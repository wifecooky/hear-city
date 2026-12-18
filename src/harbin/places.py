from people import *


def sky(w, h, n=False):
    rect(
        0,
        0,
        w,
        h,
        vert(
            0,
            h,
            *(
                ["081534", "183f7e", "6265a0", "eda3a3"]
                if n
                else ["366e9e", "77b7d5", "fce3be", "ffd098"]
            ),
        ),
    )


def forest(w, y, seed=3, night=False):
    r = R(seed)
    for _ in range(int(w * 0.086)):
        h = r.uniform(35, 107)
        x = r.uniform(-30, w + 30)
        with move(x, y, h / 99):
            c = r.choice(
                ["143660", "1a2a5c", "22376b"]
                if night
                else ["576682", "2a516c", "66849a", "345272"]
            )
            for j in range(4):
                z = -90 + j * 20
                poly([(0, z - 14), (-20 - 4 * j, z + 25), (0, z + 19), (20 + j * 4, z + 24)], c)
                poly(
                    [
                        (0, z - 14),
                        (-18 - 3 * j, z + 20),
                        (-8, z + 13),
                        (-2, z + 16),
                        (4, z + 5),
                        (16 + j * 3, z + 16),
                    ],
                    "a8d5ff" if night else snow,
                    0.88,
                )
            rect(-3, -14, 6, 14, c)


def distant(w, y, seed=32, night=False):
    r = R(seed)
    for j in range(w // 29):
        x = j * 31
        h = r.randint(45, 195)
        c = r.choice(["435181", "333a70"] if night else ["8e9eab", "b8b0ac", "9cacb5"])
        rect(x, y - h, 62, h, c, 0.57)
        if j % 4 == 0:
            rect(x + 9, y - h - 20, 32, 20, c, 0.61)
        for u in range(3):
            for k in range(int(h / 22)):
                if r.random() < 0.48:
                    rect(
                        x + 5 + u * 14,
                        y - h + 7 + k * 17,
                        7,
                        9,
                        "ffda88" if night else cream,
                        r.uniform(0.28, 0.82),
                    )


def river():
    sky(2200, 530)
    glow(640, 210, 572, "ffedb4", 0.78)
    dot(640, 215, 88, "fff7cd")
    clouds(0, 332, 186, 530)
    clouds(0, 1060, 141, 640)
    distant(2200, 558)
    forest(2200, 540)
    rect(0, 510, 2250, 76, vert(510, 591, snow, "90c3dd", "bfdff1"))
    # steel trusses, riveted diagonals and stone piers
    for j in range(-1, 5):
        x = 557 * j + 120
        with move(x, 454):
            rect(-21, 0, 43, 88, "4f5570")
            rect(-27, 0, 54, 11, "7a8595")
            for n in range(5):
                line(-20, 17 + n * 13, 20, 17 + n * 13, "f0cccc", 2, 0.43)
            rect(-1, -14, 559, 17, "193e5f")
            rect(-1, -19, 559, 5, snow)
            c = "254464"
            pts = []
            for k in range(11):
                a = k / 10
                xx = 557 * a
                yy = -21 - 93 * sin(a * pi) ** 0.86
                pts.append((xx, yy))
                if k not in (0, 10):
                    line(xx, -19, xx, yy, c, 6)
                    line(xx, -19, xx + 55.7 * (1 if k < 5 else -1), yy, c, 4)
                    dot(xx, yy, 6, c)
            curve(pts, c, 10)
            curve([(x, y - 6) for x, y in pts], "fffce7", 3)
    glow(605, 329, 446, "ffbf74", 0.51)
    rect(0, 527, 2200, 46, vert(527, 573, ("fff1d8", 0), "e7f3f9"))


def ice(night=False, near=False):
    r = R(411)
    top = 0 if near else 555
    if night:
        colors = ["64c5e7", "295997", "433e83", "202d5a"]
    else:
        colors = ["f7ecdb", "a2c9da", "c6ecf2", "5f93b6"]
    rect(0, top, 1600, 900 - top, vert(top, 910, *colors))
    for n in range(117):
        x = r.random() * 1650
        y = r.uniform(top, 900)
        w = r.uniform(17, 181)
        h = r.uniform(1, 5)
        oval(x, y, w, h, "34447e" if night else "fcfcf2", r.uniform(0.02, 0.15))
    for k in range(30 if near else 18):
        x = r.randint(-330, 1590)
        y = r.randint(top + 11, 917)
        z = r.randrange(-93, 108) if near else r.randrange(-31, 54)
        for j in [0, 4]:
            curve(
                [(x, y + j), (x + 158, y + z + j, x + 494, y + z + j, x + 861, y + 1.6 * z + j)],
                "edfcff",
                r.uniform(0.5, 2.4),
                r.uniform(0.09, 0.44),
            )
    if not night:
        glow(481, top, 432, "ffe2ad", 0.65, 1)
    else:
        for k, c in enumerate(["ffc873", "ed7e92", "6bffff", "c5b5fa", "ffcf83", "56c7ff"]):
            x = k * 292 + 77
            glow(x, top + 67, 107, c, 0.56, 2.7)


from extras import streetfig as little, masonry, glazing, masonrywalk


def window(x, y, w, h, lit=True):
    with move(x, y, w / 40, h / 90):
        for n, col in [(6, "653334"), (3, "e99661"), (0, "ffac50" if lit else "183654")]:
            rect(-20 - n, 0, 40 + 2 * n, 70 + n, col)
            oval(0, 0, 20 + n, 21 + n, col)
        rect(
            -17,
            0,
            34,
            67,
            vert(0, 65, "fff4aa", "ff9943") if lit else vert(0, 65, "173054", "41637c"),
        )
        glazing(0, 0, 40, 90)
        line(0, -19, 0, 70, "542c32", 3)
        for ty in (0, 23, 49):
            line(-19, ty, 19, ty, "6e3f39", 2.7)
        rect(-26, 70, 52, 6, "ecad73")
        rect(-27, 69, 54, 3, snow)


def dome(x, y, z):
    with move(x, y, z):
        form = [(-75, 0), (-138, -105, -26, -98, 0, -179), (22, -113, 125, -103, 75, 0)]
        poly(form, lin(-89, 0, 88, 0, "173543", "32827a", "57997c", "2f6359", "123c45"))
        with clip(path(form)):
            for n in range(-4, 5):
                curve([(n * 18, 1), (n * 31, -80, n * 8, -94, 0, -177)], "c5e1bc", 2.1, 0.73)
            for xx in range(-220, 219, 19):
                for j in (-1, 1):
                    line(xx, 2, xx + j * 163, -162, "143b43", 1, 0.53)
        curve([(-77, -1), (-130, -89, -39, -109, 0, -171)], snow, 6)
        rect(-79, -4, 158, 10, "976232", 1, 3)
        dot(0, -173, 8, "ffcc55")
        line(0, -181, 0, -226, "ffca57", 5)
        for yy, w in [(-205, 16), (-218, 9)]:
            line(-w, yy, w, yy, "ffdc7e", 5)


def tower(x, y, z):
    with move(x, y, z):
        rect(-53, -172, 106, 176, lin(-53, 0, 53, 0, "6e3637", "c96a46", "8c3a31"))
        for n in range(-1, 2):
            window(n * 30, -123, 16, 56, n == 0)
        for yy in [-62, -50, -171, -183]:
            rect(-61, yy, 122, 7, "ef955d")
            rect(-63, yy - 2, 126, 3, snow)
        poly([(-65, -184), (0, -320), (66, -184)], lin(-63, 0, 59, 0, "163147", "348378", "173f4b"))
        for j in [-1, 1]:
            line(j * 64, -185, 0, -320, snow, 5)
        dome(0, -303, 0.26)


def sofia():
    with move(480, 663, 1.03):
        brick = lin(-350, 0, 318, 0, "7c3432", "ac4934", "d97946", "99402f", "602f36")
        rect(-104, -457, 208, 248, brick)
        masonry(-104, -456, 208, 240, 0.87)
        for n in range(-2, 3):
            window(n * 39, -423, 18, 70, n == -1)
        for yy in [-455, -359, -348]:
            rect(-113, yy, 226, 8, "cf8050")
            rect(-115, yy, 230, 3, "ffe6ca")
        dome(0, -456, 1.36)
        rect(-303, -165, 606, 165, brick)
        masonry(-302, -164, 604, 160, 0.82)
        for s in (-1, 1):
            with move(0, 0, s, 1):
                poly([(88, -159), (192, -267), (324, -153)], "266462")
                curve([(68, -164), (192, -267), (324, -154)], snow, 7)
                tower(275, 0, 0.84)
                for j in range(2):
                    window(175 + j * 44, -108, 28, 108, j % 2 == 1)
                for j in range(7):
                    line(148, -20 * j, 242, -20 * j, "ffc490", 1, 0.5)
        oval(0, -215, 176, 161, brick)
        rect(-174, -214, 348, 215, brick)
        masonry(-170, -214, 340, 210, 0.8)
        with clip(path([(-171, -209), (-163, -428, 163, -428, 171, -209)])):
            masonry(-170, -377, 340, 174, 0.81)
        for n in range(5):
            z = 171 - n * 11
            curve(
                [(-z, -200), (-z, -425 + n * 13, z, -425 + n * 13, z, -200)],
                snow if not n else "7c3934" if n % 2 else "d4895c",
                9,
            )
        for j in [-2, -1, 0, 1, 2]:
            window(j * 47, -245 + 8 * j * j, 33, 129, j % 3 != 0)
        for j in [-1, 1]:
            tower(j * 148, 0, 1.04)
            rect(95 * j - 16, -167, 32, 165, "873838")
            rect(96 * j - 14, -165, 11, 162, "e6905b")
        # onion-topped porch above the arched front doors
        rect(-85, -166, 170, 166, brick)
        tower(0, -89, 0.715)
        for j in range(3):
            h = 78 - j * 12
            rect(-h, -62, 2 * h, 64, ["81352a", "d58455", "2c2734"][j])
            dot(0, -62, h, ["873529", "d58455", "382338"][j])
        for j in [-1, 1]:
            rect(j * 25 - 19, -75, 39, 75, "b15a32")
            rect(j * 25 - 14, -69, 28, 54, "ffd87b")
        for k in range(5):
            rect(-93 - k * 7, k * 6, 186 + k * 14, 6, "e7c0a4" if k % 2 else "fff8d5")


def square():
    sky(2100, 700)
    glow(1466, 282, 524, "fff0af", 0.93)
    dot(1466, 282, 84, "fff7d6")
    clouds(0, 543, 171, 500)
    distant(2100, 636)
    forest(2100, 667)
    rect(0, 643, 2100, 320, vert(643, 920, "fff5df", "d4e1eb", "5f87aa"))
    # Static shadow, plinth, and snow lines continue right up to the steps.
    for i in range(20):
        x = i * 128 - 210
        line(774 + (x - 774) * 0.15, 643, x, 910, "7c94a7", 1.42, 0.19)
    for y in [679, 702, 739, 788, 859]:
        line(0, y, 2100, y, "5a849e", 1.1, 0.14)
        line(0, y + 2, 2100, y + 2, "ffffff", 2.2, 0.49)
    poly([(344, 648), (888, 648), (827, 670), (363, 679), (226, 667)], "445978", 0.19)
    oval(606, 654, 294, 13, "3d556d", 0.31, 0, 6)
    rect(349, 647, 537, 10, "754439")
    rect(346, 654, 543, 4, "a37255")
    rect(343, 657, 548, 4, "fff6dd")
    with move(219, 104):
        with move(7, 4, 0.818):
            sofia()
    r = R(731)
    for j in range(102):
        oval(
            r.uniform(0, 2090),
            r.uniform(662, 880),
            r.uniform(19, 131),
            r.uniform(0.75, 3.4),
            "fffdee",
            0.55,
        )
    for xx in [58, 230, 1010, 1683, 1840]:
        lamp(xx, 671, 0.366)
    glow(1170, 527, 460, "ffc071", 0.26)


def block(w, h, c, seed):
    r = R(seed)
    rect(0, -h, w, h, lin(0, 0, w, 0, mix(c, ink, 0.38), c, mix(c, ink, 0.23)))
    masonry(0, -h, w, h, 1.19)
    sub = w // 6
    for j in range(6):
        x = sub * (j + 0.5)
        for v in range(-h + 74, -170, 126):
            window(x, v, 46, 90, r.random() < 0.74)
            if j in [0, 5]:
                rect(x - 36, v - 20, 6, 117, "ebac71")
    for y in [-h, -h + 15, -174, -155]:
        rect(-6, y, w + 12, 10, "7a4038")
        rect(-8, y - 5, w + 16, 8, "ffe0a0")
        rect(-11, y - 6, w + 22, 4, snow)
    for xx in [30, w - 41]:
        rect(xx - 22, -h - 38, 48, 38, c)
        rect(xx - 25, -h - 38, 54, 5, snow)
    with move(w / 2, -h):
        poly(
            [
                (-117, 0),
                (-102, -24, -92, -50, -52, -44),
                (0, -107),
                (60, -44),
                (81, -44, 100, -20, 117, 0),
            ],
            c,
        )
        curve([(-122, 0), (-79, -51, -55, -47), (0, -104), (55, -47), (84, -49, 123, 0)], snow, 7)
        dot(0, -40, 28, "ffcd77")
        dot(0, -40, 22, "224761")
        line(0, -57, 0, -24, snow, 3)
        line(-15, -40, 15, -40, snow, 3)
    for xx in [10, w - 16]:
        rect(xx, -h + 27, 7, h - 210, "f4c69d", 0.59)
        for k in range(int((h - 227) / 37)):
            rect(xx - 4, -h + 36 + k * 37, 16, 14, "e8b18c")
    for j in range(6):
        xx = j * sub
        rect(xx, -152, sub, 150, "342433")
        rect(xx + 6, -140, sub - 13, 126, vert(-146, -14, "fff1a9", "ee903b", "8c4330"))
        for n in range(8):
            xx2 = r.uniform(xx + 8, xx + sub - 8)
            dot(xx2, r.uniform(-136, -19), r.uniform(3, 9), "fffed3", r.uniform(0.25, 0.92))
        rect(xx + 10, -59, sub - 18, 7, "7c3a2d")
        rect(xx + sub / 2, -141, 4, 141, "742d29")
    rect(0, -216, w, 63, "14444b", 1, 4)
    rect(2, -211, w - 4, 2, "e5ad60")
    rect(2, -162, w - 4, 2, "e5ad60")
    if seed == 1:
        title("马迭尔" if seed == 1 else "中央大街", w / 2, -171, 43, 1, True, 10, "ffe49a")
    for j in range(w // 24):
        dot(11 + j * 24, -147, 5, "fff4b0")
        glow(11 + j * 24, -149, 31, "ffbc52", 0.71)


def boulevard():
    rect(0, 0, 2700, 900, vert(0, 690, "143968", "996583", "f39a6b", "e9ab81"))
    for j, (col, h) in enumerate(
        [("935441", 504), ("dc9b5a", 557), ("c36841", 485), ("873740", 576), ("ad6440", 509)]
    ):
        with move(j * 540, 650):
            block(539, h, col, j)
    rect(-10, 644, 2720, 256, vert(644, 900, "ffd198", "b4aab2", "32517b"))
    masonrywalk(2690)
    r = R(853)
    for j in range(169):
        x = r.randint(8, 2618)
        rect(
            x,
            r.uniform(661, 900),
            r.randint(26, 141),
            r.randint(3, 14),
            "ffe5af",
            r.random() * 0.56,
            6,
        )
    for x in range(0, 2700, 27):
        y = 84 + 71 * sin((x + 200) * 0.005)
        line(x, y, x + 27, 84 + 71 * sin((x + 227) * 0.005), "151a32", 3)
        dot(x, y, 6, "fff2b9")
        glow(x, y, 24, "ffd373", 0.66)
    for x in range(27, 2880, 483):
        lamp(x, 672, 0.95)


def warming():
    rect(0, 0, 1600, 900, vert(0, 900, "1d293f", "aa5836", "f2b457", "682739"))
    for n in [0, 1]:
        with move(800, 0, 1 - 2 * n, 1):
            rect(385, -75, 291, 742, "1c3852")
            for j in [366, 435, 665]:
                rect(j, 0, 43, 850, lin(j, 0, j + 43, 0, "3a2434", "a44b2e", "261d29"))
                rect(j, 0, 2, 788, "ffd780")
            rect(449, 265, 212, 22, "c06836")
            glow(570, 480, 224, "e18c43", 0.87)
            for j in range(3):
                line(416 + j * 110, 0, 416 + j * 110, 187 - j * 62, "f8d37f", 2)
                flake(416 + j * 110, 187 - j * 62, 41, "ffeab2", 0.94, j * 13)
            poly([(430, 0), (581, 0), (200, 797), (101, 786)], "ffefcd", 0.067)
    r = R(131)
    for k in range(104):
        x = r.uniform(-60, 1660)
        y = r.uniform(30, 790)
        v = r.uniform(5, 63)
        glow(x, y, v * 2.4, "ffad47", 0.25)
        dot(x, y, v, "ffe490", r.uniform(0.07, 0.42))
    rect(0, 729, 1600, 180, vert(729, 900, "cd894c", "572233", "2e233b"))
    rect(0, 810, 1600, 8, "eeaa56")
    rect(0, 824, 1600, 2, "ffe4a2")
    for x in [105, 1495]:
        with move(x, 708):
            for j in range(4):
                y = -94 * j
                poly(
                    [(-142 + j * 19, y), (0, y - 208), (142 - 19 * j, y)],
                    vert(y - 147, y, "25705b", "122f3a"),
                )
                curve([(-109 + 15 * j, y - 39), (0, y + 8, 103 - 18 * j, y - 35)], "f0c06b", 4)
                for u in range(-2, 3):
                    xc = u * (46 - 8 * j)
                    yc = y - 13 - abs(u) * 10
                    dot(xc, yc, 10, "ffc159" if (j + u) % 2 else "da3934")
                    glow(xc, yc - 3, 31, "ffbf65", 0.47)
            star(0, -483, 43, "fff4b3")
    glow(799, 480, 649, "37213a", 0.55)


def pop(x, y, z, sg, rot):
    with move(x, y, sg * z, z, rot=sg * rot):
        # knitted mitten around the stick, thumb on the near side
        with move(-47, 456, 1, 1, rot=32):
            rect(
                -92,
                -16,
                174,
                602,
                lin(
                    -92,
                    0,
                    82,
                    0,
                    *(
                        ["9c1427", "f34d28", "af1223"]
                        if sg == 1
                        else ["0f2e4f", "3993a7", "114764"]
                    ),
                ),
                1,
                49,
            )
            rect(-98, 12, 191, 64, "b42327" if sg == 1 else "143953", 1, 15)
            for j in range(2):
                rect(-93, 25 + j * 21, 182, 7, "ffc86b")
        with move(-15, 421, 4.52, -4.52, rot=-81):
            mitt(0, 0, 0, sg == 1)
        rect(-13, 145, 26, 347, lin(-13, 0, 13, 0, "bd783c", "ffdb91", "cb8d58"), 1, 13)
        rect(-74, -121, 148, 343, lin(-74, 0, 74, 0, "ffce7e", "fff1b3", "fff4c4", "eca959"), 1, 24)
        rect(-66, -114, 129, 326, vert(-110, 215, "fff5cb", "ffd985", "ffeba7"), 1, 17)
        curve([(-61, -81), (-66, -110, -45, -110), (39, -110)], "ffffee", 8, 0.87)
        for m in [-1, 1]:
            rect(m * 37 - 7, -82, 14, 267, "eab36a", 0.52, 7)
            rect(m * 37 - 3, -79, 8, 263, "fff1b4", 0.83, 5)
        rng = R(2)
        for m in range(112):
            dot(
                rng.uniform(-59, 57),
                rng.uniform(-106, 201),
                rng.uniform(0.8, 3.2),
                "fffbe4",
                rng.uniform(0.4, 1),
            )
        for k in range(1):
            oval(25, 414, 49, 55, "ba292a" if sg == 1 else "1c5267")
            curve([(5, 367 + k * 35), (20, 349 + k * 35, 49, 355 + k * 35)], "fff8dc", 3, 0.38)
        with move(-34, 380, 1, 1, rot=-37):
            rect(-37, -31, 115, 56, "f24e39" if sg == 1 else "34859e", 1, 25)
            curve([(-31, -12), (-21, -31, 39, -25, 53, -24)], cream, 4, 0.48)
