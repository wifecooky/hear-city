"""Autumn on the Beijing axis. The scene coordinates are 1600 by 900."""

from math import cos, pi, sin

import skia as sk

import film as f
from film import (
    RNG,
    cached,
    clamp,
    dot,
    glow,
    line,
    mix,
    move,
    oval,
    poly,
    rad,
    rect,
    vert,
)

# Mineral colours change with the sun's altitude.
skycols = [
    ("276184", "84bbbd", "fed9a4", "f9955d"),
    ("186694", "58a8c1", "c6e3d1", "ffdda3"),
    ("145388", "4897b6", "abd5ce", "fbe6ae"),
    ("31638b", "90bac2", "ffca84", "fe9657"),
    ("363762", "9c6077", "f48a62", "ffcc78"),
    ("0d2341", "1a4562", "796178", "e58960"),
    ("06172f", "103650", "325976", "b4736e"),
]


@cached
def clouds(seed, color):
    r = RNG(seed)
    for j in range(21):
        ox = r.uniform(-100, 2200)
        oy = r.uniform(44, 470)
        w = r.uniform(78, 392)
        h = r.uniform(9, 53)
        with move(ox, oy, w / 200, h / 50, r.uniform(-4, 4)):
            for k in range(7):
                a = r.uniform(-104, 23)
                b = r.uniform(-9, 20)
                c = r.uniform(24, 146)
                poly(
                    [
                        (a - 101, b + 4),
                        (a - 15, b + 1, a, b - 1, a + 25, b - 4),
                        (a + 69, b - 23, a + c, b - 4, a + 2 * c, b + 1),
                        (a + c, b + 6, a - 5, b - 2, a - 101, b + 4),
                    ],
                    color,
                    r.uniform(0.037, 0.113),
                )
    for j in range(130):
        x = r.uniform(-100, 1920)
        y = r.uniform(325, 585)
        line(
            x,
            y,
            x + r.uniform(18, 296),
            y + r.uniform(-8, 5),
            color,
            r.uniform(0.5, 3),
            r.uniform(0.04, 0.27),
        )


def heaven(t, p=0, sx=1190, sy=208, R=77, bottom=602, *, disc_alpha=1.0):
    rect(0, 0, 1600, 900, vert(0, bottom, *skycols[p]))
    if p >= 5:
        r = RNG(17)
        for j in range(123):
            x = r.random() * 1600
            y = r.random() * 450
            a = (1 - y / 600) * (0.58 + 0.32 * sin(2 * t + j * 7))
            dot(x, y, r.uniform(0.5, 1.65), "fff7cb", a)
            if j % 14 == 1:
                glow(x, y, 9, "94ebff", a)
    if R and disc_alpha > 0:
        if disc_alpha < 1:
            f.C.saveLayer(None, sk.Paint(Alphaf=disc_alpha))
        moon = p > 4
        glow(
            sx,
            sy,
            R * (4.4 if moon else 6.15),
            "ffe0a5" if moon else "ffb247",
            0.29 if moon else 0.48,
        )
        glow(sx, sy, R * 2.23, "fffbb6", 0.43 if moon else 0.76)
        dot(sx, sy, R, vert(sy - R, sy + R, "fffff0", "ffefb6" if p <= 3 or moon else "ffbd6a"))
        if moon:
            r = RNG(361)
            for j in range(25):
                q = r.random() * pi * 2
                d = R * r.uniform(0.1, 0.84)
                dot(
                    sx + cos(q) * d,
                    sy + sin(q) * d,
                    R * r.uniform(0.02, 0.14),
                    "b87546",
                    0.067,
                    0,
                    1.6,
                )
            dot(sx, sy, R + 8, "ffefbb", 0.56, 1)
        if disc_alpha < 1:
            f.C.restore()
    clouds(
        28 + p,
        "fff1c0" if p <= 3 else "ffa676",
        x=-223 - 7 * t,
        y=-20,
        w=2130,
        h=608,
        opacity=0.87 if p < 4 else 0.45,
    )


@cached
def distant(p, seed):
    rng = RNG(94 + seed)
    C = [
        ("7a776f", "e8b989"),
        ("618a90", "efce93"),
        ("537f8e", "c8d1af"),
        ("726979", "fbca8f"),
        ("66405c", "d07a59"),
        ("303555", "bd7057"),
        ("122c44", "486177"),
    ][p]
    for k in range(3):
        pts = [(-5, 383)]
        phase = rng.random() * 40
        for x in range(0, 2191, 4):
            y = (
                113
                + k * 46
                + 36 * sin(x * 0.008 + phase)
                + 17 * cos(0.024 * x + phase * 0.4)
                + 32 * cos(x * 0.003 + phase)
                + 7 * cos(x * 0.070 - phase)
                + rng.uniform(-4, 4)
            )
            pts.append((x, y))
        pts.append((2190, 383))
        poly(pts, vert(56, 301, mix(C[0], C[1], 0.43 - 0.18 * k), C[1]))
    for j in range(105):
        x = rng.uniform(0, 2140)
        y = rng.uniform(174, 235)
        w = rng.uniform(7, 51)
        h = rng.choice([0, 2, 8, 18, 39])
        rect(x, y - h, w, 318 - y + h, mix(C[0], C[1], rng.uniform(0.06, 0.55)))
    rect(0, 157, 2191, 211, vert(157, 368, (C[1], 0), C[1], C[1]), 0.63)


def mountains(t, p, y):
    distant(p, 84, x=-191 - t * 3, y=y - 268, w=2180, h=380)


def sparkle(t, seed=177, n=47):
    rng = RNG(seed)
    for k in range(n):
        x = (rng.random() * 1900 + t * rng.uniform(11, 49)) % 1900 - 150
        y = (rng.random() * 1160 - t * rng.uniform(6, 17) + sin(0.9 * t + k) * 12) % 1160 - 130
        r = rng.uniform(0.5, 2.25)
        a = (0.5 + 0.49 * sin(1.57 * t + k)) ** 2
        if k % 5 == 2:
            glow(x, y, r * 6, "ffd166", a * 0.39)
        dot(x, y, r, "fff3c3", a * 0.77)


def leaf(x, y, z, ang, color, fold=1):
    with move(x, y, z, z * fold, ang):
        poly(
            [
                (0, 11),
                (-1, 2, -17, -3, -13, -12),
                (-10, -17, -6, -18, -3, -16),
                (-1, -9),
                (-1, -17, 4, -18, 10, -15),
                (19, -10, 4, -3, 0, 11),
            ],
            color,
        )
        poly([(0, 17), (2, 5, -5, 2, -6, -10)], "ffea88", 0.61, 0.94)
        line(0, 8, 8, -10, "ffffba", 0.74, 0.52)


def scatter(t, seed, N=13, col="ffc238", spd=1):
    r = RNG(seed)
    for j in range(N):
        z = r.uniform(0.16, 1.04)
        q = t * (0.83 + z) * spd
        a = q * 2.3 + 2 * j
        x = (r.uniform(0, 2040) + q * 82 + sin(a * 0.8) * 38) % 2040 - 210
        y = (r.uniform(0, 1170) + q * 81 + 17 * sin(a * 1.3)) % 1170 - 135
        leaf(x, y, z * 1.41, 39 + 53 * sin(a * 0.61) + q * 47, col, 0.55 + 0.46 * cos(a))


@cached
def sprays(seed, tint):
    r = RNG(seed)
    branchcolor = ["402931", "251726", "11182a"][tint]

    def fork(x, y, ang, lenx, thick, depth):
        dx = lenx * cos(ang)
        dy = lenx * sin(ang)
        xx = x + dx
        yy = y + dy
        cy = y + dy * 0.62 + r.uniform(-0.14, 0.16) * lenx
        poly(
            [
                (x, y - thick),
                (x + dx * 0.41, cy - thick * 0.78, xx, yy - thick * 0.54),
                (xx, yy + thick * 0.54),
                (x + dx * 0.41, cy + thick * 0.78, x, y + thick),
            ],
            branchcolor,
        )
        poly(
            [(x, y + thick * 0.41), (x + dx * 0.48, cy + thick * 0.57, xx, yy + thick * 0.37)],
            "935531",
            0.54,
            thick * 0.29,
        )
        if depth == 0:
            for _ in range(r.randrange(5, 16)):
                ax = xx + r.uniform(-27, 29)
                ay = yy + r.uniform(-19, 25)
                line(xx, yy, ax, ay, branchcolor, 1, 0.72)
                leaf(
                    ax,
                    ay,
                    r.uniform(0.43, 1.45),
                    r.uniform(0, 360),
                    r.choice(
                        [
                            ["df7a16", "ffc330", "ec9f1e", "ffda46", "ffcc47", "c45414", "ffed94"],
                            ["aa3f18", "c85a20", "e88222", "f79f2a", "ffd649", "993020"],
                            ["142032", "071927", "233141", "172c35", "384044"],
                        ][tint]
                    ),
                    r.uniform(0.72, 1.2),
                )
        else:
            for sg in [-1, 1]:
                fork(
                    xx,
                    yy,
                    ang + sg * r.uniform(0.19, 0.81),
                    lenx * r.uniform(0.55, 0.78),
                    thick * 0.54,
                    depth - 1,
                )
            if depth in (2, 4):
                fork(
                    x + dx * 0.6,
                    cy,
                    ang + r.choice([-1.1, 0.8]),
                    lenx * 0.55,
                    thick * 0.36,
                    depth - 2,
                )

    fork(-45, 74, 0.25, 331, 33, 5)
    fork(-35, 163, 0.69, 215, 15, 4)
    fork(60, 0, 0.143, 310, 19, 4)


def branch(t, left=True, x=0, y=-54, z=1, seed=17, tint=0):
    with move(x if left else 1600 - x, y, z if left else -z, z, 0.93 * sin(t * 0.91)):
        sprays(seed, tint, x=0, y=0, w=962, h=860, scale=1.3)


trees = [
    ("163e39", "61723c", "efad31"),
    ("843a1d", "dc7823", "ffcd3a"),
    ("4c4126", "b2701b", "fcd152"),
    ("602627", "b7381b", "f69830"),
    ("10202c", "224437", "526342"),
    ("0a1524", "172733", "524034"),
]


def grove(x, y, r, typ, rng, detail=1):
    a, b, c = trees[typ]
    oval(x, y, r, r * 0.64, a, 0.91)
    for j in range(int(19 * detail)):
        phi = rng.random() * 6.28
        rad = rng.random() ** 0.56
        X = x + r * rad * cos(phi)
        Y = y + r * 0.71 * rad * sin(phi)
        w = r * rng.uniform(0.18, 0.4)
        brightness = clamp(
            0.44 + (y - Y) / r * 0.72 + (X - x) / r * 0.16 + rng.uniform(-0.23, 0.23)
        )
        color = (
            mix(a, b, brightness * 1.55)
            if brightness < 0.65
            else mix(b, c, (brightness - 0.65) * 2.72)
        )
        oval(X, Y, w, w * rng.uniform(0.49, 0.92), color)
        for k in range(8):
            rr = w * rng.uniform(0.085, 0.49)
            oval(
                X + rng.uniform(-0.95, 0.95) * w,
                Y + rng.uniform(-0.83, 0.54) * w,
                rr,
                rr * 0.77,
                color,
            )
        for k in range(int(17 * detail)):
            rr = w * rng.uniform(0.016, 0.13)
            oval(
                X + rng.uniform(-0.88, 0.95) * w,
                Y + rng.uniform(-0.84, 0.21) * w,
                rr,
                rr * 0.72,
                (c if k % 3 else a),
                rng.uniform(0.24, 0.62),
            )


def bricks(x, y, w, h, s, c1, c2, rng, op=1):
    rect(x, y, w, h, vert(y, y + h, c1, c2), op)
    dy = s * 0.283
    for j in range(int(h / dy) + 1):
        yy = y + j * dy
        for i in range(int(w / s) + 2):
            xx = x + s * (i - 0.5 * (j % 2))
            x1 = max(x, xx)
            x2 = min(x + w, xx + s - 1)
            if x2 > x1:
                rect(
                    x1,
                    yy,
                    x2 - x1,
                    min(dy - 1, y + h - yy),
                    rng.choice(["fff1bd", "161328"]),
                    op * rng.uniform(0.019, 0.125),
                )
                line(x1, yy, x2, yy, "fee0ad", max(0.6, s * 0.012), 0.18 * op)


def lantern(x, y, k, t, lit=False):
    with move(x, y, k, k, 3.1 * sin(1.35 * t + x)):
        if lit:
            glow(0, 37, 93, "fe6e22", 0.59)
        line(0, 0, 0, 20, "421c23", 2.7)
        rect(-11, 17, 22, 7, "502224")
        rect(-10, 19, 20, 3, "f3b846")
        oval(0, 44, 31, 23, rad(6, 39, 36, "ffdf6e" if lit else "ff7650", "ec3219", "8f1119"))
        for b in [-23, -12, 0, 12, 23]:
            poly([(b * 0.23, 22), (b * 1.59, 39, b * 1.43, 52, b * 0.23, 66)], "ffa443", 0.69, 1.22)
        rect(-10, 65, 20, 6, "6b2014")
        rect(-9, 66, 18, 3, "ffcf48")
        for j in range(-2, 3):
            line(j, 70, 1.5 * j + 2.4 * sin(t * 2.6 + x), 91 + cos(j) * 3, "e44917", 1.62)
        dot(0, 74, 3, "ffca45")


def glints(t, sx, y0, depth, seed=99):
    r = RNG(seed)
    for j in range(937):
        v = r.random()
        x = sx + (r.random() - 0.5) * (161 + v * 461)
        y = y0 + v * depth + 1.67 * sin(1.22 * t + j)
        a = (0.5 + 0.49 * cos(3.71 * t + j * 82)) ** 2 * (1 - abs(x - sx) / (128 + v * 235)) ** 2
        oval(x + 7 * cos(t * 1.3 + j), y, 1.32 + v * 8 * r.random(), 0.61 + v * 0.83, "ffeab9", a)
