"""Autumn light, from the downtown intersection into the sycamores."""

from journey import *
from canopy import leaf, leafbridge, drift


@lru_cache(1)
def downtown():
    def gen():
        rect(0, 0, 2080, 900, vert(0, 554, "386a93", "86c5cf", "fdd59e"))
        clouds(0, False)
        glow(997, 249, 282, "ffe2a7", 0.67)
        for i in range(20):
            x = 83 * i + 41
            y = 250 + 80 * sin(i * 5)
            rect(x, y, 123, 309, "82a3ae")
            for j in range(39):
                line(x, y + j * 8, x + 107, y + j * 8, "abc7c9", 2.1)
        for j, (x, y, w) in enumerate(
            [
                (0, 94, 225),
                (168, -120, 244),
                (592, 137, 195),
                (787, 261, 147),
                (1135, 216, 159),
                (1317, -100, 305),
                (1600, -34, 335),
                (1927, 102, 210),
            ]
        ):
            with move(x, y):
                r = 38 if j > 3 else 7
                rect(
                    0,
                    0,
                    w,
                    729,
                    lin(0, 0, w, 12, "345777", "76b6c2", "347198", "294461"),
                    1,
                    r,
                )
                with clip(sk.Path.Rect(sk.Rect.MakeXYWH(0, 30, w, 670))):
                    poly(
                        [(-90, 178), (471, -30), (482, 54), (-45, 296)], "f6e3c4", 0.27
                    )
                    for v in range(54):
                        yy = v * 13 + 16
                        curve(
                            [(-1, yy), (w * 0.68, yy + 19 * (j % 2), w + 3, yy)],
                            "1b324b" if j % 2 else "e2e2c5",
                            3,
                            0.64,
                        )
                    for v in range(int(w / 15)):
                        rect(v * 15 + 4, 0, 2, 658, "c4dce2", 0.65)
                    for v in (1, 2, 3):
                        rect(v * w * 0.25, 0, 6, 691, "1c3444", 0.53)
        # Jinling Hotel, the thin cream tower with its revolving rooftop.
        with move(481, 518):
            rect(-137, -397, 277, 414, "f7c584")
            rect(59, -397, 76, 411, "ac825c")
            rect(-108, -434, 213, 43, "977054")
            oval(-32, -449, 95, 14, "ffd29b")
            rect(-125, -450, 186, 36, "916854")
            oval(-32, -439, 101, 16, "544a48")
            oval(-32, -455, 106, 15, "ffedbe")
            for j in range(27):
                y = -379 + 14 * j
                rect(-127, y, 183, 10, "334860")
                rect(71, y, 54, 8, "3a3e4b")
                for k in range(11):
                    rect(-122 + 16 * k, y, 3, 11, "bea77b")
            rect(21, -356, 37, 130, "e2a867")
            for j, c in enumerate("金陵饭店"):
                text(c, 40, -328 + j * 30, 25, "803325", True)
        for i, x in enumerate((195, 750, 1500, 1850)):
            y = 384 - 63 * (i % 2)
            with move(x, y):
                rect(-224, 0, 450, 269, "333852", 1, 13)
                rect(
                    -219,
                    6,
                    439,
                    219,
                    lin(-220, 0, 225, 0, "76364a", "f0b351", "c73f32")
                    if i < 2
                    else lin(-220, 0, 242, 0, "315086", "236776", "c4ad87"),
                    1,
                    10,
                )
                for j in range(23):
                    rect(18 * j - 201, 0, 3, 246, "1e2338", 0.56)
                if i != 1:
                    for j in range(3):
                        bloom(
                            -70 + j * 70, 77 + 23 * cos(j * 4), 43, "f7db80", "b43631"
                        )
                else:
                    text("金陵", 1, 105, 83, "fff8bd", True, brush=True)
        rect(-6, 552, 2108, 116, "6a5456")
        for k in range(61):
            x = k * 35
            rect(x, 568, 32, 67, "e8b06c" if k % 3 else "5b7682")
            if k % 4 == 1:
                glow(x, 580, 51, "fffbb6", 0.47)
        for k in range(15):
            x = k * 166
            rect(x - 9, 459, 14, 218, "532733")
            leafball(x, 488, 72, k + 1, GOLD if k % 3 else JADE)
        rect(0, 633, 2050, 316, vert(645, 903, "f8c789", "a87768", "413b50"))
        for j in range(23):
            x = j * 120
            poly(
                [(x, 681), (x + 61, 681), (x + 144, 874), (x + 31, 874)], "ffdda1", 0.73
            )
        rect(0, 883, 2080, 9, "f3dd93")

    return plate(2050, 900, gen)


def passenger(x, y, i):
    with move(x, y, 0.86 + 0.075 * (i % 4), rot=[-4, 7, 0, 5, -1, 4][i % 6]):
        hair = "192238"
        rect(-5, -7, 10, 14, "e2a674")
        jacket = ["96534a", "c28135", "3e525f", "1e5559", "7c3f42"][i % 5]
        poly(
            [
                (-14, 14),
                (-17, -1, -9, -4, -4, -4),
                (1, 1, 7, -3, 8, -3),
                (13, -2, 16, 7, 18, 15),
            ],
            jacket,
        )
        curve([(-7, -3), (-3, 3, 2, 2, 7, -2)], "e6c07c", 1.4)
        with move(0, -12, rot=5 * i % 8 - 4):
            oval(1, 1, 9, 10, "db9963")
            if i % 2:
                dot(-8, -8, 4.4, hair)
                poly(
                    [
                        (-10, 9),
                        (-15, -16, 6, -14, 10, -4),
                        (6, -3, 1, -6, -1, 2),
                        (-1, 10, -4, 9, -10, 9),
                    ],
                    hair,
                )
            else:
                poly(
                    [
                        (-8, 6),
                        (-16, -4, -4, -15, 4, -10),
                        (8, -9, 8, -13, 12, -9),
                        (13, -4, 9, -3, 3, -4),
                        (0, -3, 2, 4, -8, 6),
                    ],
                    hair,
                )
            dot(0, 3, 1.82, "e5b180")
            dot(7, 1, 1, "47313a")
            dot(10, 3, 1.32, "e09b6d")
            curve([(-8, -4), (-5, -10, 0, -9, 2, -9)], "75656b", 0.75)


def citybus(x, y, s, t=0):
    with move(x, y, s):
        oval(-3, -8, 348, 21, "1f1d31", 0.45)
        rect(-255, -217, 491, 43, vert(-216, -197, "fff7d2", "d6bb90"), 1, 14)
        for j in range(15):
            rect(-215 + j * 5, -212, 2, 12, "988767", 0.7)
        rect(-321, -198, 642, 165, "fce3b0", 1, 14)
        rect(-320, -111, 639, 82, vert(-108, -30, "217e86", "19636e", "094857"), 1, 11)
        rect(-318, -190, 635, 104, "162e45", 1, 12)
        for i in range(12):
            xx = -307 + i * 52
            rect(xx, -180, 46, 78, vert(-176, -100, "74aaaa", "285771", "162d43"), 1, 5)
            with clip(sk.Path.Rect(sk.Rect.MakeXYWH(xx, -180, 46, 78))):
                line(xx + 4, -173, xx + 44, -173, "c6ccaa", 1.3)
                for j in (13, 34):
                    line(xx + j, -172, xx + j, -165, "e4bb6e", 1.3)
                    curve(
                        [
                            (xx + j, -166),
                            (xx + j - 4, -161),
                            (xx + j + 3, -161),
                            (xx + j, -166),
                        ],
                        "fdc372",
                        1.13,
                    )
                if i not in (2, 6, 10):
                    rect(xx + 5, -133, 17, 33, "243b50", 1, 5)
                    passenger(xx + 24, -119 + 6 * cos(11 * i), i)
                # Discrete panes occlude the same tree line reflected in the moving glass.
                if s > 2:
                    for j in range(8):
                        a = -335 + j * 115 - 172 * (t - 2.98)
                        if abs(a - xx) > 118:
                            continue
                        curve(
                            [(a, -103), (a - 3, -136, a + 3, -142, a + 25, -188)],
                            "573735",
                            3.25,
                            0.35,
                        )
                        for k in range(4):
                            oval(
                                a + 16 - 18 * k,
                                -164 + 13 * cos(5 * k + j),
                                19,
                                22,
                                "ffbc41" if (j + k) % 2 else "ed8f38",
                                0.22,
                            )
                            for m in range(3):
                                dot(
                                    a + 21 - 17 * k + 10 * sin(m * 33),
                                    -169 + 12 * cos(m * 31 + j + k),
                                    2.1 + m,
                                    "fff0b2",
                                    0.46,
                                )
                poly(
                    [(xx, -120), (xx + 33, -179), (xx + 43, -179), (xx, -109)],
                    "fff3c4",
                    0.17,
                )
                rect(xx, -119, 46, 17, vert(-118, -100, ("132938", 0), "163348"), 0.78)
        for x1 in [-190, 210]:
            rect(x1 - 33, -179, 67, 139, "102a3e", 1, 4)
            for j in (-1, 1):
                b = x1 + 16 * j
                rect(
                    b - 13,
                    -173,
                    26,
                    116,
                    vert(-173, -51, "537f89", "20556a", "0e3145"),
                    1,
                    3,
                )
                line(b - 4 * j, -126, b - 4 * j, -77, "ddb161", 1.4)
                line(b + 5 * j, -168, b + 5 * j, -65, "97c4c9", 0.8, 0.5)
            line(x1, -172, x1, -45, "d3c583", 1.65)
        for j in range(2):
            line(-147, -75 + 8 * j, 172, -75 + 8 * j, "9acca4", 2.7)
        for j in [-243, 116]:
            dot(j, -37, 42, "282138")
            dot(j, -37, 27, "a5ab99")
            dot(j, -37, 15, "625457")
            with move(j, -37, rot=degrees(533 * t / (42 * s))):
                for k in range(7):
                    with move(rot=k * 360 / 7):
                        dot(0, -21, 3.1, "5b5551")
        rect(294, -71, 26, 12, "ffe8a8")
        glow(318, -66, 44, "feface", 0.49)


def city(t):
    dx = 116 + 62 * t
    blit(downtown(), -dx, 0)
    motes(t)
    for i in range(30):
        x = 24 + i * 80 - dx + t * (-1) ** i * 86
        y = 681 + 24 * sin(7 * i)
        extra(13 + i, x, y, 0.69 + 0.15 * cos(i * 0.82), t, (-1) ** i, speed=86)
    for x, k in [(1544, 1)]:
        with move(x - 0.53 * dx, 750, 0.72):
            rect(-7, -430, 14, 430, "364359")
            rect(-9, -431, 26, 20, "fff4c1")
            rect(-126, -411, 252, 81, "fbfad9", 1, 8)
            rect(-120, -405, 240, 56, "1b688a", 1, 6)
            text("中山东路" if k else "中山路", 0, -364, 37, "fff7d4", True)
            rect(-28, -320, 56, 121, "263243", 1, 9)
            for j, c in enumerate(["be3f32", "fbbf52", "29d285"]):
                dot(0, -292 + j * 37, 14, c, 1 if j == 2 else 0.2)
    citybus(-486 + 533 * t, 827, 1.06, t)
    if t > 2.51:
        with move(3045 - 1784 * (t - 2.45), 1226, -1, 1):
            citybus(0, 0, 3.61, t)
    tag("新街口", t, 3.53)
    if t > 3.41:
        rect(0, 0, 1600, 900, "fadb9a", e(t, 3.48, 4.03) * 0.9)


from plane import tree, verge


def trunkz(t, n):
    # Projection in terms of distance from the eye, constant forward motion.
    return 1.0 / (0.275 + 0.283 * n - 0.432 * t)


def tunnel(t):
    sway = 14 * sin(t * 0.85)
    rect(0, 0, 1600, 900, vert(0, 612, "db934e", "ffcb56", "fff5b1", "fff7ca"))
    with move(800 + sway, 491):
        for j in range(18):
            leafball(
                810 * cos(j * 0.35),
                -292 + 263 * sin(j * 0.35),
                145,
                j + 47,
                GOLD if j % 2 else WARM,
            )
        for r in (-1, 1):
            with move(0, 0, r, 1):
                poly(
                    [(914, -561), (10, -7), (19, 6), (903, 299)],
                    vert(-299, 285, "f4b54a", "ffe4a2", "b4723d", "703d35"),
                )
                for n in range(29, 0, -1):
                    q = 0.36 + 0.283 * n - 0.432 * t + 0.04 * r
                    if q < 0.735:
                        continue
                    with move(0, 0, 1 / q):
                        blit(verge((n + r) % 6), 624, -296, 404, 469, 0.79)
        poly(
            [(-1495, 518), (-13, 0), (13, 0), (1495, 518)],
            vert(0, 415, "f8c083", "9b7060", "53434c"),
        )
        for j in [-1, 1]:
            with move(0, 0, j, 1):
                poly([(0, 3), (1807, 447), (1428, 500)], "a56648")
                poly([(0, 3), (1140, 404), (1286, 461)], "f2bf76")
                poly([(0, 2), (429, 483), (434, 483)], "edce90", 0.73)
                poly([(0, 1), (223, 462), (234, 462)], "fede8b")
                poly([(0, 0), (827, 308), (805, 313)], "edd08a")
        for n in range(35, -2, -1):
            q = 0.275 + 0.283 * n - 0.432 * t
            if q <= 0.38:
                continue
            z = trunkz(t, n)
            with move(0, 0, z):
                for j in [-1, 1]:
                    with move(0, 0, j, 1):
                        x = 556 + 15 * cos(3.73 * n + j * 0.69)
                        y = 179
                        # Ground shadows and small groups of sun flecks recede
                        # with their own tree, never sliding over its trunk.
                        poly(
                            [
                                (x + 46, y - 5),
                                (x - 17, y + 7),
                                (-x * 0.54, y + 31),
                                (-x * 0.45, y + 19),
                            ],
                            "422a32",
                            0.19,
                        )
                        oval(x, y + 1, 99, 7, "43212a", 0.41)
                        for i in range(6):
                            k = i * 17 + n * 4.23 + j * 1.91
                            px = x - 94 - 672 * (0.5 + 0.5 * cos(k))
                            py = 174 + 17 * sin(3 * k)
                            for m in range(3):
                                oval(
                                    px + 28 * cos(i + k * m),
                                    py + 6 * sin(k + m * 4),
                                    7 + 18 * cos(2 * k + m) ** 2,
                                    1.5 + 2 * sin(m * k) ** 2,
                                    "ffec9a",
                                    0.28 + 0.23 * cos(k * 3) ** 2,
                                )
                        if n % 3 == 0:
                            for jx in range(14):
                                v = ((27 * jx + n) % 70) / 70
                                oval(
                                    399 - 351 * v,
                                    y + 19 * sin(32 * jx),
                                    6,
                                    1.8,
                                    "ffc138",
                                )
                        if z < 2.51:
                            s = (n * 5 + (j + 1) * 2) % 9
                            with move(
                                x,
                                y,
                                -1.25 - 0.11 * sin(n * 6.9 + j),
                                0.99 + 0.076 * cos(3 * n + j * 3.9),
                            ):
                                blit(tree(s), -224, -852, alpha=1 - e(z, 1.99, 2.51))
        glow(-7, -13, 329, "ffebb1", 0.71)
        glow(1, 0, 125, "fff4c0", 0.83)
        glow(145, -165, 311, "fff2a5", 0.54)
        for x in (70, 215, 283):
            with move(x - 39 * sin(t * 0.88 + x * 0.02), -735):
                poly(
                    [(128, 0), (189, 0), (-247, 1102), (-415, 1084)],
                    vert(166, 1075, ("fff8ca", 0), "fff9c1", ("fffac3", 0)),
                    0.17 + 0.05 * sin(t * 1.63 + x),
                )
    motes(t, 0, 43)
    drift(t, 25, 0.24)
    tag("梧桐大道", t, 5.65, "钟山  陵园路")
    if t < 0.67:
        rect(0, 0, 1600, 900, "fadb9a", 0.90 * (1 - e(t, 0, 0.61)))
    leafbridge(t)
