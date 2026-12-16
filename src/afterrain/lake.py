"""Bookends on West Lake and a winter interval on the Bai Causeway."""

from math import cos, exp, pi, sin

import film as f
from film import (
    RNG,
    cached,
    clip,
    dot,
    draw,
    glow,
    lin,
    line,
    move,
    oval,
    path,
    poly,
    rect,
    smooth,
    vert,
)
from finish import label, seal

from .look import caption, lights, ridges, script, shimmer, sky, specks


def pavilion(x, y, z, night=False):
    with move(x, y, z):
        roof = "0f2934" if night else "143f40"
        wood = "743528" if night else "85432c"
        for i in (-1, 1):
            rect(50 * i - 4, -73, 8, 74, wood)
            rect(19 * i - 4, -73, 8, 74, wood)
            rect(20 * i - 1, -69, 1.6, 59, "ffdc80", 0.85)
        rect(-23, -65, 46, 63, vert(-61, -3, "ff8631", "fff083", "f69232"), 0.96 if night else 0.47)
        for i in range(8):
            rect(-23 + 6 * i, -65, 1.6, 62, roof)
        rect(-59, -75, 118, 12, wood)
        rect(-61, -65, 122, 3, "e19d4d")
        for j in range(2):
            with move(0, -70 - j * 32, 1 - j * 0.23):
                poly(
                    [
                        (-104, -20),
                        (-53, 2, -13, -35, 0, -57),
                        (15, -34, 55, 1, 104, -20),
                        (88, -4, 71, 2, 46, 0),
                        (-49, 0),
                        (-77, 0, -86, -6, -104, -20),
                    ],
                    roof,
                )
                poly(
                    [(-103, -21), (-53, 0, -15, -34, 0, -57), (17, -34, 58, 1, 104, -21)],
                    "efbc78",
                    0.85,
                    2,
                )
                for sg in (-1, 1):
                    for i in range(8):
                        poly([(0, -52), (sg * 14, -21, sg * (4 + 10 * i), -5)], "d19754", 0.32, 1.8)
                rect(-53, -3, 106, 4, "b5542c")
        dot(0, -151, 6, "f8c750")
        line(0, -151, 0, -175, roof, 2)
        rect(-65, -6, 130, 8, roof)
        for i in range(-6, 7):
            rect(i * 10, -25, 2, 22, roof)
        rect(-63, -24, 126, 4, wood)
        for i in (-1, 1):
            line(i * 64, -69, i * 64, -54, wood, 2)
            oval(i * 64, -51, 7, 10, "f24b21")
            if night:
                glow(i * 64, -49, 42, "ffb032", 0.8)
        if night:
            glow(0, -34, 91, "ffc34b", 0.51)


@cached
def causeway(night):
    q = RNG(399)
    col = "0e2f43" if night else "346459"
    for i in range(4):
        x = i * 187
        poly(
            [
                (x, 205),
                (x, 164),
                (x + 93, 120, x + 188, 164),
                (x + 188, 205),
                (x + 156, 205),
                (x + 151, 139, x + 42, 139, x + 37, 205),
            ],
            col,
        )
        poly([(x, 163), (x + 93, 119, x + 188, 163)], "ffb668" if night else "dcc99c", 1, 4)
        for j in range(17):
            y = 164 - 22 * sin(j / 16 * pi)
            rect(x + j * 11.73, y - 11, 2, 12, col)
        poly([(x, 153), (x + 93, 109, x + 188, 153)], col, 1, 2)
    for x in list(range(4, 58, 7)) + list(range(578, 1241, 7)):
        y = 161 + 9 * sin(x * 0.7)
        r = q.uniform(13, 40)
        f.foliage(x, y, r, col, "438675" if not night else "275062", q, 21)
        rect(x - 5, 165, 12, 44, col)
    pavilion(843, 156, 0.89, night)


def bank(t, night=False):
    y = 536 if not night else 555
    speed = 1 if not night else -0.44
    z = 0.853 + 0.018 * t * speed
    cx = 1124 - 19 * t * speed
    f.leifeng(night, x=cx - 505 * z, y=y - 499 * z, w=1040, h=560, z=z)
    f.isle(
        14,
        *(["0c2435", "143f4a", "33565b"] if night else ["1a5452", "326650", "c8bd54"]),
        x=-72 - 13 * t,
        y=y - 87,
        w=2100,
        h=112,
        z=0.826,
    )
    causeway(night, x=-203 - 20 * t, y=y - 128, w=1240, h=210, z=0.63)
    if night:
        lights(t, y)
    else:
        glow(687, 454, 651, "fff3bd", 0.51, 0.17)
        glow(1323, 406, 528, "fff8bc", 0.22, 0.34)
        glow(476, 331, 550, "ffeaa2", 0.3)
    return y


@cached
def bloompatch(seed):
    q = RNG(seed)
    for j in range(42):
        f.pad(
            q.uniform(118, 1024),
            157 + q.uniform(0, 139),
            q.uniform(0.41, 1.13),
            q.uniform(-7, 7),
            j + seed,
            j % 3 == 1,
        )
    for j in range(8):
        f.lotus(
            q.uniform(146, 1016), q.uniform(96, 172), q.uniform(0.34, 0.68), j * 0.61, j % 3 == 0
        )


def boat(x, y, z, t, night=False, lamp=False):
    # Refract independently drawn horizontal strips in the lake.
    if z > 0.5:
        sk = f.sk
        canvas = f.C
        k = f.S * z
        surface = sk.Surface(round(498 * k), round(165 * k))
        f.C = surface.getCanvas()
        f.C.clear(0)
        f.C.scale(k, k)
        f.rowboat(305, 151, 1, t, night, lamp)
        f.C = canvas
        image = surface.makeImageSnapshot()
        with move(x, y, z, -z * 0.84):
            for j in range(41):
                r = j / 41
                v = 146 - 3.61 * j
                offset = (sin(j * 1.47 + 2.74 * t) + 0.64 * cos(j * 1.32 - t * 4.3)) * (4 + 17 * r)
                px = sk.Rect.MakeXYWH(0, (v + 2.3 * sin(j + t)) * k, 498 * k, k * 4.05)
                dst = sk.Rect.MakeXYWH(-305 + offset, v - 154, 498, 4.34)
                f.C.drawImageRect(image, px, dst, f.samp, sk.Paint(Alphaf=0.49 * (1 - r) ** 0.71))
    f.rowboat(x, y, z, t, night, lamp)


def dawn(t):
    x = 541 - 27 * t
    sky(t, ("4593aa", "b3d7c7", "fff1c3", "ffd88b"), x, 353 - 7 * t, 70 + 1.2 * t)
    ridges(
        t,
        [
            (321, 106, "b1c5b5", "ffeecb"),
            (395, 112, "7eaaa1", "f6eac4"),
            (442, 116, "508781", "c7d8be"),
            (493, 63, "2c686b", "87ab88"),
        ],
    )
    f.birds(t, 495, 279, 0.68, 7, "355550", 0.89)
    y = bank(t)
    rect(0, y, 1600, 921 - y, vert(y, 908, "bdd6ae", "6aad9c", "258a83", "075060"))
    f.water(y, t * 0.76, x, 0.9, 0.81, 0, 1.04)
    shimmer(t, y, x, 439, 248)
    boat(1304 + t * 24, 578 + 2 * t, 0.43, t + 4)
    boat(193 + t * 103, 679 + 8 * t, 1.05 + t * 0.056, 1.16 * t)
    f.ripple(834, 828, t - 0.14, 411, 0.128, "ffffde", 0.84, 0.7)
    for j in range(2):
        bloompatch(
            24 + j, x=1344 - t * 81 + 466 * j, y=560 + 112 * j, w=1116, h=371, z=0.75 + j * 0.46
        )
    for j in range(3):
        xx = 241 - j * 156 - t * 88
        f.pad(xx, 839 + j * 43, 1.37 + j * 0.36, 8 * sin(j + t), 82 + j, True)
    f.lotus(1249 + 71 * t, 809 + 16 * sin(t), 0.85, t, True)
    f.pad(1327 + 54 * t, 909, 1.41, 4, 61, False)
    f.lotus(112 - 77 * t, 771 + 31 * t, 1.39, t)
    f.willow(1710 - 27 * t, -106, -1.07, t * 0.72, 614, 11)
    f.willow(34 - 81 * t, -124, 0.91, t, 146, 11)
    glow(405, 415, 570, "ffe199", 0.18)
    specks(t, 183, 51)
    k = smooth((t - 0.47) / 0.65) * smooth((5.33 - t) / 0.56)
    if k > 0:
        label("江 南 忆", 237, 105, 1, 26, "173837", k, 3, False, 0, 0.36)
        line(377, 95, 477, 95, "234541", 1.2, 0.65 * k)
        script("最忆是杭州", 218, 220, 99, k, "102e30", False, 2)
        seal(763, 173, 0.96, k, "乐天")


def moonpath(d):
    # Both views use the same disc through the final dissolve.
    v = max(-d - 0.42, 0) ** 2
    return 841 + 8 * d + 12.31 * v, 158 - 3 * d - 3.08 * v, 105 - 1.61 * v


def pools(t, align=False):
    # A sideways tracking move lets three rings of lanterns enter in succession.
    sx, sy, r = moonpath(t - 4.5)
    if align:
        u = smooth((t - 0.12)/3.47)
        sx = 634 + (805 + 8*t - 634)*u
        sy = (176.5 - 5*t)*(1-u) + (171.5-3*t)*u
        r = 68 + 37*u
    sky(t, ("07152e", "1c4064", "536888", "f3a879"), sx, sy, r, True)
    ridges(
        t,
        [
            (234, 74, "506381", "c49d91"),
            (302, 73, "374f72", "96a3a5"),
            (347, 61, "163950", "577584"),
        ],
    )
    y = 418
    f.isle(77, "0a2638", "12364d", "356164", x=-71 - 21 * t, y=329, w=2100, h=111, z=0.86)
    lights(t, y)
    rect(0, y, 1600, 490, vert(y, 930, "38647e", "163e64", "08223b"))
    f.water(y, t * 0.75, sx, 1.14, 0.87, 1, 0.79)
    shimmer(t, y, sx, 314, 200, 0.86)
    boat(910 + t * 37, 462, 0.42, t + 3, True, True)
    for j, (x, yy, s) in enumerate([(333, 496, 0.61), (948, 615, 0.94), (1720, 762, 1.54)]):
        X = x - 83 * s * t
        f.stone(X, yy, s, t + 0.53 * j)
        f.ripple(X, yy + 18 * s, t - [0.19, 1.21, 2.57][j], 197 * s, 0.165, "ffe3a2", 0.89, 0.5)
    f.willow(1796 - 71 * t, -137, -0.83, t, 134, 10, 1)
    specks(t, 93, 70, True)
    caption(t, 4.5, "三潭印月")


def returning(t):
    sx, sy, r = moonpath(t)
    sky(t, ("07132b", "14355d", "436382", "d89368"), sx, sy, r, True)
    ridges(
        -t * 0.65,
        [
            (337, 86, "506281", "ccac90"),
            (398, 83, "304c69", "89959e"),
            (447, 98, "203c57", "54747c"),
            (497, 73, "102c47", "225572"),
        ],
    )
    y = bank(t, True)
    rect(0, y, 1600, 387, vert(y, 926, "6e8292", "1e5367", "08233e"))
    f.water(y, t * 0.69, sx, 1.07, 0.881, 1, 1.12)
    shimmer(t, y, sx, 320, 256, 0.78)
    f.rowboat(1308 - 11 * t, 586, 0.41, t + 3, True, True)
    boat(227 + t * 48, 703 + 4 * t, 1.22 - 0.029 * t, t, True, True)
    f.willow(-75 - t * 28, -141, 1.08, t, 134, 11, 1)
    f.willow(1730 + 8 * t, -121, -0.91, t, 755, 9, 1)
    specks(t, 392, 99, True)
    f.ripple(sx, 810, t - 5.29, 413, 0.165, "fff6bf", 1.18)
    a = smooth((t - 0.51) / 0.91)
    glow(325, 226, 531, "04162c", 0.46 * a, 0.55)
    label("白居易  ·  忆江南", 210, 126, 1, 25, "ffe9b9", a, 4, False, 0.48)
    script("何日更重游", 190, 244, 88, a, "fff0c6", True, 0)
    label("？", 627, 235, 0, 74, "fff0c6", a, 0, False, 0.44)
    b = smooth((t - 2.1) / 0.88)
    with move(229, 314 + 10 * (1 - b)):
        seal(14, -14, 0.91, b)
        line(54, -13, 109, -13, "edc991", 1.3, b)
        label("HANGZHOU", 134, 0, 3, 32, "ffebb5", b, 8.6, False, 0.51)


def cause(x):
    u = x / 2048
    z = 1.79 - 1.41 * u
    return 865 - 450 * u - 138 * sin(pi * u), z


def curb(x, side):
    y, z = cause(x)
    return y + 62 * side * z


def base(x):
    return 1160 - 0.333 * x


@cached
def viaduct():
    q = RNG(71)

    def arch(r):
        return [
            (
                1097 + r * cos(a * 0.01 * pi),
                base(1097 + r * cos(a * 0.01 * pi)) - 0.926 * r * sin(pi * 0.01 * a),
            )
            for a in range(101)
        ]

    p = path(
        [(x, curb(x, 1)) for x in range(0, 2101, 10)]
        + [(2100, base(2100))]
        + arch(258)
        + [(0, 1160)]
    )
    shadow = path([(0, 1159), (0, 1390), (2100, 670), (2100, base(2100))] + arch(258))
    draw(shadow, lin(1472, 661, 1543, 864, ("25455b", 0.74), ("486b7c", 0.45), ("517489", 0)), 0.91)
    with clip(shadow):
        for j in range(1363):
            x = q.uniform(300, 2130)
            y = q.uniform(469, 1067)
            oval(x, y, q.uniform(1, 17), q.uniform(0.56, 2.14), "fff7dc", 0.19)
    poly(
        [
            (859, base(855) - 67),
            (937, 801, 1026, 711),
            (1060, 605, 1350, 697, 1356, 708),
            *arch(260),
        ],
        "22374b",
    )
    draw(p, lin(512, 842, 1501, 605, "283c54", "52667c", "96a9b5"))
    with clip(p):
        for j in range(27):
            yy = 1159 - j * 19
            line(0, yy, 2160, yy - 719, "243949", 1.9, 0.84)
            line(0, yy + 2, 2160, yy - 717, "cbd7d7", 1.26, 0.36)
            for k in range(42):
                x = 52 * k + (j % 2) * 24
                v = yy - 0.333 * x
                rect(
                    x, v - 18, 52, 16, "152f40" if q.random() < 0.5 else "d3e5e9", q.random() * 0.14
                )
                line(x, v, x, v - 18, "132e46", 1.51, 0.74)
        poly(arch(261) + arch(305)[::-1], "485869")
        for j in range(0, 101, 3):
            line(*arch(258)[j], *arch(303)[j], "adc2cb", 2.2, 0.61)
        poly(arch(304), "2b4359", 1, 3)
        poly(arch(261), "dbe3dc", 0.69, 3)
        for j in range(2270):
            x = q.uniform(0, 1980)
            y = q.uniform(curb(x, 1), base(x))
            oval(x, y, q.uniform(1, 16), q.uniform(1, 4), "153146", 0.14)
    xs = list(range(0, 2101, 10))

    def edge(side):
        return [(x, curb(x, side)) for x in xs]

    poly(edge(-1) + edge(1)[::-1], lin(872, 443, 921, 745, "fffcf9", "d9e6ec", "a9c1d8"))
    poly([(x, curb(x, 1) + 21 * cause(x)[1]) for x in xs], "2e4159", 1, 7)
    poly([(x, curb(x, 1) + 8 * cause(x)[1]) for x in xs], "748799", 1, 16)
    poly(edge(1), "f4f6f4", 1, 11)
    for j in range(936):
        x = q.uniform(25, 2016)
        y, z = cause(x)
        y += q.uniform(-54, 54) * z
        oval(x, y, q.uniform(3, 22) * z, q.uniform(0.72, 3.8) * z, "7695ab", q.uniform(0.03, 0.19))
    for i in range(3):
        for j in range(45):
            x = 241 + j * 33 + i * 96
            y, z = cause(x)
            oval(
                x,
                y + z * ((-1) ** j * 4 + (i - 1) * 26),
                8 * z,
                2.67 * z,
                "4e6979",
                q.uniform(0.11, 0.3),
            )


@cached
def rail(side):
    xs = list(range(0, 2091, 10))
    for a, h, color in [(41, 9, "394e61"), (49, 8, "6a7c8e"), (56, 6, "f8fafb"), (8, 9, "637787")]:
        p = [(x, curb(x, side) - cause(x)[1] * a) for x in xs]
        poly(p, color, 1, h)
    x = 34
    while x < 2100:
        y = curb(x, side)
        z = cause(x)[1]
        with move(x, y, z):
            rect(-9, -69, 18, 74, lin(-9, 0, 9, 0, "cddde5", "93abbd", "485d6e"))
            rect(-13, -13, 26, 17, "7793a5")
            rect(-15, -15, 30, 6, "e6f3f9", 1, 2)
            rect(-12, -69, 24, 8, "526576")
            oval(0, -77, 11, 14, "88a3b6")
            oval(-2, -83, 13, 8, "fbfcf9")
        x += 104 * z


@cached
def snowbank():
    q = RNG(601)
    with move(1283, 229, 0.771):
        for j in range(7):
            w = 23 - j * 2.04
            h = j * (-24)
            rect(-w, h - 25, 2 * w, 27, lin(-w, h, w, h, "9c6051", "694b4b", "382f3f"))
            for i in (-0.6, 0, 0.6):
                rect(w * i - 1.41, h - 18, 3, 11, "2a282d")
            poly(
                [(-w * 1.6, h - 26), (0, h - 35), (w * 1.6, h - 26), (w, h - 21), (-w, h - 21)],
                "334755",
            )
            poly([(-w * 1.6, h - 27), (0, h - 35), (w * 1.6, h - 27)], "fff9f2", 1, 2.5)
        line(0, -171, 0, -215, "433e43", 2.1)
        for j in range(8):
            dot(0, -182 - 3 * j, 4 - j * 0.41, "623f3c")
    for x in range(0, 2166, 6):
        y = 357 - 134 * exp(-(((x - 1284) / 237) ** 2)) + 10 * sin(x * 0.019)
        r = q.uniform(9, 36)
        rect(x, y, 11, 408 - y, "516479")
        oval(x, y, r, r, "6b7d8c")
        oval(x, y - 7, r * 0.92, r * 0.84, "bdced2")
        oval(x, y - 11, r * 0.88, r * 0.67, "edf0ed")
    for j in range(656):
        x = q.uniform(0, 2151)
        y = 368 - 113 * exp(-(((x - 1287) / 249) ** 2)) + q.uniform(-21, 61)
        r = q.uniform(4, 25)
        oval(x, y, r, r, "59748a")
        oval(x, y - 5, r * 0.91, r * 0.59, "cedcde")
    for j in range(172):
        x = q.uniform(0, 2151)
        y = 355 - 111 * exp(-(((x - 1287) / 249) ** 2)) + q.uniform(15, 108)
        h = q.uniform(33, 79)
        if abs(x - 1283) < 51:
            y += 35
        line(x, y, x + 2, y - h, "31465a", 1.41)
        for k in range(4):
            w = (0.264 - 0.052 * k) * h
            v = y - (0.19 + 0.21 * k) * h
            poly([(x - w, v), (x + 2, v - h * 0.39), (x + w, v), (x, v - 2)], "40556a")
            poly(
                [(x - w, v - 3), (x + 2, v - h * 0.39), (x + w, v - 3), (x, v - 0.16 * h)], "e2edf1"
            )
    for j in range(28):
        x = j * 78 + q.uniform(-27, 23)
        rect(x - 27, 381, 60, 25, "ebd8c0")
        poly([(x - 43, 384), (x - 25, 364), (x + 28, 364), (x + 41, 384)], "414f5c")
        poly([(x - 43, 380), (x - 25, 363), (x + 28, 363), (x + 41, 380)], "fff7ee")
        for k in range(4):
            rect(x - 17 + k * 13, 386, 8, 15, "c3803e")
    rect(0, 402, 2190, 24, "8596a4")
    rect(0, 403, 2190, 5, "fffadf")


@cached
def plum():
    q = RNG(42)
    limbs = [
        [(0, 81), (147, 197, 248, 114, 369, 187), (461, 232, 489, 273, 701, 212)],
        [(86, 126), (162, 134, 207, 80, 219, 34), (325, 92, 374, 147)],
        [(143, 151), (229, 261, 235, 319, 422, 327), (562, 346, 574, 402)],
        [(354, 185), (443, 157, 489, 89), (554, 115, 586, 161)],
    ]
    for j, b in enumerate(limbs):
        poly(b, "162f42", 1, [25, 13, 12, 8][j])
        with move(0, -7):
            poly(b, "f8f7f5", 0.94, [13, 7, 7, 4][j])
    for x, y in [
        (599, 241),
        (351, 331),
        (488, 347),
        (407, 155),
        (275, 171),
        (493, 244),
        (127, 131),
        (239, 283),
        (542, 127),
        (209, 72),
    ]:
        for k in range(5):
            dx = q.uniform(-12, 117)
            dy = q.uniform(-96, 52)
            poly([(x, y), (x + dx * 0.8, y + dy * 0.17, x + dx, y + dy)], "3d2735", 1, 3)
            for j in range(3):
                X = x + dx + q.uniform(-11, 11)
                Y = y + dy + q.uniform(-11, 11)
                r = q.uniform(3, 7.2)
                for i in range(5):
                    dot(
                        X + cos(i * 1.257) * r,
                        Y + sin(i * 1.257) * r,
                        r,
                        q.choice(["f34856", "cd2038", "f56a7a"]),
                    )
                dot(X, Y, r * 0.65, "ffcc65")
                if j % 2:
                    oval(X, Y - 1.67 * r, r * 1.6, r * 0.63, "fff9fa")


def snow(t):
    sky(t, ("899cae", "f6decf", "fff1d3", "c1d6dd"), 634, 204 - 5 * t, 68)
    ridges(t, [(252, 75, "9eaebe", "f8f4e9"), (318, 84, "95a6b3", "cfdde0")])
    snowbank(x=-122 - 13 * t, y=-10, w=2200, h=450)
    glow(604, 333, 601, "fff5dd", 0.68, 0.56)
    rect(0, 395, 1600, 550, vert(395, 925, "d7e4e1", "8dabbf", "3c5e78"))
    f.water(395, 0.32 * t, 600, 0.29, 0.71, 0, 0.62)
    glow(673, 473, 443, "fffbe4", 0.52, 0.26)
    X = -108 - 48 * t
    with move(X, 0):
        viaduct(w=2150, h=1270)
        rail(-1, w=2130, h=1068)
        x = 713 + 77 * t
        y, z = cause(x)
        oval(x, y + 3, 34, 6, "485970", 0.33, 0, 3)
        # Tangent to the snow path at each footfall.
        with move(x, y + 4, 2.01, rot=-14 + 1.16 * t):
            with move(-850, -f.crest(850) + 3.1):
                f.walker(850, 1, t, 1, 38.3, 0.16, "rose", "d53021")
        rail(1, w=2130, h=1068)
    plum(x=-138 - t * 66, y=-78 - t * 15, w=802, h=527, z=1.22)
    flakes(t)
    caption(t, 5.5, "断桥残雪", 1)


def flakes(t):
    q = RNG(422)
    for j in range(628):
        z = q.uniform(0.33, 1.58)
        x = (q.uniform(-100, 1730) - t * 38 * z + 26 * sin(j + t * z)) % 1672 - 36
        y = (q.uniform(-43, 987) + t * 107 * z) % 980 - 41
        dot(x, y, z * z * 1.74, "fffefa", q.uniform(0.41, 0.97), 0, z * 1.47 if z > 1.39 else 0)
