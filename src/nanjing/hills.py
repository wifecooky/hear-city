"""Stone guardians and the blue tiles of Zhongshan."""

from autumn import *
from plane import FALL, foliage, limb


def elephant(x, y, s, rest=False):
    with move(x, y, s):
        rect(-343, -31, 681, 39, "534748", 1, 9)
        rect(-337, -58, 665, 41, "91796a", 1, 10)
        rect(-329, -52, 661, 9, "cdb08a", 1, 4)
        line(-295, -33, 313, -33, "685149", 4)
        with move(0, -59, 1, 0.69 if rest else 1):
            for a in [-156, 154]:
                rect(a - 39, -207, 106, 204, "574f50", 1, 22)
            out = [
                (-281, -34),
                (-261, -123, -312, -200, -261, -320),
                (-297, -426, -204, -477, -145, -456),
                (-58, -448, -51, -475, 81, -466),
                (187, -470, 263, -410, 263, -305),
                (266, -266, 245, -226, 255, -177),
                (253, -83, 279, -35, 246, -4),
                (134, -4),
                (113, -51, 153, -116, 91, -158),
                (54, -141, -49, -127, -92, -148),
                (-106, -42, -77, 2, -121, -3),
                (-204, -2),
                (-239, -45, -197, -112, -213, -172),
                (-217, -102, -224, -67, -241, -24),
                (-246, 4, -281, 4, -281, -34),
            ]
            poly(out, lin(-131, -468, 124, 9, "eee0bd", "b9a38b", "98837b", "766962"))
            with clip(path(out)):
                for j in range(4):
                    curve(
                        [
                            (155, -358 + j * 32),
                            (236, -259 + j * 24, 158, -180 + j * 27, 200, -92 + j * 23),
                        ],
                        "3c363c",
                        4,
                        0.22,
                    )
                for a in [179, -163]:
                    for k in range(4):
                        oval(a - 28 + k * 23, -6, 12, 15, "504349", 0.6)
                        oval(a - 26 + k * 23, -5, 9, 14, "a89177")
                g = random.Random(218)
                for k in range(950):
                    xx = g.uniform(-296, 287)
                    yy = g.uniform(-468, -4)
                    dot(
                        xx,
                        yy,
                        g.uniform(0.7, 3.1),
                        "362937" if k % 3 else "fff3c4",
                        0.15,
                    )
                for j in range(19):
                    oval(
                        g.uniform(-132, 244),
                        g.uniform(-448, -122),
                        g.uniform(15, 49),
                        g.uniform(8, 29),
                        "fae5a0",
                        0.13,
                    )
            curve([(247, -361), (291, -287, 257, -197, 294, -129)], "695650", 19)
            curve([(252, -360), (303, -268, 267, -196, 297, -126)], "af9775", 9)
            # Large carved ear and continuous stone trunk.
            poly(
                [
                    (-164, -387),
                    (-121, -468, 4, -415, -3, -356),
                    (-13, -276, -75, -212, -118, -226),
                    (-134, -279, -172, -301, -164, -387),
                ],
                lin(-99, -400, -75, -226, "b59c80", "665d5c"),
            )
            poly(
                [
                    (-159, -383),
                    (-95, -448, -14, -407, -13, -373),
                    (-56, -286, -98, -242, -122, -247),
                    (-122, -303, -167, -302, -159, -383),
                ],
                vert(-404, -221, "e6ceaa", "9f8875"),
            )
            curve(
                [
                    (-137, -370),
                    (-120, -394, -58, -402, -48, -359),
                    (-70, -331, -114, -319, -116, -275),
                ],
                "786358",
                8,
                0.71,
            )
            curve(
                [
                    (-266, -313),
                    (-236, -264, -197, -276, -187, -237),
                    (-184, -158, -220, -83, -211, -16),
                ],
                "79685d",
                9,
            )
            for j in range(8):
                yy = -61 - 23 * j
                curve([(-275, yy), (-251, yy + 13, -227, yy)], "624f4e", 4, 0.58)
            curve([(-271, -375), (-237, -397, -196, -375, -202, -344)], "8d7869", 12)
            curve(
                [(-247, -356), (-230, -372, -210, -355), (-227, -337, -247, -356)],
                "423740",
                7,
            )
            dot(-229, -353, 6.5, "352c36")
            poly(
                [
                    (-170, -265),
                    (-238, -219, -308, -223, -343, -253),
                    (-325, -219, -298, -185, -236, -188),
                    (-192, -193, -166, -219, -170, -265),
                ],
                vert(-249, -187, "dbc7aa", "936f55"),
            )
            curve(
                [
                    (-282, -416),
                    (-199, -513, -133, -421, -19, -462),
                    (87, -479, 187, -462, 225, -405),
                ],
                "ffedbf",
                5,
                0.83,
            )
            if rest:
                rect(-244, -118, 486, 120, vert(-115, -7, "bba083", "6d5851"), 1, 45)
                curve([(-97, -48), (-15, -114, 101, -133, 180, -53)], "8b7161", 8)
                oval(-146, -37, 73, 41, "977d70")


@lru_cache(1)
def grove():
    def gen():
        rect(0, 0, 2370, 900, vert(0, 704, "ce7149", "fad790", "eec274", "a5532c"))
        g = random.Random(216)
        stems = random.Random(856)
        for i in range(61):
            x = 41 * i + g.randint(-18, 19)
            y = g.randint(36, 347)
            radius = g.randint(7, 28) * 0.55
            size = g.randint(95, 186)
            colour = stems.choice(("8e6749", "a77954", "855046", "84685a"))
            dx = stems.uniform(-33, 30)
            trunk = [(x - 26, 654), (x + dx, 490), (x - 8, 441), (x, y)]
            fork = tuple(
                sum(p[k] * w for p, w in zip(trunk, (0.125, 0.375, 0.375, 0.125)))
                for k in (0, 1)
            )
            for j in [-1, 1]:
                limb(
                    [
                        fork,
                        (fork[0] + 8 * j, fork[1] - 72),
                        (x + 45 * j, y + 116),
                        (x + 87 * j, y),
                    ],
                    radius * 0.47,
                    2,
                    colour,
                )
            limb(trunk, radius, radius * 0.45, colour)
            foliage(stems, x, y, size, stems.choice(FALL))
        rect(
            0,
            0,
            2370,
            616,
            vert(82, 585, ("fbb45e", 0.08), ("ffe4a4", 0.43), ("ffda90", 0.12)),
        )
        for j in range(8):
            xx = 319 * j
            with move(xx, 0, 1 if j % 2 else -1, 1):
                blit(tree(j), -221, -245, 720, 865)
        rect(0, 613, 2390, 311, vert(604, 912, "edbd73", "e1aa5b", "935445"))
        for j in range(3):
            y = 674 + j * 78
            line(0, y, 2400, y, "853c38", 3, 0.37)
            for k in range(10):
                x = 304 * k - 117 * (j % 2)
                line(x, y, x + 5, y + 74, "784639", 3, 0.53)
        for j in range(580):
            x = g.uniform(2, 2359)
            y = g.uniform(578, 893)
            oval(
                x,
                y,
                g.uniform(2, 19),
                g.uniform(0.5, 6),
                "fff29b" if j % 2 else "b83019",
                g.uniform(0.38, 0.84),
            )
        for i in range(8):
            x = i * 365 - 150
            poly(
                [(x, 602), (x + 115, 602), (x - 239, 938), (x - 416, 938)],
                "4f2a38",
                0.21,
            )
        elephant(297, 684, 0.87, True)
        elephant(1739, 680, 1.04)
        for j in range(17):
            x = 95 + j * 164
            foliage(
                stems, x, 5 + 43 * cos(j * 4), 147 + 32 * sin(7 * j), stems.choice(FALL)
            )
            foliage(stems, x + 70, 54 + 42 * sin(j * 4), 55, stems.choice(FALL), True)
        glow(919, 299, 390, "ffde76", 0.58)

    return plate(2370, 900, gen)


def stroll(t):
    k = clamp(t - 3.39, 0, 1.18)
    return 7 * 0.589 * 224 * (min(t, 3.39) + k - 0.5 * k * k / 1.18) / 3.98


def avenue_end(t):
    pan = 48 + 682 * e(t, -1.8, 6.1)
    d = stroll(t)
    blit(grove(), -pan, 0)
    for i in range(4):
        x = 995 + 63 * i - pan + 27 * t
        extra(i, x, 647, 0.49, t, speed=27)
    x = 362 + d - pan + 45 * e(t, 4.57, 5.13)
    oval(x - 24, 807, 99 - 22 * e(t, 4.57, 5.13), 11, "411c2c", 0.39)
    walker(
        1,
        x - 45 * e(t, 4.57, 5.13),
        804,
        0.589,
        d / (2 * STEP["stone"] * 0.589),
        t,
        False,
        -7 - 24 * e(t, 3.21, 4.78),
        settle=e(t, 4.57, 5.13),
    )
    drift(t, 38, 0.36)
    leaf(1255 + 63 * cos(t * 3), -178 + 187 * t, 0.38, 51 - 198 * t, 0)
    for i in range(16):
        a = i * 103 - pan
        leaf(a % 1670, 838 + 43 * cos(i * 6.36), 0.18 + sin(i) * 0.09, 77 * i, i)
    glow(209, 133, 280, "ffbd65", 0.29)
    tag("明孝陵", t, 5.24, "石象路")
    leafbridge(6 + t)


def memorial(x, y, s):
    with move(x, y, s):
        for j in range(3):
            rect(-282 + j * 13, -18 - j * 12, 564 - 26 * j, 19, "fff4d6")
            rect(-282 + j * 13, -10 - j * 12, 565 - 26 * j, 5, "908277")
        rect(
            -246, -211, 492, 174, lin(-211, -10, 240, -10, "e1cab3", "fff2cd", "dfcbb1")
        )
        for j in (-1, 0, 1):
            xx = j * 141
            rect(xx - 51, -151, 102, 104, "544043", 1, 50)
            rect(xx - 51, -103, 102, 66, "494353")
            rect(xx - 43, -145, 86, 103, "202337", 1, 43)
            rect(xx - 43, -104, 86, 63, "232137")
            # Stepped archivolt and bronze lattice in the shadow of the stone portal.
            for h, col in [(53, "ae845d"), (49, "fff2cd"), (46, "92755d")]:
                curve(
                    [
                        (xx - h * cos(i * pi / 26), -101 - h * sin(i * pi / 26))
                        for i in range(27)
                    ],
                    col,
                    2.1,
                )
            for k in range(11):
                a = k * pi / 10
                line(
                    xx - 52 * cos(a),
                    -101 - 52 * sin(a),
                    xx - 46 * cos(a),
                    -101 - 46 * sin(a),
                    "866652",
                    1.5,
                )
            for k in range(7):
                line(
                    xx,
                    -101,
                    xx + 40 * cos(k * pi / 6),
                    -101 - 40 * sin(k * pi / 6),
                    "88633f",
                    2,
                )
            rect(xx - 44, -104, 88, 4, "aa7445")
            for k in range(6):
                rect(xx - 40 + k * 14, -101, 3, 64, "a6713c")
                for j1 in range(5):
                    with move(xx - 33 + k * 14, -43 - j1 * 12):
                        curve(
                            [(-6, 0), (0, -6), (6, 0), (0, 6), (-6, 0)], "8a5d32", 1.56
                        )
                        dot(0, 0, 2.1, "e6963e")
            rect(xx - 39, -184, 78, 25, "ceb594")
            rect(xx - 37, -181, 74, 20, "77624c", 1, 2)
            for i in range(3):
                bloom(xx - 21 + i * 21, -171, 6.3, "efca86", "dc9c4f")
            for z in [-1, 1]:
                rect(xx + z * 62 - 7, -194, 16, 162, "ffedc8")
                rect(xx + z * 62 + 3, -179, 5, 141, "c49a7a")
        for y0, c in [(-211, "fcdeaf"), (-204, "816751"), (-198, "bdab83")]:
            rect(-261, y0, 522, 10, c)
        for j in range(31):
            rect(j * 17 - 261, -225, 9, 23, "53778c")
        # Cobalt hipped roof, pale shoulders.
        contour = [
            (-322, -232),
            (-260, -215, -218, -258, -176, -319),
            (176, -319),
            (226, -258, 263, -215, 322, -232),
            (275, -205),
            (0, -188, -275, -205),
        ]
        poly(contour, vert(-316, -198, "153e82", "247fc2", "123b70"))
        with clip(path(contour)):
            for j in range(-31, 32):
                curve([(j * 6, -317), (j * 7.4, -243, j * 10, -201)], "8dcacb", 2, 0.61)
        for k in range(6):
            yy = -299 + 15 * k
            curve(
                [(-181 - 11 * k, yy), (0, yy + 13, 181 + 11 * k, yy)],
                "103668",
                1.43,
                0.71,
            )
        for j in (-1, 1):
            with move(0, 0, j, 1):
                for i in range(1, 7):
                    curve(
                        [(174, -318), (183 + i * 1.8, -267, 243 + i * 11, -225)],
                        "61ace0",
                        2,
                        0.74,
                    )
                curve([(154, -319), (171, -275, 196, -238, 244, -215)], "86ccdf", 3)
        line(-184, -319, 184, -319, "184472", 10)
        line(-184, -323, 184, -323, "74b9ce", 3)
        curve([(-319, -233), (-201, -190, 202, -190, 319, -233)], "12345e", 8)
        for j in [-1, 1]:
            with move(0, 0, j, 1):
                curve([(149, -321), (190, -319, 188, -314, 209, -346)], "1b4589", 9)
                curve([(182, -317), (222, -252, 262, -203, 322, -250)], "194884", 7)


@lru_cache(1)
def summitbase():
    def gen():
        rect(0, 0, 1600, 900, vert(0, 379, "3877a0", "87c5d0", "f7e7b7"))
        clouds(3, False)
        for j in range(4):
            hill(
                -619 + 498 * j,
                570,
                1779,
                404 - j * 31,
                "64878b" if j % 2 else "557f81",
                j + 128,
            )
        for j in range(36):
            x = 54 * j - 177
            y = 426 + 43 * sin(j * 3)
            leafball(x, y, 108, j + 48, JADE)
        memorial(800, 433, 0.809)
        for side in [-1, 1]:
            with move(800, 0, side, 1):
                poly([(202, 432), (800, 288), (800, 963), (384, 945)], "435749")
                for j in range(12):
                    with move(
                        346 + j * 51,
                        506 + 25 * j,
                        0.79 + j * 0.054 + 0.14 * cos(j * 2.42),
                    ):
                        g = random.Random(77 + j)
                        line(0, 6, 0, -292, "433c38", 11)
                        line(-3, 0, -3, -289, "927350", 2)
                        for k in range(11):
                            row = -54 - 24 * k
                            span = 75 - 5.85 * k
                            for flank in (-1, 1):
                                f = span * g.uniform(0.75, 1.12)
                                with move(0, row + g.uniform(-6, 6), flank, 1):
                                    branch = [
                                        (-9, 16),
                                        (-2, -49),
                                        (0.32 * f, -24, f * 0.63, -11, f + 3, -8),
                                        (0.88 * f, 0),
                                        (0.96 * f, 1),
                                        (0.72 * f, 4),
                                        (0.81 * f, 8),
                                        (0.35 * f, 8),
                                        (0.56 * f, 13),
                                        (2, 12),
                                    ]
                                    poly(
                                        branch,
                                        vert(-32, 12, "305e52", "1e4642", "183338"),
                                    )
                                    for off in range(8):
                                        a = g.uniform(0.04, 0.96)
                                        h = -29 + 22 * a + g.uniform(-7, 3)
                                        poly(
                                            [
                                                (a * f - 11, h + 14),
                                                (a * f - 2, h - 7),
                                                (a * f + 7, h + 4),
                                                (a * f + 15, h + 4),
                                                (a * f + 9, h + 7),
                                                (a * f + 19, h + 12),
                                            ],
                                            ["335a43", "4a6749", "295746", "4e7355"][
                                                off % 4
                                            ],
                                            0.8,
                                        )
                                        if flank < 0:
                                            line(
                                                a * f + 5,
                                                h + 4,
                                                a * f - 1,
                                                h - 6,
                                                "bba455",
                                                1.73,
                                                0.6,
                                            )
                for j in range(20):
                    x = 334 + 42 * j
                    y = 490 + 21 * j + 61 * cos(j * 2.31)
                    leafball(
                        x, y, 69 + 24 * sin(j), j + 22, GOLD if j % 4 == 0 else JADE
                    )
                for j in range(3):
                    dx = 246 + 105 * j
                    y = 448 + 64 * j
                    s = 0.68 + 0.24 * j
                    with move(dx, y, s):
                        rect(-24, -144, 48, 144, lin(-27, 0, 28, 0, "eddcbc", "b79478"))
                        rect(-42, -165, 84, 20, "ffedc7")
                        rect(-27, -185, 54, 27, "c5a478")
                        dot(0, -195, 16, "f7e5bd")
        for side in (1, -1):
            for j in range(8):
                leafball(
                    800 + side * (417 + j * 69),
                    342 - 24 * j + 47 * sin(3 * j + side),
                    65 + 9 * j,
                    j + 34,
                    JADE,
                )
        rect(567, 427, 466, 22, "ead9b3")
        yy = 433.0
        while yy < 906:
            sz = 1 + (yy - 430) * 0.003
            h = sz * 6.4
            w = 205 + (yy - 433) * 0.82
            rect(
                800 - w,
                yy,
                w * 2,
                h + 1,
                vert(yy, yy + h, "ffebbf", "c4aa92", "928172"),
            )
            for k in range(-4, 5):
                line(800 + k * w * 0.2, yy, 800 + k * w * 0.2, yy + h, "aa987f", 1.6)
            yy += h
        for d in (1, -1):
            with move(800, 0, d, 1):
                for j in (0, 61, 173, 401):
                    x = 199 + 0.82 * j
                    yy = 438 + j
                    rect(x - 10, yy - 64, 16 + int(j / 19), 84, "e7c49b")
                poly([(186, 411), (216, 408), (822, 895), (590, 945)], "b79877")
                poly([(188, 411), (211, 398), (823, 888), (762, 947)], "ffeac3")
                poly([(201, 432), (231, 448), (669, 926), (591, 912)], "937867")
                for j in range(13):
                    k = (j / 12) ** 2
                    x = 204 + 577 * k
                    y = 411 + 490 * k
                    s = 0.62 + 1.34 * k
                    with move(x, y, s):
                        rect(-13, -87, 27, 94, lin(-8, 0, 9, 0, "ffeec6", "c19e83"))
                        rect(-17, -92, 35, 9, "fff5c8")
                        dot(0, -99, 9, "e5c39d")
                line(210, 384, 823, 834, "ffe7b4", 14)
        # small visitors taking in the view on the terrace
        for i in range(12):
            if i in (5, 6):
                continue
            x = 608 + i * 33 + 12 * cos(i * 8)
            with move(x, 429, 0.22):
                line(-7, -46, -11, -2, "2b2940", 15)
                line(7, -46, 11, -2, "383443", 15)
                rect(
                    -25,
                    -121,
                    50,
                    85,
                    ["be5122", "575568", "ce8729", "70473e"][i % 4],
                    1,
                    11,
                )
                dot(0, -140, 21, "4b3035")

    return plate(1600, 900, gen)


def peak(t):
    a = e(t, -0.3, 5.4)
    with move(800, 450, 1.21 - 0.18 * a):
        with move(-800, -487 + 41 * a):
            blit(summitbase(), 0, 0)
    drift(t, 22, 0.23)
    for i in range(6):
        glow(
            161 + 16 * i + 22 * cos(t * 0.77),
            129 + 9 * i,
            111 + 21 * i,
            "fff4bc",
            0.06 + 0.03 * sin(0.85 * t + i * 0.11),
        )
    glow(180 + 62 * t, 47, 306, "fff6b6", 0.33)
    tag("中山陵", t, 5)
