"""The cabin, both shores, and the long vertical tilt over the river."""

import ctypes as ct
from math import sin, cos, tau, pi
from random import Random

import skia as sk
import ink
from ink import clip, dot, glow, line, mix, move, oval, poly, rect, vert
import passage as pa
import evening as ev
import scenery as sc
from scenery import (
    E,
    box,
    cream,
    gold,
    inkblue,
    layer,
    letter,
    navy,
    rail,
    seal,
    ship,
    skyline,
    strip,
    tower,
    tree,
    housing,
)
from traveller import back
from streets import walker


def sky(t, sun, sy, r, d, shift):
    colors = [
        mix(c, k, d)
        for c, k in zip(
            ("173955", "48788a", "d68361", "ffb668", "fae498"),
            ("07142e", "112e5c", "3c4b80", "965a77", "ffb976"),
        )
    ]
    rect(-1, -1, 907, 1252, vert(0, 1123, *colors))
    if d < 0.98:
        glow(sun, sy, 528, "ffba61", 0.8 * (1 - d))
        glow(sun, sy, 2 * r, "ffdb76", 0.66 * (1 - d))
        dot(sun, sy, r, "fff6c8", 1 - d)
        glow(sun, sy, 1012, "ffdf8e", 0.27 * (1 - d), 0.15)
    rr = Random(918)
    for _ in range(41):
        x = (rr.uniform(0, 1650) + 4 * t - 0.035 * shift) % 1650 - 345
        y = rr.uniform(185, 876)
        oval(
            x,
            y,
            rr.uniform(25, 168),
            rr.uniform(0.7, 3.1),
            "fff4cc",
            (0.11 + 0.25 * y / 900) * (1 - 0.9 * d),
        )
    if d > 0:
        for k in range(107):
            x, y = rr.uniform(7, 898), rr.uniform(5, 772)
            dot(
                x,
                y,
                rr.uniform(0.45, 1.75),
                "fff1c6",
                d * d * (0.48 + 0.29 * sin(k + t)),
            )
    with move(-237, 527):
        sc.ridge(t, 480, shift * 0.23, d)


def water(t, sun, y, d):
    rect(
        -5,
        y,
        912,
        3270 - y,
        vert(
            y,
            y + 703,
            mix("ffcf93", "474870", d),
            mix("648e93", "1b3053", d),
            mix("264858", "091933", d),
        ),
    )
    ink.C.flush()
    h, w = sc.screen.shape[:2]
    sc.native.reflect(
        ct.c_void_p(sc.screen.ctypes.data),
        w,
        h,
        round(y * w / 900),
        ct.c_float(t),
        ct.c_float(d),
        ct.c_float(sun * 1600 / 900),
    )


def sunset(t):
    travel = (t - 43.25) * 69
    shift = travel * 0.79
    d = 0.74 * E(46.95, 55.5, t)
    sun = 714 - 0.136 * shift
    sy = 589 + 257 * E(46.4, 55.12, t)
    y = 1053
    sky(t, sun, sy, 125, d, shift)
    skyline(-128 - 0.12 * shift, y - 19, 1484, 254, 9, d, 0.79)
    skyline(-622 - 0.29 * shift, y - 4, 916, 383, 340, d, 0.22)
    skyline(791 - 0.35 * shift, y - 4, 759, 272, 73, d, 0.19)
    pa.bridge(668 - 0.927 * shift, y, 0.905, t, d)
    rect(0, y - 18, 908, 24, mix("5d4143", navy, d))
    for k in range(46):
        x = (k * 21 - shift * 0.4) % 945 - 17
        rect(x, y - 12, 11, 4, cream, 0.59 + d * 0.41)
        if k % 3 == 0:
            glow(x, y - 11, 27, gold, d * 0.62)
    water(t, sun, y, d)
    ship(227 + (t - 43.25) * 44, 1254, 0.97, t, d)


def suspension(t):
    x, y, z = pa.cable_pose(t)
    u = t - 43.25
    return 234 + 49.6 * u, 264 + (y - 150) * 0.92 + 5 * u, 1.215 * z


def cable(t):
    x, y, sc0 = pa.cable_pose(t)
    a, b, z = suspension(t)
    with move(a, b, z / sc0), move(-x, -y):
        # Continue the same quadratic across both edges of the portrait lens.
        for left, right in ((-430, -20), (1620, 2470)):
            for off, wid in [(-67, 2.1), (-19, 2.7), (0, 5), (19, 2.8)]:
                mid = (left + right) * 0.5
                poly(
                    [
                        (left, pa.cable_line(left) + off),
                        (
                            mid,
                            pa.cable_line(left)
                            + off
                            + (mid - left) * pa.cable_slope(left),
                            right,
                            pa.cable_line(right) + off,
                        ),
                    ],
                    navy,
                    1,
                    wid,
                )
        pa.cabin(t)


def last_facade(t):
    edge = 1011 + 1170 * (43.25 - t)
    if not -645 < edge < 2280:
        return
    left = edge - 1375
    with (
        clip(box(left, 0, 2250, 1601)),
        move(edge, 0, 1.81),
        move(-pa.wall_edge(42.5), 0),
    ):
        pa.nearwall(42.5)
    rect(left - 1, 0, 44, 1600, "683c36")
    rect(left, 0, 10, 1600, "feb85b")


def cross(t):
    sunset(t)
    cable(t)
    last_facade(t)


def roofs(t):
    sunset(t)
    cam = (t - 36.5) * 389
    with move(-cam * 0.61, 0):
        for j in range(11):
            b = 235 * j - 100
            y = 642 + 106 * cos(j * 5.17) + 98 * sin(j * 3.17)
            tree(b + 117, y + 7, 0.64, 7 + j)
            housing(b, y, 239, 1092, 75 + j)
    with move(-cam, 0):
        for i in range(6):
            x = 465 * i + 186
            top = 579 + 80 * cos(i * 6.91) + 127 * sin(i * 2.68)
            if i % 2:
                tree(x + 182, top, 0.99, 3 + i)
                tree(x + 305, top, 0.72, 51 + i)
            else:
                for k in (40, 403):
                    line(x + k, top, x + k, top - 217, navy, 8)
                line(x + 40, top - 208, x + 403, top - 208, navy, 4)
                for j, c in enumerate([cream, "326c75", "ff7e34", "d9a55d"]):
                    a = x + 69 + j * 80
                    b = 14 * sin(t * 3.3 + j)
                    poly(
                        [
                            (a, top - 207),
                            (a + 64, top - 207),
                            (a + 64 + b, top - 106 + 9 * j),
                            (a + b, top - 106 + 9 * j),
                        ],
                        c,
                    )
                    line(a + 1, top - 204, a + 62, top - 204, "73332b", 4)
            housing(x, top, 469, 1276, i + 9)
            rail(x, top - 64, 465, 66, navy, 49)
    last_facade(t)
    u = E(39.59, 43.17, t)
    with move(450, 767, 1 + 0.44 * u + 1.11 * E(42.2, 43.23, t)):
        for side in (-1, 1):
            with move(0, 0, side, 1):
                rect(382, -924, 180, 1946, "822531")
                rect(396, -911, 159, 1932, "c8432e")
                rect(374, -941, 15, 1912, navy)
                rect(378, -911, 4, 1851, "ffbe63")
        rect(-867, -982, 1823, 431, "8f2922")
        rect(-805, -653, 1793, 83, "d94825")
        rect(-802, -572, 1658, 19, navy)
        rect(-681, 507, 1394, 475, vert(497, 911, "e55f24", "ab2a29", "73242b"))
        rect(-684, 487, 1398, 26, navy)
        rect(-646, 516, 1392, 10, "ffbf63")
        line(-391, 367, 391, 367, "3c293a", 14)
        line(-391, 360, 391, 360, "ffcb78", 4)
        for j in [0, 69, 201]:
            poly(
                [(95 + j, -549), (141 + j, -549), (-127 + j, 482), (-189 + j, 482)],
                "ffedba",
                0.092 * (1 - u),
            )
    # Land the cut at the same face height, then ease away from her shoulder.
    close = 1 - E(36.5, 38.22, t)
    back(
        t,
        225 + 39 * close - 679 * u + 4 * sin(t * 2.7),
        1365 - 166 * close + 116 * u,
        5.44 + 0.72 * close,
        -8 + 2 * sin(2 * t),
    )


def ferry(t):
    return 70 + 81.5 * (t - 55.0), 1229, 1.08


def oldtown(t):
    dx = (t - 54.25) * 27
    light = 0.74 + 0.26 * E(54.25, 59.4, t)
    bank = 1054
    sky(t, 678, 745, 128, light, dx)
    skyline(-123 - 0.16 * dx, 875, 1521, 548, 1, light, 0.68)
    skyline(-27 - 0.24 * dx, 852, 1279, 416, 27, light, 0.16)
    for k in range(7):
        tower(
            51 + k * 119 - 0.44 * dx,
            795,
            91,
            426 + 137 * sin(k * 5),
            navy,
            "414673",
            light,
            3 + k,
        )
    pa.bridge(952 - 0.76 * dx, bank, 1.70, t, light)
    with move(-173 - dx, bank - 657 * 1.13, 1.13):
        poly(
            [
                (-160, 185),
                (423, 161),
                (893, 290),
                (1160, 478),
                (1208, 662),
                (-156, 662),
            ],
            "142435",
        )
        for j in range(10):
            tree(83 * j + 133, 383 + 97 * sin(7 * j), 0.67, 9 + j, 0.89)
        for j, (x, y, w, n) in enumerate(
            [
                (54, 321, 271, 3),
                (334, 261, 218, 3),
                (543, 306, 170, 3),
                (745, 339, 146, 2),
                (166, 376, 223, 3),
                (382, 411, 221, 3),
                (599, 431, 246, 3),
                (853, 446, 126, 2),
                (76, 498, 189, 3),
                (251, 507, 275, 3),
                (563, 528, 211, 3),
                (784, 535, 264, 3),
                (112, 624, 243, 3),
                (366, 621, 172, 2),
                (528, 618, 279, 2),
                (801, 634, 233, 2),
            ]
        ):
            ev.lodge(x, y, w, n, t - 0.064 * (j % 3), 15 + j)
        with move(755, 267):
            a = E(57.16, 58.35, t)
            rect(-52, -134, 104, 284, "4d1b26", 1, 4)
            rect(-46, -127, 92, 271, mix("4a2026", "b52919", a), 1, 3)
            for j in (-41, 41):
                rect(j, -119, 3, 257, gold, a)
            glow(0, 16, 145, "ff7232", 0.64 * a)
            strip("洪崖洞", 0, -54, 69, mix("704632", "fff5b4", a))
        for i in range(15):
            tree(74 * i + 159, 744, 0.54, 324 + i, 0.63)
        for j in range(35):
            u = ((41 * j + 12 * t * (-1 if j % 4 == 0 else 1)) % 1042) - 22
            walker(u, 621, 0.42 + 0.03 * (j % 3), t + j * 3, j)
        rail(0, 602, 1062, 25, inkblue, 36)
        rect(-235, 624, 1314, 54, "1d2132")
        for i in range(39):
            a = E(56.2 + 0.05 * i, 56.92 + 0.05 * i, t)
            u = 30 * i - 69
            rect(u, 628, 15, 18, "ff8945", a)
            rect(u - 1, 627, 16, 4, "ffee94", a)
            rect(u, 648, 30, 4, "ffc33c", a)
            glow(u, 632, 42, "ff7039", a * 0.59)
    water(t, 746, bank, light)
    ship(*ferry(t), t, light)


def night(t):
    pull = E(61.75, 70.8, t)
    sky(t, 718, 676, 106, 1, 82 * pull)
    skyline(-140 + 29 * pull, 991, 1471, 531, 221, 1, 0.68)
    skyline(-23 + 52 * pull, 998, 1315, 366, 317, 1, 0.28)
    for j in range(6):
        h = 288 + 241 * sin(j * 2.57) ** 2
        x = -46 + j * 97 + 32 * pull
        tower(x, 1021, 84, h, "142842", "244069", 0.98, j + 15)
        line(x, 1020 - h, x, 1008, "fd925e", 2.7)
    ev.crystal(688 - 43 * pull, 1010, 1.05 - 0.18 * pull, t)
    skyline(-34 + 114 * pull, 1031, 1099, 124, 33, 1, 0.16)
    pa.bridge(181 + 93 * pull, 1054, 1.03, t, 1)
    rect(-5, 1025, 921, 31, navy)
    for j in range(52):
        x = (j * 21 + 156 * pull) % 1062 - 40
        line(x, 1034, x + 13, 1034, "ffe499", 5)
        line(x, 1047, x + 21, 1047, "ff8251", 5)
        if j % 3 == 1:
            glow(x, 1036, 39, gold, 0.72)
    for i in range(21):
        pos = (i * 137 + (-1 if i % 2 else 1) * t * (34.6 + 5 * cos(i))) % 1028 - 29
        y = 1022 - 4 * (i % 2)
        rect(pos, y, 11, 4, "de7825" if i % 3 != 0 else "fcc494")
        dot(pos + 6, y + 1, 2, cream)
        glow(pos + 5, y + 2, 16, "ffb059", 0.54)
    water(t, 723, 1054, 1)
    ship(*ferry(t), t, 1)
    ship(-59 + (t - 61.77) * 56, 1139, 0.49, t, 1)
    rect(-3, 1255, 915, 405, vert(1255, 1636, ("091327", 0), "06162b"), 0.71)
    u = E(61.83, 65.5, t)
    with move(426, 1640 - 96 * pull, 1.73 - 0.41 * pull):
        rail(-683, -112, 1370, 198, "0a1c30", 112)
        line(-682, -118, 701, -118, "162539", 16)
        line(-682, -125, 701, -125, "edb978", 2.4)
    bounce = sin((t - 62.08) * tau / 0.612) * sin(u * pi)
    back(
        t,
        -180 + 425 * u,
        1654 - 131 * u + 9 * bounce,
        3.83 - 0.95 * u,
        -6 * E(64, 67, t) + 1.7 * sin(t * 1.35),
        sin(u * pi),
    )
    glow(-11, 973, 367, "eca061", 0.13)
    if t > 66.7:
        with layer(E(66.8, 68.46, t)):
            with move(419, 356 - 17 * E(66.75, 69.68, t)):
                for j, ch in enumerate("听见重庆"):
                    x = (j - 1.5) * 157
                    letter(ch, x + 3, 12, 164, "132346", True)
                    letter(ch, x, 6, 164, "fff2c6", True)
                seal("渝", 349, -37, 28)
    if t > 72.62:
        rect(-1, -1, 902, 1602, "071222", E(72.62, 74.92, t))


def tilt(t, extra, large):
    # Let the original frame move wholly above the top edge. Only the
    # river is visible when the shore plates exchange.
    a = E(54.0, 54.54, t)
    target = ink.C
    base = sc.screen
    h, w = base.shape[:2]
    for fn, dy, opacity in [
        (cross, 1484 * E(52.18, 54.23, t), 1 - a),
        (oldtown, 1497 * (1 - E(54.25, 56.47, t)), a),
    ]:
        if opacity <= 0:
            continue
        ink.C = large.getCanvas()
        sc.screen = extra
        with move():
            fn(t)
        ink.C.flush()
        offset = dy * w / 900
        row = int(offset)
        sub = offset - row
        image = sk.Image.fromarray(
            extra[row : row + h + 1], colorType=sk.ColorType.kRGBA_8888_ColorType
        )
        target.save()
        target.resetMatrix()
        target.drawImage(
            image,
            0,
            -sub,
            sk.SamplingOptions(sk.FilterMode.kLinear),
            sk.Paint(Alphaf=opacity if fn == oldtown else 1.0),
        )
        target.restore()
    ink.C = target
    sc.screen = base


def travel(t, extra, large):
    if t < 43.25:
        roofs(t)
    elif t <= 52.18:
        cross(t)
    elif t < 56.47:
        tilt(t, extra, large)
    elif t < 61.75:
        oldtown(t)
    else:
        night(t)
