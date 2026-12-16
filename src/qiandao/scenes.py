"""Qiandao Lake, eleven scenes drawn on the shared 1600 × 900 design canvas."""

from functools import lru_cache
from math import cos, exp, pi, sin

import film as f
from film import (
    RNG,
    cached,
    clamp,
    clip,
    ct,
    dot,
    draw,
    egret,
    fl,
    foliage,
    glow,
    home,
    lin,
    line,
    mix,
    motes,
    move,
    np,
    oval,
    path,
    poly,
    ptr,
    rad,
    rangeart,
    rect,
    ripple,
    sk,
    smooth,
    tree,
    vert,
    water,
)
from finish import fade, label, seal

fx = ct.CDLL("./qiandao.so")
fx.grove.restype = fx.valley.restype = fx.change.restype = None


@lru_cache(160)
def soil(seed, r, d, h, mode, light):
    z = 1.4
    r, d, h = r * z, d * z, h * z
    w = round(3 * r + 12)
    y = round(d * 2 + h * 1.55 + 23)
    ht = y + round(3.1 * d + h * 0.55 + 10)
    a = np.zeros((ht, w, 4), np.uint8)
    fx.grove(ptr(a), w, ht, y, fl(r), fl(d), fl(h), seed, light)
    if mode:
        lut = {
            "gold": [[1.33, 1.02, 0.76], [17, -4, -1]],
            "dusk": [[0.63, 0.48, 0.74], [29, 0, 10]],
            "blue": [[0.41, 0.62, 0.85], [10, 25, 21]],
            "far": [[0.57, 0.63, 0.56], [37, 78, 76]],
            "mist": [[0.29, 0.39, 0.4], [114, 135, 120]],
            "night": [[0.12, 0.27, 0.51], [3, 5, 7]],
            "farred": [[0.47, 0.25, 0.49], [130, 56, 52]],
            "plum": [[0.49, 0.34, 0.67], [67, 25, 20]],
        }[mode]
        for j in range(3):
            a[:, :, j] = np.minimum(255, np.maximum(0, a[:, :, j] * lut[0][j] + lut[1][j]))
    return (
        sk.Image.fromarray(
            a,
            colorType=sk.ColorType.kRGBA_8888_ColorType,
            alphaType=sk.AlphaType.kUnpremul_AlphaType,
        ),
        w / z,
        y / z,
        ht / z,
    )


def isle(x, y, r, d, h, seed, mode="", z=1, light=1, alpha=1):
    im, w, cy, ht = soil(seed, r, d, h, mode, light)
    f.C.drawImageRect(
        im,
        sk.Rect.MakeXYWH(x - z * w / 2, y - z * cy, w * z, ht * z),
        f.samp,
        sk.Paint(Alphaf=clamp(alpha)),
    )


def caption(u, d, zh, en, stamp="淳安"):
    a = fade(u, 0.48, d - 0.49, 0.53)
    if a < 0.002:
        return
    with move(91 - 18 * (1 - a), 799):
        rect(
            -110,
            -320,
            724,
            520,
            rad(60, 12, 392, ("011729", 0.68), ("031b2c", 0.35), ("001224", 0)),
            a,
        )
        seal(9, -21, 0.9, a, stamp)
        label(zh, 51, 0, 1, 47, "fff9df", a, 5, False, 0.98)
        label(en, 0, 37, 3, 16, "ffeec2", a, 2.85, False, 1, 0.31)


def shine(t, y0, sx, n=660, night=False, amount=1, wide=172):
    rr = RNG(1279)
    for i in range(n):
        z = rr.random()
        y = y0 + z * (940 - y0) + sin(2.1 * t + i) * (2 + z * 6)
        if i % 2 == 1:
            x = sx + (rr.random() - 0.5) * (wide * (0.4 + z * 1.85)) + 8 * sin(i + t * 2.1)
        else:
            x = rr.random() * 1620
        m = rr.random() * pi * 2
        p = sin(t * (1.6 + rr.random() * 2.1) + m) * 0.5 + 0.5
        k = 0.5 + 0.88 * z
        w = (1.4 + rr.random() * 13) * k
        a = (0.08 + 0.74 * exp(-(((x - sx) / (wide * (0.38 + z * 0.61))) ** 2))) * p**1.8 * amount
        col = "ffdda2" if night else "fffcd7"
        oval(x, y, w * (1.34 - 0.42 * p), (0.44 + 1.31 * p) * k, col, a)
        if a > 0.32 and i % 3 == 0:
            q = a * gap(a, 0.32, 0.76)
            dot(x, y, 2.28 * k, col, q)
            glow(x, y, 19 * k, col, q * 0.62)


def gap(t, lo, hi):
    return smooth((t - lo) / (hi - lo))


def ridges(u, y, scheme=0):
    palettes = [
        ["88c4c2", "acdaca", "5ea7a7", "8bccc0", "377d87", "579b90"],
        ["cf8b72", "ffd293", "ab6973", "f5a678", "74475a", "be725c"],
        ["315369", "5b8290", "233d57", "366173", "17293f", "235167"],
        ["8db4ad", "cbe4c2", "508e8a", "91beb1", "377b77", "619a83"],
    ]
    c = palettes[scheme]
    for j in range(3):
        rangeart(
            63 + 37 * j + scheme * 5,
            171 + j * 37,
            82 - j * 10,
            c[2 * j],
            c[2 * j + 1],
            0 if j < 2 else 0.4,
            x=-170 - u * (1 + j),
            y=y - 239 - j * 5,
            w=2070,
            h=460,
        )


def wake(x, y, z, u, w=1, foam="f9fcdf"):
    rr = RNG(311)
    with move(x, y, z):
        for k in [-1, 1]:
            for h in range(3):
                for j in range(48):
                    p = (j / 48 + u * 0.63 + h * 0.27) % 1
                    xx = -p * (250 + h * 80) * w
                    yy = k * (1 + p**0.83 * 48 * (0.71 + h * 0.14)) * w
                    oval(
                        xx,
                        yy + 1.7 * sin(p * 21 + k * 2 + h + u),
                        rr.uniform(2, 10) * w,
                        1.36 * w,
                        foam,
                        (1 - p) ** 1.3 * (0.39 if h else 0.87),
                    )
        for i in range(95):
            p = (i / 95 + u * 0.5) % 1
            oval(
                -p * 248 * w,
                rr.uniform(-1, 1) * w * (5 + p * 16),
                rr.uniform(1, 9) * w,
                1.4 * w,
                foam,
                0.3 * (1 - p),
            )


def speedboat(x, y, z, u, inv=False):
    with move(x, y, -z if inv else z, z, 6 if inv else -5):
        wake(-29, 1, 1, u)
        oval(0, 4, 43, 4, "003544", 0.64)
        poly([(-39, 0), (-42, -10), (43, -9), (30, 0)], "fff8d2")
        poly([(-30, -11), (-14, -23), (9, -23), (24, -10)], "d6dcce")
        poly([(-23, -12), (-11, -20), (9, -20), (16, -12)], "174151")
        rect(-15, -23, 23, 4, "fa5f27")
        line(-37, -5, 35, -6, "a32d1c", 2)
        line(16, 1, 56, -2, "ffffed", 1.4, 0.9)


def armada(t, y=210, bg=""):
    # Mountain tops, at varying distances from the moving observation point.
    for n, (yy, num, r, d, h, mode) in enumerate(
        [(9, 12, 99, 9, 29, "mist"), (46, 10, 106, 13, 32, "far"), (89, 9, 95, 16, 42, "blue")]
    ):
        rr = RNG(17 + n * 126)
        for j in range(num):
            if (j == 3 and n == 1) or (j in (1, 6) and n == 2):
                continue
            x = (j + 0.14) * 1770 / (num - 1) - 100 + rr.uniform(-49, 32) - t * (3 + n * 3)
            isle(
                x,
                y + yy + rr.uniform(-17, 17),
                r * rr.uniform(0.49, 1.19),
                d * rr.uniform(0.76, 1.2),
                h * rr.uniform(0.36, 1.27),
                rr.randrange(1, 669),
                mode if not bg else bg,
            )


def prologue(t):
    u = t
    rect(0, 0, 1600, 900, vert(0, 900, "043748", "086374", "278585", "105060", "032b3d"))
    for i in range(13):
        glow(1223 - 66 * i, 20 + 8 * i, 244 + 14 * i, "85ffd7", 0.022, 0.93)
    glow(503, 378, 530, "20c4bf", 0.33)
    glow(502, 119, 354, "e0ffd3", 0.29)
    rr = RNG(379)
    for j in range(78):
        x = rr.uniform(-10, 1650) + u * rr.uniform(-4, 4)
        y = rr.uniform(-30, 845) - u * rr.uniform(6, 23)
        r = rr.uniform(3, 37)
        dot(x, y, r, "fdf5bd", 0.045 * (0.61 + 0.39 * sin(j + u)), 0, 3)
        if j % 5 == 0:
            dot(x, y, r * 0.07, "faf3b7", 0.66)
    rect(0, 566, 1600, 344, vert(566, 900, "10697b", "0a415d", "031c30"))
    water(566, t, 485, 1.33, 0.47, 0, 0.87)
    shine(t, 568, 482, 360, False, 0.77, 460)
    age = t - 4 / 3
    with move(490, 660):
        if age < 0:
            a = clamp(t / 1.333333)
            y = -369 + 369 * a**3
            r = 100 - 23 * a
            with move(0, y - r * (1 + 0.4 * a**4), 1, 1 + 0.4 * a**4):
                f.bead(0, 0, r)
                with clip(
                    path(
                        [
                            (-r, 0),
                            (-r, -r * 0.55, -r * 0.55, -r, 0, -r),
                            (r * 0.55, -r, r, -r * 0.55, r, 0),
                            (r, r * 0.55, r * 0.55, r, 0, r),
                            (-r * 0.55, r, -r, r * 0.55, -r, 0),
                        ]
                    )
                ):
                    with move(0, 0, r / 100):
                        rect(
                            -100,
                            -80,
                            200,
                            163,
                            vert(
                                -80,
                                83,
                                ("81e5e3", 0),
                                ("d2ecc0", 0.85),
                                ("218782", 0.7),
                                ("228bb7", 0),
                            ),
                            0.9,
                        )
                        dot(24, -29, 15, "fff5b0", 0.93)
                        for i in range(6):
                            isle(-85 + i * 33, 6 + 9 * sin(i * 4), 27, 4, 16, 63 + i, "far")
                        isle(34, 43, 49, 10, 22, 313)
                        isle(-41, 24, 35, 8, 18, 83)
                        oval(-36, -51, 22, 8, "ffffef", 0.94)
                        dot(-54, -25, 5, "fffffc", 0.8)
                dot(0, 0, r, "ffffd6", 0.56, 1.7)
            oval(0, 7, 125 - a * 56, 13, "003240", 0.25 + a * 0.36, 0, 4)
        else:
            ripple(0, 0, age, 848, 0.195, "fffddb", 0.78, 1)
            ripple(0, 4, age - 0.14, 561, 0.216, "c1fbec", 0.74, 0.86)
            impact(age)
    motes(t, 85, 19)
    a = fade(t, 0.01, 3.13, 0.55)
    for j, c in enumerate(["千岛湖下", "藏着什么？"]):
        label(c, 1062, 323 + j * 110 + 16 * (1 - a), 0, 84, "fff6d6", a, 6, True, 0.78)
    line(945, 482, 1175, 482, "eed491", 1.35, 0.76 * a)
    label("HANGZHOU   /   CHUN'AN", 1062, 522, 3, 16, "fff1c0", a, 3.3, True, 0.4)


def panorama(t):
    u = t - 80 / 24
    k = u - 3.0
    f.horizon(u, ("4094b8", "b2e1d2", "f9e3ae"), 1104 - 2.6 * k, 86, 50)
    ridges(u, 209)
    rect(0, 215, 1600, 700, vert(215, 900, "8dc9bb", "48b0af", "1c92a0", "117288", "07516e"))
    water(215, t * 0.49, 1106, 1.34, 0.146, 0, 0.42)
    shine(u, 218, 1107, 1370, False, 1.16, 245)
    armada(k, 224)

    def land(x, y, r, d, h, s, mode=""):
        yy = y + (y - 230) * 0.029 * k
        xx = x - (y - 150) * k * 0.038 + (x - 800) * 0.022 * k
        isle(xx, yy, r, d, h, s, mode, 1 + 0.017 * k)

    for i, q in enumerate(
        [
            (72, 361, 196, 20, 54, 28, "blue"),
            (416, 381, 132, 33, 60, 84),
            (630, 384, 53, 15, 19, 407),
            (891, 379, 137, 31, 56, 136),
            (1512, 365, 296, 29, 68, 145, "blue"),
            (747, 427, 55, 13, 21, 64),
            (10, 477, 149, 41, 56, 27),
            (702, 516, 182, 32, 73, 109),
            (1349, 496, 169, 47, 65, 52),
            (991, 494, 50, 14, 22, 211),
            (1072, 551, 93, 19, 33, 176),
            (1570, 566, 128, 45, 50, 418),
        ]
    ):
        land(*q)
    speedboat(1122 - 70 * u, 623 - u * 2, 0.45, u, True)
    for q in [
        (-64, 651, 302, 54, 110, 410),
        (348, 674, 160, 67, 86, 72),
        (1475, 772, 290, 77, 138, 412),
        (1150, 756, 127, 38, 57, 65),
        (637, 755, 58, 24, 32, 41),
        (704, 855, 251, 54, 94, 608),
        (111, 955, 373, 76, 154, 174),
        (1521, 1001, 248, 66, 135, 3),
    ]:
        land(*q)
    f.birds(u, 226, 135, 0.68, 7, "0d4a5a", 0.89)
    for j in range(2):
        with move(
            -230 + u * 218 - j * 113,
            419 + 66 * j - 24 * u + sin(u * 1.4 + j) * 12,
            0.67 - j * 0.16,
            rot=-4,
        ):
            egret(
                6.4 * u + 1.15 * j,
                0.21 + 0.63 * smooth(0.9 * sin(u * 1.76 + 2.6 * j) + 0.37),
                0.17 * sin(u * 1.66),
            )
    caption(u, 6, "梅峰观岛", "MEIFENG ISLAND")


def pinebough(x, y, z, t, seed=105, night=0):
    rr = RNG(seed)
    a, b, c = ("071e29", "163937", "275747") if night else ("102f2d", "245a43", "79923c")
    with move(x, y, z, abs(z), 1.1 * sin(t * 1.4)):
        poly([(12, -28), (83, -4, 153, 57, 281, 42), (180, 56, 66, 23, -12, 6)], a)
        for i in range(8):
            p = i / 8
            x1 = p * 248
            y1 = 37 * p + 13 * sin(p * pi)
            x2 = x1 + rr.uniform(19, 101)
            y2 = y1 + rr.uniform(-72, 64)
            line(x1, y1, x2, y2, a, 3.8)
            for j in range(3):
                x3 = x2 + rr.uniform(-28, 39)
                y3 = y2 + rr.uniform(-35, 35)
                line(x2, y2, x3, y3, a, 2)
                for k in range(23):
                    ang = rr.uniform(-3.2, 0.1) + sin(t * 1.28 + j) * 0.074
                    r = rr.uniform(14, 62)
                    line(
                        x3,
                        y3,
                        x3 + cos(ang) * r,
                        y3 + sin(ang) * r * 1.1,
                        rr.choice([a, b, b, c]),
                        rr.uniform(0.9, 2.7),
                        0.94,
                    )


@cached
def ferry():
    with move(329, 252):
        ink = "122f3e"
        cream = "fff4d9"
        gold = "cf9d54"
        red = "e44826"
        # curved twin decks
        poly(
            [(-293, -64), (217, -60), (325, -84), (297, -34, 242, -5), (197, 0), (-262, 0)],
            vert(-72, 0, "6ac5bc", "195f77", "0a334c"),
        )
        poly([(-293, -69), (156, -67, 326, -88), (311, -66), (85, -42, -284, -47)], cream)
        poly([(-289, -57), (99, -45, 319, -73)], red, 1, 4)
        poly([(-270, -10), (76, -8, 241, -17)], "f3a93c", 1, 4)
        for j in range(11):
            x = -224 + j * 40
            oval(x, -32, 7, 5.4, ink)
            oval(x, -32, 7, 5.4, cream, 0.73, 1.4)
        for y, lo, hi in [(-129, -260, 212), (-187, -196, 160)]:
            rect(lo, y, hi - lo, 62, vert(y, y + 62, "dcdbc6", "fffae0"))
            for j, x in enumerate(range(lo + 7, hi - 20, 33)):
                rect(x, y + 8, 28, 34, vert(y + 7, y + 41, "0a2538", "407484"), 1, 2.1)
                poly([(x + 1, y + 10), (x + 16, y + 10), (x + 3, y + 38)], "b2f1dc", 0.29)
                if j % 3 != 1:
                    dot(x + 16, y + 26, 5.8, ink)
                    oval(x + 16, y + 37, 9, 4, ink)
                rect(x, y + 9, 26, 2, gold, 0.63)
            rect(lo - 16, y - 3, hi - lo + 29, 6, ink, 1, 2)
            rect(lo - 14, y + 1, hi - lo + 26, 4, gold, 1, 2)
            rect(lo, y + 40, hi - lo, 3, "228589")
            line(lo - 33, y + 43, hi + 32, y + 43, "f8f5dc", 2.1)
            for j in range(lo - 33, hi + 41, 16):
                line(j, y + 43, j, y + 61, "f8f5dc", 1.9)
            for x in (lo + 32, hi - 65):
                dot(x, y + 46, 10, red, 1, 5.3)
                for i in range(4):
                    dot(x + cos(i * pi / 2) * 10, y + 46 + sin(i * pi / 2) * 10, 2.75, "fff5dc")
        poly([(157, -187), (192, -187), (181, -160), (202, -130), (159, -130)], cream)
        poly([(159, -180), (186, -180), (177, -158), (160, -158)], ink)
        line(190, -127, 295, -100, cream, 1.7)
        line(296, -101, 296, -81, ink, 2)
        line(88, -188, 88, -241, cream, 4)
        line(65, -215, 111, -215, cream, 3)
        poly([(-146, -194), (-65, -219), (118, -219), (142, -194)], "217c82")
        line(-161, -193, 164, -193, red, 5)
        rect(-67, -231, 37, 13, "fff6df", 1, 3)
        for j in range(5):
            x = -253 + j * 14
            line(x, -74, x + 46, -126, ink, 1.5)
        rect(-46, -89, 112, 25, ink, 1, 3)
        label("千岛湖", 10, -70, 1, 18, "fff1bd", 1, 5, True)


def pennant(x, y, z, t, col="ed4f21"):
    with move(x, y, z):
        line(0, 11, 0, -16, "dac499", 2)
        poly(
            [
                (0, -15),
                (-14, -17, -17, -10, -46, -13 + 7 * sin(t * 8)),
                (-20, -4 + sin(t * 9) * 4, 0, 4),
            ],
            col,
        )


def wavelet(x, y, z, t):
    with move(x, y, z):
        for i in range(5):
            a = t * 1.3 + i
            poly(
                [
                    (198, -2 + i * 1.9),
                    (264, 9 + i * 2 + sin(a) * 3, 277, -13 - 3 * sin(4 * a)),
                    (265, 5, 340, 6),
                ],
                "e8fff6",
                0.73 - i * 0.105,
                2.8,
            )
        rr = RNG(57)
        for i in range(97):
            p = (rr.random() + t * 2.2) % 1
            oval(
                271 - p * rr.uniform(28, 134),
                3 + rr.uniform(-21, 22) * p - 18 * sin(p * pi),
                rr.uniform(0.8, 6),
                rr.uniform(0.56, 2.15),
                "fffde4",
                1 - p * 0.85,
            )


def cruising(t):
    u = t - 224 / 24
    f.horizon(u, ("2285ad", "79c8d1", "fff3c5"), 438 - u * 5, 157, 65)
    ridges(u, 431, 3)
    rect(0, 438, 1600, 500, vert(438, 900, "65c3bd", "14819a", "0b516b"))
    water(438, t * 0.67, 424, 1.38, 0.34, 0, 0.67)
    shine(u, 438, 413, 788, False, 1.2, 348)
    for x, y, r, d, h, s, m in [
        (364, 453, 356, 23, 102, 356, "far"),
        (995, 451, 186, 27, 80, 145, "blue"),
        (1506, 459, 294, 33, 174, 14, ""),
        (63, 516, 178, 37, 99, 28, ""),
    ]:
        isle(x - u * (y - 390) * 0.288, y, r, d, h, s, m)
    f.birds(u, 390, 199, 0.82, 5, "214450")
    speedboat(1428 - 55 * u, 524, 0.52, u, True)
    xx = 423 + u * 153
    yy = 645 + 2.5 * sin(3 * u)
    with move(xx, yy, 0.96, 0.96, 0.37 * sin(u * 2.3)):
        with move(0, 0, 1, -0.64):
            for j in range(35):
                f.C.save()
                f.C.clipRect(sk.Rect.MakeXYWH(-340, -(j + 1) * 6.7, 710, 6.83))
                ferry(
                    x=-329
                    + (2.0 + j * 0.48) * sin(j * 0.96 + t * 3.4)
                    + 3.8 * sin(j * 0.41 - t * 2.9),
                    y=-252,
                    w=670,
                    h=260,
                    opacity=0.43 - 0.0116 * j,
                )
                f.C.restore()
        ferry(x=-329, y=-252, w=670, h=260)
        pennant(88, -229, 1, u)
        wake(-252, 1, 1, u, 1.81)
        wavelet(0, 0, 1, u)
        hullwash(257, 0, 1, u)
    for i in range(3):
        with move(
            1394 - u * (107 - i * 6) + i * 115,
            228 + i * 51 + 16 * sin(1.6 * u + 2 * i),
            -0.71 - i * 0.12,
            0.71 + i * 0.12,
            2 * sin(2 * u + i),
        ):
            egret(
                u * (8.14 + i * 0.21) + i * 4.72,
                0.24 + 0.56 * smooth(0.5 + 0.68 * sin(u * 1.87 + i)),
                0.09 * sin(2 * u + i),
            )
    pinebough(1619 - u * 22, -9, -1.49, t, 271)
    caption(u, 128 / 24, "中心湖区", "CENTRAL LAKE")


@cached
def silverbody(amber):
    body = path(
        [
            (-103, -10),
            (-47, -15, -48, -47, 26, -43),
            (76, -40, 102, -14, 109, 3),
            (100, 29, 61, 41, 23, 40),
            (-38, 39, -52, 13, -104, 11),
        ]
    )
    draw(
        body,
        vert(
            -49,
            45,
            *(
                ["144655", "499995", "cce0bd", "fee6b9", "376f82"]
                if not amber
                else ["682b1d", "da5026", "ffaf51", "fff2ad", "dc6d44"]
            ),
        ),
    )
    with clip(body):
        rr = RNG(674)
        for j in range(-5, 6):
            for i in range(-9, 5):
                x = i * 13 + 5.9 * (j % 2)
                y = j * 7 + sin(x * 0.011) * 3
                poly(
                    [(x, y - 6), (x - 9, y + 0.2, x, y + 6)], "1a424f", rr.uniform(0.06, 0.33), 1.1
                )
                poly(
                    [(x + 0.7, y - 5.1), (x - 6.7, y, x + 1, y + 5)],
                    "fff7bc",
                    rr.uniform(0.08, 0.33),
                    0.9,
                )
                if rr.random() < 0.41:
                    oval(x + 3, y - 1.7, 3, 1, "ffffe9", rr.uniform(0.14, 0.47))
        poly([(-85, -4), (-15, -4, 35, -29, 74, -13)], "073f55", 0.3, 2)
        for j in range(48):
            x = rr.uniform(-56, 92)
            oval(x, rr.uniform(-47, -22), rr.uniform(0.5, 2.7), 1.6, "0b3947", 0.51)
        poly([(63, -33), (37, -17, 34, 20, 63, 31)], "184f60", 0.91, 3)
        poly([(62, -32), (42, -13, 41, 19, 66, 28)], "ffe7b4", 0.83, 1.74)
        poly([(51, 16), (77, 17, 102, 12, 107, 6), (99, 27, 79, 34, 60, 34)], "fff2d4", 0.58)
        poly([(107, 0), (97, 6, 89, 5)], "254657", 0.96, 2)
        dot(80, -7, 10.8, "ffeeb4")
        dot(80, -7, 9.5, "083c48")
        dot(80, -7, 7.8, "f1ac40")
        dot(81, -7, 5.8, "0c2433")
        dot(83, -9, 1.94, "fffff5")
        oval(96, -8, 1.7, 1.4, "175163")
    draw(body, "143f50", 0.44, 1.25)


@cached
def brightfish(amber):
    with move(113, 53):
        silverbody.__wrapped__(amber)


def carp(x, y, z, p, ang=0, amber=False, shadow=False):
    with move(x, y, z * (0.96 + 0.045 * cos(p)), abs(z), ang):
        c, d = ("c1451f", "ffdb68") if amber else ("135264", "dca059")
        if shadow:
            c = d = "1c7681"
        q = sin(p - 0.75)
        flap = 0.73 + 0.23 * cos(p - 0.41)
        with move(-87, 0, flap, 1, 8 * q):
            poly(
                [
                    (5, -8),
                    (-35, -18, -76, -57),
                    (-69, -19, -53, -3, -42, 1),
                    (-58, 12, -67, 28, -71, 50),
                    (-21, 17, 9, 8),
                ],
                lin(-72, 0, 2, 0, d, c),
                0.82,
            )
            if not shadow:
                for i in range(7):
                    for k in [-1, 1]:
                        line(-12, k * 4, -40 - 4 * i, k * (2 + i * 6), c, 1.1, 0.77)
        poly([(-45, -30), (-23, -62, -10, -66), (14, -28)], vert(-61, -29, d, c), 0.76)
        poly([(-65, 14), (-82, 43, -76, 41), (-21, 23)], d, 0.92)
        if shadow:
            poly(
                [
                    (-103, -10),
                    (-47, -15, -48, -47, 26, -43),
                    (76, -40, 102, -14, 109, 3),
                    (91, 46, 18, 51, -46, 24),
                    (-104, 11),
                ],
                "136376",
                0.87,
            )
        else:
            brightfish(amber, x=-113, y=-53, w=231, h=100)
            with move(41, 12, 1, 1, -8 - 11 * sin(p - 0.88)):
                poly(
                    [(0, -1), (-16, -3, -63, 18, -53, 26), (-25, 30, -6, 15, 0, -1)],
                    lin(-48, 26, -2, 0, d, c),
                    0.91,
                )
                for i in range(5):
                    poly([(-4, 2), (-24, 9 + i * 3, -52 + i * 3, 17 + i * 2)], "f9d786", 0.52, 0.9)
            oval(26, -37, 17, 1.44, "f2fff5", 0.45)


def shoal(t):
    u = t - 352 / 24
    rect(0, 0, 1600, 900, vert(0, 900, "4ab9b0", "0d909a", "065975", "042743"))
    glow(1032, 57, 804, "aafebd", 0.77)
    # Refracted light and gentle ripples at the ceiling of the lake
    for j in range(39):
        ox = 1038 + 254 * sin(j * 47 + 1.77 * u * 0.17)
        x = ox + (ox - 1350) * 1.17 + 612 * sin(j * 3.56) + sin(0.91 * u + j) * 120
        w = 48 + 24 * sin(j * 35.4 + u * 0.67)
        poly(
            [(ox, 0), (x, 920), (x + w * 2.8, 920), (ox + w, 0)],
            vert(0, 900, "ffffbf", ("55d8bb", 0)),
            0.037 + 0.045 * (0.5 + sin(j + u * 0.9) * 0.5),
        )
    rr = RNG(227)
    for j in range(410):
        a = rr.uniform(0, 2 * pi)
        r = rr.random() ** 0.71
        x = 926 + cos(a) * 1117 * r + 29 * sin(u * 0.7 + j)
        y = -49 + sin(a) * 203 * r + 9 * sin(u * 1.8 + 3 * r + j)
        if y < -500:
            continue
        poly(
            [(x - 51, y), (x + sin(j) * 21, y - 12 * sin(j + u), x + rr.uniform(4, 95), y + 4)],
            rr.choice(["e2ffc6", "0b95a4", "d6fabb"]),
            rr.uniform(0.09, 0.6) * (1 - 0.46 * r),
            rr.uniform(1.2, 6),
        )
    glow(1018, 41, 256, "fffcd1", 0.93, 0.58)
    glow(1018, 70, 384, "fff6bd", 0.76, 0.22)
    rr = RNG(4134)
    for j in range(21):
        z = rr.uniform(0.25, 0.58)
        x = (rr.uniform(0, 2240) + u * 64 * z) % 2210 - 250
        y = rr.uniform(161, 467) + 18 * sin(u * 0.7 + j)
        carp(x, y, z, u * 5 + j, -7 - 6 * sin(j + u * 0.74), False, True)
    rect(0, 0, 1600, 900, vert(0, 814, ("74d8bd", 0.44), ("2ba8ad", 0.22), ("034157", 0)))
    for i in range(51):
        x = i * 39 - 164
        h = rr.uniform(58, 268)
        s = sin(i * 0.23 + t) * 43
        poly(
            [(x, 959), (x + 37, 922 - h / 2, x + s, 924 - h), (x + 67, 922 - h / 2, x + 28, 959)],
            "03495b",
            0.66,
        )
    for j, (x, y, z, amt, ph, ang) in enumerate(
        [
            (1862, 437, -0.81, 152, 0.5, -1),
            (1525, 545, -0.65, 115, 3, 7),
            (1491, 360, -0.54, 126, 2.5, 6),
            (1211, 523, -0.38, 118, 3.6, 5),
            (-52, 312, 0.81, 132, 1, -4),
            (534, 764, 0.82, 145, 0.4, -5),
            (879, 634, 0.5, 123, 5, -3),
            (4, 643, 0.5, 115, 3, -7),
            (535, 284, 0.63, 124, 0.42, -8),
            (232, 482, 1.77, 163, 1, -6),
            (81, 781, 1.06, 148, 2, -6),
        ]
    ):
        xp = x + amt * u * (1 if z > 0 else -1)
        yp = y + sin(ph + 0.84 * u) * 22 - u * 10
        if j != 9:
            carp(
                xp,
                yp,
                z,
                (4.9 + 0.12 * sin(ph * 3)) * u + ph,
                ang + 5 * cos(ph + 0.84 * u),
                j in (4, 6),
            )
    rr = RNG(512)
    for j in range(215):
        x = rr.uniform(0, 1600) + sin(t + j) * 7
        y = (rr.uniform(0, 960) - u * rr.uniform(21, 49)) % 968 - 22
        dot(x, y, rr.uniform(0.44, 2.35), "ccffee", 0.18 + 0.31 * (sin(j + u) + 1) * 0.5)
    for k in range(4):
        for i in range(12):
            size = rr.uniform(2, 12)
            y = (i * 94 + 450 * k - u * 137) % 1120 - 25
            x = [309, 1358, 1078, 61][k] + 27 * sin(y * 0.01 + k) + rr.uniform(-30, 30)
            if y > 910:
                continue
            dot(x, y, size, "cafffa", 0.47, 1.1)
            dot(x - size * 0.32, y - size * 0.6, size * 0.21, "fffcec", 0.86)
    for j in range(27):
        x = rr.choice([71, 1548]) + rr.uniform(-132, 129)
        h = rr.uniform(171, 586)
        lean = sin(u * 1.18 + j * 54.6) * 66
        poly(
            [
                (x, 934),
                (x - 54, 823 - h * 0.5, x + lean, 929 - h),
                (x - 26, 833 - h * 0.5, x + 32, 957),
            ],
            vert(920 - h, 911, "1a877b", "022e41", "00172d"),
            0.87,
        )
    rect(0, 0, 1600, 900, vert(0, 900, "003e52", "001831"), 0.55 * gap(u, 2.42, 5.99))


def cyclist(x, y, z, t, phase, shirt, jersey, hair):
    # Side view. The two pedals share a crank. Solve each knee from its ankle and hip.
    ink = "0b2230"
    metal = "cddeb9"
    skin = "ffb57f"
    shade = "bc5b35"
    with move(x, y, z):
        roll = (x - 800 + 378 * t) / (z * 76)
        ang = roll * 0.554 + phase
        hip = (-43, -112 + 2 * sin(ang * 2))
        shoulder = (27, -193 + 2.8 * sin(ang * 2 - 0.6))
        saddle = (-45, -95)
        hub = (0, 12)
        joint = (81, -70)
        oval(7, 76, 207, 12, "381924", 0.38, 0, 3)
        for xc in [-112, 112]:
            with move(xc, 0):
                dot(0, 0, 74, ink, 1, 8)
                dot(0, 0, 68, "d7dabb", 1, 2.65)
                dot(0, 0, 71, "626456", 1, 1.1)
                for j in range(18):
                    r = roll + j * pi / 9
                    for a in [-0.058, 0, 0.058]:
                        line(
                            0,
                            0,
                            67 * cos(r + a),
                            67 * sin(r + a),
                            ink,
                            0.94,
                            0.31 if not a else 0.127,
                        )
                dot(0, 0, 43, "e5f3d2", 0.09, 43)
                dot(0, 0, 8, ink)
                dot(0, 0, 4, metal)
                oval(54 * cos(roll), 54 * sin(roll), 4, 3.5, "ffac3b")

        def leg(back):
            a = ang + (pi if back else 0)
            pedal = (35 * cos(a), 12 + 35 * sin(a))
            ankle = f.plus(pedal, -9, -13)
            knee = f.elbow(hip, ankle, 85, 83, -1)
            line(*hub, *pedal, ink, 7)
            line(pedal[0] - 12, pedal[1] + 3, pedal[0] + 12, pedal[1] + 3, ink, 6)
            f.tapered(hip, knee, 19, 11, "172437" if back else "223343", "304153", ink)
            f.tapered(knee, ankle, 11, 6, "cd724a" if back else skin, None, shade)
            f.tapered(knee, f.between(knee, ankle, 0.25), 11, 10, "253442" if not back else ink)
            f.tapered(f.between(knee, ankle, 0.72), ankle, 8, 6, "f5edd4" if not back else "b8c8b5")
            with move(*ankle, rot=4 * sin(a)):
                poly(
                    [(-9, 4), (-7, -1), (4, -4), (11, 2), (27, 5, 26, 11), (22, 13), (-9, 12)],
                    "e2ede3" if not back else "657577",
                )
                line(-9, 11, 25, 11, ink, 3)
                line(8, 3, 4, 8, "eb7433", 2)

        leg(True)
        line(-112, -9, -1, -7, ink, 2)
        line(-112, 9, 0, 31, ink, 2)
        for a, b in [
            ((-112, 0), (-31, -62)),
            ((-112, 0), hub),
            (hub, saddle),
            ((-31, -66), joint),
            (joint, (112, 0)),
            (hub, (85, -55)),
        ]:
            line(*a, *b, ink, 10)
            line(*a, *b, "f4c84f" if hair else "b8ecdd", 6)
        line(88, -54, 76, -109, ink, 6)
        line(76, -109, 110, -115, ink, 8)
        poly([(109, -116), (140, -113, 135, -88, 113, -90)], ink, 1, 6)
        line(-65, -96, -21, -96, ink, 9)
        line(-59, -98, -26, -98, "af5b32", 3)
        dot(*hub, 19, ink)
        dot(*hub, 14, "859289", 1, 3)
        dot(*hub, 6, metal)
        line(-3, -37, 6, -17, "f75629", 10)
        line(-3, -42, 0, -35, metal, 5)
        f.tapered(hip, shoulder, 24, 25, shirt, jersey, "172735")
        f.tapered(hip, f.between(hip, shoulder, 0.24), 23, 22, "293747")
        leg(False)
        with move(*hip, rot=-47):
            rect(7, -24, 17, 45, shirt, 1, 3)
            rect(19, -23, 4, 45, "fff6be")
        head = f.plus(shoulder, 29, -34 + 1.1 * sin(2 * t))
        f.tapered(shoulder, head, 13, 10, skin, None, shade)
        with move(*head, 2.52, 2.52, 10 + 2 * sin(t * 2)):
            f.bridgehead(0, 0, 1, 0, "mother" if hair else "man", t)
            poly(
                [(-10, -1), (-15, -12, 2, -18, 11, -8), (13, -6), (1, -5), (-7, 0)],
                vert(-13, 1, "fff3bf", "f6d644" if hair else "ff8542", "c14629"),
            )
            for j in range(3):
                poly(
                    [(-8 + j * 4, -7 - j), (-6 + j * 4, -10 - j, -3 + j * 4, -10 - j)], ink, 1, 1.35
                )
            poly([(-5, -3), (-1, 5), (5, 6)], ink, 0.95, 0.66)
            line(2, -3, 9, -3, ink, 1.1)
            oval(6, -2.1, 2.66, 1.35, "0f4859")
        hand = (108, -117)
        elbow = f.elbow(shoulder, hand, 66, 58, 1)
        f.tapered(shoulder, elbow, 14, 8, skin, None, shade)
        f.tapered(elbow, hand, 9, 5, skin, "ffce94", shade)
        f.tapered(shoulder, f.between(shoulder, elbow, 0.56), 17, 13, shirt, jersey)
        with move(*hand, rot=13):
            oval(0, 0, 10, 6, ink)
            oval(5, 3, 6, 5, shade)
            for i in range(3):
                line(3 + i * 2.42, 1, 4.2 + i * 2.24, 5.8 - 0.52 * i, skin, 1.8)
            line(0, 0, 5, 1, skin, 2.72)


@cached
def branch():
    rr = RNG(507)
    for j in range(18):
        x = rr.uniform(182, 2021)
        foliage(x, -14, rr.uniform(58, 123), "17463b", "688c33", rr, 57)
        for k in range(6):
            xx = x + rr.uniform(-90, 64)
            foliage(xx, rr.uniform(-8, 67), rr.uniform(15, 53), "185143", "aaba49", rr, 22)


def cycling(t):
    u = t - 20
    f.horizon(u, ("267fba", "81c9d9", "fbe8bc"), 1211 - u * 9, 149, 73)
    ridges(u, 365, 3)
    rect(0, 369, 1600, 525, vert(369, 870, "68cfc2", "1d9baa", "13758c"))
    water(369, t * 0.69, 1202, 1.06, 0.31, 0, 0.5)
    shine(u, 369, 1199, 441)
    for x, y, r, d, h, s, m in [
        (20, 424, 320, 35, 130, 75, ""),
        (647, 393, 209, 20, 76, 645, "blue"),
        (1056, 392, 112, 23, 51, 375, "far"),
        (1797, 432, 365, 44, 159, 329, ""),
        (2141, 468, 116, 42, 68, 91, ""),
    ]:
        isle(x - u * (y - 337) * 0.73, y, r, d, h, s, m)
    speedboat(1362 - 138 * u, 462, 0.43, u, True)
    f.birds(u, 591, 151, 0.86, 7)
    # greenway, safety railing and reflected strips of sun
    rect(0, 623, 1600, 280, vert(624, 900, "ffe0a7", "bc6b45", "8d422d"))
    rect(0, 616, 1600, 12, "78442a")
    for i in range(20):
        x = i * 134 - (u * 314) % 134
        rect(x, 516, 12, 113, "14505a")
        rect(x + 8, 516, 4, 111, "5b9c9a")
    for y in [511, 545, 593]:
        rect(0, y, 1600, 10 if y == 511 else 6, "124754")
        rect(0, y, 1600, 2, "b9d9bd")
    rect(0, 640, 1600, 5, "fbe794")
    rect(0, 797, 1600, 8, "ffefa6")
    for j in range(9):
        x = j * 246 - u * 378 % 246
        rect(x, 715, 151, 6, "fff0be", 0.85)
    for j in range(14):
        x = j * 205 - u * 378 % 205
        poly([(x, 900), (x + 175, 625), (x + 192, 625), (x + 60, 900)], "572c2b", 0.14)
    cyclist(681 + u * 117, 602, 0.87, u, 1.78, "0084a0", "76cad5", False)
    cyclist(174 + u * 129, 675, 1.14, u, 0.23, "ea4523", "ffac33", True)
    for i in range(-1, 3):
        x = i * 1724 - u * 335 - 84
        branch(x=x, y=-14 + 6 * sin(u + i), w=2205, h=211)
    rr = RNG(45)
    for j in range(42):
        x = (j * 73 - 620 * u) % 2440 - 158
        r = rr.uniform(16, 76)
        foliage(x, 944 - r * 0.66, r * 1.52, "184c37", "74a635", rr, 17)
        for k in range(4):
            dot(
                x + rr.uniform(-r, r),
                918 - r * rr.uniform(0.41, 1.32),
                r * 0.22,
                "b4cd4a" if k == 1 else "326b2a",
                0.86,
                0,
                6.3,
            )
    glow(1335, 185, 357, "ffffbe", 0.16)
    caption(u, 128 / 24, "环湖骑行", "LAKESIDE GREENWAY")


@cached
def canvas_sail(color):
    with move(229, 517):
        edge = "222e39"
        gold = "dc9247"
        ivory = "fff4d9"
        a, b, c = [
            ("981d1a", "fa5625", "ffac48"),
            ("c17630", "eec37d", "fff9dc"),
            ("6a3242", "9d5357", "ffd580"),
        ][color]
        poly(
            [
                (-202, -62),
                (-115, -34, 98, -53, 223, -82),
                (183, -26, 171, -13, 133, -4),
                (19, 2, -106, 1, -173, -15),
            ],
            vert(-66, 1, "455765", "0c3745", "131d2c"),
        )
        poly(
            [
                (-202, -62),
                (-115, -34, 98, -53, 223, -82),
                (198, -55),
                (89, -35, -111, -26, -190, -44),
            ],
            ivory,
        )
        poly([(-186, -36), (-104, -18, 63, -22, 187, -41)], gold, 1, 2.6)
        for k in range(6):
            oval(21 + k * 23, -32 - k * 2, 6, 4, "ffb75a")
        rect(-98, -78, 141, 28, "e8d9b7", 1, 4)
        for j in range(6):
            rect(-91 + j * 22, -73, 15, 10, edge, 1, 2)
        line(13, -56, 9, -489, edge, 6)
        line(15, -56, 11, -489, ivory, 2.6)
        line(-184, -55, 9, -481, "f4d7a6", 1.7)
        line(210, -77, 9, -469, "eed6b0", 2)
        line(-197, -97, 12, -91, edge, 6)
        wind = path([(2, -474), (-74, -376, -191, -196, -191, -102), (-89, -117, 1, -99)])
        draw(wind, lin(-185, -227, 5, -224, a, b, c, b))
        with clip(wind):
            for i in range(13):
                y = -92 - i * 34
                poly([(-210, y), (-104, y - 27, 7, y)], "ffdb74", 0.32, 1.2)
            poly(
                [(-221, -216), (-87, -250, 8, -221), (7, -198), (-89, -229, -211, -197)],
                ivory,
                0.91,
            )
            poly([(-210, -183), (-67, -215, 22, -188)], "ffcd58", 0.88, 5)
            poly([(-204, -153), (-87, -198, 8, -162), (7, -90), (-206, -102)], "702033", 0.28)
        poly(
            [
                (19, -440),
                (83, -375, 178, -199, 192, -114),
                (113, -97, 21, -128),
                (59, -250, 19, -440),
            ],
            lin(28, -175, 168, -267, "cf8151", "fff6c4", "fffbe5"),
        )
        poly([(21, -128), (95, -112, 193, -114), (171, -176), (85, -178, 36, -204)], b, 0.28)
        poly([(21, -128), (61, -218, 19, -440)], ivory, 0.65, 2)
        for j in range(3):
            x = -148 + j * 30
            dot(x, -83, 7, "bd744f")
            oval(x - 2, -89, 8, 5, edge)
            poly(
                [(x - 8, -79), (x + 5, -79), (x + 8, -58), (x - 9, -58)],
                "fba930" if j != 1 else "e7842c",
            )
            line(x + 2, -76, x + 12, -65, edge, 4)
            line(-165, -54, -165, -81, ivory, 2)
        for x in range(58, 199, 30):
            line(x, -53 - (x - 60) * 0.16, x, -77 - (x - 60) * 0.16, ivory, 2)
        line(59, -77, 183, -97, ivory, 1.62)


def skiff(x, y, z, u, i):
    with move(x, y + sin(u * 2.45) * 2 * z, z, z, -3.6 + 1.83 * sin(u * 1.53)):
        with move(0, 0, 1, -0.49):
            for j in range(49 if z > 0.56 else 15):
                f.C.save()
                f.C.clipRect(sk.Rect.MakeXYWH(-270, -9 * (j + 1), 545, 9.2))
                canvas_sail(
                    i,
                    x=-229 + sin(j * 1.36 + u * 3.8) * (3 + j * 0.31) + 4 * sin(j * 0.33 - u * 3),
                    y=-517,
                    w=458,
                    h=532,
                    opacity=0.44 - 0.0087 * j,
                )
                f.C.restore()
        canvas_sail(i, x=-229, y=-517, w=458, h=532)
        pennant(9, -481, 1.29, u)
        wake(-144, -7, 1, u, 1.14, "fff0bc")
        with move(-46, 1, 0.82):
            wavelet(0, 0, 1, u)
        if z > 0.5:
            hullwash(164, -12, 0.71, u)


def streaks(u, sx, sy, red=False):
    rr = RNG(946)
    for j in range(63):
        y = rr.uniform(-52, 369)
        x = rr.uniform(-441, 1794) - u * rr.uniform(5, 15)
        w = rr.uniform(125, 586)
        h = rr.uniform(6, 38)
        col = rr.choice(
            ["ffaf62", "ffc077", "ff9754", "ffe3a7"] if red else ["fff1c7", "fff9e3", "ffd780"]
        )
        poly(
            [
                (x, y),
                (x + w * 0.34, y + 11, x + w * 0.72, y - h, x + w, y - h * 0.6),
                (
                    x + w * 0.86,
                    y - h * 0.12,
                    x + w * 1.74,
                    y - h * 0.12,
                    x + w * 1.84,
                    y + h * 0.29,
                ),
                (x + w * 0.48, y + h * 0.39, x, y),
            ],
            col,
            rr.uniform(0.054, 0.28),
        )


def sailing(t, *, hero=True):
    u = t - 608 / 24
    sx = 1193 - u * 33
    f.horizon(u, ("377eb2", "f9b377", "ffea92"), sx, 181 + 5 * u, 92)
    streaks(u, sx, 221)
    ridges(u, 477, 0)
    rect(0, 474, 1600, 437, vert(474, 900, "d0b675", "74aaa1", "29788b", "10486c"))
    water(474, t, sx, 1.53, 0.3, 0, 0.87)
    shine(t, 475, sx, 897, True, 1.27, 401)
    for i, (x, r, h, s) in enumerate(
        [(103, 317, 123, 8), (741, 177, 61, 65), (1666, 313, 118, 62)]
    ):
        isle(x - 21 * u, 490, r, 24, h, s, "gold")
    for i in range(4):
        skiff(39 + i * 513 + u * (17 + i * 4), 526 + i * 15, 0.13 + i * 0.032, u + i, 1 + i % 2)
    skiff(1083 + 48 * u, 646, 0.506, u + 0.95, 1)
    if hero:
        skiff(241 + u * 101, 702, 1.11, u, 0)
    for j in range(3):
        z = [0.81, 1.4, 1.03][j]
        p = (7.81 + j * 0.106) * u + j * 2.67
        x = 1721 - 217 * u + j * 130
        y = 299 + j * 75 - 27 * u + 29 * sin(u * 1.25 + j * 1.36) + 2 * sin(p)
        with move(x, y, -z, z, 6 + sin(u * 1.25 + j) * 5):
            egret(p, 0.107 + 0.74 * smooth(0.51 + 0.57 * sin(1.75 * u + j)), 0.11 * sin(j + u * 2))
    glow(sx, 237, 348, "ffe398", 0.32)
    caption(u, 6, "湖上扬帆", "SAILING AT GOLDEN HOUR")


def elevated(u):
    # The roadway and traffic all follow the same curve in perspective.
    def deck(p, h=0):
        return 235 + p * 1405, 450 + p * 119 + p * p * 242 + (8.9 + 24 * p) * h

    def belt(h0, h1, c, a=1):
        poly(
            [deck(i / 70, h0) for i in range(71)] + [deck(i / 70, h1) for i in reversed(range(71))],
            c,
            a,
        )

    for j in range(19):
        p = j / 19
        x, y = deck(p, 0.94)
        r = 5 + 10 * p
        b = 17 + 55 * p
        oval(x, y + b + 6, r * 2.6, 6, "361e40", 0.77)
        rect(x - r, y - 2, r * 2, b + 7, "45304b")
        rect(x - r, y - 1, r * 0.76, b + 6, "e49255")
        rect(x - 1.5 * r, y + 1, r * 3, 6, "221931")
        for k in range(9):
            h = 1 - k / 9
            line(
                x - r * h + sin(k * 3 + 4 * u) * 4,
                y + b + 8 + k * 4,
                x + r * h + sin(k * 3 + 4 * u) * 8,
                y + b + 8 + k * 4,
                "2f1b34",
                3 * h + 1,
                0.68 * h,
            )
    belt(0.21, 1.15, "321f3b")
    belt(0.26, 0.45, "da724b")
    belt(-0.42, 0.21, "81525e")
    belt(-0.38, -0.32, "fbd682")
    belt(-0.127, -0.09, "edaa51")
    belt(0.18, 0.25, "f9b272")
    for j in range(44):
        p = j / 44
        x, y = deck(p, 0.24)
        h = 8 + p * 16
        line(x, y, x, y - h, "39263b", 0.93 + p)
        dot(x, y - h, 1.52 + p, "fff89e")
        glow(x, y - h, 8 + p * 10, "ff8232", 0.83)
    for d in [-1, 1]:
        for j in range(18):
            p = (j / 18 + sin(j * 741 + d) * 0.026 + d * u * 0.032) % 1
            x, y = deck(p, -0.098 + 0.15 * d)
            v = 0.43 + p
            with move(x, y, v, v, 5 + p * 19):
                rect(-6, -4, 13, 5, "342133", 1, 1.9)
                rect(-4, -6, 8, 3, "312039", 1, 1)
                dot(d * 6, -2, 1.7, "fff494")
                glow(d * 7, -2, 13, "ffcf5c", 0.88, 0.51)
                dot(-d * 6, -2, 1.45, "ff3719")


def dusk(t):
    u = t - 752 / 24
    a = smooth((u + 0.6) / 7)
    sx = 998 - 52 * a
    sy = 206 + 174 * a
    rect(
        0,
        0,
        1600,
        900,
        vert(
            0,
            386,
            mix("404d83", "202a52", a),
            mix("db5e6e", "ae465d", a),
            mix("ff9650", "f56238", a),
            "ffd486",
        ),
    )
    glow(sx, sy, 628, "ff942e", 0.43)
    glow(sx, sy, 258, "ffeb77", 0.7)
    dot(sx, sy, 109, vert(sy - 109, sy + 109, "ffffd7", "ffd05a"))
    streaks(u, sx, sy, True)
    ridges(1.96 * u, 350, 1)
    rect(0, 354, 1600, 587, vert(354, 900, "ffaf67", "d36a58", "843e55", "352342"))
    water(354, t * 0.62, sx, 2.31, 0.21, 0, 0.51)
    glow(sx, 343, 245, "ffbc61", 0.29, 1.39)
    shine(t, 355, sx, 1273, True, 1.22, 290)
    for i in range(2):
        rr = RNG(111 + i)
        for j in range(11):
            if j in (5, 6):
                continue
            x = j * 159 + (i - 0.5) * 91 + rr.uniform(-33, 54) - u * (3 + i * 4)
            isle(
                x,
                365 + i * 33 + rr.uniform(-13, 14),
                rr.uniform(62, 155),
                rr.uniform(6, 17),
                rr.uniform(12, 58),
                rr.randrange(967),
                "farred" if i == 0 else "plum",
            )
    for x, y, r, d, h, s in [
        (622, 426, 158, 21, 41, 142),
        (1229, 414, 184, 26, 56, 346),
        (1540, 421, 197, 38, 81, 108),
        (215, 472, 376, 40, 119, 243),
        (725, 512, 59, 16, 15, 95),
        (1392, 552, 303, 44, 89, 612),
        (417, 661, 159, 24, 56, 695),
    ]:
        isle(x - u * (y - 320) * 0.044, y, r, d, h, s, "dusk")
    speedboat(1143 - 60 * u, 473, 0.25, u, True)
    with move(-u * 12, 0):
        elevated(u)
        isle(57, 524, 398, 47, 105, 245, "dusk")
        isle(1566, 866, 302, 79, 150, 54, "night")
        isle(1630, 751, 176, 46, 84, 193, "dusk")
    rr = RNG(87)
    for j in range(68):
        x = rr.uniform(1338, 1710)
        y = 786 + 0.0008 * (x - 1339) ** 2 + rr.uniform(-8, 48)
        z = rr.uniform(0.04, 0.21)
        x -= u * 12
        if j % 2 == 0:
            home(x, y, z, True)
        dot(x, y, 1.49, "fff296", 0.79)
        glow(x, y, 10, "fd660a", 0.38)
    f.birds(u, 270, 187, 1.12, 9, "382033")
    isle(-74 - u * 42, 918, 469, 65, 196, 501, "night")
    pinebough(-150 - u * 26, 109, 1.47, t, 651, True)
    glow(sx, sy, 299, "ff6507", 0.24)
    for j in range(33):
        r = 1.5 + 1.4 * sin(u * 1.5 + j)
        x = 41 * j + 89 * sin(u * 0.71 + j * 0.88)
        y = 839 + 103 * sin(j * 61.77) - u * 9
        glow(x, y, r * 11, "ff9e23", 0.57)
        dot(x, y, r, "ffd478", 0.93)
    caption(u, 6, "天屿夕照", "TIANYU MOUNTAIN")


@cached
def constellations():
    rr = RNG(75)
    for k in range(7000):
        x = rr.uniform(-20, 1940)
        y = rr.gauss(185 - (x - 885) * 0.49, 68 + 45 * sin(x * 0.01)) + 11 * sin(x * 0.047)
        if 0 < y < 459:
            r = rr.random()
            if k < 230:
                glow(x, y, rr.uniform(9, 72), "83cbec", 0.035)
            dot(x, y, 0.13 + 0.94 * r**5, "c8e6ee", rr.uniform(0.13, 0.64))
    for j in range(494):
        x, y = rr.random() * 1840, rr.random() * 489
        dot(
            x,
            y,
            0.5 + 1.18 * rr.random() ** 4,
            rr.choice(["fff2db", "c9eef7", "d3fff4"]),
            rr.uniform(0.35, 0.95),
        )


@cached
def eveningtown():
    rr = RNG(486)
    for j in range(36):
        x = j * 34
        y = 117 - 38 * sin(x / 280) + rr.uniform(0, 12)
        if j < 29:
            tree(x, y + 12, rr.uniform(38, 114), "062032", "18434a", rr)
        if 2 < j < 25:
            home(x, y, rr.uniform(0.25, 0.52), True)
            glow(x, y, 26, "ffad43", 0.37)
    for j in range(17):
        x = j * 47 - 32
        y = 165 + 14 * sin(j)
        if j < 15:
            home(x, y, rr.uniform(0.45, 0.76), True)
        tree(x + 28, y + 15, rr.uniform(40, 113), "05202a", "224a43", rr)
    rect(0, 159, 1040, 21, "102630")
    for i in range(75):
        x = i * 14.2
        a = 0.55 + 0.38 * sin(745 * i)
        dot(x, 161, 2, "ffe8a1", a)
        glow(x, 161, 14, "ff9a2a", a * 0.9)


def endtitle(u):
    a = gap(u, 0.76, 3.47)
    with move(593, 244, 1, 1, -3.35):
        for j, c in enumerate("听见千岛湖"):
            op = gap(u, 0.62 + j * 0.244, 1.56 + j * 0.244)
            pos = [-411, -254, -104, 55, 210][j]
            label(
                c,
                pos,
                [-4, 17, -13, 6, -1][j] + 17 * (1 - op),
                0,
                [173, 166, 170, 172, 172][j],
                "fff3d4",
                op,
                0,
                False,
                0.56,
            )
        seal(415, -56, 1.17, gap(u, 1.95, 2.53), "淳安")
        a = gap(u, 1.87, 2.82)
        label("QIANDAO LAKE", 0, 72, 3, 25, "ffe4a8", a, 9.21, True, 1, 0.46)
        line(-244, 62, -180, 62, "ffedbe", 1.68, a)
        line(180, 62, 244, 62, "ffedbe", 1.68, a)
        b = gap(u, 2.55, 3.36)
        label("水下有故城，湖上有千山", 3, 134 + (1 - b) * 14, 1, 33, "fff4cf", b, 7.14, True, 0.97)


def night(t):
    u = t - 896 / 24
    sx = 1242 - u * 4.15
    sy = 186 - u * 2.2
    rect(0, 0, 1600, 900, vert(0, 571, "030f2a", "0f3453", "286487", "ab9c87"))
    constellations(x=-135 + u * 3, w=1880, h=533)
    rr = RNG(731)
    for j in range(38):
        x = rr.random() * 1570
        y = rr.random() * 415
        w = (0.5 + 0.5 * sin(u * 1.4 + j * 291.7)) ** 4
        glow(x, y, 14, "d9fff9", w * 0.8)
        dot(x, y, 1.66, "fff9d4", w)
        if j % 3 == 1:
            line(x - 7, y, x + 7, y, "beddf2", 0.9, w)
            line(x, y - 7, x, y + 7, "beddf2", 0.9, w)
    glow(sx, sy, 391, "f2e5b1", 0.25)
    glow(sx, sy, 193, "fff9cb", 0.56)
    dot(sx, sy, 103, vert(sy - 100, sy + 100, "fffdec", "fff5c5", "ffc477"))
    dot(sx, sy, 111, "ffe2a3", 0.4, 1.1)
    for j in range(14):
        f.cloud(
            1498 - j * 55 - u * 8,
            rr.uniform(198, 307),
            rr.uniform(240, 371),
            rr.uniform(7, 15),
            "fbdeb9",
            rr.uniform(0.07, 0.24),
            rr,
        )
    ridges(-u, 491, 2)
    for j in range(9):
        x = j * 211 - u * 5
        isle(x, 506, rr.uniform(123, 182), 15, rr.uniform(27, 118), j + 17, "night", 0.93)
    eveningtown(x=-222 - u * 4, y=384, w=1135, h=188, z=0.89)
    for j in range(139):
        x = rr.uniform(16, 1711) - u * 4
        y = 521 - 8.5 * sin(x * 0.018) + rr.uniform(0, 13)
        if 1050 < x < 1420 and j % 3:
            continue
        dot(x, y, rr.uniform(0.88, 2.6), "ffdf86", 0.91)
        glow(x, y, rr.uniform(8, 33), "ff893a", 0.38 + 0.23 * sin(1.83 * t + j))
    rect(0, 539, 1600, 400, vert(539, 900, "1c6692", "0c4467", "041a34"))
    water(539, t * 0.67, sx, 1.32, 0.96, 1, 0.85)
    shine(t, 542, sx, 829, True, 0.94, 212)
    for j in range(57):
        x = rr.uniform(0, 716) - u * 4
        h = rr.uniform(15, 154)
        for k in range(10):
            r = rr.uniform(0.9, 4.8)
            b = rr.random()
            oval(
                x + sin(k * 12 + t * 2.7) * b * 17,
                542 + b * h,
                r,
                rr.uniform(0.4, 1.8),
                "ffbb57",
                0.48 * (1 - b * 0.85) * (0.7 + 0.29 * sin(t * 2 + j * 7 + k * 4)),
            )
    for x, y, r, d, h, s in [
        (1363, 578, 131, 19, 47, 631),
        (958, 582, 130, 17, 54, 971),
        (1640, 653, 306, 52, 117, 722),
        (515, 657, 194, 34, 66, 921),
        (844, 667, 75, 26, 36, 716),
        (-106, 733, 328, 77, 148, 133),
        (1614, 929, 355, 67, 146, 148),
    ]:
        isle(x - u * (y - 450) * 0.035, y, r, d, h, s, "night")
    ripple(sx - 81, 772, t - 42, 385, 0.165, "ffe3a2", 0.94, 0.95)
    motes(t * 0.8, 841, 62, True)
    endtitle(u)


def impact(age):
    # Collapsing sheet, capillary rim, rebound jet, and deterministic droplets with ballistic arcs.
    rr = RNG(342)
    halo = exp(-age * 5.7)
    oval(0, 3, 82 + 250 * age, 16 + 43 * age, "032939", 0.61 * halo)
    oval(0, 4, 59 + 201 * age, 9 + 37 * age, "e9fff0", 0.95 * halo, 3.2)
    if age < 0.44:
        k = sin(pi * age / 0.44) ** 0.7
        for side in [-1, 1]:
            pts = []
            border = []
            for i in range(61):
                a = pi * (i / 60)
                r = 55 + 197 * age
                h = k * (29 + 15 * sin(8 * a + side) + 8 * cos(10 * a) + 8 * cos(5 * a))
                x = (r + h * 0.36) * cos(a)
                y = side * 21 * sin(a) - h
                pts.append((x, y))
                border.insert(0, (r * cos(a), side * 17 * sin(a) + 3))
                if i % 7 == 3:
                    dot(x, y, 2.26 * k, "d4ffff", 0.91)
            poly(pts + border, vert(-57, 17, "d8fff6", "57cec8", "07768b"), 0.76 * k)
            poly(pts, "d8ffef", k * 0.9, 1.6)
            for k0 in range(2, 60, 6):
                line(*pts[k0], *border[60 - k0], "c0ffec", 1.55, 0.46 * k)
    if 0.047 < age < 0.572:
        j = (age - 0.047) / 0.525
        u = sin(pi * j) ** 1.03
        h = u * 101
        poly(
            [(-55, 1), (-10, -3, -15, -h, 1, -h), (13, -h, 10, -4, 58, 2)],
            lin(-32, 0, 28, 0, "37afbc", "b0eeea", "287388", "97dacf"),
            u,
        )
        poly([(-43, -1), (-7, -11, -13, -h + 15, 0, -h)], "f8ffea", u, 1.75)
    if 0.206 < age < 0.744:
        j = (age - 0.206) / 0.538
        f.bead(
            -6 + 12 * j,
            -74 * (1 - j) - sin(j * pi) * 96,
            12 + 5 * sin(pi * j),
            1.31 - 0.37 * sin(pi * j),
        )
    ripple(4, 2, age - 0.744, 168, 0.14, "e3ffec", 1.34, 0.8)
    for j in range(35):
        b = age - rr.uniform(0.0, 0.098)
        v = rr.uniform(231, 593)
        vx = rr.choice([-1, 1]) * rr.uniform(76, 437)
        col = rr.uniform(1.83, 7.2)
        z = rr.uniform(-0.09, 0.1) * abs(vx)
        if b < 0:
            continue
        x = (51 if vx > 0 else -51) + b * vx
        a = b * (v - 819 * b)
        if a > 0:
            f.bead(x, z * b - a, col * min(1, a / 20), 1.17)
        elif j % 3 == 0:
            ripple(
                (51 if vx > 0 else -51) + v * vx / 819,
                z * v / 819,
                b - v / 819,
                62,
                0.135,
                "ceffe8",
                2,
                0.48,
            )


def hullwash(x, y, z, u):
    with move(x, y, z):
        for j in range(13):
            b = (u * 0.83 + j / 13) % 1
            oval(
                -338 * b,
                5 + sin(u * 5.1 + j * 0.62) * 3.2 + 6 * sin(b * pi),
                7 + 19 * b,
                1.23,
                "e5fff6",
                0.77 * (1 - b) ** 0.59,
            )
        rr = RNG(771)
        for j in range(63):
            p = (rr.random() + u * rr.uniform(1, 1.7)) % 1
            x = rr.uniform(-14, 29) - 148 * p
            y = 3 - rr.uniform(4, 24) * sin(p * pi) + 9 * p
            dot(x, y, rr.uniform(0.76, 2.1), "fffee7", sin(pi * p) ** 0.93)


def guide(t):
    # The near fish crosses the two underwater scenes in one continuous pass.
    u = t - 352 / 24
    if u < -0.2:
        return
    x = -219 + 176 * u + 63 * sin(0.64 * u) + 19 * sin(1.87 * u)
    y = 463 + 51 * cos(u * 1.08) + 58 * gap(u, 2.1, 5.4) + 38 * sin(0.5 * u)
    z = (1.06 + 0.69 * gap(u, -0.32, 1.76)) * (
        1 - 0.47 * gap(u, 3.22, 7.3) + 0.32 * gap(u, 7.63, 10.79)
    )
    phase = 4.58 * u + 0.61 * sin(u * 2.22)
    carp(x, y, z, phase, -11 * sin(u * 1.08) + 5 * cos(u * 0.55) + 0.91 * cos(phase))
    for i in range(4):
        w = (u * 0.91 + 0.25 * i) % 1
        dot(
            x + z * (104 - 96 * w),
            y - 125 * w + sin(w * 6) * 9,
            4.7 * w + 1,
            "d5fff4",
            0.56 * sin(w * pi),
            1.1,
        )


def banner(u, d, name, sub, stamp="淳安"):
    a = fade(u, 0.44, d - 0.46, 0.51)
    if a <= 0:
        return
    with move(92 - 15 * (1 - a), 782):
        rect(
            -130,
            -453,
            1160,
            620,
            rad(110, 34, 536, ("00142a", 0.91), ("00172c", 0.47), ("001125", 0)),
            a,
        )
        seal(9, -22, 0.94, a, stamp)
        label(name, 55, 0, 1, 51, "fff7d9", a, 5, False, 0.97)
        label(sub, -6, 56, 1, 28, "ffebc5", a, 2.56, False, 0.89)


def stele(x, y, w, h, rr, light=1):
    shadow = "0a3440"
    hi = "a4cbb8"
    with move(x, y):
        rect(
            -w * 0.5,
            0,
            w,
            h,
            lin(-w * 0.5, 0, w * 0.5, 0, "245863", "62908a", "7eaa91", "437474", "0b3941"),
        )
        rect(-w * 0.38, 2, w * 0.58, h - 4, "345e5b", 0.65)
        rect(-w * 0.35, 3, w * 0.51, h - 6, "66a194", 0.73)
        for j in range(round(h / 3.6)):
            dx = rr.uniform(-0.47, 0.43) * w
            oval(
                dx,
                rr.uniform(0, h),
                rr.uniform(0.15, 1.4),
                rr.uniform(0.68, 9),
                rr.choice([shadow, hi]),
                rr.uniform(0.12, 0.41),
            )
        for k in [0, 0.09, 0.65, 1]:
            rect(-w * 0.5, h * k, w, 2, shadow, 0.7)
            rect(-w * 0.5, h * k + 3, w, 1, hi, 0.61)
        for i, (ww, yy, hh) in enumerate(
            [
                (1.47, 0, 22),
                (1.32, 19, 14),
                (1.15, 34, 9),
                (1.36, h - 67, 33),
                (1.52, h - 39, 11),
                (1.71, h - 28, 28),
            ]
        ):
            rect(-w * 0.5 * ww, yy, w * ww, hh, vert(yy, yy + hh, "83ab95", "3d6e6b", "123c43"))
            rect(-w * 0.5 * ww, yy, w * ww, 1.65, hi, 0.76)
        line(-w * 0.5, 37, -w * 0.5, h - 65, "bcd9a8", 2, 0.72)
        for j in range(11):
            x0 = rr.uniform(-0.64, 0.64) * w
            oval(x0, h - 3, rr.uniform(1.47, 7), rr.uniform(1, 6), "17413a", 0.72)


def stonebeam(x, y, w, h):
    rect(x, y, w, h, vert(y, y + h, "356267", "7eab96", "417973", "0d333f"))
    rect(x, y, w, h * 0.16, "93bba6", 0.8)
    rect(x + 5, y + h * 0.29, w - 10, h * 0.5, "16424b")
    for j in range(int(w // 13)):
        xx = x + 9 + 13 * j
        poly(
            [
                (xx - 6, y + h * 0.55),
                (xx, y + h * 0.32),
                (xx + 5.5, y + h * 0.56),
                (xx, y + h * 0.73),
                (xx - 6, y + h * 0.55),
            ],
            "78a394",
            0.84,
            1.88,
        )
        oval(xx, y + h * 0.52, 1.9, 1.66, "adcdb0", 0.94)


def relief(x, y, r, rr):
    dot(x + 2, y + 3, r, "153f43")
    dot(x, y, r * 0.9, "57867b")
    for j in range(10):
        a = j * pi / 5
        with move(x + cos(a) * r * 0.52, y + sin(a) * r * 0.52, 1, 1, a * 180 / pi):
            oval(0, 2, r * 0.44, r * 0.18, "134040", 0.75)
            oval(0, 0, r * 0.4, r * 0.17, "a3bb8f", 0.86)
    dot(x, y, r * 0.29, "22585b")
    dot(x - 1, y - 1, r * 0.22, "86b69b")


def lintel(x, y, wide, hh, rr):
    rect(x, y, wide, hh, vert(y, y + hh, "153e46", "426f66", "143e47"))
    stonebeam(x - 6, y - 1, wide + 12, 13)
    stonebeam(x - 8, y + hh - 13, wide + 16, 16)
    for k in range(3):
        sc = 13 + 5 * (k == 1)
        relief(x + wide * (k + 1) / 4, y + hh * 0.5, sc, rr)
    for j in range(round(wide * 0.52)):
        oval(
            x + rr.random() * wide,
            y + rr.uniform(0.09, 0.96) * hh,
            rr.uniform(0.35, 2.36),
            rr.uniform(0.4, 2.11),
            rr.choice(["062e3f", "a9ba93"]),
            0.31,
        )


def eave(x, y, r, hh, rr):
    # Tiled hips and upturned eaves, broken masonry and strands of algae.
    with move(x, y):

        def y1(s):
            return -hh - 15 * abs(s) ** 5

        def y2(s):
            return -36 * abs(s) ** 4 + 2.5 * cos(s * pi)

        def point(s):
            return (s * r, y2(s))

        ridge = [(r * 0.63 * i / 32, y1(i / 32)) for i in range(-32, 33)]
        edge = [point(i / 50) for i in range(-50, 51)]
        poly(ridge + edge[::-1], vert(-hh - 20, 10, "0a383f", "2e675d", "679380", "224b4a"))
        for j in range(int(r // 4) + 1):
            k = j / (r // 4) * 2 - 1
            x1, y_1 = r * k * 0.63, y1(k)
            x2, y_2 = point(k)
            poly(
                [(x1, y_1), ((x1 + x2) * 0.5, (y_1 + y_2) * 0.5 + 8, x2, y_2)], "142f34", 0.85, 3.8
            )
            poly(
                [(x1 - 1, y_1), ((x1 + x2) * 0.5 - 1, (y_1 + y_2) * 0.5 + 6, x2 - 1, y_2)],
                "699382",
                0.82,
                1.36,
            )
            oval(x2, y_2 + 1, 4, 3.19, "0e343f")
            dot(x2, y_2, 1.9, "84a892")
        poly(ridge, "0b4047", 1, 12)
        poly([(a, b - 6) for a, b in ridge], "9bb392", 1, 3)
        poly(edge, "0a3440", 1, 7)
        poly([(a, b - 3) for a, b in edge], "99b495", 0.87, 2.2)
        for side in (-1, 1):
            with move(0, 0, side, 1):
                poly(
                    [
                        (r * 0.52, -hh - 1),
                        (r * 0.67, -hh - 13, r * 0.72, -hh - 33),
                        (r * 0.73, -hh - 8, r * 0.6, -hh + 2),
                    ],
                    "16434a",
                )
                poly(
                    [(r * 0.71, -hh - 29), (r * 0.74, -hh - 43, r * 0.78, -hh - 34)],
                    "5b8b72",
                    1,
                    4.6,
                )
                poly(
                    [(r * 0.56, -hh), (0.77 * r, -hh * 0.45, r * 0.88, -28, r, -40)], "1d5151", 1, 7
                )
                poly(
                    [(r * 0.56, -hh - 4), (0.77 * r, -hh * 0.45 - 3, r * 0.88, -31, r, -44)],
                    "a7ba8b",
                    0.9,
                    2.35,
                )
                for j in range(19):
                    k = rr.uniform(0.065, 0.98)
                    x0 = r * k
                    y0 = y2(k)
                    h = rr.uniform(4, 29)
                    poly(
                        [(x0, y0), (x0 - 5, y0 + h * 0.56, x0 + 1, y0 + h)],
                        rr.choice(["1c4f3d", "34614c", "577b52"]),
                        0.79,
                        rr.uniform(0.9, 3.3),
                    )
                    oval(x0, y0 - 1, rr.uniform(3, 10), rr.uniform(1, 4), "597b4e", 0.67)


@cached
def arch():
    rr = RNG(62)
    with move(506, 131):
        # Four pillars, three openings, stone carvings and a high inscription panel.
        for x in [-337, -170, 170, 337]:
            top = 132 if abs(x) < 200 else 248
            stele(x, top, 53 if abs(x) < 200 else 43, 682 - top, rr)
        for edge in [-1, 1]:
            with move(254 * edge, 0, edge, 1):
                lintel(-85, 246, 169, 72, rr)
                lintel(-85, 326, 169, 49, rr)
                eave(0, 245, 128, 57, rr)
                for k in (-1, 1):
                    with move(k * 64, 379, -k, 1):
                        poly(
                            [(0, 79), (7, 41, 24, 39), (19, 19, 57, 23), (63, 0), (0, 0)], "215352"
                        )
                        relief(16, 21, 13, rr)
        lintel(-188, 162, 376, 95, rr)
        lintel(-188, 265, 376, 52, rr)
        for k in (-1, 1):
            with move(k * 142, 318, -k, 1):
                poly(
                    [(0, 104), (10, 82, 34, 69), (33, 48, 53, 32), (84, 35, 109, 0), (0, 0)],
                    "1a4545",
                )
                poly([(7, 96), (26, 52, 69, 27, 106, 1)], "93af86", 0.82, 4)
                for i in range(4):
                    relief(18 + i * 20, 48 - 11 * i, 17 - 2 * i, rr)
                for i in range(4):
                    rect(-55 + i * 4, 143 * (-1) - i * 6, 59 + i * 9, 8, "83a284", 0.8)
        for x in [-138, -77, 0, 77, 138]:
            rect(x - 15, 68, 30, 92, lin(x - 15, 80, x + 15, 80, "739681", "12434b"))
        eave(0, 150, 254, 56, rr)
        lintel(-111, 42, 222, 57, rr)
        eave(0, 38, 164, 67, rr)
        rect(-52, 23, 104, 130, "153a40", 1, 5)
        rect(-46, 29, 92, 119, "a6b791", 1, 3)
        rect(-40, 35, 80, 108, "18474a", 1, 3)
        for i, c in enumerate("聖旨"):
            label(c, 0, 79 + 48 * i, 1, 41, "c8c9a3", 0.97, 0, True, 0.9)
        for x in [-337, -170, 170, 337]:
            for i in range(3):
                z = 10 + i * 12
                rect(
                    x - 48 - i * 9,
                    633 + z,
                    96 + i * 18,
                    14,
                    vert(633 + z, 647 + z, "588673", "082e39"),
                )
            for j in range(16):
                xx = x + rr.uniform(-21, 21)
                yy = rr.uniform(332 if abs(x) < 200 else 393, 644)
                line(xx, yy, xx + rr.uniform(-5, 6), yy + rr.uniform(3, 14), "183f40", 1.82, 0.55)
        for i in range(780):
            x = rr.uniform(-375, 375)
            y = rr.uniform(119, 309)
            if abs(x) > 191 and y < 233:
                continue
            dot(x, y, rr.uniform(0.33, 1.9), "133b3a", 0.35)


@cached
def stonegate():
    rr = RNG(857)
    for j in range(17):
        for i in range(12):
            x = (i - 0.5 * (j % 2)) * 72
            y = j * 24 + 54
            c = rr.choice(["0f4550", "133e49", "245761", "1b4a51"])
            rect(x, y, 70, 23, c)
            line(x + 1, y, x + 68, y, "73ada0", 1.3, 0.55)
    for j in range(16):
        rect(j * 52, 24, 34, 32, "205760")
        rect(j * 52 - 3, 18, 40, 8, "48786e")
    rect(0, 49, 807, 8, "4b837b")
    for r in range(4):
        w = 94 - r * 11
        oval(400, 232, w, w, "367370" if r % 2 == 0 else "082b38")
        rect(400 - w, 232, w * 2, 300, "367370" if r % 2 == 0 else "082b38")
    for i in range(16):
        q = pi * (1 + i / 15)
        line(
            400 + 69 * cos(q), 232 + 69 * sin(q), 400 + 91 * cos(q), 232 + 91 * sin(q), "11363e", 2
        )
    for i in range(149):
        x = rr.uniform(0, 732)
        poly(
            [(x, 41), (x + 18, 90, x - 2, rr.uniform(62, 155))],
            "133f3e",
            0.83,
            rr.uniform(1.2, 4.3),
        )


def court(u):
    # Stone street with a vanishing point behind the archway.
    rr = RNG(526)
    rect(0, 608, 1600, 320, vert(608, 900, "28625e", "346060", "082d38"))
    with move(884, 599, 1 + u * 0.017):
        for j in range(17):
            y1 = 9 * 1.278**j
            y2 = 9 * 1.278 ** (j + 1)
            for k in range(-12, 13):
                x = (k + 0.46 * (j % 2)) * 0.61
                r = rr.uniform(0, 1.23)
                poly(
                    [
                        (y1 * x, y1 + r),
                        (y1 * (x + 0.57), y1 + r),
                        (y2 * (x + 0.57), y2 - r),
                        (y2 * x, y2 - r),
                    ],
                    rr.choice(["305c5b", "355f5d", "3c6460", "295356", "1e5152"]),
                    0.68,
                )
                line(y1 * x, y1 + r, y1 * (x + 0.57), y1 + r, "98ac86", 1, 0.38)
        for j in range(216):
            x = rr.uniform(-1030, 920)
            y = rr.uniform(16, 401)
            if abs(x) < y * 1.44 and j % 5:
                continue
            d = rr.uniform(2, 44) * y / 259
            poly(
                [(x, y), (x + 0.16 * d, y - 0.53 * d), (x + 0.87 * d, y - 0.57 * d), (x + d, y)],
                "0a363d",
            )
            line(x + 0.13 * d, y - 0.53 * d, x + 0.88 * d, y - 0.57 * d, "62826b", 1.37)


def city(t):
    u = t - 20
    rect(0, 0, 1600, 900, vert(0, 900, "177988", "094058", "032937"))
    glow(1097 - u * 7, 55, 697, "52d8c7", 0.6, 1.22)
    glow(902, 382, 413, "c9ffa5", 0.21)
    for i in range(2):
        with move(896 - 1711 * i - u * 4, 318 + i * 13, 1.7, 1.7):
            for k in range(4):
                home(k * 163, 196, 0.97)
    rect(0, 0, 1600, 900, vert(0, 900, ("118390", 0.71), ("126073", 0.92), ("032c41", 0.9)))
    for j in [-1, 1, 0]:
        stonegate(
            x=465 + u + j * 708 * (0.99 + u * 0.020),
            y=321 + 23 * abs(j),
            w=789,
            h=466,
            z=0.99 + u * 0.020,
            opacity=0.76 if j else 0.92,
        )
    court(u)
    rect(0, 0, 1600, 900, vert(0, 900, ("087084", 0.61), ("247d86", 0.27), ("007685", 0)))
    for k in range(11):
        carp(
            1449 - 135 * k - u * (13 + k * 0.71),
            187 + 38 * (k % 3) + 9 * sin(k + u),
            -0.31 - 0.01 * k,
            u * 3 + k,
            3,
            False,
            True,
        )
    # Slow dolly down the street, with nearer walls moving faster than the gate.
    scale = 0.745 + u * 0.059
    with move(857 + 10 * u, 466 - u * 6, scale, scale, -1.4 + u * 0.28):
        arch(x=-506, y=-401, w=1014, h=843)
    glow(889, 497, 223, "47dacb", 0.22, 1.34)
    rr0 = RNG(734)
    for k in range(89):
        x = rr0.uniform(440, 1410)
        y = rr0.uniform(581, 923)
        lt = 0.22 * (0.5 + 0.5 * sin(u * 1.3 + rr0.uniform(0, 3 * pi))) ** 2
        length = rr0.uniform(28, 148)
        h = 9 * cos(u * 1.78 + k)
        poly(
            [
                (x, y),
                (x + 0.23 * length, y + h, x + length * 0.62, y + 2 + h, x + length, y + h * 2),
            ],
            "b2f8c6",
            lt,
            1.9 + 1.61 * sin(u * 0.85 + k),
            1.4,
        )
    for k in range(62):
        a = rr0.choice([-337, -170, 170, 337])
        x = 857 + 10 * u + (a + rr0.uniform(-59, 59)) * scale
        y = 466 - u * 6 + (401 + rr0.uniform(-5, 34)) * scale
        rr1 = rr0.uniform(3, 19)
        oval(x, y, rr1, 0.61 * rr1, "113632", 0.94)
        oval(x - 2, y - 0.33 * rr1, rr1 * 0.72, rr1 * 0.41, "456459")
        if k % 3 == 0:
            line(x, y, x + 4 * sin(k + u), y - 1.78 * rr1, "2a5542", 2.77)
    for k in range(31):
        a = 842 + sin(4 * k + u * 0.17) * 231
        b = a + (a - 1080) * 2.55 + 434 * sin(0.33 * k + 0.36 * u)
        w = 14 + 24 * (1 + sin(k * 11 + u * 0.32))
        poly(
            [(a, -20), (a + w, -20), (b + 2 * w, 918), (b, 925)],
            vert(-6, 866, ("c4ffb9", 0.95), ("aae2be", 0.31), ("58f2eb", 0)),
            0.044 + 0.025 * sin(2 * k + 0.76 * u),
        )
    for i in range(2):
        with move(1600 * i + (i * 2 - 1) * u * 29, 169 + 74 * i, 1 - 2 * i, 1):
            for j in range(12):
                for k in range(3 if j > 5 else 2):
                    x = k * 96 - 41 * (j % 2)
                    y = 66 * j + 149 + 21 * k
                    rect(x, y, 96, 75, vert(y, y + 70, "10464a", "072c34", "042731"))
                    line(x, y, x + 96, y, "45806b", 2)
                if j < 5:
                    poly(
                        [
                            (0, 118 + j * 24),
                            (310 - j * 18, 225 + j * 18),
                            (247 - j * 19, 231 + j * 18),
                            (0, 130 + j * 24),
                        ],
                        "123a3d",
                    )
                    line(0, 118 + j * 24, 309 - j * 18, 225 + j * 18, "537569", 2.24, 0.63)
                    if j == 4:
                        poly([(182, 257), (241, 296), (242, 658), (172, 717)], "062732")
                        line(240, 298, 241, 658, "2c5752", 4)
    rr = RNG(3701)
    for i in range(52):
        x = rr.choice([29, 1561]) + rr.uniform(-215, 237)
        h = rr.uniform(140, 535)
        lean = 58 * sin(0.92 * u + 3 * i)
        poly(
            [
                (x, 960),
                (x - 42, 903 - h * 0.53, x + lean, 915 - h),
                (x + 20, 883 - h * 0.53, x + 24, 960),
            ],
            vert(900 - h, 917, "146965", "0a333b", "001824"),
            0.94,
        )
    for k in range(582):
        z = rr.uniform(0.21, 1.65)
        x = rr.uniform(-160, 1740) + sin(u * 0.65 + k) * z * 18 - u * z * 8
        y = (rr.uniform(-1, 1039) - u * rr.uniform(8, 36) * z) % 1038 - 40
        dot(x, y, 0.5 + z, "ddfff2", (0.24 + 0.16 * sin(u * 1.65 + k)) * min(z, 1))
    for j in range(21):
        size = rr.uniform(2, 8)
        y = (j * 67 - 82 * u) % 1160 - 20
        x = (262 if j % 2 == 0 else 1378) + 22 * sin(0.011 * y + j) + rr.uniform(-56, 56)
        dot(x, y, size, "cbffff", 0.45, 1.1)
        dot(x - 1, y - 2, 1.1, "cffce4", 0.95)
    rect(0, 0, 1600, 900, rad(881, 397, 946, ("012439", 0), ("012439", 0.03), ("021829", 0.73)))
    banner(u, 160 / 24, "水下狮城", "这里曾是遂安县城")


def pylon(x, y, z):
    c = "304857"
    with move(x, y, z):
        for s in [-1, 1]:
            poly([(s * 30, 0), (s * 10, -117), (s * 16, -166), (0, -217)], c, 1, 3)
            for j in range(7):
                a = j / 7
                b = (j + 1) / 7
                line(s * (30 - a * 20), -a * 117, -s * (30 - b * 20), -b * 117, c, 1.2)
            line(-10 * s, -118, 16 * s, -165, c, 1.74)
            for yy, ww in [(-120, 47), (-153, 55), (-181, 44)]:
                line(0, yy - 9, s * ww, yy, c, 2)
                line(0, yy, s * ww, yy, c, 3)
                for k in range(4):
                    line(s * ww - 1.6, yy + k * 3, s * ww + 1.6, yy + k * 3, c, 1.8)


def crane(x, y, z):
    with move(x, y, z):
        rust = "932f18"
        orange = "f26d24"
        light = "ffb352"
        ink = "223944"
        for dx in [-49, 34]:
            rect(dx, -120, 15, 116, rust)
            for j in range(5):
                line(dx, -112 + j * 21, dx + 14, -92 + j * 21, orange, 3)
                line(dx + 12, -112 + j * 21, dx, -92 + j * 21, orange, 3)
            rect(dx - 1, -112, 5, 111, "ff9942")
            rect(dx - 9, -9, 33, 12, ink)
            rect(dx - 7, -15, 30, 7, orange)
            for k in range(2):
                dot(dx + k * 17, -1, 4, ink)
        poly([(-61, -122), (47, -122), (65, -130), (-44, -130)], light)
        rect(-61, -122, 112, 22, vert(-122, -100, "ff9438", "d53a13"))
        poly([(51, -122), (65, -130), (65, -107), (51, -100)], rust)
        rect(-35, -103, 40, 35, rust)
        rect(-35, -103, 31, 31, orange)
        for j in range(3):
            rect(-32 + j * 9, -99, 6, 16, "264e60")
        for j in range(16):
            line(19, -101 + 6 * j, 30, -101 + 6 * j, light, 1.27)
        for x0 in [18, 31]:
            line(x0, -103, x0, -3, orange, 2)
        line(1, -88, 16, -41, rust, 2)
        line(9, -97, 11, -37, ink, 1.4)
        for i in range(3):
            line(-73, -99 - i * 6, 62, -99 - i * 6, orange, 1.6)
        for i in range(13):
            line(-73 + 11 * i, -112, -73 + 11 * i, -99, orange, 1.2)
        rect(-63, -95, 128, 5, rust)


def granite(x, y, w, h, rr, tint="858981"):
    rect(x, y, w, h, lin(x, 0, x + w, 0, "3e514e", tint, "bab8a0", "898d83", "465556"))
    for i in range(round(w * 0.72)):
        dx = rr.uniform(0, w)
        k = rr.uniform(0.06, 0.19)
        line(
            x + dx,
            y,
            x + dx,
            y + h * rr.uniform(0.14, 0.91),
            rr.choice(["142f3b", "ffddaf"]),
            rr.uniform(0.54, 3.3),
            k,
        )
    for j in range(1, int(h // 37) + 1):
        yy = y + 37 * j
        line(x, yy, x + w, yy, "464c45", 1.25, 0.41)


@cached
def headworks():
    rr = RNG(469)
    with move(955, 260):
        f.C.skew(0, -0.058)
        # Abutments, central spillway, downstream powerhouse.
        rect(-1060, 0, 2100, 393, vert(0, 393, "c0b391", "806e5a", "39545a"))
        for i in range(31):
            granite(-1020 + 67 * i, 6, 67, 390, rr, "a98f70")
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                poly(
                    [(443, 16), (920, 16), (1130, 420), (583, 420)],
                    vert(0, 420, "8e8777", "505c56", "354243"),
                )
                for j in range(14):
                    k = 442 + 47 * j
                    line(k, 17, k + 175, 407, "344849", 2.48, 0.73)
                    line(k + 8, 17, k + 185, 407, "dbbe8b", 4, 0.24)
                for j in range(6):
                    line(430 + 17 * j, 71 + j * 53, 985, 71 + j * 53, "313f3c", 1.32, 0.43)
        for j in range(9):
            with move(-414 + 92 * j, 0):
                rect(0, 8, 92, 164, "1c3842")
                rect(9, 30, 79, 104, vert(24, 129, "254151", "38878a", "1a5555"))
                for k in range(5):
                    rect(8, 35 + 17 * k, 80, 2, "082d39", 0.69)
                for k in range(6):
                    rect(9 + k * 14, 34, 3, 91, "265260")
                    line(10 + k * 14, 34, 10 + k * 14, 125, "599993", 1, 0.66)
                poly(
                    [
                        (7, 124),
                        (89, 124),
                        (89, 181, 120, 264, 156, 346),
                        (82, 361),
                        (39, 296, 7, 213, 7, 124),
                    ],
                    vert(125, 358, "777d70", "d3c4a8", "aca892", "556f6e"),
                )
                for k in range(19):
                    dx = rr.uniform(11, 86)
                    poly(
                        [(dx, 125), (dx + 1, 196, dx + 37, 281, dx + 69, 350)],
                        rr.choice(["324647", "f5e2b9"]),
                        rr.uniform(0.07, 0.33),
                        rr.uniform(0.71, 3.2),
                    )
                for k in range(4):
                    line(22 + 11 * k, 173 + k * 43, 97 + 11 * k, 173 + k * 43, "40483e", 1, 0.54)
                poly(
                    [(6, 117), (20, 120), (39, 221, 76, 310, 99, 350), (78, 360), (10, 191)],
                    "2f4141",
                    0.68,
                )
        for j in range(10):
            x = -414 + 92 * j
            poly(
                [
                    (x - 12, 2),
                    (x + 14, 2),
                    (x + 22, 57),
                    (x + 17, 121),
                    (x + 28, 193, x + 52, 284, x + 86, 349),
                    (x + 63, 356),
                    (x + 16, 261, x - 11, 154),
                    (x - 14, 66),
                ],
                vert(0, 351, "d7c8a9", "a7987f", "b5ad94", "61746a"),
            )
            poly(
                [
                    (x - 12, 31),
                    (x - 13, 135),
                    (x + 9, 237, x + 63, 356),
                    (x + 53, 354),
                    (x - 25, 184),
                    (x - 25, 76),
                ],
                "203e42",
                0.75,
            )
            poly(
                [(x + 10, 8), (x + 12, 117), (x + 25, 218, x + 48, 277, x + 84, 348)],
                "fff1cc",
                0.82,
                2.5,
            )
            for k in range(6):
                line(x - 7 + k * 3, 13, x - 7 + k * 3, rr.uniform(62, 133), "51483c", 1.65, 0.43)
        for j in range(2):
            rect(-995, -10 + j * 12, 1970, 12, "364747")
            rect(-990, -9 + j * 12, 1970, 4, "e6d9b5")
        for j in range(207):
            line(-968 + j * 9, -14, -968 + j * 9, -24, "374549", 1.31)
        for h in (-23, -18):
            line(-968, h, 915, h, "bfbca4", 2.5)
        rect(-435, -83, 871, 7, "2a3d49")
        rect(-435, -40, 871, 5, "27394a")
        for i in range(30):
            x = -435 + i * 29
            line(x, -79, x + 29, -37, "304553", 2.7)
            line(x + 29, -79, x, -37, "304553", 2.7)
            line(x, -79, x, -37, "313f48", 2.3)
        for j in range(10):
            rect(-415 + j * 92, -81, 6, 70, "283e44")
        for i, c in enumerate("新安江水电站"):
            x = -241 + i * 96
            label(c, x, -39, 1, 52, "fff1c8", 1, 0, True, 0.78, 2.8)
            label(c, x, -39, 1, 52, "c1311a", 1, 0, True, 0, 1.33)
        crane(-357, -13, 1.03)
        crane(373, -15, 0.96)
        # Tall inscription on the left bank tower.
        rect(-552, -31, 83, 234, "395058")
        rect(-549, -29, 68, 235, vert(-29, 185, "ede3c7", "b4ab91"))
        rect(-554, -33, 94, 10, "4d5655")
        for j in range(5):
            rect(-536, -11 + 40 * j, 41, 26, "375765")
            for h in range(3):
                rect(-532 + 12 * h, -9 + 40 * j, 8, 20, "719191")
        for i in range(4):
            x = 568 + 82 * i
            rect(x, 173, 86, 191, "9a896e")
            rect(x + 3, 187, 79, 83, "285365")
            for j in range(7):
                rect(x + 6 + j * 12, 189, 2, 83, "c9b790")
            for j in range(4):
                rect(x + 4, 186 + j * 21, 80, 2, "cebd98")
            rect(x - 3, 173, 92, 6, "574a3d")
            rect(x + 7, 293, 71, 47, "1f444a")
        for j in range(4):
            rect(-1067, 327 + j * 12, 2198, 12, "716450" if j % 2 == 0 else "3b5350")
        for j in range(13):
            x = -909 + j * 27
            rect(x, 214, 9, 139, "2a3f43")
            line(x + 6, 215, x + 6, 335, "f9dca4", 1.9)
            if j < 12:
                for k in range(3):
                    line(x + 4, 214 + k * 35, x + 27, 246 + k * 35, "4e4641", 2.7)
        for j in range(5):
            line(-923, 214 + j * 30, -560, 214 + j * 30, "213f43", 4.3)


def station(t):
    u = t - 640 / 24
    f.horizon(u, ("497fad", "a4d8cc", "fff3b2"), 1267 - u * 5, 112, 72)
    ridges(u, 219, 3)
    rect(0, 221, 1600, 600, vert(221, 624, "80c4bd", "225c77"))
    for x, y, r, d, h, k in [
        (-83, 309, 512, 42, 336, 61),
        (606, 230, 248, 32, 72, 325),
        (1604, 253, 304, 35, 201, 77),
    ]:
        isle(x - u * 4, y, r, d, h, k, "")
    for j in range(3):
        pylon(67 + 130 * j, 291 - 21 * j, 1.02 - 0.23 * j)
    for j in range(4):
        poly([(184, 184 + 9 * j), (566, 309 + 11 * j, 1521, 143 + 16 * j)], "233c41", 0.47, 1.15)
    z = 1.01 - 0.095 * smooth(u / 6.34)
    headworks(x=779 - 955 * z + u * 6, y=351 - 260 * z, w=1948, h=706, z=z)
    ground = 660
    rect(0, ground, 1600, 300, vert(ground, 900, "70b9aa", "498f8b", "1d656a"))
    water(ground, t * 0.75, 1230, 1.08, 0.56, 0, 0.84)
    shine(t, ground, 1303, 670, False, 0.79)
    rr = RNG(861)
    for i in range(79):
        x = rr.uniform(-270, 1810) + u * rr.uniform(3, 21)
        y = rr.uniform(641, 750)
        glow(x, y, rr.uniform(114, 296), "e0f9df", rr.uniform(0.13, 0.34), rr.uniform(0.12, 0.32))
    for j in range(14):
        x = rr.uniform(290, 1523) + u * rr.uniform(7, 24)
        y = rr.uniform(625, 671) + 11 * sin(0.54 * u + j * 2.2)
        glow(x, y, rr.uniform(120, 295), "d6fff2", rr.uniform(0.18, 0.52), 0.19)
    for k in range(4):
        x = rr.uniform(471, 1178)
        for j in range(21):
            q = (j / 21 + 0.36 * u + sin(k * 962) * 0.2) % 1
            oval(
                x + 26 * sin(j + k * 3),
                662 + q * 64,
                11 + q * 28,
                1.4,
                "fff9d6",
                0.42 * (1 - q) ** 2,
            )
    isle(-51 - 18 * u, 765, 352, 56, 241, 179, "")
    isle(1706 - 14 * u, 813, 281, 64, 255, 482, "")
    for j in range(3):
        with move(
            -180 + u * 221 - j * 128,
            598 - 43 * j - 19 * u + sin(u * 1.46 + j) * 17,
            0.99 - j * 0.15,
            rot=-7,
        ):
            egret(
                u * 6.26 + j * 2.34,
                0.14 + 0.71 * smooth(0.6 + 0.65 * sin(u * 1.92 + j)),
                0.18 * sin(j + u * 1.11),
            )
    banner(u, 6, "新安江水电站", "1959 年，新安江水库开始蓄水", "建德")


def islands(t):
    u = t - 784 / 24
    a = gap(u, 0.09, 2.91)
    f.horizon(u, ("4287ab", "8acacb", "ffc588"), 1155 - u * 8, 126, 71)
    ridges(u, 229, 3)
    rect(0, 226, 1600, 740, vert(226, 906, "aacfbd", "43b5af", "17879e", "095b7e"))
    water(226, t * 0.51, 1142, 1.43, 0.20, 0, 0.61)
    shine(t, 227, 1142, 821, False, 1.08, 263)
    f.C.flush()
    fx.valley(ptr(f.A), 1920, 1080, fl(0.203 + 0.515 * a), fl(u))
    f.birds(u, 340, 132, 0.77, 7, "184a4f")
    b = fade(u, 0.28, 3.12, 0.41)
    glow(794, 722, 652, "052537", 0.79 * b, 0.29)
    label("山谷成了湖，山峰成了岛", 800, 741 + 11 * (1 - b), 0, 71, "fff7cd", b, 4, True, 0.97)


@cached
def passtree():
    rr = RNG(21)
    with move(655, 160):
        # backlit leaves seen past a tree on the greenway
        for j in range(215):
            x = rr.uniform(-499, 492)
            y = rr.uniform(-140, 300) - 0.42 * abs(x)
            z = rr.uniform(15, 81)
            dot(
                x,
                y,
                z,
                rr.choice(["0b4135", "366139", "657934", "486725", "153f2a"]),
                rr.uniform(0.55, 0.94),
                0,
                z * 0.24,
            )
        for z in [-1, 1]:
            with move(0, 0, z, 1):
                poly(
                    [(-60, 591), (42, 264, 171, 238, 410, -33), (219, 112, 101, 178, 15, 255)],
                    "203c2a",
                    0.98,
                    0,
                    18,
                )
        poly(
            [
                (-102, -168),
                (-179, 188, -43, 607, -78, 1055),
                (183, 1055),
                (113, 619, 18, 287, 136, -133),
            ],
            lin(-181, 0, 185, 0, "51633c", "213b2e", "0d2e33", "3b4b30"),
            1,
            0,
            17,
        )
        for j in range(46):
            x = rr.uniform(-60, 112)
            poly(
                [(x, -123), (x - 71, 248, x + 16, 650, x + 37, 1043)],
                rr.choice(["0d221f", "b28435", "826742"]),
                rr.uniform(0.14, 0.43),
                rr.uniform(4, 23),
                9,
            )
        for j in range(103):
            x = rr.uniform(-475, 419)
            y = rr.uniform(-121, 310) - 0.54 * abs(x)
            z = rr.uniform(6, 47)
            dot(x, y, z, "e9e269", rr.uniform(0.09, 0.41), 0, rr.uniform(2, 11))
        for j in range(49):
            x = rr.uniform(-333, 407)
            y = rr.uniform(779, 1089) + abs(x) * 0.34
            dot(x, y, rr.uniform(53, 119), rr.choice(["1a5240", "678324", "41642b"]), 0.91, 0, 21)
        glow(143, 201, 461, "ffbb43", 0.45)


def foreground(a, k):
    if k < 0.015 or k > 0.996:
        return
    u = 0.3 * smooth(k) + 0.7 * k
    slide = 1600 * (1.327 - 1.78 * u)
    surf = sk.Surface(a)
    f.C = surf.getCanvas()
    f.C.scale(1.2, 1.2)
    for v in [-52, 0, 52]:
        passtree(
            x=slide - 655 + v,
            y=-160,
            w=1300,
            h=1320,
            opacity=gap(k, 0, 0.19) * gap(1 - k, 0, 0.19) * (0.59 if v else 0.94),
            scale=0.57,
        )
    f.C.flush()
