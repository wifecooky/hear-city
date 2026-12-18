"""Reverse angle from the promenade. Screen direction continues into the side-on ride."""

from festival import *
from hats import on_band

XSTART = 120
SLOPE = 0.18


def surface_y(x):
    return 234 + SLOPE * (x - XSTART)


def city(t):
    plate(dusk)
    giantwheel(1300, 250, 178, t)
    with move(-82, 183, 0.8):
        plate(palace, w=2200, h=570, k=1.66)
    rect(0, 629, 1600, 308, vert(629, 910, "6792cc", "254577", "313f77", "162955"))
    with move(-82, 1075, 0.8, -0.8):
        plate(palace, w=2200, h=570, k=1.66, alpha=0.195)
    for j in range(17):
        x = j * 101
        glow(x, 624, 103, palette[j % 6], 0.42, 1.94)
        for k in range(5):
            oval(
                x + 8 * sin(t * 1.42 + k * 4 + j),
                641 + 6 * k * k,
                18 + 12 * sin(t * 2 + j + k),
                2,
                "d9ffff",
                0.6 - 0.079 * k,
            )


def icehouse():
    # Rising launch pavilion, a row of vaulted archways and a long downhill run.
    for j in range(8):
        x = 33 + 222 * j
        y = surface_y(x)
        c = palette[(j + 1) % 6]
        h = 664 - y
        rect(x - 24, y + 35, 48, h - 35, lin(x - 24, 0, x + 24, 0, "3077c4", "adf7ff", c, "22427c"))
        for k in range(3):
            line(x - 17 + 16 * k, y + 42, x - 17 + 16 * k, 657, "edfff7", 2, 0.74)
        for k in range(1, int(h / 24)):
            line(x - 23, 664 - k * 24, x + 22, 664 - k * 24, "d6ffff", 2, 0.63)
        rect(x - 38, 650, 76, 16, "a1edf5", 1, 4)
        line(x - 38, 664, x + 38, 664, "fff7d5", 3)
        oval(x, 665, 78, 10, "183673", 0.31)
        n = surface_y(x + 222)
        pts = [
            (x, y + 56),
            (x, y + 190),
            (x + 31, y + 51, x + 187, n + 53, x + 222, n + 186),
            (x + 222, n + 52),
        ]
        poly(pts, vert(y + 60, n + 183, "23537e", "63d2fc", "edc3ef"))
        curve([pts[1], pts[2]], "d0fcfc", 5)
        curve(
            [(x + 4, y + 187), (x + 34, y + 55, x + 187, n + 57, x + 218, n + 185)], "ffc774", 2.4
        )
        flake(x + 111, y + 99, 15, "ffd894")
    band = [
        (-10, surface_y(-10)),
        (1610, surface_y(1610)),
        (1610, surface_y(1610) + 91),
        (-10, surface_y(-10) + 91),
    ]
    poly(band, lin(0, 0, 1600, 320, "0d93c0", "3b88df", "8bebf1", "7780d7", "6ab1ee", "375dae"))
    with clip(path(band)):
        for j in range(36):
            x = j * 48
            line(x, 144, x, 751, "efffff", 2, 0.68)
            for k in range(2):
                line(x - 54, 126 + 273 * k, x + 48, 395 + 273 * k, "b7fdff", 2, 0.48)
    for h, c, w in [
        (0, "e5ffff", 8),
        (9, "99fafa", 4),
        (24, "edfefa", 2),
        (80, "fbd56c", 5),
        (90, "76f6fc", 6),
    ]:
        line(-5, surface_y(-5) + h, 1604, surface_y(1604) + h, c, w)
    for k in range(10):
        x = 116 + 168 * k
        y = surface_y(x)
        line(x, y, x, y - 128, "173960", 11)
        line(x, y, x, y - 125, "65e3f7", 5)
        flake(x, y - 109, 19, cream)
        dot(x, y - 132, 8, "fff9c5")
        glow(x, y - 132, 47, "ffc450", 0.71)


def pavilion():
    tower(38, 649, 148, 458, "66e2f1", 1)
    tower(119, 645, 89, 387, "8e8dff", 1)
    tower(183, 655, 69, 245, "4cebea", 1)
    tower(84, 648, 112, 341, "75bfee", 2)
    flake(91, 419, 29, "e7ffff")
    glow(94, 421, 99, "ffecae", 0.57)
    rect(24, 168, 121, 114, vert(166, 280, "b2ffff", "86caee", "61cfea"), 1, 17)
    for x in range(33, 142, 12):
        line(x, 170, x, 276, "ebffff", 2.6, 0.61)
    poly([(-35, 169), (81, 104), (171, 169)], "4b9cda")
    curve([(-27, 173), (81, 102), (171, 172)], "d8ffff", 5)
    flake(83, 214, 33, cream)
    glow(83, 214, 81, "ffefce", 0.6)


def cart_x(t, when):
    d = max(0, t - when)
    return 66 + 179 * d + 103 * d * d


RUNS = ((41.68, "ffbb45"), (43.56, "597df1"), (46.13, "f1a342"))


def little_sled(t, start, color):
    x = cart_x(t, start)
    if t < start or x > 1730:
        return
    angle = degrees(atan2(SLOPE, 1))
    with move(x, surface_y(x) - 1, 1, rot=angle):
        for j in range(14):
            a = (3.27 * t + j * 0.723) % 1
            line(
                -35 - 41 * a,
                -2 - 8 * sin(pi * a),
                -38 - 44 * a,
                -1 - 7 * sin(pi * a),
                "eeffff",
                1.8,
                1 - a,
            )
        curve([(-38, -9), (-32, -3), (23, -3), (40, -3, 41, -16)], "183254", 10)
        curve([(-39, -12), (-31, -7), (29, -7), (38, -8, 41, -17)], "ffbf48", 4)
        curve([(-17, -14), (1, -25), (21, -16)], "20325e", 12)
        line(20, -15, 25, -23, "ffebd3", 8)
        a = E(x, 80, 520)
        with move(-16, -12, rot=-5 - 17 * a):
            rect(-12, -31, 26, 32, color, 1, 9)
            oval(2, -39, 10, 12, "febc87")
            dot(7, -39, 1.37, ink)
            oval(-1, -46, 15, 11, "173461")
            oval(-1, -47, 14, 10, color)
            line(-14, -43, 14, -43, "123859", 3.5)
            curve([(-4, -23), (6, -10), (21, -19)], color, 8)
            dot(21, -19, 4.8, ink)


def overlook(t):
    plate(icehouse)
    for k in range(10):
        x = 116 + 168 * k
        y = surface_y(x)
        a = E(t, 44.79 + 0.187 * k, 45.33 + 0.187 * k)
        glow(x, y - 132, 91, "ffdb81", 0.6 * a)
        star(x, y - 132, 7 + 19 * a + 7 * bell(t, 45.27 + 0.187 * k, 0.17), "fffec7", 0.75)
        glow(x, y + 34, 117, palette[k % 6], 0.6 * a, 1.37)
        for j in range(6):
            px = x + 28 * j
            dot(px, surface_y(px) + 68, 3.6, "fff8b3", 0.42 + 0.55 * a)
    for when, c in RUNS:
        little_sled(t, when, c)
    plate(pavilion, w=291, h=715)
    for j in range(11):
        x = (67 + 139 * j + (-1) ** j * (t - 43.5) * 24) % 1670 - 32
        y = 701 + 7 * (j % 3)
        little(x, y, 0.7 + 0.09 * (j % 3), t + j * 0.27, j, (-1) ** j)
    snowing(t, 101, wind=-21)


def wool_back(t, girl, yaw):
    c, deep, hi = ("ef4328", "8b1630", "ffad68") if girl else ("2d6586", "122846", "7cc0cc")
    h = 17 * sin(yaw)
    oval(0, 8, 61, 59, "4f263a" if girl else "a59385")
    for n in range(-5, 6):
        ox = n * 9.5
        yy = 42 - 0.008 * ox * ox
        curve(
            [(ox, -16), (ox + 10 * sin(yaw), yy - 18, ox - 5 + 8 * sin(yaw), yy)],
            "ab6752" if girl else "d9bba3",
            2.2,
            0.47,
        )
    s = 1 if yaw > 0 else -1
    with move(0, 0, s, 1):
        reveal = E(abs(yaw), 0.12, 0.77)
        if reveal > 0.01:
            with move(57, 11, reveal, 1):
                oval(0, 0, 13, 33, "f7b574")
                oval(-1, 1, 7, 10, "eb9d69")
                if not girl:
                    line(-3, 0, 15, -3, ink, 2.2)
    crown = [(-65, -1), (-68, -70, -35 + h, -99, h, -98), (36 + h, -99, 72, -70, 66, -1)]
    poly(crown, lin(-60, -20, 54, -64, deep, c, hi))
    with clip(path(crown)):
        for j in range(-9, 10):
            a = j * tau / 26 + yaw
            if cos(a) <= 0:
                continue
            x = 65 * sin(a)
            curve([(x, -20), (x, -69, x * 0.7 + h, -91, h, -99)], deep, 2 * cos(a), 0.61)
            curve(
                [(x + 2, -20), (x + 2, -69, x * 0.7 + h + 3, -91, h, -99)], hi, 1.25 * cos(a), 0.52
            )
    cuff = [
        (-69, -25),
        (-68, -34, -61, -34),
        (0, -22, 61, -34),
        (69, -33, 69, -26),
        (67, -9),
        (67, -4, 60, -3),
        (0, 9, -58, -3),
        (-68, -3, -69, -12),
    ]
    poly(cuff, vert(-32, 4, c, deep))
    for y in [-29, -7]:
        curve([(-63, y), (0, y + 12, 63, y)], cream, 2.33, 0.9)
    for j in range(-12, 13):
        a = yaw + j * tau / 29
        if cos(a) < 0.03:
            continue
        x, y, w = 64 * sin(a), -17 + 5.2 * cos(a) ** 2, 5.2 * cos(a)
        poly([(x - w, y), (x, y - 5), (x + w, y), (x, y + 5)], cream, 0.95)
    if girl:
        for j in range(12):
            a = j * tau / 12
            dot(h + 19 * cos(a), -100 + 17 * sin(a), 6.3, "fff3cf")
        dot(h, -100, 20, rad(h - 5, -104, 26, "ffffdf", "ffdfad"))


def point(t):
    a = E(t, 43.99, 45.04) * E(t, 47.28, 46.41)
    reach = E(t, 45.19, 46.13)
    shoulder = (48, 91)
    elbow = plus(shoulder, polar(radians(76 - 105 * a), 78))
    angle = 49 - 110 * a + 27 * reach * a
    hand = plus(elbow, polar(radians(angle), 78))
    for col, w in [("6b2538", 43), ("e6372a", 38)]:
        curve([shoulder, elbow, hand], col, w)
    with move(*elbow, rot=angle):
        for u in (12, 30):
            curve([(u, -17), (u + 6, 0, u, 17)], "922338", 2.2)
        line(0, -14, 58, -14, "ff9161", 4)
        rect(47, -21, 21, 42, "a61d2e", 1, 3)
        rect(53, -21, 3, 42, cream)
        mitt(85, 0, 0, True)
        line(91, -3, 108, -4, "ef5332", 10)


def observer(t, girl, push):
    a = E(t, 43.5, 45.21)
    x = (430 if girl else 1128) + (-1 if girl else 1) * (28 * a + 190 * push)
    y = (661 if girl else 622) + sin(11 * (t - 43.5)) * 6 * (1 - a) - a * 13 + 521 * push
    z = (1.49 if girl else 1.62) + 0.15 * push
    look = E(t, 43.46, 44.96) if girl else E(t, 43.65, 45.34)
    c, hi, deep = ("e42e2a", "ff9858", "7c1a40") if girl else ("20557a", "60a0af", "112544")
    with move(x, y, z):
        if girl:
            point(t)
        poly(
            [(-107, 245), (-90, 112, -100, 91, -33, 66), (17, 54, 78, 69, 95, 109), (106, 245)],
            lin(-85, 65, 87, 181, hi, c, deep),
        )
        for j in range(5):
            yy = 109 + j * 25
            curve([(-90, yy), (0, yy + 30, 93, yy)], deep, 3, 0.58)
        for s in (-1, 1):
            if girl and s == 1:
                continue
            with move(s * 75, 107, rot=-s * 6):
                rect(-24, -18, 51, 164, vert(-11, 129, hi, c, deep), 1, 22)
                for j in range(4):
                    line(-22, 23 + j * 28, 22, 24 + j * 28, deep, 2, 0.67)
        ang = (-0.56 if not girl else -0.29) + 0.96 * look
        with move(5 * ang, -5 - 3 * sin(t * 3), 1, rot=(-9 if girl else -6) + 13 * look):
            wool_back(t, girl, ang)
        rect(-71, 39, 140, 48, vert(39, 87, "ffdf81", "ed8a2a", "963436"), 1, 17)
        curve([(-69, 60), (-9, 81, 67, 58)], "fff1bf", 3, 0.72)
        if girl:
            for j in range(6):
                bx = -9 + sin(3 * t - j * 0.48) * 6 + 9 * ang
                oval(bx, 31 + j * 12, 14 - j * 0.77, 13, "522634")
                line(bx - 8, 31 + j * 12, bx + 4, 34 + j * 12, "a74d39", 2.4)
            rect(bx - 11, 88, 23, 8, "ffb12a", 1, 4)


def lookout(t):
    a = E(t, 43.5, 45.51)
    push = E(t, 46.53, 49.5)
    z = 1.013 + 0.034 * a + 0.833 * push
    x = 800 + 18 * a + 72 * push
    y = 450 - 15 * a + (surface_y(890) - 154 / 1.88 - 435) * push
    with camera(x, y, z):
        city(t)
        overlook(t)
    if push < 0.997:
        for g in (True, False):
            observer(t, g, push)
    snowing(t, 37, wind=-41)
