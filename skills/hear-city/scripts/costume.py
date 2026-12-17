"""Paint a solved hand in layers. Contours adapted from the Chengdu and Suzhou visitors."""

from dataclasses import dataclass
from math import sin, cos, radians, degrees, atan2, hypot
from ink import move, poly, clip, path, lin, vert, oval, dot, line
from handrig import CHAINS, Pose


@dataclass(frozen=True)
class Robe:
    upper: tuple[str, ...]
    lower: tuple[str, ...]
    fold: str
    leaves: bool = False
    rolled: bool = False


JADE = Robe(
    ("a8dfc2", "468e85", "297476", "194346"),
    ("a1d6ad", "488d7d", "26626b"),
    "195552",
    True,
)
APRICOT = Robe(
    ("ffe4a2", "f9aa52", "dc6834", "bc5034"), ("ffce79", "f7a64b", "d47536"), "af4627"
)
RIVER = Robe(
    ("91b6a4", "377a79", "163d4a"),
    ("96b9aa", "599987", "275967"),
    "183944",
    rolled=True,
)


def _local(p):
    return move(
        *p.handle.center, p.side * p.scale * p.spread, p.scale, rot=p.handle.angle
    )


def far(p: Pose):
    with _local(p):
        _thumb(p.kind != "pinch")


def near(p: Pose, robe=JADE):
    with _local(p):
        # Continue both wrist contours under a rolled cuff, even on a foreshortened arm.
        reach = 0.62 * p.lengths[1] / p.scale if robe.rolled else 22
        _hand(p.tilt, p.kind != "pinch", p.pressure, reach=reach)
    sleeve(p, robe)


def dressed(p, prop, robe=JADE):
    """Insert a city-specific prop callback between the thumb and near fingers."""
    far(p)
    prop()
    near(p, robe)


def skeleton(p, weight=1.0):
    for i, chain in enumerate(CHAINS):
        tint = "f59249" if i == 0 else "5ae6c4"
        for a, b in zip(chain, chain[1:]):
            x, y = p.joints[a][:2]
            X, Y, z = p.joints[b]
            line(x, y, X, Y, tint, weight * 0.53, 0.85 if z >= 0 else 0.58)
            dot(X, Y, weight * 0.64, tint)
            dot(X, Y, weight * 0.25, "193345")
    for a, b in ((p.shoulder, p.elbow), (p.elbow, p.wrist)):
        line(*a, *b, "77ccff", weight * 1.2)
        dot(*a, weight * 2.25, "193345")
        dot(*a, weight * 1.55, "bcf4ff")
    dot(*p.wrist, weight * 1.7, "ffffff")
    dot(*p.handle.center, weight * 2.25, "ffd668", 1, weight * 0.65)


def block(p):
    """Unshaded silhouette for staging and occlusion review."""
    w = p.scale
    line(*p.shoulder, *p.elbow, "85929a", 39 * w)
    line(*p.elbow, *p.wrist, "a2b0b8", 31 * w)
    with _local(p):
        _hand(p.tilt, p.kind != "pinch", p.pressure, flat=True)


def mark(points, c, width, opacity=1):
    poly(points, c, opacity, width)


def _thumb(fan):
    # The thumb comes from the far side, behind the bamboo. Its pad remains
    # just above the point where the proximal index phalanx hides the shaft.
    with move(-0.45 if fan else 2.45, 1.2 if fan else -0.4, 1 if fan else 1.1, 1):
        p = [
            (-15, -1),
            (-10, -5, -9.1, -10.4, -6.9, -13.3),
            (-4.6, -16.1, -3.5, -18.3, -0.6, -18.2),
            (2.3, -18.14, 2.1, -16.2, 2.15, -13.5),
            (2.4, -8.4, 1.2, -6, 1.1, -2.6),
            (-9, 4.5),
        ]
        poly(p, lin(-6, -18, 1, -7, "fff0ca", "f7bd8d", "bc6247"))
        mark(p[:4], "c97951", 0.52, 0.73)
        mark(
            [(-6, -13.4), (-4.1, -13.4, -3.4, -12.6, -3.0, -11.8)], "a74c3d", 0.41, 0.48
        )
        mark([(-3.1, -16.4), (-2.4, -17.2, -1.9, -17.4, -1.4, -17.37)], "fff0c8", 0.7)
        if fan:
            poly(
                [
                    (-3, -13.3),
                    (3, -14.6, 7, -11, 8, -7.8),
                    (9, -1.5, 7.4, 5.4, 4.6, 8),
                    (1, 12, -2, 11.5, -7, 10),
                ],
                vert(-14, 12, "f4ac7c", "b76142"),
            )


def _hand(deg, fan, press, flat=False, reach=22):
    # The two wrist outlines follow the forearm all the way under the cuff.
    a = radians(deg)

    def w(u, v):
        return (-17 + u * cos(a) - v * sin(a), 6 + u * sin(a) + v * cos(a))

    if fan:
        tips = [
            (-6, -11.5, -2.65, -12.9),
            (1.4, -14.5, 6.6, -14.35, 8.9 - 0.35 * press, -12.06),
            (10.9, -10.4, 10.55, -8.3, 9.25 - 0.35 * press, -7.05),
            (12.08, -5.49, 11.75, -2.0, 9.54 - 0.35 * press, -0.72),
            (11.05, 1.3, 9.4, 4.4, 7.64, 5.16),
            (8.3, 8.48, 4.99, 10.72, 2.16, 11.3),
            (-3.8, 12.6, -5.4, 12.85, -9.2, 13.4),
        ]
    else:
        tips = [
            (-8.24, -10.87, -2.62, -13.4),
            (-0.26, -14.4, 2.07, -15.04, 3.83, -14.22),
            (
                5.71,
                -13.29,
                8.19 - 0.7 * press,
                -11.65,
                8.33 - 0.7 * press,
                -9.21 + 0.28 * press,
            ),
            (
                8.47 - 0.7 * press,
                -7.71,
                7.22 - 0.59 * press,
                -6.94,
                5.63 - 0.34 * press,
                -7.74 + 0.31 * press,
            ),
            (3.32, -8.98, 1.96, -9.44, 0.34, -8.87),
            (-1.63, -8.2, -3.13, -6.61, -4.23, -5.08),
            (-0.91, -6.77, 1.46, -7.37, 3.19 - 0.38 * press, -5.66 - 0.68 * press),
            (
                4.53 - 0.49 * press,
                -4.16 - 0.68 * press,
                5.54 - 0.48 * press,
                -1.12 - 0.57 * press,
                4.85 - 0.52 * press,
                0.52 - 0.32 * press,
            ),
            (4.23, 1.95, 2.22, 2.52, 0.96, 1.53),
            (0.22, 1.01, -0.59, 0.28, -1.4, 0.56),
            (0.83, 2.04, 0.34, 5.02, -2.86, 6.80),
            (-3.1, 9.72, -6.69, 11.57, -9.15, 12.39),
        ]
    back = [
        w(-reach, -8.3),
        (*w(-11, -7.72), *w(-5, -6.76), *w(-2, -6.71)),
        (*w(1.7, -6.66), *tips[0]),
    ]
    outline = (
        back
        + tips[1:]
        + [
            (-12.6, 13.3, *w(-0.7, 6.93), *w(-4.0, 7.01)),
            (*w(-10, 7.2), *w(-15, 8.2), *w(-reach, 8.9)),
        ]
    )
    if flat:
        poly(outline, "d1d9dc")
        return
    poly(outline, lin(-8, -11, -2, 13, "ffe6ba", "ffce9c", "f7b481", "db875c"))
    with clip(path(outline)):
        oval(-9.4, -2.8, 9.5, 7.8, "ffdfb6", 0.55, blur=3.0)
        oval(8, 4, 6, 17, "b35a44", 0.33, blur=3)
        # A single soft shadow where skin disappears into the silk.
        shade = reach - 15
        poly(
            [
                w(-reach - 1, -20),
                w(-shade, -16),
                w(-shade + 1.4, 16),
                w(-reach - 1, 21),
            ],
            "91432b",
            0.15,
        )
        if fan:
            split = [
                [(-6, -5.6), (-3.1, -7.94, 4.6, -9.4, 9.25 - 0.35 * press, -7.05)],
                [(-6.65, 0.14), (-2.2, -1.52, 5.84, -1.42, 9.54 - 0.35 * press, -0.72)],
                [(-9.33, 6.15), (-4.77, 5.64, 2.74, 5.6, 7.64, 5.16)],
            ]
        else:
            split = [
                [(-9.0, -1.63), (-6.7, -3.38, -5.72, -4.69, -4.23, -5.08)],
                [(-10.58, 3.8), (-7.58, 2.4, -4.56, 0.05, -1.4, 0.56)],
                [(-11.4, 8.25), (-8.38, 7.64, -5.38, 5.65, -2.86, 6.80)],
            ]
        for curve in split:
            end = curve[1]
            x, y = curve[0]
            with move(0, 0.64):
                mark(curve, "ffedc6", 0.46, 0.48)
            poly(
                [
                    (x, y),
                    end,
                    (end[4], end[5] + 0.47),
                    (end[2], end[3] + 0.64, end[0], end[1] + 0.13, x, y),
                ],
                "a54e37",
                0.8,
            )
        points = (
            [(4.22, -12, 8), (4.87, -5.84, 3), (4, 0, -5), (2.19, 6.02, -9)]
            if fan
            else [
                (1.51, -13.51, 12),
                (1.06 - 0.31 * press, -5.73 - 0.5 * press, 26),
                (-4.51, 1.65, 16),
                (-6.01, 7.83, -12),
            ]
        )
        for i, (x, y, r) in enumerate(points):
            with move(x, y, 1 if (i < 2 or fan) else 0.72, rot=r):
                mark(
                    [(-2.64, 0.16), (-1.9, -0.47, -0.38, -0.54, 0.1, -0.21)],
                    "fff1c9",
                    0.64,
                    0.85,
                )
                mark(
                    [(0.85, 0.09), (0.27, 0.68, 0.47, 1.35, 0.72, 1.61)],
                    "be674b",
                    0.38,
                    0.53,
                )
                if i < 2:
                    mark([(1.57, 0.36), (1.29, 0.91, 1.39, 1.35)], "bd6546", 0.34, 0.53)
        mark(
            [(-15.5, 2.43), (-12.74, 0.44, -11.72, -3.01, -7.3, -6.28)],
            "fff4ce",
            0.63,
            0.51,
        )
        mark(
            [(-15.31, 6.65), (-12.68, 6.2, -10.5, 3.62, -8.42, 1.52)],
            "c97152",
            0.36,
            0.27,
        )
        if not fan:
            with move(6.61 - 0.62 * press, -9.76 + 0.16 * press, rot=41 + 12 * press):
                oval(0, -0.15, 1.83, 0.78, "fff0db", 0.9)
            with move(4 - 0.48 * press, -1.32 - 0.5 * press, rot=77):
                oval(0, -0.15, 1.42, 0.60, "ffe9ce", 0.68)
    mark(outline[:3], "be724a", 0.53, 0.63)
    mark([outline[2][-2:]] + outline[3:5], "ffedc7", 0.56, 0.87)
    mark([outline[4][-2:]] + outline[5:], "974432", 0.51, 0.68)


def sleeve(p, robe):
    sx, sy = p.shoulder
    ex, ey = p.elbow
    rx, ry = p.wrist
    upper, lower = p.lengths
    width = p.scale
    if robe.rolled:
        # Short work clothes leave bare forearm between cuff and palm.
        with move(sx, sy, width, rot=degrees(atan2(ey - sy, ex - sx))):
            length = upper / width
            poly(
                [
                    (-10, -11),
                    (-6, -20, 9, -19, 22, -16),
                    (length, -18),
                    (length + 22, -15, length + 27, 16, length, 19),
                    (22, 21, -18, 15, -10, -11),
                ],
                vert(-18, 20, *robe.upper),
            )
            poly(
                [(-5, -12), (12, -19, length - 18, -11, length - 10, -15)],
                "b5d6b9",
                0.82,
                1.3,
            )
        with move(ex, ey, width, rot=degrees(atan2(ry - ey, rx - ex))):
            n = 0.5 * lower / width
            poly(
                [
                    (-7, -12),
                    (6, -18, n - 11, -14, n, -15),
                    (n, 14),
                    (5, 17, -7, 20, -13, 12),
                    (-19, 1, -13, -10, -7, -12),
                ],
                vert(-15, 16, *robe.lower),
            )
            poly([(-10, 9), (-1, 14, 6, 10, n - 5, 13)], robe.fold, 0.7, 1.3)
            poly([(-6, -11), (4, -10, 5, -7, n - 8, -10)], "bdd7b3", 0.7, 1.4)
            line(n, -13, n, 13, "ffe4ad", 6)
            line(n + 2, -13, n + 2, 13, robe.fold, 1.4)
        return
    # Two tailored curved sleeve panels meet at a flexing elbow.
    angle = degrees(atan2(ey - sy, ex - sx))
    with move(sx, sy, upper / 81, width, rot=angle):
        poly(
            [
                (-16, -9),
                (-10, -28, 13, -26, 20, -24),
                (78, -21),
                (107, -15, 109, 16, 86, 33),
                (46, 38, 12, 31, -6, 19),
                (-12, 13, -18, 1, -16, -9),
            ],
            vert(-26, 32, *robe.upper),
        )
        poly([(-8, -17), (19, -27, 58, -18, 71, -21)], "ffeabd", 0.7, 1.8)
        for i in range(3):
            poly(
                [(6 + 3 * i, 10), (27, 21, 55, 22 + 4 * i, 73, 23 + i)],
                robe.fold,
                0.47,
                1.25,
            )
        for j in range(10 if robe.leaves else 0):
            yy = 1 + 11 * sin(0.46 * j)
            xx = 14 + j * 5.4
            with move(xx, yy, rot=29 * j):
                poly([(0, 0), (0, -5, 4, -7, 5, -5), (4, -1, 0, 0)], "c6db9d", 0.65)
                dot(0, 0, 0.84, "ffecab", 0.94)
    length = hypot(ry - ey, rx - ex)
    with move(ex, ey, width, rot=degrees(atan2(ry - ey, rx - ex))):
        n = length / width - 18
        poly(
            [
                (-12, -16),
                (6, -18, n - 19, -27, n, -23),
                (n + 1, 19),
                (35, 33, -3, 33),
                (-26, 29, -30, 7, -12, -16),
            ],
            vert(-23, 33, *robe.lower),
        )
        poly([(-21, 17), (-7, 34, 32, 26, n, 19)], robe.fold, 0.9, 1.6)
        poly([(-6, -16), (11, -23, 30, -17, 40, -22)], "fef1c2", 0.65, 1.4)
        for i in range(3):
            poly(
                [(-16, 13 + i * 4), (2, 9, 9, -6 + i, 30, -10 + i * 3)],
                robe.fold,
                0.45,
                1.1,
            )
        poly([(n - 14, -23), (n + 1, -25), (n + 2, 20), (n - 13, 23)], "284c52")
        for j in (-14, -2):
            line(n + j, -22, n + j, 20, "f4c77d", 1.25)
        for z in range(5):
            with move(n - 6, -16 + 8 * z):
                poly([(-3, 0), (0, -3), (3, 0), (0, 3), (-3, 0)], "f4cc84", 1, 1)
        poly([(n + 1, -23), (n + 9, -20), (n + 9, 16), (n + 1, 19)], "ffedbc")
        line(n + 1, -22, n + 1, 20, "904527", 1.2)
        poly([(n + 1, -23), (n + 9, -20), (n + 9, 16), (n + 1, 19)], "b07442", 0.9, 1.2)
