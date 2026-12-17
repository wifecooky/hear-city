"""Tall city. Original 48 Hz motion in a 900 by 1600 camera."""

from math import pi, sin, cos
from random import Random
from ink import clip, dot, glow, lin, line, move, oval, poly, rect, vert
from scenery import (
    E,
    box,
    cream,
    gold,
    housing,
    inkblue,
    lamp,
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
from railway import cars, concrete, rail_nose, grove
from streets import cab, walker, carriage, cat


def morning(t, sx, sy, r, shift=0):
    rect(-5, -5, 910, 1610, vert(0, 1020, "368296", "93c2c0", "ffe5b2", "efa065"))
    glow(sx, sy, r * 4, "fff2bd", 0.69)
    dot(sx, sy, r, "fff2c8")
    rng = Random(810)
    for _ in range(27):
        x = (rng.uniform(0, 1640) + t * 6 - shift * 0.073) % 1640 - 310
        y = rng.uniform(96, 724)
        oval(x, y, rng.uniform(24, 174), rng.uniform(1.1, 4.2), "fff8d1", 0.29)
    glow(sx, sy, 760, "fff6be", 0.22, 0.11)


def lift(t):
    pan = E(2.63, 7.14, t)
    travel = E(1.09, 5.95, t)
    morning(t, 550 - 32 * pan, 603 - 495 * pan, 78)
    with move(-225, 340 - 460 * pan):
        ridge(t, 495, 82 * pan)
        skyline(-55 - 97 * pan, 630, 1555, 387, 12, 0, 0.62)
    z = 1.08 + 0.192 * travel
    slide = E(6.08, 7.98, t)
    with move(468 - 57 * travel - 209 * slide, 849 - 725 * pan, z), move(-750, -465):
        housing(303, -40, 194, 1640, 13)
        housing(484, 290, 176, 1480, 4)
        housing(724, 454, 155, 1550, 10)
        housing(893, 218, 158, 1563, 29)
        housing(1030, -120, 341, 2000, 43)
        housing(1381, 62, 198, 1781, 8)
        for j in (0, 1):
            y = 1331 - 317 * j
            rect(-100, y, 1950, 132, "243848")
            rect(-100, y, 1950, 18, "e8b67b")
            rect(-100, y + 29, 1950, 19, "8c644f")
            for u in range(13, 1800, 201):
                rect(u + 6, y + 50, 37, 632, "334554")
                rect(u + 6, y + 50, 9, 632, "bc9168")
                poly(
                    [
                        (u - 11, y + 50),
                        (u + 58, y + 50),
                        (u + 42, y + 98),
                        (u + 8, y + 98),
                    ],
                    "3a4650",
                )
            for m in range(5):
                x = (m * 395 + 465 + (t - 5) * (213 - 24 * j) + j * 163) % 1975 - 50
                cab(x, y, 1.13 - 0.14 * j)
            rail(0, y - 14, 1750, 15, "364348", 62)
        for x in [154, 1032]:
            housing(x, 307, 270, 1595, x)
            tree(x + 69, 330, 0.81, x)
        rail(0, 420, 1700, 43, "2a4249", 41)
        for i in range(12):
            walker(
                (i * 327 + (34 + i % 3 * 4) * t * (-1 if i % 4 == 0 else 1)) % 1738
                - 50,
                465,
                1.43 + 0.07 * (i % 3),
                t + 3 * i,
                i,
            )
        rect(0, 465, 1745, 56, "9e6e55")
        rect(0, 466, 1745, 12, "f4b975")
        for i in range(0, 1700, 119):
            line(i, 476, i + 42, 520, navy, 6)
        for j in (-1, 1):
            with move(742, 0, j, 1):
                housing(274, -453, 237, 2130, 51 + j)
                rect(269, -560, 12, 2254, "502e32")
                line(274, -258, 274, 1690, "ffa759", 3)
                tree(263, 689, 0.74, 22 + j)
                rect(192, 674, 310, 23, "453936")
                rect(192, 675, 305, 6, "db9558")
                rail(193, 628, 302, 48, navy, 40)
                for a in [205, 319]:
                    line(a, 696, a + 75, 763, "322f32", 8)
                    line(a + 75, 763, a + 75, 692, "372e37", 9)
                for i in range(3):
                    line(367, -156 + 44 * i, 165, 462, "583c36", 3)
    elev = E(3.21, 5.78, t)
    deck = 1234 - 1614 * elev
    roll = E(2.82, 4.45, t)
    thickness = 410 - 367 * E(3.16, 4.65, t)
    rect(-8, deck, 916, thickness, vert(deck, deck + 340, "fedda0", "c68b61", "613f38"))
    for i in range(-4, 5):
        xx = 400 + i * 154 - 460 * roll
        line(xx, deck, xx + i * 41, deck + thickness, "773940", 2, 0.45)
    rail(-160 - 771 * roll, deck - 228, 2270, 228, "20343b", 106)
    rect(-1, deck, 902, 20, "793c31")
    rect(-1, deck + thickness - 2, 902, 19, inkblue)
    if 1.35 < t < 4.3:
        glow(536, 765, 620, "ffdc83", 0.16 * sin((t - 1.35) / 2.95 * pi))
    if t < 2.78:
        gap = 501 * E(0.64, 2.57, t)
        dy = -468 * E(0.89, 2.69, t)
        for j in [-1, 1]:
            with move(450 + j * gap, 0, j, 1):
                rect(
                    0,
                    -5,
                    563,
                    1612,
                    lin(0, 0, 556, 0, "49202b", "993d32", "773130", "391f2c"),
                )
                for x in [8, 21, 397, 408, 441]:
                    rect(x, 0, 4, 1600, "efb25d", 0.8)
                    line(x + 5, 0, x + 5, 1612, "45232a", 5)
                for x in range(50, 384, 39):
                    line(x, 544, x, 1612, "f79d50", 1.74, 0.24)
                for a in range(42, 384, 85):
                    poly(
                        [
                            (a, 468),
                            (a + 42, 432),
                            (a + 85, 468),
                            (a + 42, 504),
                            (a, 468),
                        ],
                        "ffca78",
                        0.52,
                        2.3,
                    )
                glow(128, 691, 517, "f07d35", 0.15, 0.32)
        rect(
            -1,
            -520,
            902,
            dy + 888,
            vert(dy - 10, dy + 368, "130f1e", "312030", "623935"),
        )
        for offset in (87, 105, 346, 356):
            rect(0, dy + offset, 900, 4, gold, 0.71)
        rect(298, dy + 139, 304, 157, "d4914d", 1, 13)
        rect(305, dy + 145, 290, 145, "231929", 1, 9)
        glow(426, dy + 214, 166, "ffad48", 0.17)
        letter("22" if t >= 0.19 else "21", 421, dy + 257, 105, "ffdf84")
        poly([(525, dy + 230), (547, dy + 202), (569, dy + 230)], gold)
        for j in (-1, 1):
            with move(450, dy + 220, j, 1):
                line(180, 0, 466, 0, gold, 2)
                line(195, 8, 453, 8, gold, 1)
    approach = E(0.87, 4.13, t)
    back(
        t,
        334 + 42 * approach - 694 * E(2.5, 4.1, t),
        1507 - 175 * approach - 1614 * elev,
        4.73 - 1.71 * approach + 0.82 * roll,
        8 * E(2.72, 4.25, t),
        sin(approach * pi),
    )


def train_cam(t):
    # Soft catch-up keeps all of the station sign visible as the nose appears.
    n = rail_nose(t)
    diff = n - 608
    cam = 0 if diff <= -132 else (diff if diff >= 132 else (diff + 132) ** 2 / 528)
    z = 1.025 + 0.225 * E(8.31, 13.79, t)
    return cam, z, 808 + 101 * E(9.2, 14.5, t)


def track(t):
    cam, z, y0 = train_cam(t)
    morning(t, 736 - cam * 0.083, 413 + E(9, 15, t) * 43, 107, cam)
    with move(0, 317):
        ridge(t, 481, cam * 0.24)
        skyline(-cam * 0.16 - 131, 646, 1700, 434, 14, 0, 0.4)
    rect(-10, 961, 930, 708, vert(960, 1522, "fcd693", "71a8a0", "284659"))
    for j in range(72):
        x = (j * 172.7 - cam * 0.32) % 1015 - 105
        y = 969 + 345 * sin(j * 354) ** 2
        line(x, y, x + 97, y, cream, 2, 0.58)
    ship(865 - cam * 0.42 + (t - 9) * 36, 1090, 0.64, t)
    with move(-cam * z, y0 - 503 * z, z):
        concrete(cam)
        rect(-109, 244, 615, 261, "142331")
        for j in range(8):
            rect(44 + j * 61, 323, 26, 7, "ffdfac")
        cars(t, cam, carriage)
        rect(447, 319, 175, 181, lin(447, 0, 622, 0, ("091d2c", 0.74), ("14253a", 0)))
        for i in range(4):
            x = 194 * i - 150
            housing(x, -436 + 128 * sin(i * 8), 198, 759 - 128 * sin(i * 8), 12 + i)
            housing(x, 525, 198, 1050, 27 + i)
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
    for j in range(18):
        x = 183 * j - 231 - cam * 1.17
        tree(x, 1374 + 122 * sin(2 * j), 1.17, 22 + j)
        tree(x * 1.16 + 75, 1662 + 66 * cos(5 * j), 1.18, 129 + j, 0.14)
    with move(-cam * 0.23, 24):
        wires(16, t)
    # Overhead boughs enter from above. Trunks never end in the open sky.
    with move(1480 - 1.32 * cam, -12):
        poly([(-263, -110), (-80, -7, 135, 103, 467, 83)], "343134", 1, 24)
        rr = Random(34)
        for k in range(54):
            x = rr.uniform(-240, 525)
            y = 34 + 68 * sin(x * 0.004) + rr.uniform(-94, 34)
            dot(
                x,
                y,
                rr.uniform(20, 57),
                rr.choice(("183d42", "1e534e", "3d6749", "587547")),
            )


def lift_rail(t):
    x = 1008 * (1 - E(6.65, 8.0, t))
    if x > 0:
        lift(t)
    if x < 900:
        with clip(box(max(x, 0), 0, 906, 1602)), move(x, 0):
            track(t)
    if -99 < x < 925:
        rect(x - 86, 0, 86, 1600, "342d39")
        rect(x - 75, 0, 42, 1600, "74504c")
        rect(x - 8, 0, 8, 1600, "f7c88e")


def lane_cam(t):
    # Track the pelvis trend, independent of vertical gait oscillation.
    follow = E(18.8, 21.3, t) * (1 - E(22.39, 24.18, t))
    scale = (
        2.0
        + 0.21 * E(16.22, 18.49, t)
        - 0.39 * E(18.61, 21.41, t)
        + 0.13 * E(22.68, 24.8, t)
    )
    center = 492 + 177 * E(16, 23.7, t) + 35 * follow
    top = 397 - 800 / scale - 48 * E(19.34, 22.47, t)
    return center, top, scale


def lane(t):
    center, top, scale = lane_cam(t)
    with move(450 - center * scale, -top * scale, scale):
        stairs(t)


def stairs(t):
    # The tracking shot and the preceding tree wipe use separate foreground plates.
    k = (t - 16.12) / 0.545
    cx = 379 + 68 * k - 427 - 177 * E(16, 23.7, t)
    cy = 434 + 31 * k - 594 + 35 * E(19.6, 22.5, t)
    sky(t, 709 - 0.12 * cx, 157, 0, 0.64)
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
        for x, z in [(-73, 0), (1028, 1)]:
            y = step_point(0 if not z else 12)[1] - 475 - 154 * z
            with move(x, y, 1 - 0.135 * z):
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
        with move(768, 115, 0.81):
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
        for a in [65, 1076]:
            line(a, -90, a, 36, navy, 4)
            lamp(a, 30, 1.42, t)
        for a in [-70, 1190]:
            tree(a, 1160, 1.55, int(a))
    for i in range(7):
        tree((-65 + 186 * i - cx * 0.44), 1058 + i * 61, 0.99, 78 + i)
    for i in range(5):
        tree(1507 + i * 160 - cx * 0.6, 1042 + i * 52, 0.97, 94 + i)


def rail_lane(t):
    x = 2150 - 3400 * E(14.88, 17.05, t)
    if x > 0:
        track(t)
    if x < 900:
        with clip(box(max(0, x), 0, 908, 1602)):
            lane(t)
    # The same trunk remains in front of both plates for the entire change.
    if 14.88 < t < 17.05:
        from railway import reveal

        with move(x - 1.65 * reveal(t), 0, 1.65, 1.78):
            grove(t)


def day(t):
    if t < 8.0:
        lift_rail(t)
    elif t < 14.88:
        track(t)
    elif t < 17.05:
        rail_lane(t)
    else:
        lane(t)
