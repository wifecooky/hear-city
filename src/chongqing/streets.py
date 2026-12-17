"""A false ground floor, the passing monorail, the lane and the table."""

from math import cos, pi, sin
from random import Random

from ink import clip, dot, glow, lin, line, move, oval, path, poly, rect, text, vert

from hotpot import rolling, steam_threads
from railway import cars, concrete, rail_cam
from scenery import (
    E,
    box,
    coral,
    cream,
    gold,
    housing,
    inkblue,
    lamp,
    layer,
    letter,
    navy,
    rail,
    ridge,
    ship,
    sky,
    skyline,
    strip,
    tree,
    wires,
)
from traveller import back, step_point, walk


def cab(x, y, s=1):
    with move(x, y, s):
        oval(0, 1, 63, 5, navy, 0.41)
        poly(
            [
                (-55, -8),
                (-52, -25),
                (-36, -28),
                (-25, -44),
                (15, -45),
                (34, -29),
                (53, -24),
                (59, -8),
            ],
            "ffa919",
        )
        poly([(-32, -29), (-23, -41), (13, -41), (29, -28)], "263c48")
        line(-6, -43, -6, -27, "d27a24", 3)
        rect(-12, -48, 17, 5, "fff5b4")
        rect(-52, -17, 104, 4, "2b3e4a")
        for i in [-34, 36]:
            dot(i, -8, 10, navy)
            dot(i, -8, 4, "9da598")
        dot(51, -21, 4, "fff8c1")
        dot(-49, -21, 4, coral)


def walker(x, y, s, t, idx):
    sig = -1 if idx % 4 == 0 else 1
    hue = ["a84a30", "304550", "456f6b", "efb762", "294456", "863c35"][idx % 6]
    phase = 2 * pi * t * (0.89 + 0.047 * (idx % 3))
    with move(x, y, s * sig, s):
        oval(0, 0, 12, 2, "40232a", 0.3)
        for i in [-1, 1]:
            v = phase + (0.5 - 0.5 * i) * pi
            dx = 6.38 * sin(v)
            h = 4 * max(0, cos(v))
            line(0, -21, dx * 0.5 + 2 + h * 0.55, -12 - h * 0.4, inkblue, 4.6)
            line(dx * 0.5 + 2 + h * 0.55, -12 - h * 0.4, dx, -2 - h, inkblue, 3.8)
            line(dx - 1, -1 - h, dx + 3, -1 - h, navy, 2)
        with move(0, -20 + abs(sin(phase))):
            line(1, -17, 1, 1, hue, 10)
            line(-1, -13, -1 - 5 * sin(phase), 1, inkblue, 3.5)
            dot(1, -24, 6, "1b2535")
            oval(5, -23, 2.2, 3.8, "dea06f")
            if idx % 3 == 1:
                rect(-9, -12, 5, 10, "79402a", 1, 1.5)


def lift_gap(t):
    return 0.0 + 873 * E(0.64, 2.57, t)


def lift(t):
    k = E(2.7, 7.26, t)
    zoom = 1 + 0.34 * E(0.5, 5.5, t)
    sky(t, 1005, 283, 0, 0.27)
    with move(0, -490 * k):
        ridge(t, 438, 50 * k)
        skyline(-90, 580, 1920, 338, 12, 0, 0.64)
    with (
        move(850 - 156 * E(2.31, 4.87, t) - 239 * E(6.2, 7.82, t), 340 - 823 * k, zoom),
        move(-800, -340),
    ):
        # Two levels of roads, separated vertically. The upper crossing stays anchored to the roofs.
        housing(421, 240, 144, 1290, 33)
        housing(511, 334, 168, 1290, 12)
        housing(754, 443, 157, 1519, 25)
        housing(868, 107, 159, 1510, 5)
        housing(1019, 10, 291, 1600, 4)
        housing(-70, -260, 526, 1976, 74)
        housing(1100, -70, 420, 1907, 11)
        housing(1500, 140, 220, 1480, 13)
        rect(495, 1374, 657, 246, "354553")
        for j in range(2):
            y = 1250 - j * 273
            rect(-10, y, 1860, 83, "213943")
            rect(-10, y, 1860, 16, "c0a078")
            rect(-10, y + 28, 1860, 16, "61514a")
            for u in range(-100, 1850, 248):
                rect(u + 8, y + 49, 31, 700, "334752")
                rect(u + 10, y + 49, 9, 700, "bb8966")
            for m in range(3):
                x = (m * 633 + 400 + (t - 5) * (242 - 44 * m) + j * 181) % 1899 - 140
                cab(x, y, 1.11 - 0.18 * j)
            rail(0, y - 14, 1600, 14, "424047", 65)
        for x in [286, 1050]:
            housing(x, 367, 204, 1212, x)
            tree(x + 38, 373, 0.59, x)
        rail(0, 423, 1600, 40, "2a4249", 48)
        for i in range(12):
            walker(
                (i * 327 + (36 + 3 * (i % 3)) * t * (-1 if i % 4 == 0 else 1)) % 1738
                - 50,
                465,
                1.21 + 0.07 * (i % 3),
                t + 3 * i,
                i,
            )
        rect(0, 465, 1600, 42, "9e6e55")
        rect(0, 466, 1600, 11, "f4b975")
        for i in range(0, 1600, 121):
            line(i, 476, i + 34, 504, navy, 6)
        for i in range(5):
            line(1284, 90 + 27 * i, 976, 465, "543c36", 3)
        for i in range(4):
            line(300, 87 + i * 53, 562, 467, "503c37", 3)

        for j in [-1, 1]:
            with move(800, 0, j, 1):
                tree(575, 639, 0.79, 50 + 3 * j)
                rect(470, 632, 247, 23, "3f3539")
                rect(470, 633, 242, 7, "d08959")
                for a in [489, 625]:
                    line(a, 654, a + 67, 703, "3f3738", 9)
                    line(a + 67, 703, a + 67, 653, "3f3738", 8)
                rail(470, 590, 240, 44, navy, 41)
    elev = E(3.35, 5.9, t)
    deck = 714 - 1085 * elev
    rect(
        -30,
        deck,
        1660,
        435 - 399 * E(3.3, 4.71, t),
        vert(deck, deck + 210, "fed293", "bc7855"),
    )
    for j in range(-6, 8):
        xx = 700 + j * 193
        line(
            xx, deck, xx + j * 60, deck + 415 - 390 * E(3.3, 4.71, t), "784340", 2, 0.46
        )
    rect(-30, deck, 1660, 16, "814839")
    roll = E(2.81, 4.45, t)
    rail(-100 - 808 * roll, deck - 191, 2770, 191, "20343b", 104)
    rect(-10, deck + 426 - 394 * E(3.3, 4.71, t), 1640, 21, inkblue)
    line(
        0,
        deck + 422 - 394 * E(3.3, 4.71, t),
        1600,
        deck + 422 - 394 * E(3.3, 4.71, t),
        "a35b36",
        6,
    )
    if 1.35 < t < 4.3:
        glow(797, 364, 516, "ffdc83", 0.18 * sin((t - 1.35) / 2.95 * pi))
    if t < 2.85:
        u = lift_gap(t)
        # Doors roll apart behind the traveller.
        for i in (-1, 1):
            with move(800 + i * u, 0, i, 1):
                rect(
                    0,
                    0,
                    904,
                    900,
                    lin(0, 0, 906, 0, "41202a", "983f32", "783133", "391f2c"),
                )
                for x in [9, 22, 632, 669, 700]:
                    rect(x, 0, 5, 900, "e8a851", 0.79)
                    line(x + 6, 0, x + 6, 900, "411b2a", 6)
                for x in range(72, 611, 54):
                    line(x, 275, x, 924, "f38f40", 2, 0.21)
                for x in range(0, 6):
                    a = 65 + x * 85
                    poly(
                        [
                            (a, 208),
                            (a + 42, 172),
                            (a + 85, 208),
                            (a + 42, 244),
                            (a, 208),
                        ],
                        "ffc16c",
                        0.34,
                        2,
                    )
        dy = -264 * E(0.89, 2.69, t)
        rect(0, dy - 40, 1600, 188, vert(0, 141, "241b2a", "513134"))
        rect(0, dy + 137, 1600, 8, "dfa359")
        rect(648, dy - 21, 304, 148, "c98240", 1, 13)
        rect(654, dy - 21, 292, 142, "281f2c", 1, 10)
        glow(786, dy + 65, 136, "ffbd55", 0.21)
        letter("22" if t >= 0.19 else "21", 779, dy + 90, 76, "ffcb66")
        poly([(854, dy + 66), (874, dy + 42), (894, dy + 66)], gold)
        line(282, dy + 87, 612, dy + 87, gold, 1)
        line(986, dy + 87, 1316, dy + 87, gold, 1)
    approach = E(0.87, 4.13, t)
    with move(-809 * roll, -1085 * elev):
        back(
            t,
            478 + 86 * approach,
            875 - 198 * approach,
            3.71 - 1.28 * approach + 0.55 * roll,
            9 * E(2.9, 4.7, t),
            sin(approach * pi),
        )


def carriage(x, y, head, t, idx):
    with move(x, y):
        shape = (
            [
                (-499, 0),
                (-499, -146),
                (-480, -159),
                (-61, -159),
                (-27, -157, -13, -131),
                (7, -87, 0, -43),
                (-4, -3),
                (-33, 4),
            ]
            if head
            else [
                (-499, 0),
                (-499, -140),
                (-478, -158),
                (-26, -158),
                (-6, -145),
                (-5, 0),
            ]
        )
        rect(-341, -170, 169, 20, "596d70", 1, 3)
        for i in range(14):
            rect(-330 + 11 * i, -168, 5, 6, "263644")
        rect(-470, -167, 85, 15, "586268", 1, 3)
        rect(-145, -165, 54, 9, "46565c")
        poly(shape, vert(-159, 0, "fff1c7", "e4dfc0", "a4bdaf"))
        with clip(path(shape)):
            rect(-501, -139, 510, 87, "155265")
            rect(-501, -62, 510, 35, "129b81")
            rect(-502, -31, 510, 6, "b4d786")
            rect(-502, -19, 510, 23, "27434b")
            for j in range(6):
                p = -485 + j * 73
                rect(
                    p,
                    -130,
                    62,
                    57,
                    lin(p, -136, p + 51, -73, "0c3445", "266276", "2b4657"),
                    1,
                    8,
                )
                if j in [1, 4]:
                    rect(p + 29, -139, 4, 115, inkblue)
                    for xx in (p - 4, p + 64):
                        line(xx, -137, xx, -24, "1b4950", 2)
                for k in range(1 + ((j * 43 + idx * 19) % 3 == 2)):
                    a = p + 15 + k * 29
                    b = -98 + 5 * cos(j * 319 + idx * 12 + k * 3) + 1.2 * sin(5 * t + j)
                    if j == 4 and idx == 0:
                        with move(a + 1, -58, 0.386):
                            from traveller import jacket

                            with clip(box(-48, -166, 112, 122)):
                                jacket(t, True, 0.13, 4)
                    else:
                        dot(a, b, 8, "132c3a")
                        rect(a - 4, b + 2, 8, 14, "142c37")
                        oval(a, b + 19, 13, 11, "122e3a")
                line(p + 50, -128, p + 50, -78, "c6a174", 1.55)
                line(p + 27, -127, p + 27, -121, cream, 1)
                dot(p + 27, -117, 3, "eee0be", 0.88, 1.6)
                if j in [1, 4]:
                    rect(p + 26, -132, 5, 113, "304b51")
                    rect(p + 18, -55, 5, 5, "f5c77d")
                    rect(p + 36, -55, 5, 5, "f5c77d")
                for off in (13, 28):
                    poly(
                        [
                            (p + off, -127),
                            (p + off + 9, -127),
                            (p + off - 8, -76),
                            (p + off - 17, -76),
                        ],
                        "c3e6d9",
                        0.16,
                    )
            rect(-502, -154, 452, 5, "fff8d7")
            rect(-501, -23, 462, 4, "e5cca4")
            rect(-501, -14, 468, 8, "2c3d48")
            for z in range(5):
                rect(-464 + 13 * z, -16, 7, 7, "091d28")
            # Light skims the glass as the car clears the station roof.
            spec = 3610 - 318 * t + idx * 509
            poly(
                [(spec, -151), (spec + 113, -151), (spec + 56, -42), (spec - 63, -42)],
                "fff5d8",
                0.18,
            )
            if head:
                poly(
                    [
                        (-52, -139),
                        (-12, -136),
                        (5, -96),
                        (-2, -57),
                        (-31, -62),
                        (-54, -77),
                    ],
                    "112838",
                )
                poly([(-18, -134), (-6, -96), (-13, -68), (-24, -70)], "86b6b1")
                line(-38, -86, -19, -110, "0a2630", 2)
                line(-47, -54, -9, -54, "ffcc7a", 1.7)
                letter("2", -82, -43, 18, "fff1bb")
                oval(-17, -41, 11, 6, "fff8ba")
                glow(-6, -41, 50, "ffdd69", 0.6)
            else:
                rect(-25, -150, 22, 138, "204250")
        rect(-510, -131, 12, 121, "172837")
        for j in range(4):
            rect(-509 + 3 * j, -122, 1, 107, "5d5f5b")


def rail_scene(t):
    cam = rail_cam(t)
    sky(t, 1142 - cam * 0.02, 228, 0, 0.16)
    ridge(t, 491, cam * 0.10)
    skyline(-cam * 0.14 - 330, 617, 2540, 340, 14, 0, 0.38)
    rect(0, 610, 1600, 400, vert(610, 978, "f8d491", "56949a"))
    for j in range(40):
        x = (j * 172.7 - cam * 0.32) % 1624
        y = 614 + 142 * sin(j * 354) ** 2
        line(x, y, x + 82, y, cream, 2, 0.52)
    with move(-cam, 0):
        concrete(cam)
        rect(-109, 259, 671, 244, "142331")
        for j in range(8):
            rect(45 + j * 64, 325, 28, 6, "fce2a7")
            glow(47 + j * 64, 330, 56, "ffac4a", 0.58)
        cars(t, cam, carriage)
        rect(447, 319, 175, 181, lin(447, 0, 622, 0, ("091d2c", 0.74), ("14253a", 0)))
        for i in range(4):
            x = 194 * i - 150
            housing(x, -31 + 115 * sin(i * 8), 198, 354 - 115 * sin(i * 8), 12 + i)
            housing(x, 525, 198, 540, 27 + i)
        rect(-35, 271, 662, 53, "6c5141")
        rect(-35, 278, 662, 30, "f4d1a1")
        rect(92, 243, 439, 73, "175647", 1, 5)
        rect(105, 252, 59, 54, "c3d14d", 1, 5)
        letter("2", 134, 292, 35, inkblue)
        letter("李 子 坝", 276, 294, 40, cream)
        letter("LIZIBA", 451, 291, 26, cream)
        rect(-35, 323, 470, 211, "805246")
        for j in range(-1, 9):
            x = 53 * j
            rect(x, 335, 45, 149, vert(335, 485, "243747", "264456", "152d38"))
            poly([(x + 16, 337), (x + 30, 337), (x, 425), (x, 389)], cream, 0.11)
            if j % 3:
                dot(x + 24, 426, 9, navy)
                rect(x + 15, 435, 19, 47, navy, 1, 6)
            rect(x + 1, 337, 3, 142, "edb971")
            line(x, 391, x + 48, 391, "976855", 6)
        rect(-42, 490, 519, 46, "5a5148")
        rect(-42, 499, 511, 8, "fed697")
        rect(450, 312, 22, 190, "413640")
        rect(469, 311, 10, 182, "f6c485")
        rect(-10, -44, 54, 980, "38424a")
        rect(14, -20, 17, 960, "966449")
        rect(34, 0, 6, 910, "fff1bf")
        for j in range(6):
            tree(249 * j, 875 + 17 * sin(j), 1.02, j)
        for j in range(14):
            x = 167 * j - 108 - cam * 0.17
            tree(x, 1024 - 61 * cos(8 * j), 1.05, j + 18)
    with move(-cam * 0.9, 0):
        wires(-48, t)
        tree(-8, 357, 1.32)


def cat(x, y, t):
    with move(x, y):
        poly(
            [(0, 0), (56, 8, 75, -18, 45, -21), (23 + 5 * sin(4 * t), -23, 36, -33)],
            "b75026",
            1,
            9,
        )
        oval(6, -19, 24, 24, "e28b37")
        oval(-3, -16, 13, 17, "fff0cb")
        for j in [-1, 1]:
            oval(j * 7, 0, 8, 4, cream)
        with move(-7, -41, rot=-7 - 9 * E(21, 23, t)):
            poly(
                [(-17, -9), (-23, -28), (-4, -15), (12, -15), (22, -24), (18, -4)],
                "d16a2a",
            )
            oval(0, -2, 21, 16, "f29339")
            oval(-3, 5, 10, 7, cream)
            for x1 in [-12, 6]:
                blink = 1 - E(21.93, 22.1, t) * (1 - E(22.15, 22.29, t))
                oval(x1, -5, 2.25, 1 + 2.1 * blink, inkblue)
                dot(x1 - 0.3, -6, 0.86, cream, blink)
                for i in range(2):
                    line(x1 * 1.5, 3 + 4 * i, x1 * 2.5, 1 + i * 6, cream, 1.1)
            for k in [-5, 1, 7]:
                line(k, -16, k - 1, -11, "9e3f22", 2)
            oval(-4, 6, 3, 3 * E(22.17, 22.31, t) * (1 - E(22.44, 22.66, t)), "913527")
            dot(-4, 1, 2, "5d3737")


def lane(t):
    # The tracking shot and the preceding tree wipe use separate foreground plates.
    approach = t < 16.0
    k = (t - 16.12) / 0.545
    cx = 379 + 68 * k - 427 - 177 * E(16, 23.7, t)
    cy = 434 + 31 * k - 594 + 35 * E(19.6, 22.5, t)
    sky(t, 1071 - 0.051 * cx, 179, 0, 0.64)
    ridge(t, 425, 0.18 * cx)
    skyline(-cx * 0.155, 638, 2090, 390, 48, 0, 0.58)
    rect(0, 573, 1600, 448, vert(573, 900, "ffca7e", "c89b67", "437573"))
    for j in range(58):
        x = (j * 151 - 0.22 * cx) % 1673
        y = 582 + 125 * sin(j * 231) ** 2
        line(x, y, x + 48, y, cream, 2, 0.48)
    ship(1313 + (t - 22) * 34, 651, 0.41, t)
    with move(-0.55 * cx, -0.48 * cy):
        for i in range(4):
            housing(-80 + i * 253, 65 + i * 94 + 41 * cos(i * 23), 253, 1152, 23 + i)
            tree(i * 246 + 204, 585 + i * 76, 1.28, 11 + i)
        for i in range(5):
            housing(1530 + i * 257, 368 - i * 58, 255, 1180, 22 + i)
        wires(52, t)
    with move(175 - cx * 0.7, 201 - cy * 0.58):
        for i in range(3):
            tree(720 + 185 * i, 572 + i * 101, 0.94, 17 + i)
        for x in [13, 194, 375]:
            rect(x, -130, 26, 1243, "603632")
        for j in range(2):
            dy = j * 203
            rect(0, dy + 4, 511, 233, "5b2f2b")
            for i in range(8):
                x = 20 + i * 59
                rect(x, dy + 18, 48, 149, "ffce71")
                for k in range(4):
                    line(x + 10 * k, dy + 18, x + 10 * k, dy + 169, "64302b", 3)
                for k in range(4):
                    line(x, dy + 29 + k * 40, x + 51, dy + 29 + k * 40, "4b2d2c", 5)
            rect(-48, dy - 19, 624, 43, "203744")
            rect(0, dy + 25, 528, 11, "763329")
            for j1 in range(30):
                dot(j1 * 21 - 40, dy + 16, 9, "345052")
        lamp(487, 192, 0.72, t)
    with move(-cx, -cy):
        glow(1261, 530, 372, "f9bf6e", 0.25)
        for x, z in [(-73, 0), (1241, 1)]:
            y = step_point(0 if not z else 12)[1] - 475 - (0 if approach else 91 * z)
            with move(x, y):
                rect(-68, -101, 374, 997, "7f3930")
                rect(-52, 87, 349, 377, "291f28")
                for i in range(16):
                    rect(-50 + i * 21, 296, 16, 552, "582b28")
                for i in range(4):
                    rect(26 + 60 * i, 100, 50, 105, "e7ac57")
                    strip(
                        ["牛肉", "豌杂", "肥肠", "小面"][i],
                        51 + 60 * i,
                        142,
                        29,
                        inkblue,
                    )
                rect(-64, 267, 361, 28, "c67039")
                rect(-71, 262, 374, 9, "fcaa51")
                rect(-53, -31, 360, 108, inkblue)
                letter(
                    "山 城 巷" if z == 0 else "重 庆 小 面", 132, 40, 48, "ffe495", True
                )
                rect(-87, -49, 428, 22, "32202a")
                for j in range(21):
                    dot(-77 + 20 * j, -31, 10, "37424a")
                lamp(-41, 31, 0.92, t)
                if z:
                    for j in range(9):
                        a = (t * 0.76 + j * 0.232) % 1
                        glow(
                            151 + 18 * sin(j + t),
                            251 - 127 * a,
                            24 + 29 * a,
                            "ffeab5",
                            0.61 * (1 - a),
                        )
                    oval(148, 263, 40, 6, "662929")
                    poly(
                        [(104, 237), (111, 267, 147, 266), (177, 266, 194, 237)],
                        "d7ceb1",
                    )
                    oval(149, 237, 45, 10, cream)
                    oval(149, 237, 38, 7, "a93a21")
                    for j in range(13):
                        oval(
                            120 + j * 5,
                            235 + 3 * sin(6.8 * j),
                            4,
                            2.5,
                            "6d972a" if j % 3 else "ffa122",
                        )
                    line(116, 253, 177, 253, "285974", 3.5)
                    line(153, 236, 181, 202, "af692e", 3)
                    line(159, 236, 191, 204, "8a4421", 3)
                    cat(277, 265, t)
        with move(879, 18):
            line(0, -540, 0, -88, navy, 4)
            rect(-54, -88, 115, 299, "744230")
            rect(-49, -83, 105, 288, "9b3023")
            strip("山城巷", 4, -4, 65, "ffe4a3")
        # Stone stairs have horizontal treads. The camera follows the descent, not the gait bob.
        for i in range(-11, 44):
            x, y = step_point(i)
            rect(
                x - 34, y, 69, 1202, vert(y + 30, y + 350, "865340", "604247", "3a3242")
            )
            rect(x - 34, y, 68, 74, vert(y, y + 77, "f2c584", "b38669"))
            rect(x - 34, y + 32, 70, 10, "624344")
            line(x - 37, y + 2, x + 33, y + 2, "fff2b8", 5)
            line(x - 32, y + 32, x + 33, y + 32, "6d4637", 3)
            rr = Random(113 + i)
            for j in range(10):
                u = x + rr.uniform(-31, 18)
                v = y + rr.uniform(4, 28)
                line(u, v, u + 11, v, cream if j % 2 else "5d3933", 1.65, 0.35)
            for j in range(6):
                v = y + 69 + j * 36
                line(x - 32, v, x + 33, v, "5c3737", 2, 0.75)
                line(x - 32, v + 2, x + 33, v + 2, "f2a859", 2, 0.38)
                a = x + rr.uniform(-21, 21)
                rect(a, v - 34, 3, 33, "482937", 0.47)
                if j > 1 and rr.random() < 0.42:
                    for z in range(8):
                        oval(
                            a + 11 * sin(z * 3.42),
                            v + 6 * cos(1.6 * z),
                            6,
                            3,
                            "486246" if z % 2 else "7b8f53",
                        )
            line(x + 34, y, x + 34, y + 31, "fff6ca", 3, 0.79)
        for i in range(-8, 32, 3):
            x, y = step_point(i)
            rect(x - 9, y - 127, 13, 122, "453533")
            rect(x - 11, y - 121, 18, 24, "ffb459")
            for offset in [0, 49, 91]:
                line(
                    x,
                    y - 126 + offset,
                    x + 204,
                    y - 33 + offset,
                    "523636",
                    8 if offset == 0 else 4,
                )
        for i in range(-8, 32, 3):
            x, y = step_point(i)
            line(x - 3, y - 131, x + 204, y - 38, "ffd988", 2.5, 0.8)
            oval(x - 2, y - 129, 14, 8, "5f392d")
            oval(x - 4, y - 133, 10, 3, "de9a45")
            line(x, y + 6, x - 16, y + 18, "6f4739", 5, 0.39)
        walk(t)
    # Farther layers move slowly, the nearest lintel passes faster.
    with move(-cx * 1.28, 0):
        for a in [65, 1260 if approach else 1060]:
            line(a, -90, a, 36, navy, 4)
            lamp(a, 30, 1.42, t)
        for a in [-70, 1190]:
            tree(a, 1160, 1.55, int(a))
    for i in range(7):
        tree((-65 + 186 * i - cx * 0.44), 1058 + i * 61, 0.99, 78 + i)
    for i in range(5):
        tree(1507 + i * 160 - cx * 0.6, 1042 + i * 52, 0.97, 94 + i)


def transition_lamp(t):
    u = E(23.15, 25.53, t)
    r = 89 + 480 * E(23.51, 25.53, t)
    return 1722 - 922 * u, 196 + 267 * E(23.38, 25.53, t), r


def lantern_cut(t):
    x, y, r = transition_lamp(t)
    # Paint the approaching lantern as a single foreground object.
    with move(x, y, r / 42, rot=(1 - E(24.3, 25.54, t)) * 2.3 * sin(2 * t)):
        rect(-0.62, -275, 1.24, 230, "271e2e")
        line(0, -112, 0, 94, "75231b", 1.64)
        glow(0, 0, 77, "ffa035", 0.58)
        dot(
            0,
            0,
            42,
            lin(-42, 0, 42, 0, "821f1a", "ed4b1c", "ffae37", "ea3914", "74231e"),
        )
        glow(-3, -4, 39, "ffe584", 0.77)
        for k in [-34, -22, -9, 9, 22, 34]:
            poly(
                [(k * 0.33, -39), (k * 1.23, -23, k * 1.23, 23, k * 0.33, 39)],
                "ad3019",
                0.59,
                0.54,
            )
        for k in [-1, 1]:
            rect(-18, 40 * k - 3, 36, 6, "68302a", 1, 1)
            rect(-17, 40 * k - 1, 34, 2, gold)
        for i in range(-4, 5):
            line(i * 0.72, 44, i + sin(2 * t) * 3, 76, "d64515", 1.2)
        dot(0, 0, 41.6, "ffbc45", 1, 1.2)
        text("渝", 0, 10, 29, "b42919", True, 1 - E(24.85, 25.51, t), True)


def towards_pot(t):
    x, y, r = transition_lamp(t)
    mixout = E(24.92, 25.77, t)
    if t < 25.77:
        lane(t)
    if t > 24.92:
        with layer(mixout):
            table(t)
    if t < 25.9:
        with layer(1 - E(25.31, 25.83, t)):
            lantern_cut(t)
        glow(x, y, 1130, "ffac37", 0.36 * sin(pi * mixout))


def bowl(x, y, r, veg):
    dot(x + 9, y + 13, r + 7, "301b24", 0.5)
    dot(x, y, r, "ffecc4")
    dot(x, y, r * 0.91, "eee3be")
    dot(x, y, r * 0.89, "285573", 1, 6)
    dot(x, y, r * 0.79, "42647a", 1, 3)
    dot(x, y, r * 0.68, "9d5732" if not veg else "836648")
    rr = Random(845)
    for j in range(28):
        with move(x, y, rot=j * 360 / 28):
            oval(0, r * 0.846, r * 0.022, r * 0.043, "285273")
            h = rr.uniform(0.1, 0.43) * r
            if veg:
                line(0, 12, 0, h + 29, "bdcf6a", 6)
                oval(0, h, 21, 53, rr.choice(["b4c552", "528149", "638443", "8ea546"]))
                line(0, h, 0, h + 32, "e1bf62", 3)
            else:
                dot(
                    0,
                    h + 13,
                    rr.uniform(3, 9),
                    rr.choice(["fad28c", "ba3618", "dba249", "839939"]),
                )


def pot_zoom(t):
    return (
        1.47
        - 0.54 * E(25.5, 28.8, t)
        + 0.1 * E(28.8, 31.1, t)
        + 1.39 * E(31.02, 32.84, t)
    )


def table(t):
    u = t - 25.5
    z = pot_zoom(t)
    with (
        move(
            800 - 43 * E(28, 30.8, t) * (1 - E(31, 32.43, t)),
            463 - 12 * E(31, 32.46, t),
            z,
            rot=(-9 + u * (2.48 if t < 25.5 else 2.12)) * (1 - E(30.56, 32.45, t)),
        ),
        move(-800, -450),
    ):
        rect(-570, -400, 2940, 1730, vert(-100, 1280, "8f4627", "66312e", "341e2b"))
        for j in range(-7, 10):
            y = j * 138
            rect(-440, y, 2790, 6, "422131")
            for a in range(8):
                line(-150, y + 14 + a * 17, 2000, y + 15 + a * 17, "e0a169", 2, 0.23)
        bowl(131, 100, 209, True)
        bowl(1420, 111, 153, False)
        bowl(273, 712, 131, False)
        bowl(1512, 909, 253, True)
        for j in range(2):
            x = 1278 + j * 24
            line(x, 362, x + 45, 907, "281e2b", 15)
            line(x, 388, x + 10, 495, "d69641", 7)
            line(x, 410, x + 2, 430, "9c321c", 9)
        with move(800, 450):
            for j in [-1, 1]:
                oval(421 * j, 0, 65, 97, "d07932", 1, 22)
                oval(421 * j, 0, 68, 98, "ffc971", 1, 7)
            dot(0, 7, 432, "341a20", 0.5)
            dot(0, 0, 421, "693332")
            dot(
                0,
                0,
                416,
                lin(
                    -420, -90, 378, 31, "d4803f", "fff4aa", "a14920", "e6a446", "ffeb94"
                ),
            )
            for i in range(0, 360, 15):
                with move(rot=i):
                    dot(400, 0, 4.5, "984524")
                    dot(401, -1, 2.7, "ffe7a0")
                    poly([(392, -32), (396, 2, 392, 43)], cream, 0.43, 1.3)
            dot(0, 0, 387, "612a28")
            dot(0, 0, 368, vert(-374, 370, "7e1e21", "ec4d19", "a12512"))
            rolling(t)
            dot(0, 0, 374, "ffaa52", 1, 9)
            dot(0, 0, 388, "efa456", 1, 3)
        steam_threads(t)
        for j in range(19):
            a = (j * 0.421 + u * 0.47) % 1
            glow(
                517 + 1030 * (j * 0.37 % 1) + 93 * cos(3 * a + j),
                675 - 837 * a,
                105 + 214 * a,
                cream,
                0.37 * sin(pi * a),
            )
