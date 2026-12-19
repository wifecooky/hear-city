"""The river, the pier and Zhongshan Avenue. All backgrounds built in project space."""

from home import *

WARM = ("733934", "b5522d", "de8134", "ffc45e")
GOLD = ("834034", "c76f26", "edaa2e", "ffe574")
JADE = ("1e3e45", "2e5752", "617944", "a2a442")


def tag(name, t, d, small=""):
    a = e(t, 0.14, 0.61) * (1 - e(t, d - 0.73, d - 0.12))
    if a < 0.005:
        return
    with move(66, 65 + 9 * (1 - a)):
        w = 51 + len(name) * 42
        rect(-13, -15, w + 25, 70, "122936", 0.57 * a, 6)
        rect(-2, -4, 45, 46, "b83523", a, 4)
        text("宁", 20, 31, 34, "fff4ce", True, a, True)
        text(name, 55, 35, 42, "fff9da", False, a, True, limit=w - 47)
        if small:
            rect(-12, 54, len(small) * 25 + 24, 43, "342533", 0.45 * a, 5)
            text(small, 0, 85, 24, "fff8d0", False, a)


def truss(x, y, w, h, tint="38475c", lw=5):
    n = max(3, round(w / (h * 1.13)))
    dx = w / n
    for i in range(n):
        xx = x + dx * i
        line(xx, y, xx, y + h, tint, lw)
        line(xx, y + h, xx + dx * 0.5, y, tint, lw)
        line(xx + dx * 0.5, y, xx + dx, y + h, tint, lw)
    for u in (0, h):
        line(x, y + u, x + w, y + u, tint, lw * 2)


def fort(x, y, s, c="f7ddaa", red="d33424", flat=False):
    with move(x, y, s):
        rect(-60, -23, 120, 66, "66463d" if not flat else c)
        rect(-36, -186, 72, 164, c)
        if not flat:
            rect(15, -195, 21, 176, "be7653")
            for j in [-20, -4, 11]:
                rect(j, -173, 8, 136, "ae714f")
        for j in range(3):
            rect(-43 - j * 5, -191 - j * 8, 87 + j * 10, 9, c)
        for j in (0, 1, 2):
            # The three rigid red flag sculptures are part of the bridge, not cloth.
            with move(-42 + j * 29, -212, 1.02, 1, rot=4 * j - 12):
                poly(
                    [
                        (-3, 0),
                        (-13, -94),
                        (-3, -97),
                        (27, -85, 17, -76, 72, -83),
                        (56, -73, 70, -63, 28, -56),
                        (31, -18),
                        (25, -2),
                    ],
                    red,
                )
                if not flat:
                    curve([(-4, -91), (22, -84, 12, -73, 64, -80)], "ffaf55", 2)
        rect(-58, -220, 116, 14, c)
        rect(-72, -30, 144, 14, c)


def sparkle(t, level, count=180):
    g = random.Random(24)
    for j in range(count):
        v = g.random()
        px = 422 + g.gauss(0, 33 + 157 * v) + 12 * sin(4 * t + j)
        py = level + (900 - level) * v + 4 * sin(3 * t + j)
        oval(
            px,
            py,
            1 + (3 + 21 * v) * g.random(),
            1 + 2.5 * v,
            "fff3c8",
            0.4 + 0.34 * cos(t * 4 + j * 0.8),
        )


@lru_cache(1)
def riversky():
    def gen():
        rect(0, 0, 1600, 900, vert(0, 540, "476e92", "f19a77", "ffcf85", "ffe5ab"))
        clouds(0, False)
        glow(426, 223, 314, "ffe6a2", 0.84)
        dot(426, 223, 91, "fff1bd")
        for j in range(5):
            hill(
                -430 + 380 * j,
                542,
                1210,
                163 + 55 * sin(31 * j),
                "c98772" if j % 2 else "d59372",
                3 + j,
            )
        g = random.Random(333)
        for j in range(92):
            xx = 10 + j * 18
            h = g.randint(23, 132)
            rect(xx, 539 - h, g.randint(16, 41), h, "796379", 0.56)
        rect(0, 521, 1600, 379, vert(521, 880, "ffcf8b", "e17b59", "695368", "1e4153"))
        for j in range(620):
            y = g.uniform(524, 906)
            x = g.uniform(-90, 1610)
            line(
                x,
                y,
                x + g.uniform(12, 138),
                y,
                g.choice(["ffcd81", "423653", "872f44", "ffefe7"]),
                g.uniform(0.7, 3),
                0.23,
            )
        for x in range(23, 1750, 343):
            rect(
                x - 31,
                378,
                61,
                174,
                lin(x - 28, 0, x + 37, 0, "b5745d", "62506a", "38384a"),
            )
            rect(x - 50, 374, 94, 44, "494054")
            line(x - 27, 418, x - 27, 538, "d59669", 4)
            oval(x, 549, 68, 6, "584453", 0.9)
            for i in range(46):
                oval(
                    x + 22 * sin(i * 6.4),
                    554 + 3 * i,
                    16 + 9 * cos(i * 7),
                    2.6,
                    "492f44",
                    0.39 * (1 - i / 47),
                )
        fort(1321, 297, 0.752, "ba7953", "b73324")
        truss(-27, 306, 1690, 85, "88574b", 4)
        for j in range(22):
            xx = 6 + j * 78
            line(xx, 302, xx, 238, "614554", 3)
            for s in [-1, 1]:
                curve([(xx, 253), (xx + s * 12, 247, xx + s * 11, 238)], "57475d", 2)
                oval(xx + s * 10, 236, 4, 7, "fff9bd")

    return plate(1600, 900, gen)


def traintip(t):
    return 1720 - 339 * t


def riverback(t):
    blit(riversky(), 0, 0)
    sparkle(t, 524, 141)
    for jj in range(8):
        x = traintip(t) + jj * 211
        if x < -240 or x > 1690:
            continue
        with move(x, 351):
            rect(0, -7, 206, 37, "29565a", 1, 5)
            rect(6, -11, 197, 8, "7d7a67", 1, 3)
            rect(6, 17, 198, 3, "fad182")
            if jj == 0:
                rect(4, 0, 34, 12, "ffe5b6")
            for k in range(9):
                rect(15 + k * 21, 0, 14, 12, "ffda88" if k % 3 else "f59556", 1, 2)
            line(-7, 28, 211, 28, "251f32", 5)
    for j in range(28):
        x = (134 * (j // 2) + (-1) ** j * 154 * t + 63 * (j % 2)) % 1899 - 132
        with move(x, 278 + 7 * (j % 2), (-1) ** j * 0.95, 0.93):
            c = ["a13326", "ffcc6a", "345264", "ba6b49", "fff1bf"][j % 5]
            rect(2, -8, 56, 16, c, 1, 4)
            rect(9, -17, 32, 13, c, 1, 6)
            rect(14, -15, 22, 8, "442f40", 1, 2)
            glow(57, -3, 14, "fff8ac", 0.57, 0.46)
            dot(55, -2, 2.7, "fff8bf")
            dot(13, 6, 5, "23283c")
            dot(46, 6, 5, "23283c")
    truss(-22, 301, 1700, 92, "373348", 6.2)
    for j in (0, 6, 79, 87):
        line(-1, 301 + j, 1601, 301 + j, "ed9666", 2.7)
    rect(0, 290, 1600, 7, "613a45")
    for j in range(118):
        rect(14 * j, 281, 3, 13, "904c43")
    rect(0, 278, 1600, 3, "724647")
    fort(1228, 311, 0.808)
    with move(1228, 310):
        rect(-76, 25, 153, 55, "d09561")
        for j in range(-6, 7):
            rect(j * 11 - 4, 26, 5, 51, "804c47")
    for j in range(30):
        x = (151 * j + 18 * t) % 1650
        line(
            x,
            542 + j % 6 * 59,
            x + 32,
            542 + j % 6 * 59,
            "ffecc7",
            1.7,
            0.45 + 0.23 * sin(t * 2 + j),
        )
    glow(418, 267, 200, "ffe29c", 0.43)


def ferryshape(t):
    base = [
        (-335, -43),
        (-338, -101),
        (332, -101),
        (394, -107),
        (355, -31, 306, -4, 231, -3),
        (-269, -3),
        (-324, -10),
    ]
    poly(base, "142f40")
    poly(
        [
            (-335, -91),
            (-341, -126),
            (330, -132),
            (389, -122),
            (345, -59),
            (231, -52),
            (-310, -56),
        ],
        vert(-137, -49, "ffffdf", "ebc59b"),
    )
    curve([(-328, -37), (234, -36), (302, -36, 353, -56, 371, -83)], "df462d", 12)
    for i in range(13):
        oval(i * 51 - 301, -79, 12, 10, "213345")
    for i in range(2):
        with move(-20, -113 - i * 70, 1 - 0.14 * i, 1):
            rect(-303, -71, 588, 74, "fff1cd")
            rect(-311, -9, 631, 10, "27778b")
            rect(-311, -77, 623, 10, "294859")
            rect(-279, -64, 469, 45, vert(-68, -15, "547c87", "123546"), 1, 5)
            for j in range(13):
                xx = -274 + 36 * j
                rect(xx, -64, 4, 48, "fff5d2")
                poly(
                    [(xx + 5, -21), (xx + 28, -62), (xx + 35, -62), (xx + 14, -21)],
                    "f0e3b1",
                    0.28,
                )
            for j in range(6):
                dot(205 + j * 14, -38, 5, "4e3130")
                rect(
                    199 + j * 14,
                    -33,
                    11,
                    18,
                    ["a84329", "a5824a", "163546", "602735"][j % 4],
                    1,
                    4,
                )
            for j in range(12):
                rect(185 + j * 11, -27, 2.4, 22, "7c7061")
            rect(186, -31, 129, 4, "e8efe1")
            for j in (-211, -24, 95):
                ring(j, -17, 13, "cc4428", 7)
                line(j - 14, -16, j - 9, -16, "fff0ac", 6)
    rect(-164, -304, 234, 47, "f3e4bd")
    poly([(97, -256), (97, -312), (224, -315), (215, -270), (202, -258)], "fff3cd")
    rect(102, -300, 113, 24, "225463")
    for i in range(4):
        rect(113 + i * 29, -300, 4, 25, "f2eacb")
    rect(83, -317, 156, 8, "26556b")
    for j in (-103, -62, 12):
        rect(j, -302, 20, 30, "21425b")
    for j in range(14):
        line(-221 + 16 * j, -264, -221 + 16 * j, -276, "646263", 2.4)
    line(-227, -277, -13, -277, "646263", 2.5)
    line(37, -266, 37, -368, "45323d", 5)
    line(4, -332, 72, -332, "47323e", 4)
    line(-95, -275, 37, -354, "84685c", 2)
    line(37, -354, 138, -307, "84685c", 2)
    rect(-176, -336, 50, 36, "b02b27")
    rect(-176, -341, 50, 11, "24283e")
    text("中山", 285, -81, 25, "344156", True)
    for j in range(4):
        a = -315 + j * 182
        oval(a, -47, 16, 27, "152636")
        oval(a, -47, 8, 17, "415162")


def ferrypos(t):
    return 166 + 223 * t, 769 + 3 * sin(t * 2.54), 0.91 + 0.045 * sin(t * 0.78)


@lru_cache(1)
def vessel():
    def pic():
        with move(364, 384):
            ferryshape(0)

    return plate(781, 397, pic)


def crossing(t):
    with move(800, 445, 1.065 - 0.055 * e(t, 0, 4.55)):
        with move(-800, -445):
            riverback(t)
    x, y, z = ferrypos(t)
    with move(x, y, z):
        for j in range(0, 183, 3):
            dx = (4 + 0.16 * j) * sin(j * 0.47 + t * 3.15)
            blit(
                vessel(),
                -364 + dx,
                j,
                781,
                3.27,
                (1 - j / 190) * 0.63,
                (0, 376 - j * 0.91 + 1.84 * sin(1.7 * t + j * 0.134), 781, 3.66),
            )
        blit(vessel(), -364, -384)
        for j in range(62):
            k = (j * 0.243 + 1.07 * t) % 1
            xx = 333 - k * 829
            yy = -22 + 26 * (1 - k) ** 3 + 15 * sin(25 * k)
            oval(
                xx,
                2.3 + (1 + sin(j)) * 8,
                11 + 33 * sin(j) ** 2,
                3,
                "fef7cd",
                0.77 - k * 0.5,
            )
            dot(328 - k**2 * 143, yy + 11, 2 + 4 * (j % 4 == 0), "fff3cb", 0.65)
        for j in range(45):
            u = (j * 0.217 + t * 0.36) % 1
            line(
                -287 - u * 583,
                u * 82 + 9 * sin(40 * j),
                -198 - u * 582,
                u * 82 + 10 * sin(40 * j),
                "ffe6ba",
                1 + j % 3,
                0.72 * (1 - u),
            )
    motes(t, 0, 22)
    tag("南京长江大桥", t, 4.5)


@lru_cache(1)
def stationplate():
    def gen():
        rect(0, 0, 1600, 900, vert(0, 451, "4b94ab", "b7ddd4", "fff0c4"))
        clouds(5, False)
        for j in range(13):
            x = j * 160 - 124
            h = 261 + 110 * sin(j * 1.13)
            rect(x, 544 - h, 138, h, "81a0a1")
            for k in range(15):
                rect(x, 557 - h + 24 * k, 138, 6, "517781")
        for j in range(23):
            leafball(j * 85, 451, 136, j + 24, GOLD if j % 2 else JADE)
        with move(971, 619):
            for x in (-472, 0, 472):
                h = 319 if x else 471
                rect(x - 239, -h, 478, h, "dbc38f")
                rect(
                    x - 233,
                    -h + 14,
                    466,
                    h - 14,
                    lin(x - 223, 0, x + 236, 0, "b99c74", "ffe7aa", "e1be83"),
                )
                for j in range(13):
                    rect(x - 211 + 34 * j, -h + 19, 7, h - 24, "c99763", 0.6)
                for k in range(5):
                    xx = x - 161 + 80 * k
                    rect(xx - 30, -h + 56, 58, h - 66, "7c533e", 1, 5)
                    rect(xx - 26, -h + 60, 51, h - 70, "234152", 1, 3)
                    for y in range(-h + 68, -3, 23):
                        line(xx - 25, y, xx + 24, y, "909081", 2)
                    rect(xx - 2, -h + 60, 4, h - 69, "b6956b")
                for y0 in [-h, -32, -163]:
                    rect(x - 246, y0, 492, 16, "956045")
                    rect(x - 247, y0 - 5, 495, 8, "ffebb9")
            rect(-256, -462, 511, 129, "f4d09a")
            rect(-268, -485, 536, 23, "b27051")
            rect(-259, -491, 519, 11, "ffebad")
            for i, c in enumerate("中山码头"):
                text(c, -174 + 115 * i, -366, 82, "772d26", True, brush=True)
            rect(-323, -144, 645, 151, "332e38", 0.72)
            for j in range(6):
                rect(-294 + j * 114, -139, 24, 144, "fce1a3")
            rect(-357, -159, 716, 22, "7e4638")
            rect(-363, -167, 727, 13, "ffdc86")
        rect(0, 613, 1600, 387, vert(611, 887, "eece9a", "966a52"))
        for j in range(18):
            line(-10, 612 + j**1.4 * 12, 1620, 612 + j**1.4 * 12, "997665", 2)
        for j in range(8):
            rect(634, 617 + j * 11, 685, 9, "bb9168")

    return plate(1600, 900, gen)


def dock(t):
    with move(810, 497, 1 + 0.05 * e(t, 0, 3)):
        with move(-810, -497):
            blit(stationplate(), 0, 0)
            for j in range(19):
                x = j * 102 - 154 + (-1) ** j * 61 * t
                extra(
                    13 + j,
                    x,
                    699 + 72 * sin(j * 4),
                    0.65 + 0.23 * cos(j * 4),
                    t,
                    (-1) ** j,
                    speed=61,
                )
    person(
        442,
        329 + 7 * cos(3 * t),
        1.78,
        t,
        8 - 19 * e(t, 0.16, 1.66),
        0.18 + 0.69 * e(t, 0.26, 1.17),
        0.4 + 0.51 * e(t, 1.35, 2.6),
        134 + 67 * e(t, 0.2, 1.32),
    )
    x = -103 + 705 * t
    if x < 1800:
        swallow(
            x, 235 - 148 * sin(t * 1.08), 0.7, t, -16 + 17 * sin(0.92 * t), 0.5, 0.63
        )
    motes(t)


def onboat(w):
    t = 1.322 * w
    if t < 6:
        riverback(4.5 + w)
        rect(0, 0, 1600, 900, "ffb569", 0.18)
        for j in range(3):
            rect(-12, 487 + j * 97, 1650, 24, "fff2d2")
        for j in range(5):
            rect(80 + j * 360, 497, 24, 430, "fff2d2")
        z = e(t, 1.86, 5.86)
        q = e(t, 0.39, 2.24)
        k = 1.018 + 0.34 * q - 0.47 * z
        xx = 795 - 322 * q + 237 * z
        yy = 450 + 74 * z
        intro = 1 - e(w, -0.12, 0.56)
        with move(
            xx + 14 * intro,
            yy + 526 * intro,
            k,
            k * (1 - 0.21 * intro),
            rot=-2.4 * intro,
        ):
            page(
                t,
                1 - e(t, 1.42, 2.67),
                0,
                33 * e(t, 1.44, 2.53) * (1 - e(t, 2.61, 3.18)),
            )
            spray(t - 1.88, 540, 1)
        a = e(t, 2.38, 3.34)
        if a > 0.001:
            lift = e(t, 2.86, 4.38)
            away = e(t, 4.05, 5.93)
            x = xx + 540 * k - 128 * lift + 855 * away
            y = yy - 22 - 170 * lift - 153 * away - 18 * sin(t * 4.4) * a
            swallow(
                x,
                y,
                a * (1.41 + 0.37 * lift - 0.45 * away),
                w,
                -29 + 26 * lift - 6 * away,
                0.32 + 0.35 * lift - 0.2 * away,
                0.92 - 0.73 * e(t, 4.19, 4.65) + 0.54 * e(t, 5.22, 5.68),
                1 - a,
            )
