"""Final approach and perch. On the 24 fps timeline the feet touch at ticks 1248 and 1249."""

from dataclasses import dataclass
from math import exp, hypot, pi, radians, sin, tau

from film import (
    angleof,
    between,
    clamp,
    dot,
    elbow,
    lerp,
    line,
    move,
    oval,
    poly,
    smooth,
    tapered,
)

from .pigeon import flapping, fuselage, tail_feathers

TOUCH = 30 / 24


def bump(t, centre, width):
    return exp(-(((t - centre) / width) ** 2))


def drift(t):
    return -1094 * max(0, 1 - t / 1.454) ** 1.905 + 2.95 * bump(t, 1.507, 0.122)


def magnify(t):
    return 1.77 + 1.37 * smooth((t - 0.18) / 1.05)


def camera(t):
    lens = smooth((t - 1.71) / 2.73)
    return 976 + 115 * lens, 682 + 64 * lens, 1 + 0.983 * lens


@dataclass
class Arrival:
    t: float
    fixed_camera: bool = False

    def __post_init__(self):
        t = self.t
        phase = tau * (t - 0.15) / 0.33 + 3.72
        self.flare = smooth((t - 0.47) / 0.7)
        self.rest = smooth((t - 1.25) / 0.72)
        self.pull = smooth((t - 0.15) / 0.76)
        self.snap = 7.21 * bump(t, 1.361, 0.113) * smooth((t - 1.236) / 0.095) - 1.29 * bump(
            t, 1.596, 0.124
        )
        stop = smooth((t - 1.347) / 0.15)
        self.wave = lerp(phase, 4 * tau + 2.08, stop)
        self.strength = 0.95 - 0.085 * self.flare
        self.bank = -0.108 + 0.075 * sin(t * 2.83) - 0.167 * self.flare
        self.yaw = 0.197 - 0.073 * self.flare
        self.height = (274 + 28 * sin(pi * t / 1.25)) * max(0, 1 - t / 1.25) + 33.8 * sin(
            pi * clamp(t / 1.25)
        ) ** 2
        self.rail_x, self.rail_y, self.zoom = (976, 682, 1) if self.fixed_camera else camera(t)
        self.z = magnify(t) * self.zoom
        self.x = self.rail_x + self.zoom * drift(t)
        self.bob = 2.62 * sin(phase - 0.94) * (1 - self.flare)
        self.breath = 0.54 * sin(3.62 * t) * self.rest
        self.y = (
            self.rail_y
            + 14 * self.zoom
            - self.height
            + self.z * (-44.72 + self.snap + self.bob + self.breath)
        )
        self.pitch = (
            lerp(5.04 - 19.84 * self.flare, -0.67, self.rest)
            + 3.46 * bump(t, 1.375, 0.104)
            + 0.54 * sin(4.22 * t)
        )
        self.posture = 0.28 * self.flare + 0.72 * self.rest
        self.steady = smooth((t - 1.33) / 0.61)
        self.fold = clamp((t - 1.361) / 0.688)
        self.fan = clamp(
            0.17
            + 0.82 * smooth((t - 0.338) / 0.61)
            - 0.56 * smooth((t - 0.97) / 0.39)
            - 0.39 * smooth((t - 1.33) / 0.59)
        )
        # The tail fans under the air brake, then levels above the rail.
        height = (
            1.33
            + 34 * self.flare
            - 17 * smooth((t - 0.971) / 0.382)
            + 2 * self.rest
            + 2.13 * bump(t, 1.57, 0.128)
        )
        self.drop = (
            height
            - 10.1 * self.flare * (1 - self.steady)
            + (123 - 10 * self.fan) * sin(radians(self.pitch))
        )

    def contact(self, side):
        # Body continues forward over fixed toes during compression.
        t = self.t
        time = TOUCH + (1 - side) / 48
        aft = -0.5 * (1 - side)
        q = t + 0.04167 * aft
        spread = smooth((q - 0.499) / 0.604)
        base = side * 10.92 + 2.9
        fixed = base - drift(t) / magnify(t)
        reach = base + 8.28 + 6.18 * bump(q, 0.94, 0.154)
        forward = lerp(reach, fixed, smooth((q - 1.15) / 0.10))
        x = lerp(-38 + 5 * side, forward, spread)
        plane = (self.rail_y + (14 + side * 2.39) * self.zoom - self.y) / self.z
        stretch = lerp(12.9 + side * 1.23, 43.24 + side * 0.73, spread)
        y = lerp(stretch, plane, smooth((t - time + 0.075) / 0.075)) if t <= time else plane
        # A planted foot is horizontal and has three forward toes and a hallux.
        curl = 1 - smooth((q - 0.68) / 0.55)
        return x, y, spread, curl


def claws(side, curl, touch):
    near = side > 0
    scale = "ff9970" if near else "bc6055"
    skin = "cf5d4c" if near else "943d44"
    shade = "8b3440" if near else "6b3442"
    # The toes spread in depth as the pad takes weight. The claw tips hook
    # down onto the wood without changing the heel position.
    for i in (-1, 2, 0, 1):
        aft = i == -1
        length = [13.16, 9.63, 7.12, -7.58][i]
        sgn = 1 if length > 0 else -1
        root = (0.33 * sgn, -2.15)
        tip = (length * (1 - curl * 0.39), [-0.31, 1.58, -1.37, 0.28][i] + curl * (4.31 + 0.46 * i))
        bend = 0.88 + 0.50 * sin(i + 1) + 2.03 * curl
        m = (tip[0] * 0.51, tip[1] - 0.79 * bend - 0.11)
        faded = i == 2 or aft
        place = skin if not faded else shade
        for a, b, rad in [(root, m, 1.28), (m, tip, 0.921)]:
            line(*a, *b, shade, rad * 2.25)
            line(a[0], a[1] - 0.29, b[0], b[1] - 0.29, place, rad * 1.68)
            if near:
                line(a[0], a[1] - 0.74, b[0], b[1] - 0.55, scale, rad * 0.53)
        dot(*m, 1.12, place)
        if near and not faded:
            for k in range(4):
                p = between(root, m, 0.18 + 0.197 * k)
                line(p[0] - 0.06, p[1] - 0.84, p[0] + 0.07, p[1] + 0.28, shade, 0.31, 0.8)
        with move(*tip, sgn, 1, curl * 12 * sgn):
            length = 2.34 if not aft else 1.85
            poly(
                [
                    (-0.6, -0.68),
                    (0.95, -0.91, length, 0.24, length, 0.89 - 0.4 * touch),
                    (1.26, 0.22, 0.11, 0.62, -0.34, 0.46),
                ],
                "372031",
            )
            poly([(-0.43, -0.53), (0.96, -0.84, length - 0.61, 0.18)], "f7bb8c", 0.71, 0.29)
    oval(-0.18, -1.9, 2.2, 1.48, skin)
    if near:
        oval(0.09, -2.37, 1.62, 0.67, scale)


def leg(s, side):
    xx, yy, open_, curl = s.contact(side)
    near = side > 0
    pigment = "c84c4a" if near else "963845"
    lit = "ff9874" if near else "cf6755"
    root = (6.8 * side - 1, 13.1)
    heel = (xx, yy - 2.01)
    hock = elbow(root, heel, 18.9, 17.52, 1)
    hock = between((-22, 13.38 + side), hock, smooth((open_ - 0.25) / 0.75))
    line(*root, *hock, "803442", 4.03)
    line(*root, *hock, pigment, 2.65)
    tendon = between(root, hock, 0.73 - 0.07 * open_)
    tapered(root, tendon, 5.31, 3.39, "a38d87" if near else "785761", "d0bfa7", "483743")
    with move(*hock, rot=angleof(hock, heel)):
        n = hypot(hock[0] - xx, hock[1] - heel[1])
        tapered((0, 0), (n, 0), 1.81, 1.39, pigment, lit, "722c3a")
        for j in range(8):
            x = (0.13 + 0.093 * j) * n
            poly([(x, -1.29), (x + 0.52, -0.37, x + 0.24, 0.81)], "6c2e3b", 0.57, 0.43)
            line(x + 0.51, -1.17, x + 0.73, -0.6, lit, 0.4, 0.61)
    with move(xx, yy, rot=159 * (1 - open_) + 16 * curl):
        claws(side, curl, smooth((s.t - TOUCH + 0.07) / 0.085))


def wingbeat(s, side):
    # The far wing lags by less than a frame while the primaries stack.
    closing = clamp(s.fold - (1 - side) * 0.021 * sin(pi * s.fold))
    flap = 1 - s.steady
    with move(0, 0, rot=s.pitch * 0.61 * flap):
        flapping(
            s.wave,
            side,
            s.strength,
            s.bank,
            False,
            3,
            brake=s.flare,
            closing=closing,
            yaw=s.yaw,
            shutter=0.081 * (1 - s.flare * 0.68) * flap,
        )


def draw_landing(t, *, fixed_camera=False):
    s = Arrival(t, fixed_camera=fixed_camera)
    q = smooth((t - 0.18) / 1.12)
    # Contact shadows converge onto two fixed patches when the claws touch.
    oval(
        s.x - s.z * 21,
        s.rail_y + s.zoom * 15,
        100 * s.z,
        (6.11 + 0.5 * q) * s.z,
        "200f26",
        0.45 * q,
        0,
        7,
    )
    for side in [-1, 1]:
        footx, footy, _, _ = s.contact(side)
        pressure = smooth((t - TOUCH + (side - 1) / 48 + 0.126) / 0.128)
        oval(
            s.x + footx * s.z,
            s.rail_y + (14 + side * 2.39) * s.zoom,
            16.5 * s.z,
            1.45 * s.z,
            "1b1327",
            0.55 * pressure,
            0,
            2.8,
        )
    with move(s.x, s.y, s.z):
        wingbeat(s, -1)
        leg(s, -1)
        leg(s, 1)
        with move(0, 0, rot=s.pitch):
            tail_feathers(s.drop, s.fan, True, False, True, s.posture)
            # After recovery, a short look toward the roof and a quiet blink.
            glance = smooth((t - 2.27) / 0.217) - smooth((t - 2.826) / 0.339)
            blink = bump(t, 2.134, 0.048) + bump(t, 3.575, 0.049)
            nod = (
                -s.pitch * 0.95
                + 4.27 * s.flare * (1 - s.rest)
                + 4.87 * glance
                - 3.78 * smooth((t - 3.04) / 0.76)
            )
            reach = 2.36 * (1 - s.pull) + 2.27 * glance - 1.3 * smooth((t - 3.14) / 0.396)
            fuselage(
                t,
                s.posture,
                False,
                True,
                nod,
                reach,
                -0.61 * s.bob - 0.36 * s.snap + 0.87 * glance,
                blink,
            )
        wingbeat(s, 1)
