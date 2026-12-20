from city import *
from kaede import temple_tree
from lettering import sign


def roof(x, y, w, h):
    with move(x, y, w / 400, h / 90):
        p = path(
            [
                (-200, -20),
                (-126, -6, -99, -52, -81, -85),
                (85, -85),
                (116, -36, 130, -9, 200, -20),
                (187, 6),
                (108, 20, -108, 20, -187, 6),
            ]
        )
        draw(p, vert(-90, 10, "284958", "4b6774", "153344"))
        with clip(p):
            for i in range(-38, 39):
                curve(
                    [(i * 2.8, -85), (i * 3.8, -31, i * 7.4, 14)], "e4eadb", 1.8, 0.35
                )
        rect(-92, -87, 184, 7, "19334a", 1, 3)
        curve([(-200, -20), (-145, 15, 145, 15, 200, -20)], "193145", 8)
        curve([(-192, -16), (-133, 11, 133, 11, 192, -16)], ivory, 2.4)
        for i in range(-18, 19):
            dot(i * 10, 10 - i * i * 0.04, 3.1, "fed77a")
        for s in (-1, 1):
            poly([(s * 90, -82), (s * 110, -85), (s * 95, -96)], "132435")
            dot(s * 96, -89, 3.7, "f6c674")


def pagoda(x, y, k):
    with move(x, y, k):
        rect(-118, -35, 236, 35, "976755")
        for j in range(5):
            Y = -77 - 96 * j
            w = 196 - j * 13
            with move(0, Y):
                rect(-w / 2, -26, w, 107, "a42e1a")
                rect(-w / 2, 4, w, 59, "fae5ba")
                for i in range(-2, 3):
                    xx = i * w / 4.6
                    rect(xx - 6, -21, 12, 98, "b72e18")
                    rect(xx - 6, -18, 3, 91, "ff8556")
                rect(-w * 0.2, 0, w * 0.4, 69, "421c24")
                for i in range(-5, 6):
                    xx = i * w * 0.111
                    rect(xx - 4, 29, 8, 32, "ae381c")
                    rect(xx - 8, -4, 16, 12, "fa5427")
                for i in (31, 48, 62):
                    rect(-0.63 * w, i, 1.26 * w, 7, "cb3b1b")
                    rect(-0.63 * w, i, 1.26 * w, 2, "ffc66c")
                roof(0, -22, w * 1.94, 105 if j == 4 else 68)
        line(0, -578, 0, -701, "564335", 6)
        for i in range(10):
            oval(0, -559 - 11 * i, 19 - i, 3, "b28039")
        dot(0, -695, 6, "f2c373")


def lantern(x, y, k, words="雷門"):
    with move(x, y, k):
        rect(-94, -189, 188, 47, "302129", 1, 11)
        rect(-90, -162, 180, 24, "ffc75a", 1, 6)
        p = path(
            [
                (-77, -158),
                (-167, -135, -162, 134, -78, 154),
                (-38, 166, 38, 166, 78, 154),
                (163, 130, 169, -135, 77, -158),
                (40, -168, -40, -168, -77, -158),
            ]
        )
        draw(p, rad(-46, -55, 222, "ff8351", "ee311a", "aa161a", "621728"))
        with clip(p):
            for j in range(-20, 21):
                v = j * 8
                curve([(-155, v), (0, v + v * 0.25, 155, v)], "6e1b25", 2, 0.56)
                curve(
                    [(-155, v + 3), (0, v + 3 + v * 0.25, 155, v + 3)],
                    "ffb875",
                    1.6,
                    0.62,
                )
            if words:
                if words == "小舟町":
                    sign(words, 0, -1, (85, 91, 94), 92, "17121c", weight=13, rim=3.15)
                else:
                    sign(words, 0, -2, (139, 128), 141, "17121c", weight=7, rim=2.86)
        rect(-85, 154, 170, 35, "161a21", 1, 8)
        rect(-89, 177, 178, 18, "ffd472", 1, 7)
        for i in range(8):
            dot(-69 + i * 20, 166, 4, "e8b767")
        oval(0, 194, 81, 11, "bf8533")
        oval(0, 195, 65, 7, "574023")


def gate(top):
    x = 800
    rect(324, 320, 952, 409, "592525")
    rect(539, 350, 522, 377, "28454c")
    for i in range(20):
        rect(551 + i * 25, 480, 13, 205, "ffd192", 0.65)
    for s in (-1, 1):
        with move(x, 0, s, 1):
            rect(170, 378, 294, 287, "291d25")
            # recessed guardian statues, screened with dark lattice
            oval(332, 542, 66, 101, "975644")
            oval(330, 433, 35, 39, "ac714e")
            for j in range(18):
                rect(208 + 14 * j, 378, 6, 287, "422327")
            for j in range(8):
                rect(208, 388 + j * 38, 246, 5, "301824")
            for dx in (198, 458):
                rect(
                    dx - 36,
                    303,
                    72,
                    435,
                    lin(dx - 36, 0, dx + 36, 0, "761b13", "ef4c23", "c83118", "8d201e"),
                )
                rect(dx - 39, 669, 78, 58, "202533")
                rect(dx - 41, 670, 82, 5, "ffbc4f")
                rect(dx - 45, 712, 90, 29, "73615a")
                for j in range(3):
                    rect(dx - 54 - j * 15, 340 - j * 23, 108 + j * 30, 18, "e8491e")
                    rect(dx - 48 - j * 15, 341 - j * 23, 96 + j * 30, 4, "ffc668")
    for i, y in enumerate([283, 308, 333, 366]):
        rect(288, y, 1024, 19, "a91d13")
        rect(288, y, 1024, 5, "fb6a2a")
    for i in range(36):
        rect(263 + i * 30, 247, 16, 59, "e94f29")
        rect(264 + i * 30, 286, 14, 16, "fae7aa")
    roof(800, 242, 1374, 112 if top else 172)
    if top:
        rect(360, 73, 880, 130, "fae6bf")
        for j in range(14):
            rect(374 + j * 63, 59, 31, 124, "c83d1e")
            rect(371 + j * 63, 132, 38, 22, "412625")
        for y in [109, 136, 179]:
            rect(328, y, 943, 16, "dc4723")
            rect(328, y, 943, 4, "f5b044")
        roof(800, 73, 1190, 186)
        rect(759, 60, 82, 126, "e9bf6b")
        rect(764, 65, 72, 116, "1e2330")
        sign("浅草寺", 800, 123, 30, 35, ivory, weight=13)
        for i in (-1, 1):
            lantern(800 + i * 338, 485, 0.35, "")
    else:
        rect(671, 264, 258, 72, "ffcf68", 1, 3)
        rect(677, 270, 246, 60, "242a35")
        sign(
            "風雷神門", 800, 300, (45, 44, 44, 42), 53, ivory, vertical=False, weight=10
        )


@lru_cache(2)
def stones(top):
    def make():
        if top:
            pagoda(375, 712, 0.94)
            with move(431, 236, 0.657):
                gate(True)
            lantern(957, 551, 0.421, "小舟町")
        else:
            gate(False)
            lantern(800, 503, 0.84, "雷門")

    return plate(1600, 900, make)


def crowd(t, n=16, winter=False):
    r = random.Random(38)
    for j in range(n):
        k = 0.13 + 0.12 * j / n
        s = (-1) ** j
        v = (1.1 + r.random() * 0.45) * t + r.random() * 5
        x = (s * v * k * 180 + r.uniform(0, 1599)) % 1900 - 163
        y = 739 + 37 * j / n
        col = r.choice(
            [
                "bf6551",
                "26546f",
                "ede9bd",
                "8d8995",
                "e19e69",
                "efb58c",
                "876277",
                "37405d",
            ]
        )
        with move(x, y, s * k, k):
            oval(0, 0, 101, 9, "43262c", 0.31)
            for i in (0, 1):
                trouser(
                    v + i / 2,
                    90,
                    7 * (1 - 2 * i),
                    190,
                    4 * cos(v * 2 * TAU),
                    "222239" if not i else "364051",
                    "2a1d32" if j % 4 else "754738",
                )
            with move(0, -400 + 4 * cos(v * 2 * TAU)):
                rect(-52, 11, 115, 224, col, 1, 31)
                dot(0, 0, 61, "ffbc8e")
                dot(-14, -28, 61, "2b2333")
                dot(43, -2, 4.3, "21192d")
                dot(9, 7, 11, "dc9678")
                if j % 3 == 1:
                    oval(-46, 3, 39, 61, "312133")
                if winter:
                    oval(-11, -65, 64, 42, col)
                    rect(-78, -62, 135, 26, mix(col, "ffffff", 0.26), 1, 10)
                    dot(-19, -99, 19, "ffdaa2")
                    line(-40, 52, 56, 49, "e5b363" if j % 2 else "a9433d", 23)
                elif j % 4 == 0:
                    oval(9, -61, 103, 14, "ffdb85")
                    oval(-2, -84, 62, 37, "e8be79")
                line(-18, 79, -13 + 53 * cos(v * TAU), 207, "e8ac83", 25)
                line(-16, 55, -19 + 34 * cos(v * TAU), 149, col, 52)
                if j % 3 == 2:
                    rect(-77, 53, 54, 119, "6f4238", 1, 18)


def grounds(t, top):
    u = t - (25 if top else 33)
    daysky(t)
    with move(-18 * u, -8 * u, 1 + 0.019 * u):
        rect(0, 659, 1600, 273, vert(657, 898, "a78468", "e4bb88", "efcfa8"))
        for i in range(-16, 17):
            line(801 + i * 75, 706, 800 + i * 238, 930, "b68f75", 2, 0.67)
        for y in (717, 751, 805, 891):
            line(0, y, 1600, y, "a87761", 3, 0.63)
        blit(stones(top), 0, 0)
        for i in (-1, 1):
            with move(800 + i * 808, 0, -i, 1):
                temple_tree(t, i)
                rect(-85, 553, 334, 170, "66382b")
                for q in range(8):
                    rect(q * 32, 563, 21, 143, "a45630")
                rect(-57, 544, 318, 48, "272c33")
        crowd(t, 21)
        if not top:
            d = u * 151
            walk(194 + d, 826, 0.708, d, t, True)
    glow(1352, 89, 430, "fff1a2", 0.53)
    motes(t, 0, 77)
    if not top:
        tag(t, 33.41, "浅草  雷门", length=2.21)


def baked(x, y, k, kind, steel=False):
    with move(x, y, k):
        dark, light = ("242034", "5e5256") if steel else ("8c3312", "ffc367")
        fill = rad(-38, -35, 157, light, "a95218" if not steel else "473741", dark)
        if kind:
            rect(-55, -125, 110, 250, dark, 1, 19)
            oval(0, 0, 97, 113, fill)
            for i in range(-6, 7):
                q = sqrt(1 - (i / 7) ** 2) * 89
                curve([(-q, i * 15), (0, i * 19, q, i * 15)], dark, 3, 0.6)
            sign("雷門", 0, 1, (62, 57), 65, dark, weight=12, alpha=0.94)
        else:
            rect(-59, -92, 118, 201, fill, 1, 15)
            rect(-85, 99, 170, 21, dark, 1, 8)
            for i in range(5):
                y = 70 - i * 39
                w = 100 - i * 10
                p = path(
                    [
                        (-w, y + 3),
                        (-w + 21, y - 3, -17, y - 28),
                        (7, y - 28),
                        (w - 16, y - 1, w, y + 3),
                        (w - 6, y + 13),
                        (-w + 8, y + 13),
                    ]
                )
                draw(p, fill)
                draw(p, dark, 0.79, 5)
            line(0, -117, 0, -140, dark, 11)


def cake(t):
    u = t - 29.5
    rect(0, 0, 1600, 900, vert(0, 848, "3f1e25", "a55b30", "efab56"))
    for i in range(15):
        line(0, 84 * i, 1600, 84 * i - 23, "5b2119", 6, 0.3)
    with move(80 - 13 * u, 36 - 7 * u, 1.012 + 0.02 * u, rot=-4):
        rect(50, 221, 1143, 606, "281c24", 1, 40)
        for i in range(2):
            for j in range(4):
                x = 211 + j * 276
                y = 379 + i * 287
                rect(x - 133, y - 137, 264, 273, "6d4734", 1, 26)
                rect(x - 128, y - 130, 254, 261, "33212a", 1, 26)
                oval(x + 8, y + 6, 116, 125, "171526")
                baked(x, y, 1, (i + j) % 2)
        a = pi * 0.94 * e(u, 0.02, 1.38)
        with move(0, 223, 1, cos(a)):
            rect(50, 0, 1140, 606, vert(12, 600, "66423a", "232031", "583732"), 1, 39)
            if cos(a) < 0:
                for j in range(4):
                    baked(211 + j * 276, 151, 1, j % 2, True)
            else:
                rect(499, 144, 232, 304, "1e1720", 1, 30)
                sign("浅草", 615, 296, 106, 128, "ca9753")
        for i in range(6):
            rect(
                98 + i * 181,
                204,
                118,
                42,
                vert(206, 244, "44232a", "c9915b", "47232a"),
                1,
                9,
            )
        for i in range(17):
            x = 120 + (i * 287) % 1056
            w = (u * 0.74 + 0.33 * i) % 1
            y = 585 - 354 * w
            glow(
                x + 38 * sin(t * 4 + i),
                y,
                71,
                "fff6db",
                e(u, 0.66, 1.5) * 0.42 * sin(pi * w),
                1.69,
            )
        rect(1260, 115, 117, 648, "ffe2a6", 1, 6)
        sign("人形焼", 1319, 409, (82, 80, 83), 126, "532119")
        rect(1289, 620, 59, 63, "b5291c", 1, 4)
        sign("浅", 1319, 651, 44, 0, ivory)
    tag(t, 29.61, "人形烧", stamp="味", length=1.88)
