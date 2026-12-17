"""Golden-hour crossing. Coordinates of hangers, sheaves and rails are shared with the motion tests."""

from math import atan, cos, degrees, pi, sin

from ink import clip, dot, glow, lin, line, mix, move, oval, poly, rect, vert
from ink import lerp as L

import streets as st
from scenery import (
    E,
    box,
    coral,
    cream,
    gold,
    housing,
    inkblue,
    layer,
    letter,
    navy,
    rail,
    ramp,
    ridge,
    ship,
    sky,
    skyline,
    tree,
    water,
)
from traveller import back, jacket


def closing(t):
    return 254 * (1 - E(33.48, 35.13, t))


def steam(t):
    k = E(31.21, 32.44, t) * (1 - E(32.49, 33.66, t))
    if k < 0.001:
        return
    for i in range(12):
        p = (i * 0.357 + t * 0.33) % 1
        glow(
            775 + 726 * cos(i * 5.43 + p),
            1190 - 1480 * p,
            580,
            cream,
            0.89 * k * sin(p * pi),
        )
    rect(0, 0, 1600, 900, "ffe6c3", 0.32 * k)


def station(t):
    k = E(32.04, 34.82, t)
    close = E(35.18, 36.85, t)
    rect(0, 0, 1600, 900, "213244")
    with move(
        800 - 268 * close + 102 * ramp(t, 35.3, 36.32),
        479 + 124 * close,
        1.02 - 0.051 * k + 1.14 * close,
    ):
        rect(
            -941, -444, 1882, 860, vert(-438, 416, "83302a", "ce462c", "9f2c25"), 1, 35
        )
        rect(-935, -434, 1870, 178, "ffdf9b")
        rect(-926, -446, 1852, 16, navy)
        for v in [278, 318, 376]:
            rect(-919, v, 1838, 4, "812322", 0.72)
            rect(-919, v + 5, 1838, 2, "fea15c", 0.78)
        for j in [-1, 1]:
            for i in range(9):
                rect(j * 586 - 107 + 24 * i, 239, 18, 14, "972428", 1, 4)
                line(
                    j * 586 - 106 + 24 * i,
                    252,
                    j * 586 - 89 + 24 * i,
                    252,
                    "ffb357",
                    2.1,
                )
        for x in [-890, 875]:
            rect(x, -384, 16, 724, "faa259")
        for x in range(-833, 842, 23):
            dot(x, 340, 3.7, "ffb75f", 0.72)
        letter("长 江 索 道", 0, -323, 74, "4f302b", True)
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                for i in range(3):
                    line(344, -348 + i * 10, 768 - i * 26, -348 + i * 10, "b64727", 4)
                rect(378, -234, 455, 436, "5b2525", 1, 24)
                rect(381, -229, 450, 412, "f1c381", 1, 20)
                rect(
                    390,
                    -218,
                    431,
                    390,
                    vert(-234, 171, "183644", "659191", "ecbf77"),
                    1,
                    19,
                )
                for ii in range(5):
                    dot(449 + 69 * ii, -127, 15, "415762", 1, 4)
                    line(449 + 69 * ii, -216, 449 + 69 * ii, -141, "435866", 5)
                rect(389, -45, 432, 11, navy)
                for i in [0, 1]:
                    with move(
                        528 + 161 * i + 4 * sin(t * 3 + 2 * i),
                        156,
                        1.41 + i * 0.17,
                        rot=sin(3 * t + i * 5),
                    ):
                        oval(0, -61, 49, 54, inkblue)
                        rect(-49, -60, 98, 70, inkblue)
                        oval(-6, -123, 30, 39, "173042")
                        rect(-21, -109, 27, 51, inkblue)
                        oval(15, -118, 10, 12, "233442")
                rect(592, -218, 12, 388, navy)
                for j in [0, 45, 153]:
                    poly(
                        [
                            (556 + j, -217),
                            (578 + j, -217),
                            (444 + j, 149),
                            (420 + j, 149),
                        ],
                        cream,
                        0.15,
                    )
        rect(-333, -269, 666, 682, "59242b", 1, 13)
        rect(-310, -251, 620, 661, vert(-260, 390, "162435", "162938", "554039"))
        with clip(box(-300, -245, 600, 650)):
            for x in [-290, 5]:
                rect(x, -188, 273, 291, vert(-220, 117, "326179", "f6b768"), 1, 8)
                rect(x, 41, 273, 8, inkblue)
            oval(-111, 389, 101, 15, "0a151e", 0.81)
            with move(-117 + 3 * sin(t * 3), 125, 2.16, rot=1 + 1.2 * sin(t * 3)):
                for side in (-1, 1):
                    line(
                        11 * side,
                        9,
                        14 * side,
                        121,
                        "202237" if side > 0 else "292c43",
                        19,
                    )
                    line(14 * side, 121, 14 * side + 12, 121, navy, 12)
                    line(14 * side - 4, 125, 14 * side + 15, 125, "d7bb87", 2.2)
                jacket(t, True, -0.25, 4 * sin(t * 2))
            for j in [-1, 1]:
                with move(j * closing(t), 0, j, 1):
                    for a, b in [(-247, -199), (147, 429)]:
                        rect(0, a, 335, b - a, "c43926")
                    rect(0, -248, 13, 689, "982b21")
                    rect(1, -243, 5, 665, navy)
                    rect(261, -212, 79, 402, "bd3424")
                    rect(12, -196, 249, 345, "418897", 0.23)
                    for u in [3, 51]:
                        poly(
                            [
                                (119 + u, -200),
                                (150 + u, -200),
                                (45 + u, 146),
                                (13 + u, 146),
                            ],
                            cream,
                            0.15,
                        )
                    rect(14, -203, 248, 9, "fbb263")
                    rect(14, 137, 248, 11, "68292b")
                    rect(5, 265, 334, 12, "fdbc69")
                    rect(298, -231, 5, 635, "fb8750")
                    rect(40, 181, 82, 18, inkblue, 1, 6)
            rect(-331, 392, 664, 26, inkblue)
            with layer(E(35, 36.46, t)):
                for v in [-201, -46, 63]:
                    u = v + 125 * close
                    poly(
                        [(u + 41, -197), (u + 117, -197), (u + 22, 138), (u - 54, 138)],
                        cream,
                        0.18,
                    )
                glow(127, 46, 227, "ffb94c", 0.26)
    rect(0, 873, 1600, 35, "402a2d", 1 - close)
    line(0, 877, 1600, 877, "e6b76a", 8, 1 - close)


def bridge(x, y, s, t, d):
    with move(x, y, s):
        shadow = mix("9f4834", "321f38", d)
        ruby = mix("d56836", "f76641", d)
        for j in range(2):
            b = j * 38
            poly(
                [
                    (b - 34, 57),
                    (b - 31, -305),
                    (b - 6, -394),
                    (b + 9, -394),
                    (b + 29, -289),
                    (b + 24, 65),
                ],
                shadow,
            )
            poly(
                [
                    (b - 31, -305),
                    (b - 6, -394),
                    (b + 2, -394),
                    (b - 6, -305),
                    (b - 6, 64),
                    (b - 33, 52),
                ],
                ruby,
            )
            for i in range(13):
                u = -366 + i * 7
                for a in [-1, 1]:
                    line(
                        b,
                        u,
                        b + a * (741 - 52 * i),
                        -57,
                        mix("784036", "ffb062", d),
                        2.5,
                    )
        rect(-1980, -66, 3850, 21, shadow)
        for side in (-1, 1):
            for i in range(4):
                u = (727 + i * 225) * side
                rect(u - 13, -51, 26, 92, shadow)
                rect(u - 11, -51, 5, 92, ruby)
                poly(
                    [(u - 34, -49), (u + 34, -49), (u + 11, -21), (u - 11, -21)], shadow
                )
        for i in range(-1874, 1862, 64):
            line(i, -67, i + 31, -46, navy, 2.6)
            line(i + 31, -46, i + 62, -67, navy, 2.6)
            if i > 920 or i < -864:
                line(i, -88, i, -67, shadow, 2)
        for i in range(-850, 920, 64):
            line(i, -68, i + 21, -45, navy, 3)
            line(i + 21, -45, i + 63, -68, navy, 3)
            rect(i, -89, 2, 24, shadow)
            if d:
                glow(i, -89, 12, "ffc55e", d * 0.78)
        line(-1980, -66, 1870, -66, gold, 5)
        line(-1980, -70, 1870, -70, cream, 2)
        line(30, -396, 32, -102, cream, 3, d)
        for i in range(34):
            sign = 1 if i % 2 else -1
            p = (i * 271 + t * 55 * sign) % 3672 - 1880
            rect(p, -75, 13, 6, navy if i % 2 else "f2c670")
            rect(p + 5, -78, 6, 4, navy)
            lampColor = "ffe5a4" if sign == 1 else "ff4824"
            dot(p + 6 + sign * 6, -73, 2.3, lampColor)
            if d:
                glow(p + 6 + sign * 6, -73, 12, lampColor, 0.51 * d)
        for j in range(13):
            u = -366 + j * 7
            for side in (-1, 1):
                prog = E(0.23, 0.87, d)
                line(
                    38, u, 38 + side * (741 - 52 * j), -57, "fff4b4", 1.25, prog * 0.83
                )
                if d > 0.6:
                    for k in range(4):
                        a = (k + 0.26 + (t * 0.17 + j * 0.11) % 1) / 4.26
                        dot(
                            38 + side * (741 - 52 * j) * a,
                            L(u, -57, a),
                            1.8,
                            "ffecc3",
                            prog * 0.66,
                        )
        dot(34, -394, 5, coral)
        glow(34, -394, 38, "ff5a29", 0.8 * d)


def cable_line(x):
    return 205 - 0.000103 * (x - 980) ** 2


def cable_slope(x):
    return -0.000206 * (x - 980)


def cable_pose(t):
    h = t - 43.25
    x = 249 + 154 * h - 1.14 * h * h
    return x, cable_line(x), 1.163 - 0.046 * h + 0.00044 * h * h


def sway(t):
    # The hanger pivots about the rolling bogie. Inertia and air drag are small.
    u = t - 43.25
    return (
        0.71 * sin(2.61 * u - 0.8) * (0.65 + 0.35 * cos(0.61 * u))
        - 0.32 * cos(1.56 * u)
        + 0.26
    )


def cabin(t):
    for dis, wid in [(-67, 2.1), (-19, 2.7), (0, 5), (19, 2.8)]:
        poly(
            [
                (-20, cable_line(-20) + dis),
                (
                    800,
                    cable_line(-20) + dis + 820 * cable_slope(-20),
                    1620,
                    cable_line(1620) + dis,
                ),
            ],
            navy,
            1,
            wid,
        )
    x, y, sc = cable_pose(t)
    with move(x, y, sc):
        with move(rot=degrees(atan(cable_slope(x)))):
            for j in range(-3, 4):
                u = j * 14
                dot(u, -7, 7, "182133")
                dot(u, -7, 4.4, "9f7859")
                with move(u, -7, rot=degrees(x / 7)):
                    line(0, -4, 0, 4, "172737", 1.25)
                    line(-4, 0, 4, 0, "172737", 1.25)
                dot(u, -7, 1.7, cream)
            rect(-55, -18, 110, 8, navy, 1, 3)
            rect(-52, -18, 104, 1.9, "e79957")
            for u in [-34, 34]:
                rect(u - 9, -20, 18, 14, navy, 1, 3)
            for side in [-1, 1]:
                line(41 * side, -12, 0, 7, navy, 6)
        with move(rot=sway(t)):
            for side in (-1, 1):
                line(0, 0, side * 31, 70, "26232d", 9)
                line(0, 50, side * 116, 86, "262232", 6)
                rect(-7, 0, 14, 81, "182135")
            line(-2, 13, -2, 65, "72664f", 3)
            dot(0, 0, 7, navy)
            dot(0, 0, 3, "c4874e")
            rect(-73, 64, 146, 17, "232739", 1, 5)
            for j in range(7):
                rect(-60 + 19 * j, 70, 11, 4, "87704f")
            rect(-105, 73, 213, 14, "393138", 1, 4)
            poly([(155, 85), (190, 101), (189, 246), (161, 264)], "87282a")
            poly([(171, 100), (187, 109), (187, 198), (171, 205)], "1d3643")
            line(187, 107, 187, 235, "ffce87", 2)
            line(171, 132, 187, 136, "a4533f", 3)
            line(171, 204, 185, 198, "eec675", 3)
            rect(-167, 75, 332, 199, "762c29", 1, 20)
            rect(-173, 80, 346, 182, "fcce7f", 1, 17)
            rect(
                -173,
                91,
                345,
                160,
                vert(91, 243, "ed5c24", "f76525", "d73322", "a42724"),
                1,
                13,
            )
            rect(-173, 109, 346, 103, vert(110, 215, "284254", "507676", "395363"))
            poly([(-167, 109), (-140, 109), (-140, 214), (-167, 214)], navy, 0.58)
            with clip(box(-172, 110, 343, 96)):
                for n in range(10):
                    a = -149 + 32 * n + 1.15 * sin(2 * t + n * 5)
                    b = 161 + 9 * cos(n * 73) + 1.4 * sin(3 * t + n)
                    if n == 7:
                        with move(a + 3, 213, 0.65):
                            jacket(t, True, 0, 5)
                    else:
                        oval(a, b, 10 + n % 3, 12 + n % 4, navy)
                        oval(a + 7, b + 3, 5, 5, "203541")
                        if n % 4 == 2:
                            oval(a - 6, b + 8, 10, 16, navy)
                        oval(
                            a,
                            b + 45,
                            18,
                            32,
                            ["16263c", "134252", "2c333d", "132b3b"][n % 4],
                        )
                        rect(a - 4, b + 7, 8, 12, navy)
                    poly(
                        [(a - 4, 109), (a + 7, 109), (a - 31, 210), (a - 45, 210)],
                        cream,
                        0.11,
                    )
                u = 315 - 69 * (t - 43.25)
                poly([(u, 104), (u + 51, 104), (u, 213), (u - 47, 213)], cream, 0.25)
            for j in range(7):
                rect(-172 + j * 56.8, 109, 6, 105, "edb967")
                rect(-172 + j * 56.8, 109, 2, 100, "9f5339")
            for j in range(12):
                rect(-156 + j * 27, 90, 14, 5, "da9b52")
                dot(-156 + j * 27, 251, 1.65, "fff4b1")
            rect(-167, 99, 329, 6, navy)
            rect(-173, 204, 346, 6, "faaa51")
            rect(-163, 239, 324, 4, "ffac45")
            rect(-170, 136, 344, 3, "202c39")
            rect(-170, 84, 339, 15, "ffe6b2", 1, 5)
            rect(-160, 76, 320, 6, "232334")
            rect(-126, 260, 262, 13, navy)
            rect(-135, 257, 277, 3, "f59746")
            for j in [-31, 31]:
                line(j, 111, j, 251, "75302a", 2)
                line(j + 3, 149, j + 3, 194, gold, 1.6)
            for j in range(2):
                line(-158, 259 + j * 4, 157, 259 + j * 4, "6d3729", 2)
            for side in (-1, 1):
                rect(side * 108 - 43, 216, 86, 10, "fbaf5c")
                dot(side * 150, 246, 4, cream)
            rect(-59, 211, 118, 26, "b5271b", 1, 4)
            letter("长 江 索 道", 0, 231, 21, "fff8d5", True)
            glow(164, 119, 65, "ffdb79", 0.5)


def river_plate(t):
    cam = 55 * (t - 43.25)
    sunset = E(46.8, 55.2, t)
    d = 0.78 * sunset
    sun = 1174 - 0.12 * cam
    sky(t, sun, 258 + 147 * sunset, d, 1, 1.54)
    ridge(t, 479, cam * 0.34, d)
    skyline(-306 - cam * 0.18, 569, 2165, 171, 9, d, 0.73)
    skyline(-650 - cam * 0.31, 577, 1165, 255, 340, d, 0.14)
    skyline(1332 - cam * 0.33, 567, 716, 214, 73, d, 0.32)
    bridge(779 - 0.44 * cam, 581, 0.88, t, d)
    rect(0, 563, 1600, 22, mix("513945", navy, d))
    for j in range(78):
        a = (j * 21 - cam * 0.46) % 1620
        rect(a, 568, 11, 3, cream, 0.45 + d * 0.73)
    water(581, t, d, sun)
    ship(159 + (t - 36) * 45.4, 709, 0.72, t, d)


def river_pan(t):
    river_plate(t)
    cabin(t)
    nearwall(t)


def roofs(t):
    cam = (t - 36.5) * 416
    river_plate(t)
    with move(-cam * 0.69, 0):
        for j in range(11):
            b = 215 * j
            v = 220 + j * 13 + 95 * cos(j * 5.17)
            tree(b + 107, v + 8, 0.63, 7 + j)
            housing(b, v, 215, 791, 75 + j)
    with move(-cam, 0):
        for i in range(6):
            x = 435 * i + 336
            y = 218 + 64 * i + 140 * sin(i * 22.8)
            if i % 2:
                tree(x + 190, y - 2, 0.98, 3 + i)
            else:
                for j in (42, 365):
                    line(x + j, y, x + j, y - 156, navy, 6)
                line(x + 42, y - 149, x + 365, y - 149, navy, 3)
                for j, c in enumerate([cream, "39727c", "ff883c", "e6c68b"]):
                    a = x + 83 + j * 65
                    k = 9 * sin(t * 3.3 + j)
                    poly(
                        [
                            (a, y - 150),
                            (a + 49, y - 150),
                            (a + 49 + k, y - 59 + j * 7),
                            (a + k, y - 59 + j * 7),
                        ],
                        c,
                    )
                    line(a + 2, y - 147, a + 48, y - 147, "754738", 3)
            housing(x, y, 435, 818, i + 9)
            rail(x, y - 46, 433, 49, navy, 50)
    nearwall(t)
    window(t)


def wall_edge(t):
    return (43.797 - t) * 1010


def nearwall(t):
    x = wall_edge(t)
    if x > -10 and x < 3580:
        rect(
            x - 1910,
            -100,
            1910,
            1175,
            lin(x - 1910, 0, x, 0, "834839", "cb7347", "dda05e", "825349"),
        )
        for i in range(6):
            u = x - 1906 + i * 303
            rect(u, -10, 38, 972, inkblue)
            rect(u + 10, 0, 22, 900, "d89356")
            for j in range(4):
                y = j * 271 - 71
                rect(u + 39, y - 18, 265, 236, "7f4834")
                rect(
                    u + 47,
                    y,
                    245,
                    192,
                    vert(y, y + 184, "283746", "41646b", "df9858"),
                    1,
                    3,
                )
                for m in range(4):
                    b = u + 46 + m * 62
                    rect(b, y + 6, 5, 189, "31313e")
                    rect(b + 4, y + 6, 4, 189, "db9860")
                    poly(
                        [
                            (b + 41, y + 2),
                            (b + 49, y + 2),
                            (b + 10, y + 116),
                            (b + 10, y + 86),
                        ],
                        cream,
                        0.14,
                    )
                if (i + j) % 3 == 0:
                    poly(
                        [
                            (u + 53, y + 2),
                            (u + 142, y + 2),
                            (u + 109, y + 104, u + 63, y + 150),
                            (u + 93, y + 179),
                            (u + 53, y + 179),
                        ],
                        "ffcd82",
                        0.76,
                    )
                rect(u + 47, y + 55, 245, 5, "382838")
                rect(u + 47, y + 59, 245, 2, "df9f68")
                if (i + 3 * j) % 4 == 1:
                    rect(u + 194, y + 127, 93, 62, "dfba8e")
                    dot(u + 227, y + 157, 26, "79655f")
                    for v in range(6):
                        line(
                            u + 202,
                            y + 137 + 8 * v,
                            u + 251,
                            y + 137 + 8 * v,
                            "edd5a1",
                            2,
                        )
                    for v in range(4):
                        rect(u + 261, y + 139 + 9 * v, 22, 6, "985239")
                a = u + 62 + 48 * ((i * 17 + j * 7) % 3)
                for k in range(9):
                    with move(a, y + 162, rot=k * 17 - 62):
                        oval(0, -27, 9, 33, ["285143", "84943f", "38654d"][k % 3])
                        line(1, -6, 1, -49, "c1b661", 1.5)
                rect(a - 22, y + 151, 44, 36, "ae3926")
                rect(a - 25, y + 150, 50, 7, "e7853b")
                rail(u + 34, y + 105, 271, 90, navy, 29)
                rect(u + 34, y + 185, 274, 26, "633436")
                rect(u + 34, y + 185, 274, 8, "fdd68d")
        rect(x - 97, -50, 97, 1041, "fcbb68")
        rect(x - 80, -90, 83, 1048, "583438")
        rect(x - 13, -30, 13, 968, "ffa15d")
        glow(x + 56, 350, 233, "ffae42", 0.35)


def window(t):
    # Window and near shoulder move only slightly until the last moment.
    u = E(39.65, 43.2, t)
    with move(800, 453, 1 + 0.39 * u + 1.21 * E(42.27, 43.25, t)):
        for x in (-705, 704):
            rect(x - 142, -570, 284, 1179, "972d25")
            rect(x - 131, -552, 258, 1108, "d6522a")
        for x in (-555, 544):
            rect(x, -565, 13, 1187, navy)
        rect(-900, -535, 1800, 186, "81221f")
        rect(-890, -379, 1800, 36, "d84827")
        rect(-812, -343, 1620, 16, navy)
        rect(-612, 306, 1280, 232, "d54a22")
        rect(-579, 284, 1158, 22, navy)
        line(-625, 305, 629, 305, "ffb363", 7)
        line(-550, 181, 550, 181, "472837", 12)
        line(-550, 175, 550, 175, "ffdd8a", 3)
        for v in [0, 70, 225]:
            poly(
                [(138 + v, -327), (177 + v, -327), (-63 + v, 285), (-102 + v, 285)],
                "fff9e8",
                0.08 * (1 - u),
            )
    back(t, 392 - 692 * u + 6 * sin(t * 2.7), 960 + 88 * u, 4.87, -8 + 2 * sin(2 * t))


def cross(t):
    if t < 36.5:
        if t < 32.24:
            st.table(t)
        elif t < 32.71:
            st.table(t)
            with layer(E(32.24, 32.71, t)):
                station(t)
        else:
            station(t)
        steam(t)
    elif t < 43.25:
        roofs(t)
    else:
        river_pan(t)
