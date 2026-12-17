"""Shared drawing on a 1600 x 900 stage. All distances are in scene units."""

import ctypes as ct
from contextlib import contextmanager
from math import cos, pi, sin
from random import Random

import ink
import skia as sk
from ink import clamp, dot, glow, line, mix, move, oval, poly, rect, smooth, text, vert

from locations import BUILD

inkblue = "14293b"
navy = "122339"
cream = "fff0cb"
gold = "ffbf63"
coral = "da452c"


def E(a, b, t):
    return smooth((t - a) / (b - a))


def ramp(t, a, b):
    if t < a:
        return 0
    if t >= b:
        return t - (a + b) / 2
    u = (t - a) / (b - a)
    return (b - a) * (u**3 - 0.5 * u**4)


@contextmanager
def layer(a):
    ink.C.saveLayerAlpha(None, int(clamp(a) * 255 + 0.5))
    yield
    ink.C.restore()


def box(x, y, w, h):
    return sk.Path().addRect(sk.Rect.MakeXYWH(x, y, w, h))


def letter(s, x, y, z, c, brush=False):
    text(s, x, y, z, c, True, 1, brush)


def strip(s, x, y, sz, c):
    for j, ch in enumerate(s):
        letter(ch, x, y + j * sz * 1.12, sz, c, True)


def seal(ch, x, y, s):
    rect(x - s, y - s, 2 * s, 2 * s, "cf3e2a", 1, s * 0.13)
    letter(ch, x, y + s * 0.57, s * 1.54, cream, True)


def lamp(x, y, s, t, on=True):
    with move(x, y, s, rot=2 * sin(t * 2 + 0.007 * x)):
        line(0, -12, 0, 114, "502326", 2)
        if on:
            glow(0, 36, 100, "ff8733", 0.43)
        for j, col in enumerate(["88251e", "e34821", "ff7028", "ff9f39", "ffb643"]):
            oval(0, 40, 42 - 8 * j, 37, col if on else mix(col, "881d19", 0.3))
        for side in [-1, 1]:
            poly([(0, 4), (side * 46, 32, side * 26, 70)], "88221d", 0.6, 1.7)
        for yy in [0, 72]:
            rect(-20, yy, 40, 8, "592429", 1, 3)
            rect(-16, yy + 5, 32, 3, "f8af47")
        dot(0, 88, 6, "ea6821")
        for j in [-1, 0, 1]:
            line(j * 2, 93, 3 * j + 4 * sin(t * 2), 118, "c44321", 3)


def tree(x, y, s, seed=7, night=0):
    r = Random(seed)
    with move(x, y, s):
        poly([(-16, 20), (-6, -43, -23, -135), (3, -140), (3, -74, 17, 18)], "493735")
        for i in range(8):
            a = (i - 3.5) * 31
            b = -142 - r.random() * 63
            line(0, -50, a, b, "433431", 6)
            for j in range(13):
                u = a + r.uniform(-44, 44)
                v = b + r.uniform(-52, 12)
                rad = r.uniform(13, 42)
                col = ["214e48", "356554", "66834d", "afac59"][
                    min(3, max(0, int((-v - 110) / 39 + r.uniform(-1, 0.25))))
                ]
                dot(u, v, rad, mix(col, "11253a", night))


def hill(t, y, k, col, seed, shift=0):
    points = [(-80, 1080)]
    for x in range(-80, 1700, 13):
        a = x + seed * 917 + shift
        points.append(
            (
                x,
                y
                + k
                * (
                    0.53 * sin(a / 244)
                    + 0.31 * cos(a / 94)
                    + 0.15 * sin(a / 40)
                    + 0.06 * cos(a / 19)
                    + 0.016 * sin(a / 4)
                ),
            )
        )
    poly(points + [(1710, 1080)], col)


def sky(t, x, y, d=0, a=0, scale=1):
    # peach midday, saffron evening, deep river blue
    cols = [
        mix(mix(i, j, a), k, d)
        for i, j, k in zip(
            ("57b4be", "bad8c7", "ffe4ad", "f8ad76"),
            ("477f9b", "ed916c", "ffc978", "fff3b5"),
            ("091a37", "243e72", "6f6893", "f49170"),
        )
    ]
    rect(-180, -540, 2110, 2010, vert(-95, 640, *cols))
    if d < 1:
        glow(x, y, 396 * scale, "ffdd89", 0.76 * (1 - d))
        dot(x, y, 81 * scale, "fff6cb", 1 - d)
        glow(x, y, 920 * scale, "ffef9c", 0.34 * (1 - d), 0.135)
    rr = Random(314)
    for i in range(40):
        u = ((rr.uniform(-80, 1790) + t * 6) % 2000) - 180
        v = rr.uniform(60, 445)
        oval(
            u, v, rr.uniform(32, 246), rr.uniform(1, 6), "fff3c9", 0.26 * (1 - d * 0.83)
        )
    if d:
        for i in range(81):
            dot(
                rr.random() * 1600,
                rr.random() * 346,
                rr.random() * 1.42 + 0.42,
                "ffeec0",
                d * (0.45 + 0.2 * sin(i + t)),
            )


def ridge(t, base, shift=0, d=0):
    for k, pair in enumerate(
        [("dfac83", "605781"), ("b38778", "394777"), ("6f7776", "233857")]
    ):
        hill(
            t,
            base - 120 + 55 * k,
            123 - k * 13,
            mix(*pair, d),
            k + 47,
            shift * (0.3 + 0.22 * k),
        )


def skyline(x, y, w, h, seed, d=0, far=0):
    # stepped cluster of thin towers, alternating sunlit faces
    rr = Random(seed)
    p = x
    while p < x + w:
        b = rr.uniform(23, 61) * (1 - 0.31 * far)
        a = rr.uniform(0.15, 1) * h * (0.86 + 0.14 * sin((p - x) * 0.025))
        u = y - a
        shade = rr.choice(["495e64", "567778", "50727b", "786967", "597577"])
        shade = mix(mix(shade, "e3c899", far * 0.59), mix("12283f", "484971", far), d)
        lit = mix(mix("f5c589", "ffc790", far), "3b5072", d)
        rect(p, u, b + 2, a + 1, shade)
        rect(p, u, b * 0.23, a, lit, 0.81)
        if rr.random() < 0.6:
            rect(p + 5, u - 8, b * 0.56, 10, shade)
            if a > 130:
                line(p + b * 0.38, u - 22, p + b * 0.38, u - 3, shade, 1.6)
        if far < 0.6:
            rect(p + b * 0.43, u + 3, 2, a - 3, lit, 0.51)
            for j in range(7, int(a), 10):
                z = rr.random()
                line(p + b * 0.27, u + j, p + b * 0.89, u + j, "092943", 2, 0.31)
                a1 = E(z * 0.92, 0.10 + z * 0.92, d * 0.72)
                if a1:
                    rect(
                        p + b * 0.26,
                        u + j,
                        b * (0.23 + 0.27 * z),
                        2.4,
                        "ffd282",
                        0.89 * a1,
                    )
                    if z < 0.34:
                        rect(p + b * 0.74, u + j, b * 0.14, 2.4, cream, 0.63 * a1)
            if d > 0.3:
                line(p, u, p + b, u, "ffad68", 1.8, d * 0.74)
        p += b


def tower(x, y, w, h, col, lit, d=0, seed=2):
    r = Random(seed)
    with move(x, y - h):
        rect(0, 0, w, h, col)
        rect(0, 0, w * 0.26, h, lit)
        rect(w * 0.86, 0, w * 0.14, h, navy, 0.3)
        rect(w * 0.15, -13, 0.49 * w, 13, col)
        rect(w * 0.17, -13, 0.13 * w, 13, lit)
        for i in range(6, int(h) - 1, 13):
            rect(w * 0.28, i, w * 0.7, 5, "0c2330", 0.38)
            for j in range(6):
                litroom = E(0, 0.19, d * 0.63 - r.random())
                if litroom:
                    rect(
                        (0.29 + j * 0.112) * w,
                        i,
                        0.079 * w,
                        4,
                        ("f8b877", "ffe7a8", "aacdcc")[(seed + i + j) % 3],
                        0.85 * litroom,
                    )
            rect(0.04 * w, i, 0.15 * w, 4, "27394f", 0.38)
        line(0, 0, w, 0, lit, 2)
        line(w * 0.25, 0, w * 0.25, h, lit, 2)


def housing(x, y, w, h, seed, d=0, lit="ffc67b"):
    r = Random(seed)
    wall = mix(
        r.choice(("d6ad83", "ddb983", "f6d4a2", "e7ad78", "b4b1a1")), "33455a", d
    )
    sh = mix("77584e", "1d293f", d)
    with move(x, y):
        rect(0, 0, w, h, vert(0, h, wall, mix(wall, "864335", 0.36)))
        rect(0, 0, w * 0.18, h, sh)
        rect(0.21 * w, -24, 0.29 * w, 25, wall)
        rect(0.59 * w, -28, 0.14 * w, 36, sh)
        for k in range(2):
            line(0.6 * w + k * 21, -64, 0.6 * w + k * 21, 2, sh, 2)
            line(0.6 * w + k * 21 - 10, -59, 0.6 * w + k * 21 + 12, -59, sh, 2)
        rect(-5, -3, w + 10, 9, inkblue)
        rect(-5, -6, w + 10, 4, lit, 1 - d * 0.65)
        n = max(1, int(0.77 * w / 39))
        step = w * 0.76 / n
        for j in range(23, int(h) - 27, 53):
            for i in range(n):
                a = w * 0.208 + step * i
                b = step * 0.7
                c = r.choice(["354953", "315665", "527675", "242f37"])
                rect(a - 1, j - 2, b + 4, 30, mix(wall, "fff3bc", 0.32))
                rect(a, j, b, 26, mix(c, "ffae56", d if r.random() < 0.52 else 0))
                line(a + b * 0.48, j, a + b * 0.48, j + 26, wall, 2)
                # Reflected daylight, sun shades and flower ledges.
                rect(a, j, b, 4, navy, 0.41)
                variant = (seed * 13 + j * 17 + i * 71) % 137
                if variant < 56:
                    poly(
                        [
                            (a, j + 1),
                            (a + b * 0.46, j + 1),
                            (a + 6, j + 13),
                            (a + 11, j + 25),
                            (a, j + 25),
                        ],
                        "f3d9a7",
                        0.71,
                    )
                if variant > 98:
                    line(a + 5, j + 23, a + b * 0.65, j + 3, "9fc3bd", 2.4, 0.45)
                if variant % 13 == 0:
                    rect(a - 2, j - 4, b + 4, 7, "893d2c")
                    rect(a - 1, j - 4, b + 4, 3, "f19453")
                rect(a - 3, j + 26, b + 7, 4, sh)
                if variant % 10 == 4:
                    for g in range(4):
                        dot(a + 3 + 4 * g, j + 20 - (g % 2) * 3, 4, "38654d")
                    rect(a + 1, j + 21, 17, 6, "b95532")
                if (i + j) % 4 == 0:
                    rect(a - 4, j + 29, 17, 10, "c0b394")
                    dot(a + 1, j + 34, 4, sh)
                    line(a + 1, j + 31, a + 1, j + 37, "c5b096", 1.4)
            rect(0, j - 10, w, 5, sh, 0.74)
            rect(0, j - 12, w, 2, lit, 0.68)
            rect(6, j, w * 0.11, 23, "243749")
        poly([(w * 0.18, 0), (w * 0.81, 0), (w * 0.18, min(h, 212))], navy, 0.08)
        rect(0, 0, w * 0.18, h, "22263c", 0.19)
        for a in [w * 0.16, w * 0.97]:
            line(a, 3, a, h, sh, 6)
            line(a + 1, 3, a + 1, h, lit, 2, 0.64)


def cliff(x, y, w, h, d=0):
    rect(x, y, w, h, mix("815950", "132038", d))
    for i in range(int(h / 25)):
        rect(x, y + i * 25, w, 2, "182539", 0.45)
        for j in range(int(w / 54) + 1):
            xx = x + j * 54 + (i % 2) * 21
            line(xx, y + i * 25, xx, y + i * 25 + 25, "162536", 1.75, 0.52)


def rail(x, y, w, h, c=inkblue, space=105):
    for i in range(0, int(w) + 1, space):
        rect(x + i - 4, y, 8, h, c)
        rect(x + i - 6, y, 12, 14, c)
    for ratio in [0, 0.25, 0.78]:
        line(x, y + h * ratio, x + w, y + h * ratio, c, 8 if not ratio else 3)
    line(x, y - 4, x + w, y - 4, "ffd895", 1.5, 0.8)


def wires(offset, t):
    for k in range(3):
        poly(
            [
                (-60, offset + 13 * k),
                (708, offset + 195 + k * 9, 1700, offset - 19 + k * 14),
            ],
            inkblue,
            0.91,
            2.5,
        )
    for i in [0, 1]:
        x = 300 + i * 67
        y = offset + 64 + i * 8
        oval(x, y - 10, 13, 8, inkblue)
        dot(x + 9, y - 15, 6, inkblue)
        poly([(x + 12, y - 17), (x + 19, y - 15), (x + 13, y - 12)], inkblue)
        line(x - 4, y - 6, x - 21, y - 3, inkblue, 4)
        line(x, y - 6, x, y, inkblue, 2)


def ship(x, y, s, t, d=0):
    with move(x, y + sin(t * 2) * 2 * s, s):
        if t > 36:
            # Wake, keel shadow and broken cabin lights move with the boat.
            oval(2, 4, 141, 8, "031528", 0.45)
            for i in range(123):
                q = (i * 117.43 + t * 0.88) % 1
                u = 210 * (sin(i * 3.37) * 0.5 + 0.5) - 119
                v = 9 + 82 * q * q + 5 * sin(i * 53)
                w = (2 + 8 * q) * sin(i * 3.77 + t * 3)
                line(
                    u + w,
                    v,
                    u + w + 12 + 14 * q,
                    v,
                    cream if i % 3 else "ef812b",
                    1.7 + q,
                    (0.49 + 0.48 * d) * (1 - q) ** 2,
                )
            for j in range(3):
                a = j * 14 + t * 6
                poly(
                    [(124, -3), (63 + j * 2, 5 + sin(a) * 1.2, -160, 19 + j * 4)],
                    cream,
                    0.52 - j * 0.086,
                    1.7,
                )
                poly(
                    [(-81, 0), (-207, 16 + j * 6 + sin(a), -335, 25 + j * 9)],
                    "ffce83",
                    0.52 - j * 0.12,
                    2,
                )
            for i in range(28):
                wave = (i * 0.417 + t * 1.23) % 1
                dot(
                    126 - 72 * wave,
                    1.6 - 9 * sin(wave * pi) * sin(i * 8) ** 2,
                    1.75,
                    cream,
                    0.72 * (1 - wave),
                )
        for i in range(34):
            r = (i * 0.711 + t * 0.7) % 1
            line(
                -101 - r * 235,
                4 + sin(i * 73.3) * 13 * r,
                -109 - r * 259,
                4 + sin(i * 73.3) * 13 * r,
                "fff4c5",
                2,
                0.7 * (1 - r),
            )
        poly([(-126, -22), (140, -22), (117, -2), (86, 2), (-112, 2)], "142535")
        poly([(-126, -22), (140, -22), (130, -15), (-122, -15)], "d74623")
        for k in range(3):
            a = -105 + 12 * k
            b = 194 - 34 * k
            top = -48 - k * 24
            rect(a, top, b, 24, "faf1c2")
            rect(a, top + 5, b, 13, "152c3d")
            for j in range(6, int(b) - 8, 12):
                rect(a + j, top + 7, 8, 9, "ffd461", 0.24 + 0.75 * d)
            rect(a - 6, top - 2, b + 22, 4, "e8a24b")
            if d:
                line(a - 6, top - 1, a + b + 12, top - 1, "fff1a0", 2, d)
        if t > 36:
            for j in range(-85, 83, 11):
                line(j, -14, j, -5, "ffe199", 2.4, 0.44 + 0.41 * d)
            line(-126, -26, 127, -26, "79292c", 1.5)
            for j in range(-93, 91, 10):
                line(j, -56, j, -49, navy, 1.4)
                line(j, -56, j + 10, -56, navy, 1.1)
                if j % 3 == 0:
                    dot(j, -62, 2.4, navy)
                    rect(j - 2, -60, 4, 9, navy)
            rect(-46, -110, 54, 13, navy)
            for j in range(-43, 3, 9):
                rect(j, -108, 6, 6, cream)
            poly([(-14, -130), (-46, -124), (-15, -120)], "eb4422")
        line(-13, -100, -13, -129, inkblue, 2)
        line(-8, -100, 6, -119, inkblue, 2)
        dot(-13, -129, 3, "fd6434")
        if d:
            glow(-13, -124, 28, "ff8841", d * 0.8)


native = ct.CDLL(str(BUILD / "river.so"))
screen = None


def water(y, t, d, sun):
    rect(
        -30,
        y,
        1660,
        1930 - y,
        vert(
            y,
            944,
            mix("f6bf83", "435077", d),
            mix("62999a", "102749", d),
            mix("244c5b", "0b1b32", d),
        ),
    )
    ink.C.flush()
    h, w = screen.shape[:2]
    native.reflect(
        ct.c_void_p(screen.ctypes.data),
        w,
        h,
        round(y * w / 1600),
        ct.c_float(t),
        ct.c_float(d),
        ct.c_float(sun),
    )


def finish(n):
    ink.C.flush()
    h, w = screen.shape[:2]
    native.tone(
        ct.c_void_p(screen.ctypes.data), w, h, n, ct.c_float(0.19), ct.c_float(1)
    )
