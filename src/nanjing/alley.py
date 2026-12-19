"""A southbound crossing and an imagined Eastern Jin scroll."""

from read import *
from passage import innercourt, doorwaybird


def ship(t, bridge=True):
    return (-205 + 212 * t, 664, 0.86) if bridge else (-70 + 196 * t, 667, 1.09)


def passbridge(t):
    def people():
        for i in range(15):
            x = 41 + i * 69 + t * 43 * (-1) ** i
            if -60 < x < 1236:
                extra(
                    i,
                    x,
                    pathy(x) - 4,
                    0.36,
                    t,
                    (-1) ** i,
                    speed=43,
                    grade=0.000536 * (x - 355),
                )
        x = 51 + 141 * t
        walker(
            1,
            x,
            pathy(x),
            0.305,
            walkphase(t, 141, 0.305),
            t,
            False,
            -12,
            grade=0.000536 * (x - 355),
            stride=STEP["cross"],
        )

    zoom = 1.54 - 0.52 * e(t, -0.7, 6.7)
    with move(833, 442, zoom):
        with move(-564 - 245 * e(t, -0.6, 6.1), -366 - 75 * e(t, -0.6, 6.1)):
            riverside(t, "bridge", ship(t), people)
    rect(0, 492, 1600, 409, vert(492, 899, ("ffac79", 0), "ca6756", "352746"), 0.24)
    glow(855, 174, 297, "ffe496", 0.23)
    for j in range(15):
        y = 535 + j * 22
        x = 860 + 83 * cos(14 * j + 2 * t)
        oval(x, y, 6 + 8 * sin(t + j) ** 2, 1.6, "ffc177", 0.26)
    if t > 1.78:
        a = (t - 1.78) / 4.16
        x = -122 + 2028 * a + 55 * sin(6 * a)
        y = 545 - 408 * e(a, 0.22, 0.74) + 57 * sin(a * 9)
        swallow(
            x,
            y,
            0.36 + 0.17 * sin(a * pi),
            t / 1.2,
            -16 * sin(pi * a) + 6 * cos(6 * a),
            0.57 + 0.23 * sin(8 * a),
            0.48 + 0.37 * cos(a * 11),
        )
    motes(t)
    # Let the plum pin clear the left edge of the caption.
    label("文德桥", "秦淮河", t - 1.61, 3.91)


def chalk(x, y, s=1, r=1):
    with move(x, y, s * r, s):
        for j in [0, 1]:
            rect(0, j * 46, 110, 7, "ad5d3c", 0.42)
            rect(0, j * 46 + 5, 110, 2, "ffd78b", 0.61)
        for i in range(5):
            rect(3 + i * 24, 5, 7, 44, "9d5a41", 0.44)


def lintel(x, y, w):
    rect(x, y, w, 37, vert(y, y + 37, "424145", "1f202b", "583b39"))
    for j in range(int(w / 22)):
        xx = x + 11 + j * 22
        oval(xx, y + 32, 11, 7, "231e27")
        dot(xx, y + 32, 4, "78534b")
        rect(
            xx - 11,
            y,
            20,
            29,
            lin(xx - 8, y, xx + 5, y + 7, "3f3c3e", "997362", "453e3e"),
        )
    rect(x, y - 4, w, 5, "ffc480")


@lru_cache(1)
def lane():
    def gen():
        rect(0, 0, 2140, 900, vert(0, 480, "687494", "e69873", "ffdda5", "ffcca1"))
        glow(1443, 167, 301, "ffe69d", 0.68)
        clouds(0.8, False)
        for x in [46, 796, 1570, 2150]:
            hill(x - 411, 537, 860, 264, "957072")
        for i in range(10):
            minihall(i * 236 - 25, 467 + 64 * sin(i), 1.04)
        for i in range(29):
            leafball(
                i * 79 - 32,
                306 + 71 * cos(i * 0.62),
                67 + 16 * sin(i * 42),
                42 + i,
                ("393b43", "485641", "888348", "ce9d48"),
            )
        rect(0, 672, 2140, 235, vert(672, 900, "885453", "cc8051", "663f43"))
        for j in range(8):
            for i in range(18):
                x = 165 * i - 83 * (j % 2)
                y = 700 + j * 29
                rect(x, y, 162, 27, "e8a96b", 0.32, 3)
                line(x + 11, y, x + 142, y, "eec080", 2, 0.4)
        for x, r in [(0, 1), (2140, -1)]:
            with move(x, 0, r, 1):
                w = 1337 if r > 0 else 410
                rect(
                    -30,
                    311,
                    w + 32,
                    394,
                    vert(311, 704, "532e36", "e58747", "ffcb86", "f4bc78"),
                )
                rect(-30, 624, w + 30, 89, "644443")
                lintel(-20, 291, w + 25)
                for i in range(3):
                    for j in range(14):
                        xx = j * 123 - (i % 2) * 62
                        yy = i * 28 + 629
                        if xx < w - 46:
                            rect(xx, yy, min(121, w - xx), 25, "a77359", 0.34, 3)
                for j in (0, 1, 2):
                    if j * 366 + 152 > w:
                        continue
                    xx = 202 + j * 366
                    dot(xx, 457, 83, "da9557")
                    dot(xx, 452, 78, "402839")
                    with clip(sk.Path.Circle(xx, 452, 67)):
                        rect(xx - 72, 390, 148, 135, "ef8e45")
                        for z in range(-6, 7):
                            line(xx + z * 24, 343, xx + z * 24, 538, "5b3334", 7)
                            line(
                                xx - 100,
                                450 + z * 22,
                                xx + 100,
                                450 + z * 22,
                                "5b3334",
                                8,
                            )
                poly([(0, 317), (w, 317), (w * 0.96, 375), (0, 382)], "481e33", 0.34)
        with move(1530, 0):
            innercourt()
            for i in (1, -1):
                with move(0, 0, i, 1):
                    rect(
                        173,
                        201,
                        99,
                        508,
                        lin(173, 0, 260, 0, "522f32", "a4522e", "ffbc75"),
                    )
                    rect(235, 209, 47, 456, "e6a461")
                    rect(165, 641, 119, 77, "6f5250")
                    rect(168, 643, 112, 6, "edb273")
                    for n in range(4):
                        x = 183 + 8 * n
                        line(x, 324, x, 628, "e6914b", 1.3, 0.63)
                    line(173, 315, 173, 640, "4a2838", 5)
                    line(176, 320, 176, 639, "ffd280", 2.5)
                    line(140, 305, 140, 342, "471f2e", 4)
            rect(-275, 175, 550, 134, vert(179, 304, "b77e55", "ffda91", "e69b58"))
            for i in [-1, 1]:
                rect(i * 224 - 10, 300, 21, 332, "8a4939")
            rect(-208, 283, 422, 26, "442132")
            rect(-172, 300, 344, 19, "9d402a")
            rect(-283, 177, 566, 18, "653532")
            roof(0, 176, 712, 91, 0)
            rect(-161, 190, 322, 96, "453137", 1, 6)
            rect(-157, 194, 314, 88, "f9c078", 1, 6)
            rect(-152, 198, 304, 80, "2d2531", 1, 5)
            text("乌衣巷", 0, 261, 74, "ffe2a5", True, brush=True)
            glow(-31, 501, 160, "ffac51", 0.4)
        for n in range(5):
            x = n * 146 + 89
            poly(
                [(x, 311), (x + 67, 312), (x - 150, 702), (x - 211, 702)],
                "492d41",
                0.12,
            )
        for i in range(31):
            x = i * 36 + 8
            y = 366 + 218 * (0.5 + 0.5 * cos(i * 0.55))
            oval(x, y, 12 + 7 * cos(i), 9, "ffeb9d", 0.37)
        for x in [312, 1092, 1930]:
            curve([(x, 740), (x + 35, 530, x - 35, 267, x - 126, 122)], "442237", 28)
            curve([(x + 6, 735), (x + 61, 399, x - 78, 255, x + 97, 103)], "573039", 14)
            for j in range(9):
                leafball(
                    x + 167 * cos(8 * j),
                    95 + 87 * sin(j * 4),
                    87 + 34 * sin(j),
                    j + x,
                    ("35363a", "53613e", "afa045", "f8bd4a"),
                )

    return plate(2140, 900, gen)


def walkdist(v):
    a = 4.1
    k = 1.15
    d = clamp(v - a, 0, k)
    return (6 * 224 * 0.685 / (a + k * 0.5)) * (min(v, a) + d - 0.5 * d * d / k)


def gateview(t):
    pan = 480 * e(t, -1, 5.4)
    z = e(t, 4.74, 6.68)
    with move(1030 - 210 * z, 434, 1 + 2.89 * z):
        with move(-1050, -434):
            blit(lane(), -pan, 0)
            for a in [1388, 1670]:
                lantern(a - pan, 356, 0.85, t, 0.66)
            for j in range(9):
                x = 175 + j * 271 - 119 * (j % 2) + (-1) ** j * 73 * t - pan
                if j not in (6, 7):
                    extra(
                        10 + j,
                        x,
                        746 - 21 * cos(j),
                        1.02 + sin(j) * 0.21,
                        t,
                        (-1) ** j,
                        speed=73,
                    )
            d = walkdist(t)
            x = 244 + d - pan
            oval(x + 51 * e(t, 5.25, 5.81), 817, 98, 13, "462038", 0.52)
            walker(
                1,
                x,
                814,
                0.685,
                d / (2 * STEP["lane"] * 0.685),
                t,
                False,
                -9 - 17 * e(t, 3.9, 5.3),
                settle=e(t, 5.25, 5.81),
                stride=STEP["lane"],
            )
            with move(1530 - pan, 0):
                doorwaybird(t, swallow)
    glow(1008 - 215 * z, 485, 305, "ffbf4c", 0.16)
    motes(t)


def scholar(x, y, s, t):
    with move(x, y, s):
        # Long sleeves, high hair knot and low writing table.
        f = sin(t * 4)
        oval(0, 0, 200, 26, "493336", 0.28)
        poly(
            [
                (-176, -15),
                (-103, -88, -66, -139, -58, -238),
                (-27, -285, 42, -255, 54, -200),
                (133, -64, 174, -37, 198, -16),
                (49, 7, -123, -1, -176, -15),
            ],
            vert(-222, 5, "235563", "2f8583", "144657"),
        )
        for j in range(3):
            curve(
                [(-150 + 49 * j, -15), (-46, -117, -41, -97, -54, -213)],
                "8ab899",
                4,
                0.5,
            )
        poly([(-32, -253), (74, -154), (37, -246)], "eee6b3")
        curve([(-42, -264), (-11, -204, 87, -170)], "a94931", 16)
        rect(-14, -292, 47, 57, "e19057", 1, 9)
        with move(11, -312, rot=8 + f):
            oval(-4, 0, 55, 69, "252836")
            oval(-22, -66, 22, 30, "253039")
            line(-54, -64, 14, -74, "bf8035", 6)
            dot(15, -74, 6, "efd986")
            poly(
                [
                    (-22, -12),
                    (21, -7, 46, -14, 51, -23),
                    (55, -9, 49, 4, 64, 19),
                    (50, 22),
                    (48, 57, 25, 62, 4, 55),
                    (-8, 39),
                ],
                "efb679",
            )
            oval(-5, 9, 10, 15, "e29e64")
            line(28, 1, 44, 4, "351e21", 3)
            curve([(29, 11), (33, 16, 42, 13)], "2c252d", 3)
            poly(
                [(13, 35), (44, 47), (51, 39), (44, 64, 38, 81, 9, 84), (15, 61)],
                "232d33",
            )
            line(34, 30, 51, 35, "59302e", 3)
        rect(84, -77, 265, 17, "652f22", 1, 4)
        rect(104, -64, 14, 63, "6e3820")
        rect(315, -64, 14, 63, "6e3820")
        rect(120, -82, 176, 5, "fff0bf")
        oval(310, -86, 26, 8, "26363c")
        dx = 175 + f * 19
        ang = -12 + f * 4
        ax = dx + 81 * sin(ang * pi / 180)
        ay = -82 - 81 * cos(ang * pi / 180)
        # Thin strokes gather on the silk. All distances to the shaft are in brush space.
        for k in range(5):
            if t > k * 0.82 + 0.62:
                x0 = 156 + 7 * k
                curve([(x0, -80), (x0 + 2, -84, x0 + 4, -80)], "50413b", 1.9)
        seg((55, -172), (ax - 9, ay + 2), "a2482c", 21)
        with move(dx, -82, rot=ang):
            palm = [
                (-34, -90),
                (-20, -90, -12, -98, -2, -95),
                (11, -94, 15, -85, 10, -79),
                (13, -63, 1, -59, -9, -65),
                (-23, -71, -25, -68, -34, -71),
            ]
            poly(palm, lin(-18, -95, -21, -63, "ffdc9b", "db844b", "ac4e32"))
            curve([(-12, -80), (1, -86, 9, -72, 11, -80)], "ffb269", 6.4)
            line(0, -161, 0, -23, "572431", 6.7)
            line(-1, -159, -1, -29, "ac6039", 2)
            for yp in (-152, -114, -110, -24):
                line(-2, yp, 2, yp, "ffcd73", 3)
            poly(
                [
                    (-4, -21),
                    (5, -21),
                    (6, -12, 2, -10, 0, 0),
                    (-4, -6, -7, -14, -4, -21),
                ],
                "20232e",
            )
            line(-4, -24, 5, -24, "fff0a1", 3)
            for k, (xx, yy, w) in enumerate(
                [(-12, -72, 14), (-7, -79, 16), (-8, -87, 18)]
            ):
                with move(xx, yy, rot=-2 - k * 5):
                    rect(
                        -6,
                        -4,
                        w + 6,
                        8.2,
                        vert(-4, 5, "ffe6b8", "f6ad65", "b55430"),
                        1,
                        4,
                    )
                    line(w - 5, -1, w - 2, -1, "ffeed1", 2)
            curve([(-26, -86), (-13, -89, -8, -92, -3, -90)], "f6ba75", 8)
            curve([(-27, -89), (-13, -92, -9, -96, -3, -93)], "ffdfa5", 1.5)

        poly(
            [
                (-39, -225),
                (-77, -205, -63, -65, 17, -45),
                (111, -25, 107, -72, dx - 32, -139),
                (dx - 36, -184),
                (93, -172, 38, -180, -39, -225),
            ],
            lin(0, -210, 0, -51, "3e8f8a", "1b5362", "276873"),
        )
        curve([(-26, -224), (44, -155, 115, -175, dx - 38, -188)], "f3cb7b", 6)
        curve([(dx - 38, -188), (dx - 12, -115, 77, -22, 54, -44)], "f3cb7b", 5)


@lru_cache(1)
def scroll():
    def gen():
        rect(0, 0, 2320, 900, vert(0, 860, "e5b775", "ffedc4", "ffedc1", "d5965a"))
        dot(818, 219, 93, "d55032")
        for j in range(18):
            x = j * 181 - 450
            y = 463 + (j % 3) * 26
            s = 242 + 105 * cos(j * 7)
            hill(x, y, 519, s, vert(y - s, y, "417f7c", "90b39a", "f3e6b9"), j * 3)
            for i in range(5):
                curve(
                    [
                        (x + 31, y),
                        (x + 143 + i * 9, y - 44, x + 201, y - s * 0.53 + i * 13),
                    ],
                    "efe9b3",
                    2,
                    0.61,
                )
        rect(0, 533, 2320, 360, vert(528, 837, "63a89c", "306c76", "295062"))
        for i in range(12):
            with move(i * 225, 531, 0.42 + 0.25 * (i % 2)):
                minihall(0, 0, 0.9)
                if i % 3 == 0:
                    temple(119, -60, 0.45)
        for j in range(130):
            x = 3 + ((j * 233) % 2320)
            y = 545 + j % 19 * 7
            curve([(x, y), (x + 42, y + 9, x + 124, y - 1)], "f6cf7b", 2, 0.35)
        for i in range(29):
            x = i * 86
            rect(x, 602, 13, 112, "7f2f22")
            rect(x, 611, 5, 90, "dea54e")
            dot(x + 5, 599, 9, "fbce7a")
            for j in range(5):
                rect(x + j * 17, 655, 4, 56, "702b32")
        for y in (628, 665, 701):
            rect(0, y, 2320, 9, "9b402d")
            rect(0, y, 2320, 2, "ffcd89")
        rect(0, 716, 2320, 228, vert(718, 927, "dd9a5e", "8f3d21"))
        for j in range(16):
            line(j * 170, 717, j * 193 - 140, 930, "51282d", 3, 0.44)
        for i in range(7):
            rect(0, 760 + i * 41, 2320, 3, "7f472f", 0.64)
        for x in [98, 673, 1454, 2123]:
            rect(
                x - 29,
                0,
                58,
                752,
                lin(x - 28, 0, x + 25, 0, "592537", "c94425", "762833"),
            )
            for y in [125, 138, 158, 678, 705]:
                rect(x - 34, y, 68, 10, "562e2f")
                rect(x - 34, y, 68, 4, "fcb74e")
        for y in (0, 47, 111):
            rect(0, y, 2320, 44, "532b2e")
            rect(0, y, 2320, 4, "dda45f")
            for i in range(48):
                a = i * 48
                curve(
                    [
                        (a, y + 23),
                        (a + 24, y + 5),
                        (a + 48, y + 23),
                        (a + 24, y + 38),
                        (a, y + 23),
                    ],
                    "efb85c",
                    3,
                )
                dot(a + 24, y + 23, 4, "93b592")
        for i in range(14):
            x = i * 182 - 99
            poly(
                [(x, 0), (x + 117, 279, x + 165, 164, x + 219, 0)],
                vert(14, 144, "8a2429", "c84924", "962e24"),
            )
            curve([(x, 0), (x + 117, 279, x + 165, 164, x + 219, 0)], "f4aa4f", 2)

    return plate(2320, 900, gen)


def portal(t):
    dx = 60 + 579 * e(t, -0.95, 7.61)
    blit(scroll(), -dx, 0)
    scholar(1127 - dx, 780, 1.16, t)
    for i in range(3):
        x = 97 + i * 941 - 0.88 * dx
        with move(x, 202, 0.82, rot=5 * cos(t + i)):
            line(0, -75, 0, 106, "582036", 4)
            lantern(0, 83, 1.07, t, 0.63, 1)
            tassel(0, 157, 102, t)
    x = -140 + t * 268
    y = 337 + 68 * cos(1.08 * t) + 34 * cos(t * 2.6)
    swallow(
        x,
        y,
        0.77 + 0.35 * sin(t * 0.57),
        t / 1.452,
        11 * cos(1.45 * t + 1.45),
        0.58 + 0.22 * cos(2.61 * t),
        0.53 + 0.19 * cos(3 * t),
    )
    for j in (0, 1):
        px = 351 + j * 1811 - dx * 2.12
        rect(
            px - 55,
            0,
            110,
            904,
            lin(px - 55, 0, px + 54, 0, "541c23", "ad3224", "711d26"),
        )
        for y in (111, 732, 761):
            rect(px - 59, y, 118, 11, "efac52")
    aa = e(t, 0.35, 1.03) * (1 - e(t, 5.91, 6.38))
    rect(81, 190, 83, 305, "183647", aa * 0.81, 7)
    rect(87, 198, 71, 288, "e4c67f", aa * 0.77, 3)
    for j, c in enumerate("六朝金陵"):
        text(c, 123, 260 + j * 68, 58, "332336", True, aa, True)
    dust = 63
    for i in range(dust):
        x = (i * 311 - t * 37) % 1620
        y = (i * 421 + t * 22) % 908
        oval(x, y, 4, 2, "fff3ac", 0.5 + 0.37 * cos(i + t))
