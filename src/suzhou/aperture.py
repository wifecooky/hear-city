"""The path of the camera is continuous from the last step through the garden window."""

from math import sin, cos, pi, tau
from random import Random
from functools import lru_cache
from ink import line, poly, rect, dot, glow, move, vert, lin, lerp as L, smooth
import banks
from walk import wrist, girl_pos


def E(a, b, t):
    return smooth((t - a) / (b - a))


def integral(a, b, t):
    if t <= a:
        return 0.0
    if t >= b:
        return t - (a + b) * 0.5
    u = (t - a) / (b - a)
    return (b - a) * u**3 * (1 - 0.5 * u)


def radius(t):
    # Integrate eased velocities. No stop or change of speed at the scene boundary.
    return (
        46
        + 98 * integral(14, 16.2, t)
        - 60 * integral(16.36, 18.35, t)
        + 320 * integral(18.62, 21.6, t)
    )


def sightline(t):
    x = girl_pos(t)[0]
    _, _, rotation, fx, fy = wrist(t)
    k = E(14.0, 17.17, t)
    size = radius(t) / 46.0
    # Follow the fan as it rises. A small antiphase correction keeps the push centred.
    anchor = L(399 + (x - 228) * 0.70, fx, k)
    height = L(400, fy, k)
    ty = L(440, 410, k)
    return (anchor, height, size, 800, ty), (
        800 + (fx - anchor) * size,
        ty + (fy - height) * size,
        46 * size,
        rotation,
    )


def surface():
    rect(
        -1120,
        -708,
        2240,
        1416,
        lin(-766, -470, 751, 471, "b3c5ab", "f2e7c9", "fff2d1", "e7d7b3", "a6ae93"),
    )
    a = Random(792)
    for i in range(750):
        x, y = a.uniform(-930, 930), a.uniform(-568, 557)
        delta = a.uniform(5, 47)
        line(
            x,
            y,
            x + delta,
            y + a.uniform(-1.5, 1.5),
            "82725a",
            a.uniform(0.5, 2),
            a.uniform(0.03, 0.11),
        )
    # Dappled light across the plaster, with slim geometric wooden sidelights.
    for j in [-1, 1]:
        with move(0, 0, j, 1):
            glow(401, -210, 483, "fff6c7", 0.54)
            for u in (0, 44, 132):
                poly(
                    [(460 + u, -670), (528 + u, -670), (196 + u, 580), (125 + u, 580)],
                    "416756",
                    0.06,
                )
            for x in (606, 778, 950):
                rect(x - 7, -556, 192, 1006, "574237", 1, 3)
                rect(x + 2, -557, 169, 1003, "a36845")
                rect(x + 6, -556, 159, 990, "423932")
                rect(
                    x + 13,
                    -529,
                    144,
                    950,
                    vert(-407, 302, "748c76", "c9c494", "e8d09b"),
                )
                for k in range(5):
                    u = x + 13 + 36 * k
                    line(u, -489, u, 417, "513c2c", 5)
                    line(u + 2, -489, u + 2, 417, "d1995a", 1.6)
                for k in range(12):
                    w = -451 + k * 81
                    for i in [0, 1]:
                        u = x + 49 + 72 * i
                        poly(
                            [
                                (u, w - 41),
                                (u + 36, w),
                                (u, w + 40),
                                (u - 36, w),
                                (u, w - 41),
                            ],
                            "57392c",
                            1,
                            5,
                        )
                        poly(
                            [
                                (u, w - 30),
                                (u + 26, w),
                                (u, w + 30),
                                (u - 26, w),
                                (u, w - 30),
                            ],
                            "9d653c",
                            1,
                            2.7,
                        )
                    line(x + 13, w - 40, x + 157, w - 40, "523326", 5)
                rect(x - 3, 329, 178, 122, vert(329, 444, "623522", "9b5e36", "4c3529"))
            rect(
                578,
                -553,
                37,
                1000,
                lin(578, 0, 617, 0, "412f24", "996040", "624335", "43302b"),
            )
            line(584, -511, 584, 438, "ffd58c", 2.4, 0.72)
            for x in (355, 377):
                rect(x, -524, 4, 981, "79663d", 0.24)
    # A single joined plinth and stone sill, receding in perspective.
    rect(-1100, 319, 2200, 358, vert(319, 533, "727968", "475c58", "506157"))
    for i in range(6):
        u = 319 + 31 * i + 2.1 * i * i
        line(-1100, u, 1100, u, "f9da9f", 4.8, 0.9)
        line(-1100, u + 6, 1100, u + 6, "2d453e", 2, 0.57)
        for j in range(-6, 7):
            x = 179 * j + 83 * (i % 2)
            line(x, u, x + x * 0.032, u + 30 + 4.2 * i, "2b423c", 2, 0.81)
    rect(-1100, 304, 2200, 18, vert(304, 322, "ffefc2", "a69976", "5e6355"))
    rect(-1130, -623, 2260, 268, vert(-540, -355, "2f4840", ("375345", 0)), 0.32)


@lru_cache(1)
def plaster():
    return banks.image(surface, -1080, -645, 2160, 1290, 1.3)


def wall(x, y, r, t):
    # The foreground frame passes faster than the garden behind it.
    z = 1 + (r - 301) * 0.00265
    with move(x, y, z):
        banks.place(plaster(), -1080, -645, 2160, 1290)
        for side in (-1, 1):
            with move(0, 0, side, 1):
                for j in range(3):
                    base = 542 + 46 * j + 55 * side
                    s = sin(t * 1.2 + 0.7 * j + side)
                    u = base - 153 + 62 * j + 10 * s
                    poly(
                        [(base, 334), (base - 56, 27, u, -432)],
                        "2c5743",
                        0.16,
                        8 + 3 * j,
                        2,
                    )
                    for n in range(5):
                        q = (n + 0.5) / 5.0
                        X = L(base, u, q)
                        Y = 337 - 757 * q
                        for h in range(5):
                            with move(
                                X, Y, 1, rot=-67 + h * 29 + 7 * sin(t * 1.65 + n + h)
                            ):
                                poly(
                                    [
                                        (0, 0),
                                        (-19, -39, 5, -81, 8, -121),
                                        (17, -39, 12, -34, 0, 0),
                                    ],
                                    "325744",
                                    0.17,
                                    0,
                                    1.8,
                                )


def rim(x, y, r, t):
    k = E(16.15, 18.02, t)
    if k <= 0:
        return
    a = (0.42 + 0.58 * k) * (r / 292) ** 0.83
    dot(x, y, r + 17 * a, "392e1d", 0.26 * k, 44 * a, 8 * a)
    dot(x, y, r + 15 * a, "143c3b", k, 32 * a)
    for d, w, c in (
        (1, 3, "73512e"),
        (4, 1.5, "ffd18e"),
        (8, 4, "415f4d"),
        (25, 2, "cab678"),
        (29, 3, "102f36"),
        (33, 2.8, "bb935a"),
    ):
        dot(x, y, r + d * a, c, k, w * a)
    # Inlaid lozenges grow out of the fan binding.
    for n in range(80):
        theta = tau * n / 80
        u = r + 17 * a
        with move(x + cos(theta) * u, y + sin(theta) * u, a, rot=n * 4.5):
            if n % 4 == 0:
                poly(
                    [(0, -9), (4, 0), (0, 9), (-4, 0), (0, -9)], "edc278", k * 0.9, 1.4
                )
                dot(0, 0, 1.8, "ffd685", k)
            else:
                dot(0, 0, 1.48, "dec286", k * 0.82)


def sheen(x, y, r, t):
    if t > 18:
        return
    q = E(15.36, 18.0, t)
    light = sin(q * pi) ** 2
    p = x + L(-1.39 * r, 1.31 * r, q)
    glow(p, y - 0.37 * r, 0.83 * r, "fff0af", 0.5 * light, 1.4)
    poly(
        [
            (p - r * 0.22, y - r),
            (p + r * 0.27, y - r),
            (p - r * 0.22, y + r),
            (p - r * 0.59, y + r),
        ],
        "fff5bd",
        0.18 * light,
    )
