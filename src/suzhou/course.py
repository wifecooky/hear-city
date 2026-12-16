"""Boat-local coordinates: distance towards the bow, towards the near rail, and height above water."""

from dataclasses import dataclass
from math import sin, pi, hypot
from ink import smooth
from aperture import integral


def ease(a, b, t):
    return smooth((t - a) / (b - a))


@dataclass(frozen=True)
class Pose:
    x: float
    y: float
    size: float
    side: float
    head: float
    pitch: float
    t: float
    night: bool
    street: bool
    light: float

    def screen(self, u, v, h=0):
        # Local pinhole projection preserves a straight keel at any yaw.
        z = self.head * u + self.side * v
        k = self.size / (1 - z * self.size / 1870.0)
        return self.x + k * (self.side * u - self.head * v), self.y + k * (
            self.pitch * z - h
        )

    def ago(self, age):
        return route(self.t - age, self.night, self.street)

    def water_args(self):
        bx, by = self.screen(*oar(self.t)[4])
        return (self.x, self.y, self.size, self.side, self.head, self.pitch, bx, by)


def route(t, night=False, street=False):
    if street:
        # The second camera is on the bank, facing across the water.
        return Pose(
            658 + 220 * (t - 11),
            566 + 2.1 * sin(0.63 * t),
            0.496,
            0.99955,
            0.0299966,
            0.178,
            t,
            False,
            True,
            1.0,
        )
    q = (t - 45.08) * 0.556 if night else t
    # One smooth centreline. The helm begins the bend *after* the stern clears the arch.
    x = 722 + 5 * q + 0.76 * q * q + 0.224 * q**3
    y = 456 + 8.5 * q + 19.5 * integral(0.35, 4.65, q) - 25 * integral(5.4, 11.4, q)
    vx = 5 + 1.52 * q + 0.672 * q * q
    vy = 8.5 + 19.5 * ease(0.35, 4.65, q) - 25 * ease(5.4, 11.4, q)
    z = (y - 390) / 332
    pitch = 0.175 + 0.121 * z
    mag = hypot(vx * pitch, vy)
    return Pose(
        x, y, z, vx * pitch / mag, vy / mag, pitch, t, night, False, ease(2.22, 5.64, q)
    )


def oar(t):
    # One traverse per 1.32 s. Pitch changes at the end of a sweep, never lifting the tip.
    ph = (t - (5.42 if t < 20 else 49.73)) * pi / 1.32
    s = sin(ph)
    sx, sy, sz = -287, 49, 63
    ux, uy, uz = 46 + 14 * s, -7 + 19 * s, 61 + 3.7 * sin(2 * ph - 0.5)

    def along(k):
        return sx + k * ux, sy + k * uy, sz + k * uz

    return ph, (sx, sy, sz), along(1), along(1.14), along(-sz / uz), along(-1.61)
