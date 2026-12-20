"""Late light and falling ginkgo fans on the walk from Aoyama."""

from blossom import *
from asakusa import crowd


def fanleaf(x, y, k, turn=0, flip=1, colour="ffca23"):
    if abs(flip) < 0.056:
        flip = 0.056 if flip >= 0 else -0.056
    with move(x, y, k, k * flip, rot=turn):
        curve([(1, -4), (4, 21, 13, 33)], "ac5621", 2.45)
        curve([(0, -4), (3, 21, 12, 33)], "fbc344", 1.34)
        p = [
            (0, 2),
            (-6, -19, -23, -18, -37, -32),
            (-38, -39, -31, -38, -28, -45),
            (-23, -44, -20, -52, -15, -53),
            (-9, -58, -7, -51, -3, -52),
            (0, -40),
            (4, -53),
            (10, -57, 16, -53, 20, -52),
            (24, -50, 26, -44, 28, -43),
            (33, -45, 36, -37, 37, -33),
            (19, -25, 7, -12, 0, 2),
        ]
        col = mix("e8911e", colour, clamp(0.61 + flip * 0.44))
        poly(p, vert(-55, 0, "fff894", col, "db7f16"))
        if k > 0.32:
            with clip(path(p)):
                for i in (-3, -2, -1, 1, 2, 3):
                    for z in (-1, 0, 1):
                        u = i + z * 0.29
                        curve(
                            [(0, 0), (u * 1.9, -21, u * 12, -42 - 13 * cos(u * 0.47))],
                            "fffac5" if z != 1 else "c67b2d",
                            0.64,
                            0.69 if z != 1 else 0.4,
                        )
                poly([(0, 4), (30, -52), (68, -40), (41, 0)], "e09315", 0.22)
                curve([(-40, -36), (-20, -60, 18, -58, 42, -33)], "fff7c8", 2.2, 0.91)
                curve([(1, -5), (1, -30, 0, -49)], "fffdaf", 1.9, 0.78)


def fall(t, n=42, k=1):
    r = random.Random(245)
    for j in range(n):
        sc = k * r.uniform(0.09, 0.52)
        p = t * (1.32 + r.random()) + j * 1.72
        x = (
            r.uniform(0, 2020) - t * 49 * sc - 68 * sin(p) + 13 * cos(p * 1.43)
        ) % 1900 - 124
        y = (
            r.uniform(0, 1150) + t * (80 + 92 * sc) - 11 * cos(p) - 12 * sin(2 * p)
        ) % 1130 - 99
        fanleaf(
            x,
            y,
            sc,
            74 * sin(p - 0.26) + 27 * cos(2 * p) + 12 * j,
            0.49 + 0.49 * cos(p * 1.29),
            ["f7a11a", "ffda24", "fff38b"][j % 3],
        )


@lru_cache(6)
def plume(seed):
    def drawleaf():
        r = random.Random(seed + 88)
        for j in range(240):
            x = r.gauss(89, 30)
            y = r.gauss(66, 21)
            if 6 < x < 169 and 6 < y < 130:
                col = r.choice(
                    [
                        "f69915",
                        "ffde27",
                        "ffda10",
                        "e38715",
                        "ffce0e",
                        "ffef46",
                        "fff39c",
                        "fff09b",
                    ]
                )
                with move(x, y, rot=r.uniform(-70, 70)):
                    oval(0, 0, r.uniform(3, 9), r.uniform(4, 11), col, 0.84)

    return plate(180, 137, drawleaf)


@lru_cache(5)
def gingko(seed):
    def tree0():
        g = random.Random(113 + seed * 91)
        with move(282, 850):
            p = [
                (-4, -825),
                (-79, -598, -74, -535, -133, -453),
                (-169, -355, -210, -353, -171, -261),
                (-101, -204, -19, -201, 68, -219),
                (182, -225, 219, -294, 165, -408),
                (99, -498, 91, -670, -4, -825),
            ]
            poly(p, lin(-174, -306, 137, -453, "cd6821", "ef9525", "ffc722", "fff68a"))
            poly(
                [
                    (-41, 3),
                    (-18, -62, -19, -102, -15, -253),
                    (-10, -626),
                    (1, -676),
                    (20, -251),
                    (15, -47, 25, -15, 39, 3),
                ],
                lin(-21, -7, 30, -3, "342638", "6b4331", "a5632c", "fcb83a"),
            )
            for s in [-1, 1]:
                with move(0, 0, s, 1):
                    for j in range(12):
                        h = -152 - j * 38
                        w = 145 - j * 9
                        v = g.randint(50, 143)
                        curve(
                            [
                                (4, h),
                                (
                                    69 - j * 4,
                                    h - 67,
                                    w,
                                    h - v - 43,
                                    w * 0.78,
                                    h - v - 94,
                                ),
                            ],
                            "633424",
                            11 - j * 0.65,
                        )
                        curve(
                            [(30, h - 47), (72, h - v * 0.82, w + 13, h - v)],
                            "976031",
                            4,
                        )
                    for j in range(46):
                        u = g.random() ** 0.76
                        x = (142 * u + 21) * g.uniform(0.04, 1.26)
                        y = -784 + u * 549
                        k = 0.4 + 0.64 * u
                        blit(plume(j % 6), x - 91 * k, y - 54 * k, 180 * k, 135 * k)
            for i in range(29):
                x = g.uniform(-141, 126)
                y = g.uniform(-432, -292)
                fanleaf(x, y, 0.31, g.randint(-70, 80))
            for j in range(8):
                curve(
                    [(-15 + j * 4, 1), (-10 + j * 4, -78, -10 + j * 2, -128 - j * 6)],
                    "d08337",
                    1.7,
                    0.4,
                )
            glow(90, -455, 259, "fffd77", 0.43, 1.61)

    return plate(564, 865, tree0)


def gallery():
    # Meiji Memorial Picture Gallery, terminating the axis.
    with move(801, 557, 0.59):
        rect(-281, -116, 562, 119, "e5b481")
        rect(-282, -120, 564, 8, "935130")
        for j in range(19):
            x = j * 30 - 270
            rect(x - 9, -90, 18, 68, "754139")
            rect(x - 9, -85, 18, 9, "f2ca98")
            rect(x - 7, -61, 14, 34, "4c3d46")
        rect(-81, -140, 162, 132, "976044")
        rect(-51, -167, 102, 34, "dca776")
        poly(
            [(-62, -163), (-47, -225, 47, -225, 62, -163)],
            vert(-215, -164, "8e9484", "394957"),
        )
        for j in [-37, -12, 12, 37]:
            curve([(j, -164), (0.8 * j, -211, 0, -209)], "d8c699", 2)
        rect(-96, -148, 192, 9, "fff3c2")
        for j in range(6):
            x = j * 28 - 70
            rect(x - 6, -130, 12, 105, "ffeac4")
        for j in range(4):
            rect(
                -95 - 6 * j,
                -24 + 6 * j,
                190 + 12 * j,
                6,
                "97553f" if j % 2 else "fff4bf",
            )


@lru_cache(1)
def avenue():
    def scene():
        g = random.Random(21)
        rect(0, 0, 1600, 900, vert(0, 556, "3077a3", "82cad3", "fdf9ce"))
        clouds(0.42)
        for i in range(12):
            dot(204 * i, 512, 66, "799041")
        gallery()
        rect(0, 550, 1600, 350, vert(551, 900, "ffdb84", "f3b158", "cc7d40"))
        poly(
            [(723, 550), (877, 550), (1535, 900), (64, 900)],
            vert(553, 880, "bd966c", "80645f", "a07f6a"),
        )
        for side in [-1, 1]:
            line(800 + 82 * side, 559, 800 + 725 * side, 900, "fff8bd", 4)
            for j in range(8):
                d = j**2 * 5.3
                line(
                    800 + (0.16 * d + 14) * side,
                    563 + d,
                    800 + (0.2 * d + 16) * side,
                    567 + d * 1.16,
                    "fff6cb",
                    1.6 + j * 0.59,
                    0.94,
                )
            with move(800, 0, side, 1):
                for j in range(13, -1, -1):
                    k = 0.102 + 1.24 / (1 + 0.47 * j)
                    x = 34 + 473 * k
                    y = 532 + 218 * k
                    oval(x, y, 282 * k, 22 * k, "582c1b", 0.36)
                    poly(
                        [
                            (x - 28 * k, y),
                            (x + 24 * k, y),
                            (x - 243 * k, y + 100 * k),
                            (x - 439 * k, y + 119 * k),
                        ],
                        "55384b",
                        0.2,
                    )
                    for a in (1, 0):
                        x1 = x + a * 158 * k
                        y1 = y - a * 47 * k
                        blit(
                            gingko((j + a + (1 if side > 0 else 2)) % 5),
                            x1 - 282 * k,
                            y1 - 850 * k,
                            564 * k,
                            865 * k,
                        )
                    if j % 3 == 1:
                        line(x - 62 * k, y, x - 62 * k, y - 234 * k, "543e39", 7 * k)
                        curve(
                            [
                                (x - 62 * k, y - 172 * k),
                                (x - 78 * k, y - 264 * k, x - 134 * k, y - 227 * k),
                            ],
                            "473836",
                            5 * k,
                        )
                        oval(x - 132 * k, y - 221 * k, 21 * k, 10 * k, "412930")
                        oval(x - 132 * k, y - 219 * k, 16 * k, 6 * k, "ffeeb4")
        for i in range(1550):
            a = g.random()
            x = g.uniform(0, 1600)
            if abs(x - 800) < (101 + 526 * a) * g.uniform(0.5, 1.11):
                continue
            oval(
                x,
                569 + 338 * a,
                1 + a * 9,
                0.57 + 2.8 * a,
                g.choice(["ffeb98", "ffd633", "f6b620", "cf7324", "904522"]),
            )
        glow(703, 493, 489, "ffdd6a", 0.37)
        glow(1138, 237, 320, "fff29c", 0.79)
        glow(1150, 245, 114, "fffce2", 0.9)

    return plate(1600, 900, scene)


def gold(t, close=False):
    u = t - 34.25
    with camera(1.39 if close else 1 + 0.152 * e(u, 0, 6), 798, 528):
        blit(avenue(), 0, 0)
        for side in [-1, 1]:
            with move(800 + side * 278, 357, 0.35 * side, 0.35):
                crowd(t, 10)
        for j in range(5):
            x = 1155 + j * 53
            poly(
                [(x, 108), (x + 32, 118), (x - 440, 895), (x - 598, 900)],
                vert(122, 877, ("fff693", 0.16), ("fff8a2", 0)),
                0.66 + 0.24 * sin(t + j),
            )
    fall(t, 42, 0.63 if close else 1)
    if not close:
        for j in range(22):
            p = (t * 0.34 + j * 0.25157) % 1.0
            x = 240 + 1223 * abs(sin(j * 17.74)) - 28 * sin(TAU * p)
            g = sin(pi * p) ** 2
            y = 708 + 184 * abs(cos(42 * j))
            oval(x + 5, y + 4, 12.4, 3.2, "784220", 0.28)
            fanleaf(
                x,
                y - 12 * g * abs(sin(p * 8)),
                0.22 + g * 0.12,
                30 * j + 48 * g,
                0.29 + 0.23 * g,
                "f0b82e",
            )
        motes(t, 1, 100)
        name(t, 34.94, "神宫外苑  银杏大道", "秋", 3.6)
        for j in range(4):
            v = u * 0.25 - j * 0.23
            fanleaf(
                1636 - 229 * j - v * 684 + 112 * sin(5 * v),
                -60 + 1276 * v,
                1.02 + 0.41 * sin(j),
                32 + 204 * sin(v * 7),
                0.28 + 0.64 * cos(9 * v),
            )
