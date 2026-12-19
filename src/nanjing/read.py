"""The same book, same ink position, a change of mind."""

from vista import *

# Yellow spring overshirt, navy collar, persimmon day pack
FAB[1] = ("a84f27", "eca332", "ffdc72", "134e59", "fff1bc")


def cuff(x, y, s, side):
    with move(x, y, side * s, s, rot=10):
        rect(-72, 50, 148, 647, lin(-68, 0, 78, 0, "b45a26", "ffc243", "f9aa31"), 1, 27)
        for j in range(2):
            rect(-71, 59 + j * 12, 146, 7, "ffeda7", 1, 3)


def thumb(side):
    with move(629 * side, 222, side, 1, rot=-21):
        p = [
            (-28, 57),
            (-31, 37, -32, 22, -56, -23),
            (-71, -57, -40, -65, -24, -51),
            (-7, -36, 8, -12, 23, 0),
            (25, 49),
            (17, 100),
            (-27, 100),
        ]
        with move(-6, 8):
            draw(path(p), "883c1c", 0.31, blur=5)
        poly(p, lin(-56, -23, 9, 55, "ffe7b9", "fcb981", "dc8456"))
        curve([(-26, 54), (-29, 21, -32, 18, -55, -22)], "b45836", 1.45, 0.74)
        curve([(-56, -44), (-52, -61, -31, -52, -24, -47)], "fff8df", 2, 0.83)
        curve([(-37, 1), (-29, -9, -23, -3)], "c96d41", 1.7)
        nail = [
            (-55, -36),
            (-59, -46, -46, -53, -37, -48),
            (-24, -40, -19, -36, -23, -30),
            (-26, -21, -39, -15, -45, -19),
            (-54, -26, -55, -36),
        ]
        poly(nail, vert(-49, -18, "fff3d4", "ffcb9d"))
        curve([(-55, -41), (-49, -52, -37, -47)], "fffbde", 2.6)
        curve([(-42, -16), (-31, -14, -22, -25)], "cf774e", 1.6, 0.72)
        cuff(-8, 21, 0.79, 1)


def page(t, word=1, answer=0, spot=0, grip=True, illustration=None):
    if grip:
        for s in (-1, 1):
            with move(s * 640, 222, s, 1):
                oval(-25, 30, 54, 91, "e79663")
                for j in range(4):
                    with move(3 - j * 3, 1 + j * 19, rot=17):
                        rect(
                            -13,
                            -21,
                            36,
                            67,
                            lin(-5, -20, 39, 16, "ffc98c", "f5aa71", "dc7653"),
                            1,
                            17,
                        )
    for s in (-1, 1):
        with move(0, 0, s, 1):
            q = [
                (-3, 310),
                (-2, -269),
                (119, -325, 353, -301, 635, -283),
                (642, 287),
                (285, 271, 136, 267, -3, 310),
            ]
            with move(4, 18):
                poly(q, "103c43")
                curve(q, "103b44", 24)
                curve(q, "d99542", 4)
            with move(2, 12):
                poly(q, "c79154")
            with move(0, 6):
                poly(q, "edd3a0")
            poly(q, lin(0, 0, 635, 5, "bc8d60", "efd6a1", "fff0ca", "fff1cd", "ffebc2"))
            curve(
                [
                    (17, -261),
                    (170, -304, 441, -280, 606, -263),
                    (612, 256),
                    (365, 251, 199, 255, 21, 285),
                    (17, -261),
                ],
                "b98a48",
                2,
                0.62,
            )
            rect(1, -240, 48, 528, lin(0, 0, 48, 0, ("84552e", 0.41), ("c99469", 0)))
    if illustration:
        with move(-311, 2):
            illustration()
    else:
        with move(-359, -12):
            for i in range(4):
                hill(
                    -200 + i * 37,
                    78,
                    338,
                    91 + i * 28,
                    mix("d5c9a4", "67a6a0", i * 0.24),
                    i,
                )
            dot(133, -108, 47, "dd592f", 0.9)
            rect(-176, 93, 368, 64, "87b9ad", 0.39)
            for j in range(17):
                x = -160 + (j * 67.5) % 325
                y = 105 + 42 * (j * 0.21 % 1)
                line(x, y, x + 29, y - 1, "689f99", 1.7)
            for i in [-1, 1]:
                minihall(i * 89, 93, 0.48)
            for j in range(6):
                x = 171 - j * 19
                line(x, -64, x + 29, 82, "374849", 4 - abs(j - 2) * 0.62)
            for j in range(14):
                dot(
                    110 + 71 * sin(j * 4),
                    -71 + 26 * cos(j * 1.31),
                    18 + 8 * sin(j),
                    "527a63",
                    0.68,
                )
            text("乌衣巷", -45, -121, 89, "27343d", True, brush=True)
            text("唐   刘禹锡", -56, 212, 34, "513b35", True)
            rect(66, 182, 41, 38, "b63c28", 1, 3)
            text("诗", 86, 212, 29, "fff0bd", True, brush=True)
    for j in range(2):
        for i, c in enumerate(["朱雀桥边野草花", "乌衣巷口夕阳斜"][j]):
            text(c, 114 + i * 70, -158 + j * 71, 53, "5c5043", True, brush=True)
    for i, c in enumerate("旧时王谢堂前燕"):
        text(c, 102 + i * 73, 26, 72, "162535", True, word if i == 6 else 1, True)
    if spot > 0:
        drop(540, 1, spot, t)
    for i, c in enumerate("飞入寻常百姓家"):
        text(
            c,
            102 + i * 73,
            138,
            72,
            "983926",
            True,
            e(answer, i * 0.086, i * 0.086 + 0.3),
            True,
        )
    if answer > 0:
        curve([(92, 169), (367, 158, 445, 184, 570, 158)], "ba4129", 3.5, answer)
        glow(318, 127, 312, "ffb838", 0.13 * answer, 0.39)
    if grip:
        for s in (-1, 1):
            thumb(s)


def frontcover(x, y, s, t, tilt=0):
    with move(x, y, s, rot=tilt):
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                p = [
                    (-3, 65),
                    (0, -32),
                    (49, -59, 89, -58, 136, -64),
                    (140, 35),
                    (63, 42, 16, 47, -3, 65),
                ]
                with move(0, -4):
                    poly(p, "ffe1a3")
                poly(p, lin(0, -62, 0, 65, "3f827e", "114858", "142940"))
                curve(p, "e6b358", 2.5)
                hill(18, 29, 108, 44, "317074")
                curve([(16, -21), (81, -46, 112, -42, 127, -49)], "afc18c", 1.7)
                with move(120, 13, rot=-15):
                    oval(0, 22, 19, 26, "d87e5a")
                    for j in reversed(range(4)):
                        with move(-16 + j * 9, -4 + abs(j - 2) * 3, rot=4 * j):
                            rect(
                                -5,
                                0,
                                11,
                                26 - abs(j - 1),
                                vert(1, 23, "ffebbd", "fbb477", "ea915e"),
                                1,
                                5,
                            )
    with move(x, y, s, rot=tilt):
        with move(66, -1, rot=-9):
            text("金陵诗选", 0, 0, 22, "ffebb2", True, brush=True)
        dot(-69, -14, 11, "fdc875")


def person(x, y, s, t, tilt=0, gaze=0, smile=0.4, booky=181, reading=True):
    with move(x, y, s):
        for side in [-1, 1]:
            line(side * 52, 118, side * 92, 249, "bd5d29", 55)
            line(side * 51, 119, side * 95, 248, "f7ae39", 48)
        poly(
            [
                (-99, 336),
                (-79, 187, -98, 102, -52, 87),
                (61, 78),
                (104, 111, 78, 139, 102, 336),
            ],
            lin(-80, 100, 67, 197, "ffed83", "ffb437", "cb6029"),
        )
        poly([(-45, 90), (-20, 71, 27, 71, 46, 90), (0, 111)], "f9e4b1")
        poly([(-42, 91), (0, 105), (40, 89), (4, 204)], "f7f0c4")
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                poly(
                    [(2, 190), (21, 99), (54, 81), (78, 112), (41, 109), (56, 144)],
                    "ffc54c",
                )
                curve([(52, 121), (32, 105, 4, 194)], "fff9bd", 3)
        line(-51, 103, 83, 301, "793631", 16)
        line(-50, 103, 84, 301, "c05434", 12)
        face(1, t, tilt, gaze, smile)
        if reading:
            for j in (-1, 1):
                a = (92 * j, 246)
                b = (119 * j, booky + 27)
                seg(a, b, "b45f23", 47)
                seg(a, b, "fbc351", 42)
            frontcover(0, booky, 1, t)


def balustrade(t):
    rect(-40, 565, 1700, 344, vert(581, 899, "777560", "38404a"))
    for j in range(5):
        for i in range(9):
            x = 206 * i - 100 * (j % 2)
            y = 571 + 78 * j
            rect(x, y, 204, 76, vert(y, y + 74, "b9a67f", "706959"), 1, 3)
            line(x, y, x + 200, y, "eed596", 3, 0.72)
    for j in range(4):
        x = -70 + 486 * j
        rect(x, 412, 302, 159, vert(419, 573, "baa97f", "6d6758"))
        for k in range(3):
            y = 420 + 47 * k
            line(x, y, x + 302, y, "594f48", 3)
            line(x + 96 + 60 * (k % 2), y, x + 96 + 60 * (k % 2), y + 47, "5c594e", 2)
        rect(x - 5, 412, 310, 11, "f9da93")


def first(t):
    if t < 6:
        blit(lake(True), 0, 0)
        ripple(t)
        balustrade(t)
        z = e(t, 1.86, 5.86)
        q = e(t, 0.39, 2.24)
        k = 1.018 + 0.34 * q - 0.47 * z
        xx = 795 - 322 * q + 237 * z
        yy = 450 + 74 * z
        with move(xx, yy, k):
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
            x = xx + 540 * k - 174 * lift + 814 * away
            y = yy - 35 - 173 * lift - 177 * away - 32 * sin(t * 5) * a
            swallow(
                x, y, a * (1.75 + 0.3 * lift), t, -24 + 14 * away, 0.45, 0.91, 1 - a
            )
    else:
        v = t - 6
        with move(800, 450, 1.09 - 0.065 * e(v, 0, 4.8)):
            with move(-800, -450):
                blit(lake(True), 0, 0)
                ripple(t)
                balustrade(t)
                person(
                    527 + 35 * e(v, 0.1, 1.7),
                    313 + 4 * sin(4 * v),
                    1.92,
                    v,
                    13 - 29 * e(v, 0, 1.7),
                    -0.28 + 1.18 * e(v, 0.15, 1.2),
                    0.19 + 0.71 * e(v, 2.7, 4),
                    111 + 85 * e(v, 0, 1.62),
                )
        x = seq(v, (0, -225), (1.74, 931), (2.45, 1119), (3.51, 1246), (4.95, 1955))
        y = seq(v, (0, 336), (1.23, 223), (2.67, 381), (4.97, 193))
        swallow(x, y, 1.04 + 0.41 * cos(v * 1.06), t, -14 * sin(v * 2), 0.61, 0.78)
        motes(t)


def train(t):
    rect(0, 0, 1600, 900, vert(0, 900, "8faea3", "eff2de", "759695"))
    rect(30, 24, 1540, 243, "e7efd9", 1, 23)
    rect(36, 33, 1528, 227, "fffff2", 1, 19)
    rect(0, 67, 245, 130, "238b64", 1, 6)
    text("3", 60, 164, 94, "fffbd4", True)
    text("号线", 155, 155, 61, "ffffe3", True)
    line(278, 172, 1585, 172, "338c6a", 13)
    f = 4 * e(t, 0.61, 4.1)
    for j, cap in enumerate(["鸡鸣寺", "浮桥", "大行宫", "常府街", "夫子庙"]):
        q = 346 + j * 259
        text(cap, q, 114, 46, "1b3e43", True)
        dot(q, 172, 25, "197a65")
        dot(q, 172, 16, "fff4d7")
        if j <= f:
            dot(q, 172, 13, "ff6825")
    xx = 346 + 259 * f
    glow(xx, 172, 41, "ffa728", 0.66)
    poly([(xx - 12, 215), (xx + 12, 215), (xx, 194)], "fa6237")
    for s in [-1, 1]:
        x = 58 if s == -1 else 824
        rect(x - 25, 315, 763, 810, "90a29c", 1, 92)
        rect(x - 13, 322, 739, 818, "c6dad2", 1, 96)
        rect(x - 6, 331, 721, 792, "17383e", 1, 91)
        box = path(
            [
                (x + 62, 348),
                (x, 348, x, 408),
                (x, 938),
                (x + 709, 938),
                (x + 709, 426),
                (x + 709, 348, x + 626, 348),
            ]
        )
        with clip(box):
            rect(x, 344, 731, 600, vert(330, 895, "1c384e", "387f88", "255363"))
            for j in range(5):
                xx = (j * 377 - 3700 * e(t, -0.25, 4.9)) % 1900 - 198
                rect(xx, 300, 54, 700, "061731", 0.34)
                rect(xx + 62, 428, 167, 14, "fffcbd", 0.65, 7)
                glow(xx + 126, 439, 73, "ffdda4", 0.3, 0.37)
            if s == 1:
                with fog(0.75):
                    person(
                        1180,
                        536 + 4 * cos(t * 15),
                        1.6,
                        t,
                        7 - 17 * e(t, 2.9, 4),
                        -0.49,
                        0.4,
                        140,
                    )
            if s == -1:
                glow(360, 610, 330, "ffdfa3", 0.32)
                text("乌衣巷", 373, 644, 103, "fff3cd", True, 0.77, True)
            poly(
                [(x + 72, 939), (x + 278, 297), (x + 385, 299), (x + 193, 939)],
                "e1f5d9",
                0.095,
            )
    with move(
        177 - 590 * e(t, 0.08, 1.04),
        861 - 26 * cos(t * 4) + 268 * e(t, 0.16, 1.44),
        0.84,
        rot=-9,
    ):
        page(t, 0, 0)
