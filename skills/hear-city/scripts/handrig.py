"""Planar arm IK and 2.5D hand poses. Points use the actor's space, +z towards camera."""

from dataclasses import dataclass
from math import atan2, cos, degrees, dist, isfinite, radians, sin, sqrt

Point = tuple[float, float]
Joint = tuple[float, float, float]
CHAINS = tuple((0, i, i + 1, i + 2, i + 3) for i in (1, 5, 9, 13, 17))


@dataclass(frozen=True)
class Handle:
    """Axis from top to bottom. Station is distance from start, not a screen offset."""

    top: Point
    bottom: Point
    radius: float
    station: float

    def __post_init__(self):
        if (
            not all(map(isfinite, (*self.top, *self.bottom, self.radius, self.station)))
            or self.radius <= 0
            or not 0 < self.station < dist(self.top, self.bottom)
        ):
            raise ValueError("握点应在有长度的柄上，半径须为正")

    @property
    def axis(self):
        length = dist(self.top, self.bottom)
        return tuple((b - a) / length for a, b in zip(self.top, self.bottom))

    @property
    def angle(self):
        u, v = self.axis
        return degrees(atan2(-u, v))

    @property
    def center(self):
        return tuple(x + self.station * d for x, d in zip(self.top, self.axis))

    @classmethod
    def upright(cls, center, angle, radius, above, below):
        r = radians(angle)

        def at(d):
            return center[0] - sin(r) * d, center[1] + cos(r) * d

        return cls(at(-above), at(below), radius, above)


@dataclass(frozen=True)
class Pose:
    handle: Handle
    shoulder: Point
    elbow: Point
    lengths: Point
    joints: tuple[Joint, ...]
    kind: str
    side: int
    scale: float
    spread: float
    pressure: float

    @property
    def wrist(self):
        return self.joints[0][:2]

    @property
    def tilt(self):
        # Forearm angle in the handle frame, accounting for mirrored actors.
        u, v = self.handle.axis
        x, y = (a - b for a, b in zip(self.wrist, self.elbow))
        return degrees(atan2(x * u + y * v, self.side * (x * v - y * u) / self.spread))


def hinge(a, b, lengths, bend):
    r, s = lengths
    d = dist(a, b)
    if (
        not all(map(isfinite, (*a, *b, r, s)))
        or min(r, s, d) <= 0
        or not abs(r - s) <= d <= r + s
    ):
        raise ValueError(
            f"腕点超出手臂可达范围，距离 {d:.3f}，可达 {abs(r - s):g} 至 {r + s:g}"
        )
    c = (r * r - s * s + d * d) / (2 * d)
    h = sqrt(max(0, r * r - c * c)) * bend
    x, y = ((v - u) / d for u, v in zip(a, b))
    return a[0] + x * c - y * h, a[1] + y * c + x * h


def _fingers(kind, depth, p):
    # Wrist + 4 landmarks per digit. Thumb and index pads straddle the cylinder.
    # The remaining fingertips tuck behind it in a power grip.
    front = depth + 2.1
    back = -front
    thumb = [(-12, 1, -1), (-8, -6, back), (-4, -12, back), (0, -15, back)]
    if kind == "pinch":
        fingers = [
            [
                (-8, -7, front),
                (0, -11, front),
                (4, -11, front),
                (6.3 - 0.7 * p, -9 + 0.28 * p, front),
            ],
            [
                (-9, -2, front),
                (-3, -4, front),
                (2, -4 - 0.5 * p, front),
                (3.3 - 0.5 * p, -1 - 0.5 * p, front),
            ],
            [(-10, 3, 2), (-6, 2, 3), (-2, 3, front), (-3.6, 5, 1)],
            [(-11, 7, 2), (-8, 7, 3), (-6, 8, 2), (-8, 10, 0)],
        ]
    else:
        fingers = [
            [
                (x - 10, y + 2, front),
                (0, y, front),
                (x + 6.5 - 0.35 * p, y + 0.2, front - 0.6),
                (x + 5 - 0.5 * p, y + 1.2, back),
            ]
            for x, y in [(1, -10.3), (1.7, -4), (0.7, 2), (-1.2, 8)]
        ]
    return [(-17, 6, 0), *thumb, *(pt for finger in fingers for pt in finger)]


def solve(
    shoulder: Point,
    handle: Handle,
    *,
    kind="wrap",
    lengths=(81.0, 84.0),
    scale=1.0,
    side=1,
    bend=1,
    pressure=0.0,
) -> Pose:
    """Solve once, then use the same pose for blocking, ink and diagnostics."""
    if (
        kind not in ("pinch", "wrap", "power")
        or side not in (-1, 1)
        or bend not in (-1, 1)
    ):
        raise ValueError("请选择 pinch、wrap 或 power，side 和 bend 取 1 或 -1")
    if not 0 <= pressure <= 1 or not isfinite(scale) or scale <= 0:
        raise ValueError("手的比例须为正，握力取 0 至 1")
    depth = handle.radius / scale
    if not 0.4 <= depth <= 12:
        raise ValueError("柄太粗或太细，请调整道具、手的尺寸或握姿")
    if (
        handle.station < 15 * scale
        or dist(handle.top, handle.bottom) - handle.station < 8 * scale
    ):
        raise ValueError("握点太靠近柄端，手指会悬空")
    spread = 1 + 0.038 * (depth - {"pinch": 1.765, "wrap": 2.825, "power": 6.5}[kind])
    u, v = handle.axis
    cx, cy = handle.center

    def place(x, y, z):
        x *= side * spread
        return (cx + scale * (x * v + y * u), cy + scale * (-x * u + y * v), scale * z)

    joints = tuple(place(*p) for p in _fingers(kind, depth, pressure))
    elbow = hinge(shoulder, joints[0][:2], lengths, bend)
    return Pose(
        handle, shoulder, elbow, lengths, joints, kind, side, scale, spread, pressure
    )


def solve_scull(
    shoulders,
    shaft: Handle,
    guide: Point,
    *,
    rope_radius=1.25,
    scales=(0.399, 0.37),
    lengths=(28, 26),
    side=-1,
    bend=-1,
    tail=5,
):
    """A pin-mounted scull. Guide holds the lanyard tied at the operating hand.
    Keep a short straight section through the guiding hand before bending to the deck.
    """
    x, y = shaft.center
    gx, gy = guide
    rope = Handle.upright(
        guide,
        degrees(atan2(x - gx, gy - y)),
        rope_radius,
        dist(shaft.center, guide),
        tail,
    )
    far = solve(
        shoulders[0],
        shaft,
        kind="power",
        scale=scales[0],
        lengths=lengths,
        side=side,
        bend=bend,
    )
    near = solve(
        shoulders[1],
        rope,
        kind="wrap",
        scale=scales[1],
        lengths=lengths,
        side=side,
        bend=bend,
    )
    return far, near


def errors(pose: Pose, actual: Handle):
    """Measure against a separate rendered prop. A shifted shaft or axial slip must fail."""
    if len(pose.joints) != 21 or not all(
        isfinite(c)
        for point in (*pose.joints, pose.elbow, pose.shoulder)
        for c in point
    ):
        raise ValueError("手部需要 21 个有效关节点")
    axis = actual.axis

    def local(j):
        x, y, z = pose.joints[j]
        x -= actual.top[0]
        y -= actual.top[1]
        return x * axis[1] - y * axis[0], x * axis[0] + y * axis[1], z

    pad = actual.radius + 2.1 * pose.scale
    error = slip = 0.0
    for j, offset, sign in (
        (4, -15, -1),
        (6, -11 if pose.kind == "pinch" else -10.3, 1),
    ):
        x, d, z = local(j)
        error = max(
            error, abs(x), abs(z - sign * pad), -d, d - dist(actual.top, actual.bottom)
        )
        slip = max(slip, abs(d - actual.station - offset * pose.scale))
    return dict(
        contact=error,
        slip=slip,
        bone=max(
            abs(dist(a, pose.elbow) - r)
            for a, r in zip((pose.shoulder, pose.wrist), pose.lengths)
        ),
    )
