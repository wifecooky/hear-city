"""At the eaves, sound tells the traveller to release the bird."""

from alley import *


def rain(t, amount=1):
    if amount < 0.01:
        return
    rng = random.Random(1351)
    for i in range(211):
        k = rng.random() * 0.74 + 0.53
        y = (rng.random() * 998 + t * 753 * k) % 1002 - 53
        x = (rng.random() * 1781 - t * 223 * k) % 1781 - 33
        line(
            x,
            y,
            x - 8 * k,
            y + 27 * k,
            "d9f7ff",
            k * 1.53,
            (0.27 + 0.16 * cos(i)) * amount,
        )
    for i in range(46):
        x = rng.uniform(4, 1598)
        y = rng.uniform(764, 930)
        k = (t * 1.36 + rng.random()) % 1
        oval(x, y, 3 + 23 * k, 0.8 + 5 * k, "caf8f5", amount * 0.48 * (1 - k), 1.6)


def sign(x, y, s):
    with move(x, y, s):
        rect(-338, -70, 676, 147, "1a202f", 1, 12)
        rect(-325, -57, 650, 118, "ad512b", 1, 7)
        rect(-316, -51, 632, 106, "432632", 1, 4)
        text("鸭血粉丝汤", 0, 35, 100, "ffdf90", True, brush=True)
        for d in [-1, 1]:
            with move(277 * d, 3, 1, 1):
                oval(0, -10, 17, 4, "fbd47e")
                curve([(-15, -5), (0, 28, 15, -5)], "fbd47e", 3)


@lru_cache(1)
def shopfront():
    def gen():
        rect(0, 0, 1600, 900, vert(0, 900, "333852", "606686", "162739"))
        rect(0, 124, 1600, 594, vert(129, 713, "482e38", "b86544", "6b3037"))
        for i in range(13):
            x = i * 133 - 60
            rect(x, 260, 124, 424, vert(268, 650, "be612c", "ffc26a", "b54d32"))
            for k in range(1, 5):
                rect(x + 24 * k, 261, 6, 301, "6c3830")
            for y in (267, 315, 361, 532, 560, 615):
                rect(x, y, 134, 9, "543034")
            glow(x + 71, 414, 98, "ffce84", 0.37, 1.4)
        for x in [18, 270, 827, 1357, 1580]:
            rect(x, 156, 43, 566, lin(x, 0, x + 42, 0, "291f33", "7c3330", "3c2130"))
        rect(0, 655, 1600, 100, "2d2738")
        for j in range(5):
            x = 120 + j * 370
            oval(x, 475 - j % 2 * 21, 45, 51, "472e3a")
            oval(x + 11, 603, 78, 90, "452938")
            line(x + 40, 577, x + 81, 544, "472e3a", 29)
            line(x + 81, 531, x + 47, 496, "472e3a", 23)
            rect(x - 108, 606, 298, 24, "302033")
            oval(x + 103, 589, 52, 15, "ffdda0")
        lintel(0, 24, 1610)
        rect(-3, 748, 1610, 167, vert(748, 917, "20263b", "52607a", "344459"))
        for i in range(143):
            x = (33 + i * 413.5) % 1640
            y = 751 + (i * 83.1) % 160
            oval(
                x,
                y,
                34 + 29 * cos(i * 0.46),
                0.7 + i % 4,
                "ffb850" if i % 2 else "e86b3b",
                0.46,
            )
        sign(963, 175, 0.84)
        rect(0, 0, 280, 720, lin(0, 1, 270, 2, "162638", ("121e31", 0)), 0.76)

    return plate(1600, 900, gen)


def under(t, lights=True):
    blit(shopfront(), 0, 0)
    for j, x in enumerate([241, 579, 1445]):
        a = e(t, 0.26 + j * 0.29, 1.33 + j * 0.48) if lights else 1
        line(x, 0, x, 145, "321f28", 8)
        lantern(x, 198, 1.42, t, a, 1)
        glow(x, 192, 249, "ffac36", a * 0.42)


def shower(t):
    under(t)
    rect(-5, 0, 1612, 904, "112c4b", 0.63 - 0.29 * e(t, 0.2, 2.3))
    rain(t, 0.81 + 0.17 * sin(t))
    x = -159 + 327 * t + 171 * sin(1.28 * t)
    y = 238 + 93 * sin(2.06 * t) + 53 * t + 117 * e(t, 3.8, 5.35)
    swallow(x, y, 0.82 + 0.27 * e(t, 1.7, 4), t, 8 + 19 * cos(t * 2.06), 0.63, 0.88)
    with move(0, 230 * (1 - e(t, 2.51, 4.36))):
        with move(-55, 90, 2.76, rot=4 - 10 * e(t, 2.63, 4.13)):
            poly(
                [(0, 2), (147, 46, 164, 140, 208, 322), (-10, 323)],
                vert(0, 300, "ffda8a", "ffaa3b", "c9762c"),
            )
            oval(0, -12, 172, 178, "201b30")
            bloom(137, 5, 26, "ffe4a4", "ffad31")
    with move(865, 1068 - 308 * e(t, 3.16, 4.78), 0.58, 0.44, rot=-6):
        page(t, 0, 0)
    rect(0, 0, 1600, 900, "283e57", 1 - e(t, 0, 0.53))


def paperpos(v):
    return (
        251 + 6 * sin(1.4 * v),
        677
        - 64 * e(v, 0, 2.18)
        + 8 * e(v, 2.34, 2.45)
        - 7 * e(v, 2.45, 2.84)
        - 156 * e(v, 7.46, 8.76)
        + 6 * sin(v * 1.7),
        1.286,
    )


def pagepose(t):
    x, y, z = paperpos(t)
    px = x + 540 * z
    py = y + 4
    l = e(t, 0, 2.35)
    enter = 1 - e(t, 2.33, 2.78)
    take = e(t, 8.55, 8.94)
    fly = e(t, 8.86, 10)
    legs = e(t, 1.69, 2.31) * (1 - e(t, 8.86, 9.16))
    sx = 2.01
    xx = px - 620 * (1 - l) + 1170 * fly
    footy = py - 527 * (1 - l) + 31 * sin(t * 4.1) * (1 - l) - 679 * fly
    dy = 6 * e(t, 2.31, 2.45) * (1 - e(t, 2.45, 2.89)) + 6 * e(t, 8.31, 8.62) * (
        1 - e(t, 8.62, 8.87)
    )
    return xx, footy - sx * 39 + dy, sx, enter, take, legs - dy / (sx * 18), dy


def returnbird(t):
    v = t
    rect(0, 0, 1600, 900, vert(0, 900, "152139", "52405a", "b8573f"))
    bokeh(t, 88)
    for i in range(4):
        x = 140 + i * 530
        y = 107 + i % 2 * 50
        glow(x, y, 165, "ff8533", 0.43)
        oval(x, y, 63, 71, "feb863", 0.18)
    rain(t, 0.22)
    x, y, z = paperpos(t)
    # the open leaf tilts away from the lens so a foot can settle visibly
    with move(x, y, z, 0.665, rot=0):
        page(t, 0, 0, 14 * e(t, 8.83, 9.34))
    bx, by, sc, arr, take, legs, dy = pagepose(v)
    oval(bx, y + 7, 111, 17, "53212b", 0.22 * (1 - arr) * (1 - take))
    look = seq(
        t,
        (0, 0),
        (2.33, -4),
        (2.94, 38),
        (3.54, 21),
        (3.95, 22),
        (4.2, -29),
        (4.71, -20),
        (7.4, -31),
        (8.32, -13),
        (9.2, 6),
    )
    swallow(
        bx,
        by,
        sc,
        t,
        (14 * sin(4 * t) - 6) * (1 - e(t, 1.77, 2.32)) - 29 * e(t, 8.86, 9.22),
        0.3 * arr + 0.38 * take,
        0.82 * arr + 0.84 * take,
        1 - arr - take,
        legs,
        look,
        0.85 * sin(t * 23) ** 2 * e(t, 3.98, 4.25),
    )


def chick(x, y, s, t, k):
    with move(x, y, s, rot=8 * sin(k + 6 * t) - 9):
        z = 0.56 + 0.41 * sin(13 * t + k * 3)
        oval(-6, 17, 50, 62, vert(-47, 75, "854c39", "362436", "eee1b4"))
        oval(-6, 6, 47, 38, vert(-18, 47, "775042", "feca7b"))
        for j in [-1, 1]:
            oval(28 * j, -11, 5.7, 6, "0c1623")
            dot(28 * j + 2, -13, 2, "fff4de")
        poly(
            [
                (-37, 6),
                (-29, -2, -4, -11 - 11 * z, 1, -9 - 10 * z),
                (15, -7, 23, 1, 36, 6),
                (15, 12 + z * 25),
                (1, 19 + z * 24),
                (-19, 16 + z * 25),
            ],
            "ffcb55",
        )
        poly([(-29, 6), (1, -1 - z * 11), (30, 6), (2, 13 + z * 20)], "752332")
        curve([(-30, 6), (0, -8 - 28 * z, 31, 6)], "fff1a0", 3)
        oval(2, 8 + z * 10, 11, 6, "ff7976")
        for l in range(4):
            curve(
                [(-9 + 5 * l, -41), (-13 + 7 * l, -55, -8 + 7 * l, -55 + sin(l) * 4)],
                "a16440",
                2.3,
            )


def family(t, wait=False):
    oval(0, 2, 350, 89, "301c20")
    for k in range(3):
        amp = e(t, 0.04 + k * 0.11, 0.36 + k * 0.11) if wait else 1
        chick(
            16 + 101 * k,
            -21 - amp * (43 + 22 * sin(7 * t + k * 1.3)),
            0.92 + 0.075 * sin(k * 2.2),
            t,
            k,
        )
    p = [
        (-349, -10),
        (-213, 40, 169, 16, 354, -9),
        (329, 118, 203, 229, 44, 218),
        (-237, 240, -298, 109, -349, -10),
    ]
    poly(p, vert(2, 221, "d38750", "955032", "52312c"))
    with clip(path(p)):
        g = random.Random(472)
        for j in range(394):
            x = g.uniform(-348, 343)
            y = g.uniform(1, 218)
            r = g.uniform(8, 22)
            oval(
                x,
                y,
                1.25 * r,
                r,
                g.choice(["8b482c", "a55938", "b3704a", "63342b", "b86639"]),
                0.86,
            )
            line(x - 6, y - r, x + 7, y - r - 1, "ecc480", 2.2, 0.65)
    curve(p[:2], "f4b85f", 8)
    for j in range(32):
        x = -272 + j * 18
        y = 51 + (j * 37) % 101
        curve([(x - 44, y - 26), (x, y + 15, x + 57, y - 10)], "e0ae58", 2, 0.86)


def nestpose(t):
    a = e(t, 0.14, 2.03)
    f = 1 - e(t, 1.99, 2.53)
    x = -128 - 700 * (1 - a)
    y = 5 - 39 * 1.65 - (1 - a) * (70 + 208 * sin(pi * a))
    return x, y, f


def nest(t, wait=False):
    rect(0, 0, 1600, 900, vert(0, 820, "1c2334", "894033", "ffae51"))
    for x in range(0, 1800, 155):
        rect(
            x + 2,
            0,
            139,
            906,
            lin(x, 0, x + 141, 0, "773329", "4f2732", "3c1d2e"),
            0.84,
        )
        rect(x + 10, 0, 3, 905, "fa9752", 0.36)
    for y in [0, 135, 195, 727]:
        rect(-3, y, 1612, 94, vert(y, y + 96, "542532", "77312b", "331b29"))
        rect(-5, y + 10, 1612, 7, "e79750", 0.46)
    for j in [-1, 1]:
        x = 826 + j * 678
        lantern(x, 312, 2.29, t, 1, 1)
    with move(865, 543, 1.44 if wait else 1.16 - 0.12 * e(t, 0, 4.61)):
        oval(0, -40, 421, 360, rad(1, 22, 403, ("230e1f", 0.89), ("311a2b", 0)))
        family(t, wait)
        if not wait:
            x, y, f = nestpose(t)
            if x > -633:
                swallow(
                    x,
                    y,
                    1.65,
                    t,
                    -13 * (1 - e(t, 1.59, 2.01)),
                    0.35 * f,
                    0.8 * f,
                    1 - f,
                    e(t, 1.54, 2.02),
                    -7 + 44 * e(t, 2.65, 3.51) - 22 * e(t, 3.82, 4.56),
                    0.35,
                )
    motes(t, 1)


def release(t):
    if t < 1.26:
        nest(t, True)
    elif t < 2.39:
        under(5 + t)
        rect(0, 0, 1600, 900, "161426", 0.52)
        person(
            744,
            396 - 39 * e(t, 1.26, 2.39),
            2.66,
            t,
            -8 - 7 * e(t, 1.26, 2.32),
            0.8,
            0.24 + 0.74 * e(t, 1.34, 2.17),
            186 - 46 * e(t, 2.01, 2.39),
        )
        glow(190, 521, 502, "ffae57", 0.26)
    else:
        returnbird(5 + t)


def wood(t):
    rect(0, 0, 1600, 900, vert(0, 900, "3f2229", "9c4a27", "6c3028"))
    for j in range(80):
        x = 317 * j % 1700
        y = 91 * j % 914
        curve(
            [
                (x - 236, y),
                (x + 20, y + 19 * cos(j), x + 147, y - 14, x + 448, y + 23 * sin(j)),
            ],
            "ea9661" if j % 3 else "231628",
            1 + j % 3,
            0.26,
        )
    for j in range(4):
        line(0, 219 + j * 232, 1600, 194 + j * 232, "33172c", 6, 0.66)


def soupsteam(x, y, s, t):
    for j in range(12):
        u = (0.44 * t + j * 0.179) % 1
        xx = x + s * ((j * 159) % 439 - 224 + 20 * sin(4 * u + j + t))
        yy = y - s * 391 * u
        with move(xx, yy, s * (0.58 + u)):
            curve([(0, 0), (-47, -81, 63, -69, 15, -179)], "fff5df", 13, (1 - u) * 0.19)
            glow(0, -54, 73, "ffeed9", 0.12 * (1 - u), 1.86)


def chop(t):
    u = e(t, 0.42, 2.66)
    return 51 + u * 54, -13 - 299 * u, 22 - 13 * e(t, 0.14, 0.51)


def bowl(x, y, s, t, detail=False):
    with move(x, y, s):
        oval(0, 219, 349, 55, "2b1122", 0.68)
        rect(-187, 199, 374, 48, "b3aba0", 1, 15)
        p = [(-393, 0), (-355, 244, -139, 230, 0, 224), (200, 225, 359, 212, 393, 0)]
        poly(p, lin(-393, 0, 392, 0, "559495", "b5dbc5", "ffefc8", "e0c79b", "807475"))
        for j in range(39):
            a = j * TAU / 39
            if sin(a) < 0.1:
                continue
            with move(
                333 * cos(a), 72 + 120 * sin(a), 0.76 * sin(a), 0.77, rot=18 * cos(a)
            ):
                bloom(0, 0, 19, "216e79", "edd193")
                oval(21, -10, 8, 4, "255363")
        for d in [0, 8]:
            curve(
                [(-371, 56 + d), (-289, 194 + d, 272, 191 + d, 371, 56 + d)],
                "195d71",
                4,
            )
        oval(0, 0, 397, 133, "ffefbd")
        oval(0, 0, 386, 124, "196883")
        oval(0, 0, 377, 120, "ffdb9b")
        oval(0, 0, 369, 112, rad(-40, -21, 382, "ffbe61", "cf5927", "6c271a"))
        with clip(sk.Path.Oval(sk.Rect.MakeXYWH(-367, -109, 734, 220))):
            g = random.Random(91)
            for i in range(51):
                xx = g.uniform(-313, 267)
                yy = g.uniform(-97, 89)
                curve(
                    [(xx, yy), (xx + 95, yy - 67, xx - 9, yy + 86, xx + 166, yy - 26)],
                    "ffe3a0",
                    3.4,
                    0.86,
                )
            for j in range(49):
                xx = g.uniform(-340, 341)
                yy = g.uniform(-91, 78)
                oval(xx, yy, 6 + 3 * sin(j), 3, "ffcc5b")
            for j in range(19):
                xx, yy = (
                    (-215 + g.uniform(-90, 130), g.uniform(-61, 70))
                    if j < 10
                    else (g.uniform(85, 295), g.uniform(-61, 70))
                )
                with move(xx, yy, 1, rot=g.uniform(-21, 21)):
                    if j < 10:
                        rect(-48, -26, 93, 57, vert(-6, 29, "b6442a", "581621"), 1, 5)
                        rect(-48, -26, 93, 28, vert(-26, 1, "e8734f", "9c3029"), 1, 6)
                        line(-36, -23, 27, -23, "ffd19a", 2, 0.9)
                    else:
                        rect(-29, -27, 71, 54, vert(-19, 28, "ffd78c", "ac471a"), 1, 12)
                        rect(-28, -27, 66, 29, "ffd069", 1, 14)
                        for z in range(11):
                            dot(
                                g.uniform(-23, 29),
                                g.uniform(-22, 3),
                                2 + 2 * g.random(),
                                "dd7832",
                            )
            for j in range(41):
                x1 = g.uniform(-131, 98)
                y1 = g.uniform(-93, 87)
                with move(x1, y1, 1, rot=j * 48):
                    oval(0, 0, 14, 9, "38773a")
                    oval(1, -3, 12, 6, "65a33e")
                    line(-12, 0, 12, -3, "ccd861", 2)
        if detail:
            xx, yy, gap = chop(t)
            for i in range(9):
                dx = (i - 5) * 5.1
                z = xx + dx
                end = 42 - 13 * cos(t * 4 + i * 0.45)
                pts = [
                    (z, yy - 2),
                    (
                        z - 46 * sin(t + 2 * i),
                        0.56 * yy,
                        z + 51 * cos(2 * t + i),
                        end,
                        z + 22 * cos(i * 3),
                        end,
                    ),
                ]
                curve(pts, "aa4e1c", 6.3, 0.55)
                curve(pts, "fff1bd", 4.4, 0.99)
                curve(
                    [(z - 13, yy - 2), (z - 10, yy - 14, z + 5, yy + 9)], "ffde8a", 3.3
                )
            for sg in [-1, 1]:
                x0 = xx + sg * gap * 0.33
                y0 = yy + sg * gap * 0.71
                x1 = xx + 919
                y1 = yy - 338 + sg * 39
                line(x0 - 21, y0 + 7, x1, y1, "77321e", 15)
                line(x0 - 21, y0 + 5, x1, y1 - 4, "ffd071", 5)
                line(x0 + 94, y0 - 37, x1, y1, "7d2c1a", 18)
                line(x0 + 94, y0 - 42, x1, y1 - 3, "e88843", 6)
                for j in range(3):
                    line(
                        x0 + 253 + 11 * j,
                        y0 - 100 - 4 * j,
                        x0 + 259 + j * 11,
                        y0 - 86 - j * 4,
                        "f4d786",
                        3,
                    )
            for i in range(3):
                f = (t * 1.56 + 0.31 * i) % 1
                dot(
                    xx + i * 11 - 14,
                    lerp(yy + 19, 26, f * f),
                    4.5,
                    "ffde82",
                    e(t, 0.65, 1.5),
                )
            oval(64, 35, 23 + 17 * sin(t * 7), 5, "ffe290", 0.79, 2)
    soupsteam(x, y, s, t)


def soup(t):
    if t < 2.65:
        under(8)
        sig = 1 - e(t, 0.37, 2.67)
        rect(248, 25, 335, 20, "311d23", 1, 4)
        rect(323, 42, 166, 108, "572c27")
        with move(406, 122, 0.331 + sig * 0.015):
            family(t)
            swallow(-143, -58, 1.65, t, 0, 0, 0, 1, 1, 25 + 7 * sin(t * 4))
        glow(1437, 351, 382, "ffb841", 0.46)
        rect(0, 320, 1600, 630, vert(344, 821, ("2c263b", 0), "291927"), 0.78)
        person(
            470,
            433 - 17 * sin(2 * t),
            1.47,
            t,
            -8 + 19 * e(t, 0.22, 1.99),
            0.84 - 0.61 * e(t, 0.38, 1.72),
            0.58 + 0.43 * e(t, 1.1, 2.5),
            194,
            False,
        )
        rect(0, 732, 1600, 204, vert(731, 894, "da8140", "91422a", "743735"))
        with move(1180, 821, 0.51, 0.203, rot=1):
            page(t, 0, 0, 16, False)
        bowl(496, 724 - 12 * (1 - e(t, 0.3, 0.8)), 0.55, t)
    else:
        wood(t)
        with move(-147, 342, 0.59, 0.46, rot=-11):
            page(t, 0, 0, 16, False)
        sc = 1.16 + 0.13 * e(t, 2.6, 5.9)
        bowl(837, 551, sc, t - 2.65, True)
        if t > 5.49:
            rect(0, 0, 1600, 900, "fff0d5", e(t, 5.49, 6) * 0.65)


def answer(t):
    wood(t)
    a = e(t, 0, 4.8)
    with move(-92 - 113 * a, 458, 0.63):
        bowl(12, 49, 1, t)
    with move(858 - 102 * a, 458, 0.956 + 0.111 * a, rot=-3 + 3 * a):
        page(t, e(t, 0.53, 1.55), e(t, 1.13, 3.18), 19 * (1 - e(t, 0.8, 1.48)), False)
        spray(t - 0.67, 540, -2)
    glow(1270, 95, 408, "ffbb4c", 0.22)
    if t < 0.58:
        rect(0, 0, 1600, 900, "fff0d5", (1 - e(t, 0, 0.58)) * 0.65)
    if t > 4:
        z = e(t, 4, 5)
        with fog(z):
            riverside(t - 5, "wall", ship(t - 5, False))


def nightview(t):
    riverside(t, "wall", ship(t, False))
    motes(t, 1)
    for side in (1, -1):
        x = 137 if side == 1 else 1463
        line(x, -3, x, 148 + 17 * cos(t * 0.82), "341525", 6)
        lantern(x, 169 + 17 * cos(t * 0.82), 1.63, t, 1, 1)
        glow(x, 166 + 17 * cos(t * 0.82), 131, "ff903d", 0.21 + 0.04 * cos(t * 1.9))


def finale(t):
    nightview(t)
    a = e(t, 0.97, 2.35)
    glow(785, 105, 585, "10132e", 0.52 * a, 0.34)
    text("听见南京", 793, 163 + 11 * (1 - a), 138, "301f27", True, a * 0.67, True)
    text("听见南京", 790, 158 + 11 * (1 - a), 138, "fff4c8", True, a, True)
    rect(1121, 61, 54, 79, "b63a28", a, 6)
    for i, c in enumerate("金陵"):
        text(c, 1148, 101 + 33 * i, 33, "fffbcf", True, a, True)
    if a > 0.01:
        for j in (-1, 1):
            line(787 + j * 191, 213, 787 + j * 261, 213, "ffc572", 2, a)
        text("一城入书", 788, 228, 43, "ffebad", True, a)
