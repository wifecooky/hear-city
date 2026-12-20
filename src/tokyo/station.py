"""A walk past Tokyo station's three-storey Marunouchi facade in winter."""

from blossom import *
from asakusa import crowd

stone = "ffdcac"


def pane(x, y, z, arch=True):
    with move(x, y, z):
        if arch:
            dot(0, 0, 13, stone)
            dot(0, 1, 9, "984839")
            dot(0, 2, 7, "fff2a3")
        else:
            rect(-14, -4, 28, 6, stone)
        rect(-11, 1, 22, 38, "71313a")
        rect(-8, 2, 16, 33, vert(0, 34, "fffaad", "ffad38", "bd4b21"))
        line(0, 1, 0, 37, "683441", 2)
        line(-8, 12, 8, 12, "813a39", 2)
        rect(-14, 36, 28, 4, stone)
        glow(0, 25, 28, "ff9e35", 0.54)


def dome(x, y, z):
    with move(x, y, z):
        rect(
            -123,
            -223,
            246,
            230,
            lin(-124, -169, 118, -228, "943931", "cd6141", "873334"),
        )
        for i in [-1, 1]:
            with move(0, 0, i, 1):
                poly([(85, 1), (85, -229), (139, -203), (139, -2)], "98392f")
                for h in (39, 52, 97, 159, 213):
                    line(83, -h, 139, -h + 7, stone, 4)
                for b in [64, 119]:
                    pane(117, -b - 30, 0.9, False)
        # Copper dome and belvedere
        poly(
            [
                (-143, -206),
                (-112, -216, -81, -247, -80, -272),
                (-77, -333, -37, -342, 0, -347),
                (58, -335, 78, -320, 81, -274),
                (86, -243, 98, -222, 144, -205),
            ],
            lin(-106, -246, 95, -289, "212239", "597080", "273148"),
        )
        for i in range(-3, 4):
            curve(
                [(36 * i, -214), (21 * i, -266, 31 * i, -326, 3 * i, -345)],
                "98a8a2",
                2.2,
                0.83,
            )
        rect(-26, -357, 52, 27, "272a3f")
        rect(-29, -339, 58, 6, stone)
        for i in range(4):
            rect(-21 + i * 12, -355, 7, 14, "f6bf67")
        poly([(-39, -356), (-4, -380), (0, -403), (4, -380), (39, -356)], "263044")
        line(0, -378, 0, -415, "341d28", 3)
        dot(0, -418, 4, "ffcf64")
        for i in [-1, 0, 1]:
            with move(72 * i, -237):
                rect(-18, -18, 36, 35, stone, 1, 5)
                poly([(-25, -14), (0, -35), (25, -14)], "412936")
                dot(0, 1, 12, "683739")
                dot(0, 1, 8, "ffc863")
        for i in (-84, -58, -29, 26, 55, 82):
            rect(i, -212, 6, 160, stone)
        for h in (-218, -207, -153, -103, -54, -4):
            rect(-95, h, 190, 6, stone)
        for j in (-1, 0, 1):
            pane(45 * j, -189, 1.04, True)
            pane(45 * j, -134, 0.92, False)
            dot(48 * j, -65, 21, "ffdda4")
            dot(48 * j, -65, 17, "673033")
            rect(48 * j - 17, -65, 34, 64, vert(-65, 0, "ffc45a", "fff1a4", "682d2d"))
            for m in (-1, 0, 1):
                rect(48 * j + 11 * m - 2, -65, 3, 64, "5a2b30")
        rect(-106, -43, 212, 9, "413347")
        rect(-108, -35, 216, 4, "ffce6c")
        glow(0, -32, 186, "ffab53", 0.45, 0.56)


def terminal():
    rect(-65, 485, 1730, 216, vert(473, 688, "8e3b32", "cc6845", "67262d"))
    rect(-60, 452, 1720, 40, vert(452, 493, "28324a", "465065"))
    for n in range(46):
        x = n * 36
        if n % 2 == 0:
            rect(x - 11, 454, 21, 27, "c77458")
            poly([(x - 14, 458), (x, 442), (x + 14, 458)], "273646")
            rect(x - 6, 462, 11, 16, "ffc266")
        rect(x - 15, 493, 4, 195, "ffbd86", 0.74)
        for j in range(3):
            pane(x + 5, 516 + j * 62, 1.12, j != 1)
    for h in (486, 497, 566, 622, 683):
        rect(-89, h, 1778, 7, stone)
    for k in range(18):
        x = k * 98
        rect(x - 3, 626, 8, 69, "ffedae")
        glow(x, 654, 62, "ffae54", 0.69)
    for x in [188, 1412]:
        dome(x, 693, 1.11)
    for x in [473, 1127]:
        dome(x, 693, 0.72)
    with move(800, 691):
        rect(-159, -231, 318, 230, "ac4534")
        poly(
            [(-189, -220), (-75, -280), (60, -281), (189, -220)],
            vert(-288, -218, "5c6a75", "13213a"),
        )
        for i in range(-5, 6):
            line(29 * i, -225, 12 * i, -278, "b8b6ae", 2, 0.52)
        rect(-175, -226, 350, 8, "ffe1ad")
        for x in (-125, -89, 89, 125):
            pane(x, -190, 1.13)
            pane(x, -127, 1.04)
        for s in (-1, 1):
            with move(87 * s, 0):
                for j in range(3):
                    rect(20 * s * j, -220, 6, 210, "f9b580")
        for i in [0, 1, 2]:
            rect(-155, -149 + i * 58, 310, 6, "ffcd90")
        poly([(-77, -60), (-77, -234), (0, -266), (77, -234), (77, -60)], "c66647")
        curve([(-87, -228), (0, -268), (87, -228)], stone, 8)
        dot(0, -213, 18, stone)
        dot(0, -213, 12, "673243")
        for i in [-1, 0, 1]:
            pane(i * 31, -171, 1.23)
        rect(-83, -123, 166, 39, "5c2c2b")
        text("東京駅", 0, -94, 27, "ffe4a0", True)
        line(0, -263, 0, -294, "403142", 3)
        rect(-164, -70, 328, 68, vert(-70, 0, "753335", "ffad46", "fff2bb"))
        for j in range(-5, 6):
            rect(j * 31 - 4, -76, 8, 74, "5c3234")
        poly([(-202, -56), (-155, -87), (155, -87), (202, -56)], "3c3440")
        rect(-202, -56, 404, 6, "ffe09e")
        glow(0, -42, 255, "ffb352", 0.51, 0.39)


@lru_cache(1)
def plaza():
    def bg():
        r = random.Random(68)
        rect(0, 0, 1600, 900, vert(0, 593, "213d70", "a25a7c", "ffba7e", "ffe2a2"))
        for j in range(33):
            x = j * 61 - 106
            y = r.uniform(76, 320)
            rect(x, y, 67, 539, vert(y, 377, "606080", "a78084"))
            for k in range(7):
                rect(x + 14, y + 12 + k * 34, 30, 16, "ffdfa5", r.uniform(0.21, 0.61))
        glow(800, 198, 518, "ffd683", 0.36)
        for x, w, h in [
            (-33, 201, 65),
            (210, 146, 116),
            (333, 82, 229),
            (530, 176, 183),
            (938, 126, 211),
            (1177, 150, 96),
            (1381, 259, 7),
        ]:
            rect(x + 11, h - 15, w - 14, 28, "364159")
            rect(x, h, w, 570, lin(x, h, x + w, h, "263653", "4b5877", "292f47"))
            for i in range(23):
                rect(x + 2, h + 4 + 17 * i, w - 6, 12, "2a3449")
                for n in range(int(w // 15)):
                    if r.uniform(0, 1) < 0.62:
                        rect(
                            x + 4 + 15 * n,
                            h + 7 + 17 * i,
                            12,
                            7,
                            r.choice(["ffefc0", "d6dfe0", "ffaa60"]),
                            0.84,
                        )
        rect(0, 676, 1600, 231, vert(676, 901, "e3926c", "836378", "392f4b"))
        for i in range(410):
            x = r.uniform(0, 1610)
            rect(
                x,
                689,
                r.uniform(1, 15),
                218,
                vert(690, 932, ("ffb275", 0.24), ("d39085", 0)),
            )
        for i in range(-19, 20):
            line(800 + 64 * i, 681, 800 + i * 249, 900, "332744", 2, 0.6)
        for i in range(6):
            line(0, 693 + i * i * 10, 1600, 693 + i * i * 10, "614253", 3, 0.78)
        terminal()
        for side in [-1, 1]:
            with move(800, 0, side, 1):
                rect(530, 3, 6, 10, "ffcf77")
                for n in range(5):
                    x = 248 + n * 137
                    rect(x - 4, 565, 9, 162, "262137")
                    rect(x - 28, 711, 55, 13, "372338")
                    for j in [-1, 1]:
                        line(x, 582, x + 23 * j, 550, "2e2840", 7)
                        dot(x + 23 * j, 548, 12, "ffebaa")
                        glow(x + 23 * j, 548, 61, "ffa244", 0.74)
                curve([(809, 772), (783, 480, 757, 460, 803, 337)], "161936", 31)
                for i in range(45):
                    u = i / 45
                    a = 802 - 131 * sin(i * 4.48)
                    b = 200 + u * 457
                    curve(
                        [(785, 541), (710 + 41 * sin(i), b, a, b - 112)], "292039", 2.5
                    )
                    for n in range(13):
                        xx = a + 62 * sin(i + n)
                        yy = b - 16 + 46 * cos(i * 9 + n)
                        dot(xx, yy, 3.6, "fff7bd")
                        glow(xx, yy, 24, "ffbd63", 0.54)

    return plate(1600, 900, bg)


def marunouchi(t):
    with camera(1.029 + 0.075 * e(t, -0.7, 3.55), 800, 501):
        blit(plaza(), 0, 0)
        # A short, broken column of reflected light below each of the entrance bays.
        for j in range(-5, 6):
            x = 800 + j * 31
            with move(x, 709, rot=-j * 3.4):
                poly(
                    [(-9, -3), (8, -3), (17, 190), (-17, 190)],
                    vert(-3, 179, ("ffcc76", 0.33), ("ffcf8f", 0)),
                )
                for i in range(9):
                    y = 7 + i * 16 + 5 * sin(i * 27 + j)
                    oval(0, y, 5 + 4 * cos(i * 23), 1.69, "fff2b9", 0.37 * (1 - i / 10))
        for side in (-1, 1):
            for n in range(4):
                x = 800 + side * (248 + 137 * n)
                glow(x, 767, 36, "ffac5c", 0.26, 2.61)
                for q in (-1, 1):
                    glow(x + 23 * q, 548, 35, "ffdc93", 0.51 + 0.07 * cos(t * 1.8 + n))
                    dot(x + 23 * q, 548, 5, "fff7dc")
                for m in range(8):
                    oval(
                        x + side * m * 3.7,
                        730 + m * 13,
                        15 + 8 * cos(1.42 * m),
                        2,
                        "fff3aa",
                        0.29 * (1 - m / 10),
                    )
        for x, h, n in [
            (210, 116, 8),
            (333, 229, 4),
            (530, 183, 10),
            (938, 211, 7),
            (1177, 96, 9),
            (1381, 7, 10),
        ]:
            for j in range(8):
                y = h + 7 + 17 * ((j * 3) % 11)
                if y > 383:
                    continue
                k = x + 4 + 15 * ((7 * j + 1) % n)
                glow(
                    k + 6, y + 4, 16, "ffc690", 0.23 + 0.11 * cos(t * 1.33 + j * 7 + x)
                )
                rect(k, y, 12, 7, "ffe6a9", 0.58 + 0.24 * sin(t * 1.1 + j * 4))
        crowd(t, 33, True)
        with move(36, -47, 1.13):
            crowd(t + 0.67, 12, True)
        for x in (386, 1196):
            glint(x, 557, 0.99, 0.81 + 0.1 * sin(4 * t))
    reunion(t)
    motes(t, 1, 55)
    name(t, 0, "东京站  丸之内", "冬", 3.02)


def reunion(t):
    for j in range(2):
        x = 971 + 113 * j
        y = 858 + 5 * j
        with move(x, y, 0.45):
            d, b, c = (
                ("1f6784", "183451", "96d7c5")
                if not j
                else ("bf4540", "772937", "ffdeb4")
            )
            oval(0, 1, 118, 12, "261e3b", 0.57)
            for side in (-1, 1):
                line(37 * side, -131, 49 * side, -11, "33243f", 32)
                rect(48 * side - 20, -49, 48, 49, "6f3b37", 1, 11)
                line(47 * side - 17, -3, 47 * side + 24, -3, "231e34", 8)
            with move(0, 4 * sin(t * 2 + j)):
                for side in (-1, 1):
                    line(67 * side, -239, 94 * side, -142, b, 47)
                    dot(95 * side, -135, 19, c)
                poly(
                    [
                        (-78, -252),
                        (-31, -295, 35, -295, 76, -251),
                        (93, -84),
                        (7, -59, -84, -86),
                    ],
                    lin(-77, -165, 92, -200, b, d, b),
                )
                line(-63, -249, 50, -92, "e68a53", 13)
                rect(19, -144, 79, 64, "783a31", 1, 9)
                rect(18, -151, 83, 48, "b66236", 1, 14)
                dot(58, -110, 9, "ffe786")
                with move(0, -309, rot=(-1 if j else 1) * (4 + 4 * sin(t * 2.4 + j))):
                    if j:
                        rect(-74, -18, 149, 105, "452637", 1, 21)
                    else:
                        dot(-13, -69, 48, "282132")
                    oval(0, -4, 80, 86, lin(-24, -71, 14, -1, "5d3944", "251931"))
                    curve([(-64, -52), (-27, -94, 33, -91, 55, -47)], "d58069", 5, 0.41)
                    bloom(61 if j else -56, -51, 20, "ff8741" if j else "fff0bb", ivory)
                curve([(-58, -247), (-7, -223, 58, -251)], c, 34)
