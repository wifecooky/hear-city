"""Shichahai, the bicycle lane, the two towers and the return home."""

from math import cos, exp, pi, sin

import film as f
from film import (
    RNG,
    cached,
    dot,
    glow,
    lin,
    line,
    move,
    oval,
    poly,
    rad,
    rect,
    smooth,
    vert,
)
from finish import label, seal

from . import arrival, walk
from .architecture import (
    brickhall,
    frieze,
    hallbody,
    roof,
)
from .art import (
    branch,
    bricks,
    glints,
    grove,
    heaven,
    lantern,
    leaf,
    mountains,
    scatter,
    sparkle,
)
from .bike import cyclist
from .morning import caps, foregroundtiles, hutongs, stone
from .pigeon import fly, group


def pagoda(x, y, z):
    with move(x, y, z):
        stone = lin(-67, 0, 66, 0, "876572", "e8cfa7", "fff5d6", "ffca7e")
        for j in range(5):
            rect(-103 + 4 * j, -13 * j, 206 - 8 * j, 14, stone)
            rect(-103 + 4 * j, -13 * j, 206 - 8 * j, 2, "ffddad")
        poly(
            [
                (-61, -58),
                (-54, -121, -125, -194, -34, -210),
                (35, -210),
                (128, -199, 53, -107, 61, -58),
            ],
            stone,
        )
        for i in range(4):
            w = 55 + 4 * sin(i)
            rect(-w, -210 + i * 8, 2 * w, 6, "cca273")
            rect(-w, -210 + i * 8, 2 * w, 2, "fff9e8")
        rect(-36, -230, 72, 26, "bb6238")
        for i in range(14):
            v = 32 - i * 1.47
            rect(-v, -233 - i * 6, v * 2, 7, stone)
            rect(-v, -233 - i * 6, v * 2, 2, "bc896b")
        oval(0, -325, 37, 10, "674240")
        poly([(-39, -327), (-2, -333, 0, -346), (4, -333, 39, -327)], "f2b949")
        dot(0, -345, 9, "ffda7d")
        line(0, -365, 0, -348, "a45122", 4)
        dot(0, -362, 3, "ffdf76")


@cached
def bank():
    r = RNG(375)
    pagoda(490, 369, 0.709)
    for j in range(34):
        X = 74 * j
        y = 433 + sin(j) * 28 - 117 * exp(-(((X - 430) / 267) ** 2))
        grove(X, y, r.uniform(57, 95), r.choice([3, 4, 5, 5]), r, 0.94)
    for j in range(14):
        X = 170 * j
        y = 482 + r.uniform(-8, 13)
        hallbody(X, y, 171, 53, 5, True)
        roof(X, y - 51, 198, 34, r.choice(["night", "slate", "slate"]), "hut", 0.88)
    for j in range(34):
        x = j * 72
        if not 250 < x < 720 or j % 8 == 0:
            grove(x, 443 + r.uniform(-31, 53), r.uniform(31, 117), r.choice([0, 3, 4, 4, 5]), r)
    rect(0, 484, 2380, 30, "332334")
    for j in range(142):
        x = 15 * j + 3
        dot(x, 481, 2.6, "ffcd66")
        glow(x, 482, 19, "ff6924", 0.6)


@cached
def jadebridge():
    # arch and balustrade
    poly(
        [
            (0, 200),
            (53, 199),
            (116, 43, 268, 45, 310, 200),
            (573, 200),
            (660, 5, 870, 13, 917, 200),
            (1188, 200),
            (1285, 35, 1414, 58, 1474, 200),
            (1552, 200),
            (1552, 96),
            (734, -49, 0, 110),
        ],
        vert(42, 200, "f3c896", "9e6561", "44263a"),
    )
    for x, w, y in [(175, 246, 99), (745, 346, 61), (1335, 284, 94)]:
        poly(
            [(x - w * 0.5, 203), (x - w * 0.34, y - 66, x + w * 0.35, y - 66, x + w * 0.51, 209)],
            "e3a26e",
            0.74,
            6,
        )


@cached
def balustrade():
    for i in range(42):
        x = i * 37.8
        y = 32 + 0.000126 * (x - 801) ** 2
        rect(x - 3, y - 25, 6, 29, "f7d198")
        dot(x, y - 25, 4, "fff1b2")
        for a in [0, 12, 19]:
            line(x, y - a, x + 38, 32 + 0.000126 * (x + 38 - 801) ** 2 - a, "ffe2ae", 4)


def boat(x, y, z, t, lit):
    with move(x, y + sin(t * 2.2) * 2, z, z):
        for i in range(7):
            s = (i * 0.146 + t * 0.39) % 1
            oval(-192 - 124 * s, 6 + s * 11, 75 + 117 * s, 5 + s * 7, "ffd585", 0.69 * (1 - s), 1.5)
        for i in range(19):
            xx = -118 + 14 * i
            yy = 10 + sin(i * 394 + t * 3) * 7 + i * 1.3
            oval(xx, yy, 43, 7.2, "2b1b34", 0.43)
        for j in range(6):
            X = -115 + j * 45
            poly([(X - 1, -24), (X + 5, -24), (X + 9, -121), (X - 2, -121)], "501f1c")
            if j < 5:
                rect(X + 8, -110, 33, 68, vert(-107, -39, "7b231b", "fb9433", "813022"), 0.92)
                for k in range(4):
                    rect(X + 8 + k * 9, -108, 3, 70, "632622")
                rect(X + 4, -54, 42, 14, "3a1d27")
        poly(
            [
                (-169, -126),
                (-93, -119, -121, -140, -81, -144),
                (88, -144),
                (115, -126, 118, -116, 161, -124),
                (146, -93, -108, -91, -169, -126),
            ],
            vert(-144, -106, "2f3347", "153140", "10212e"),
        )
        poly([(-169, -126), (-103, -95, 119, -101, 161, -124)], "ffbd53", 1, 3)
        for X in [-131, 136]:
            lantern(X, -112, 0.56, t, True)
            for i in range(18):
                oval(
                    X + 5 * sin(i + t * 6),
                    12 + 4 * i,
                    8 + 6 * cos(i * 2 + t),
                    2.4,
                    "ff8040",
                    0.63 - i * 0.033,
                )
        poly(
            [
                (-231, -49),
                (-114, -25, 168, -24, 226, -54),
                (204, -12, 176, 4, 140, 3),
                (-181, 4),
                (-201, -1, -231, -49),
            ],
            vert(-40, 1, "974026", "6c1f21", "291929"),
        )
        poly([(-231, -47), (-112, -25, 172, -24, 225, -54)], "f6a444", 1, 5)
        poly([(-213, -29), (-92, -11, 169, -12, 210, -37)], "f5ac55", 1, 2)
        a = t * 2.81
        with move(-170, -39):
            hip = (0, -26)
            head = (7 - 6 * sin(a), -65)
            for xx in [-14, 9]:
                line(*hip, xx, 4, "291b2b", 8)
            f.tapered(hip, head, 10, 13, "463045", "2f2131")
            with move(head[0], head[1] - 8, 1):
                oval(0, 0, 9, 12, "ce8351")
                poly([(-9, -7), (4, -17, 11, -9, 9, 1), (-9, -1)], "21182a")
                oval(0, -6, 20, 4, "402531")
                poly([(-17, -7), (-8, -13, 0, -16), (17, -7)], "83563c")
            o = (-26, -12)
            dx = -cos(0.45 + 0.23 * sin(a))
            dy = sin(0.45 + 0.23 * sin(a))
            line(o[0] - 59 * dx, o[1] - 59 * dy, o[0] + 163 * dx, o[1] + 163 * dy, "3d1f29", 6)
            line(o[0] + 111 * dx, o[1] + 111 * dy, o[0] + 156 * dx, o[1] + 156 * dy, "623433", 12)
            for k in (0, 1):
                h = (o[0] - (43 + 15 * k) * dx, o[1] - (43 + 15 * k) * dy)
                p = f.elbow(head, h, 22, 23, 1)
                line(*head, *p, "583243", 9)
                line(*p, *h, "783f35", 7)
                dot(*h, 4, "e3a15a")
        for j in range(-1, 4):
            f.ripple(
                -319 - j * 36,
                28 + 2 * j,
                (t - 0.024 - 2.236 * j) % 13,
                94,
                0.13,
                "ffdeb2",
                0.91,
                0.85,
            )
        for i in range(37):
            k = (i * 0.043 + t * 0.94) % 1
            oval(192 - k * 221, 5 + 9 * sin(k * pi), 15 * k + 4, 1.31, "ffe7a8", 0.93 - k * 0.87)


@cached
def abutment():
    r = RNG(416)
    bricks(0, 179, 296, 55, 32, "925949", "442836", r)
    for j in range(8):
        grove(19 + j * 32, 130 + r.uniform(-33, 29), r.uniform(40, 80), r.choice([3, 4, 5]), r)
    for j in range(15):
        dot(6 + j * 20, 176, 1.8, "ffe9ac")
        glow(6 + j * 20, 175, 9, "f17125", 0.84)


def lake(t, *, disc_alpha=1.0):
    k = t / 5.5
    sx = 1132 - 26 * t
    heaven(t, 4, sx, 266 + 55 * k, 110, 526, disc_alpha=disc_alpha)
    mountains(t, 4, 481)
    bank(x=-91 - 37 * k, y=57, w=2232, h=499)
    glow(sx, 331, 499, "ff8628", 0.53)
    jadebridge(x=654 - 158 * k, y=417, w=1551, h=209, z=0.67)
    walk.bridge_visitors(t, 654 - 158 * k)
    balustrade(x=654 - 158 * k, y=419, w=1551, h=209, z=0.67)
    abutment(x=378 - 158 * k, y=318, w=354, h=234)
    rect(0, 550, 1600, 355, vert(550, 912, "f7a85b", "9c4f56", "392238", "132238"))
    f.water(550, t * 0.72, sx, 1.55, 0.93, 1, 1.24)
    glints(t, sx, 550, 340)
    with move(368 + t * 154, 704 + 8 * t, 1.03 + t * 0.047):
        for j in range(26):
            v = j / 26
            dx = sin(j * 1.73 + t * 3.17) * 9 + sin(j * 0.48 - t * 6) * 7
            w = 158 - 25 * v + dx
            rect(-w + dx, 3.4 * j, 2 * w, 3.7, "211428", 0.72 - v * 0.39)
            for k0 in [-1, 1]:
                oval(k0 * 131 + dx, 3.4 * j, 22 - v * 6, 2.1, "ff9c31", 0.65 - v * 0.45)
            for k0 in range(5):
                if 5 < j < 20:
                    oval(
                        -91 + k0 * 45 + dx,
                        j * 3.4,
                        12 + 9 * sin(k0 * 5 + j + t * 4),
                        1.8,
                        "ff933c",
                        0.41,
                    )
    boat(368 + t * 154, 701 + 8 * t, 1.03 + t * 0.047, t, 1)
    group(t, 1668 - 218 * t, 227 - 16 * t, 0.151, -1, 11, 27)
    f.willow(-27 - t * 17, -3, 1.04, t, 26, 27, 1)
    f.willow(1742 - t * 6, -11, -1.34, t, 514, 24, 1)
    sparkle(t, 418, 63)


@cached
def alleyfront():
    for X in (0, 1910):
        stone(37, x=X, y=214, w=2200, h=702)
    with move(0, 158, 1, 0.57):
        for X in (0, 2114):
            caps(31, False, x=X, y=0, w=2211, h=263, scale=1.3)
    for x in (436, 2037):
        with move(x, 784):
            rect(-320, -508, 643, 509, "3e2431")
            rect(-287, -518, 574, 518, vert(-533, 0, "3c1323", "b12617", "731d19"))
            for j in range(-14, 15):
                line(j * 20, -506, j * 20, -4, "2c1321", 2, 0.32)
            for sg in [-1, 1]:
                x = 112 * sg
                rect(
                    sg * 303 - 28,
                    -519,
                    56,
                    527,
                    lin(sg * 303 - 28, 0, sg * 303 + 28, 0, "400f14", "b73419", "7c2117", "3a1416"),
                )
                for i in range(7):
                    for j in range(4):
                        dot(
                            (47 + 65 * j) * sg,
                            -430 + 58 * i,
                            6.83,
                            rad(
                                (47 + 65 * j) * sg + 2,
                                -433 + 58 * i,
                                8,
                                "ffc253",
                                "b86e26",
                                "682721",
                            ),
                        )
                dot(sg * 52, -248, 29, "c9812c")
                for j in range(10):
                    a = j * 0.6283
                    dot(sg * 52 + 19 * cos(a), -247 + 18 * sin(a), 6, "61311f")
                dot(sg * 52, -248, 14, "e29d3a")
                oval(sg * 52, -224, 17, 23, "3c1e1b", 1, 8)
                oval(sg * 52 + 1, -226, 17, 21, "ffc765", 1, 4)
                rect(sg * 252 - 17, -387, 36, 271, "e14519", 1, 1)
                for j, ch in enumerate("春满人间福满门" if sg == 1 else "天增岁月人增寿"):
                    label(ch, sg * 252, -354 + 35 * j, 0, 30, "422124", 0.94, 0, True)
                rect(sg * 301 - 51, -81, 103, 85, "aca092", 1, 6)
                dot(301 * sg, -83, 51, "c8ae8f")
                dot(301 * sg, -87, 42, "53454a", 1, 3)
                dot(301 * sg, -87, 32, "655b55", 1, 6)
            rect(-5, -475, 10, 474, "2e1420")
            rect(-324, -36, 651, 35, "75665e")
            rect(-339, -20, 679, 18, "a58d71")
            frieze(-340, -530, 680, 63, 12)
            roof(0, -533, 852, 174, "slate", "hip", 0.77)
            rect(-260, -488, 520, 173, vert(-488, -318, ("240d1c", 0.77), ("3a0b18", 0)))
    for j in range(2):
        X = 1044 + j * 324
        rect(X - 81, 394, 160, 183, "431e22")
        rect(X - 71, 406, 140, 159, vert(405, 554, "64342e", "ffc05b", "7e1c17"))
        for i in range(8):
            line(X - 69 + i * 19, 406, X - 69 + i * 19, 565, "4d1b15", 7)
            line(X - 73, 405 + i * 22, X + 69, 405 + i * 22, "6e2819", 5)
        roof(X, 396, 233, 55, "slate", "hut", 0.82)
    rect(0, 0, 3058, 876, lin(0, 0, 807, 816, ("2b1a3e", 0.1), ("1e152a", 0.35)), 0.63)


def kitten(t, x, y):
    with move(x, y, 1.22):
        oval(11, -21, 34, 22, "48202a")
        poly(
            [
                (-26, -9),
                (-15, -22, -40, -58, -23, -72),
                (2, -90, 6, -68, 12, -52),
                (32, -26, 37, -31, 36, -6),
            ],
            "392637",
        )
        with move(-17, -66, 1, 1, 8 * sin(t * 2)):
            poly(
                [
                    (-21, 1),
                    (-26, -24),
                    (-13, -16),
                    (3, -19, 9, -15),
                    (21, -26),
                    (21, -3),
                    (26, 15, -21, 26, -21, 1),
                ],
                "392637",
            )
            for xx in (-13, 4):
                oval(xx, 0, 4, 3, "ffcc57")
                dot(xx - 1, -0.5, 1.84, "23172c")
            dot(-4, 6, 2, "ffc47e")
            line(9, -15, 20, -24, "ffc068", 2.5)
        poly(
            [(33, -19), (98, -27, 34, -70, 70 + 7 * sin(t * 3), -71 + 9 * sin(3 * t))],
            "392637",
            1,
            10,
        )
        line(-13, -30, -11, -4, "584552", 2)
        oval(-17, -3, 9, 3, "c49d82")


def alley(t, *, disc_alpha=1.0):
    heaven(t, 4, 1400, 71, 72, disc_alpha=disc_alpha)
    rect(0, 751, 1600, 164, vert(765, 909, "b36842", "71434a", "532b39"))
    p = -172 * t - 62
    alleyfront(x=p, y=0, w=3168, h=798, z=1, scale=1.19)
    for X in (436, 2037):
        for sg in [-1, 1]:
            lantern(p + X + sg * 293, 256, 2.04, t, True)
        line(p + X - 317, 784, p + X + 314, 784, "231126", 5)
    kitten(t, 1388 + p, 157)
    for j in range(5):
        line(0, 792 + j * 26, 1600, 792 + j * 26, "4c2629", 1.4)
    for j in range(23):
        x = 131 * j + p
        line(x, 798, x + (x - 800) * 0.106, 900, "52353b", 1.3)
    for j in range(56):
        x = 61 * j + p
        leaf(x, 795 + (j * 91) % 107, 0.76, j * 46, "e9ad36", 0.37)
    v = 225 * t + 168
    cyclist(v, 737, 1.31, t, 0.7, "174666", "268d92", True)
    branch(t, True, -414 - 24 * t, -237, 1.21, 55, 1)
    branch(t, False, -440 + 56 * t, -212, 1.07, 34, 1)
    glow(1431 - 16 * t, 64, 662, "ffb040", 0.39)
    scatter(t, 293, 18)
    sparkle(t, 631, 28)


def drum(t, *, disc_alpha=1.0):
    v = t / 4.75
    heaven(t, 5, 1028, 148, 65, 580, disc_alpha=disc_alpha)
    mountains(t, 5, 475)
    hutongs(-87 - 37 * v, 360, 0.88, 99, 1)
    brickhall("bell", 1163 - 85 * v, 579 + 44 * v, 0.441 + 0.04 * v)
    k = 0.70 + 0.083 * v
    X = 582 + 61 * v
    Y = 759 + 93 * v
    brickhall("drum", X, Y, k)
    for level, wt in [(-450, 790), (-649, 737), (-735, 756)]:
        for i in range(41):
            x = X + (i * 0.025 - 0.5) * wt * k
            y = Y + k * (level - 19 * abs(i / 20 - 1) ** 5)
            dot(x, y, 2.15, "ffefae")
            glow(x, y, 14, "ff690c", 0.68)
    for sg in [-1, 1]:
        for j in range(3):
            lantern(X + sg * (130 + 82 * j) * k, Y - 439 * k, 0.665, t, True)
    group(t, 1640 - 295 * t, 247 - 11 * t, 0.234, -1, 9, 841)
    fly(2021 - 437 * t, 436 + 42 * sin(t * 1.62) - 65 * t, 0.71, t, 0.7, -1, 6, wh=True)
    hutongs(-117 - 161 * v, 544 + 142 * v, 0.953, 188, 1)
    with move(-82 - 278 * v, 794 + 159 * v, 1.12, 1.12, -4):
        foregroundtiles(False, w=2100, h=446)
    branch(t, False, -453 - 17 * t, -205, 0.94, 491, 2)
    lantern(1635 - 37 * t, -206, 5.1, t, True)
    sparkle(t, 41, 61)


@cached
def blurredroof():
    r = RNG(187)
    for i in range(9):
        x = i * 251
        rect(x - 123, 183, 275, 302, "1d2337")
        roof(x, 181, 307, 86, "night", "hut", 0.84)
        for j in range(13):
            u = x - 109 + j * 19
            rect(u, 218, 15, 104, vert(218, 316, "641a24", "f87e30", "d0532f"), 0.77)
            line(u, 241, u + 15, 241, "723434", 3)
            line(u, 287, u + 15, 287, "723434", 4)
    for j in range(88):
        x = r.uniform(0, 2179)
        y = r.uniform(143, 451)
        r1 = r.uniform(6, 27)
        dot(x, y, r1, "ffa944", 0.35, 0, 5.1)
        glow(x, y, r1 * 2.38, "ff782a", 0.52)
        dot(x, y, 0.72 * r1, "ffe493", 0.51, 0, 3.3)
    rect(0, 0, 2322, 639, vert(0, 509, ("242135", 0), ("181a30", 0.39), ("10142a", 0.8)))


@cached
def timber():
    r = RNG(92)
    rect(0, 0, 2457, 85, vert(0, 93, "ffdf8a", "d4894a", "9d4f31", "502321"))
    rect(0, 41, 2461, 317, vert(40, 292, "753428", "341222", "200d1a"))
    for i in range(661):
        x = r.uniform(0, 2496)
        y = r.uniform(1, 99)
        poly(
            [(x, y), (x + 34, y - 1, x + 65, y + 3, x + r.uniform(88, 269), y)],
            r.choice(["2c0f1b", "f7c86c"]),
            r.uniform(0.09, 0.47),
            r.uniform(0.41, 1.93),
        )
    for x in range(0, 2459, 176):
        dot(x, 75, 14, "3c1c20")
        dot(x + 1, 72, 12, "b05f37")
        dot(x + 3, 66, 6, "eaab56")
    for j in range(91):
        X = r.uniform(0, 2444)
        line(X, 36, X + r.uniform(40, 189), 36, "ffcb6d", 2, 0.48)


def home(t, *, disc_alpha=1.0):
    lens = smooth((t - 1.71) / 2.73)
    heaven(t, 6, 374 - 28 * t, 194 - 42 * lens, 85 + 32 * lens, 685, disc_alpha=disc_alpha)
    mountains(t, 5, 551)
    hutongs(-97 - 18 * t, 350, 0.99, 64, 1)
    with move(-51 - t * 21, 385 - 48 * lens, 1.08 + 0.127 * lens):
        blurredroof(w=2300, h=595)
    r = RNG(233)
    for i in range(26):
        X = r.uniform(0, 1671)
        Y = r.uniform(331, 757)
        R = r.uniform(8, 27)
        dot(X, Y, R, "ffd894", 0.102 + 0.093 * sin(i * 6 + t), 0, 5)
        glow(X, Y, R * 2.35, "ff7124", 0.18)
    sparkle(t, 313, 41)
    cx, yy, zoom = arrival.camera(t)
    timber(x=cx - 1215 * zoom, y=yy, w=2457, h=307, z=zoom)
    arrival.draw_landing(t)
    a = max(0, t - 1.216)
    leaf(
        cx + zoom * (-296 - a * 170),
        yy + zoom * (19 - 101 * sin(min(pi, a * 3.64)) + 128 * max(0, a - 0.86) ** 1.45),
        1.55 * zoom,
        117 + 247 * a,
        "ea9c36",
        0.85,
    )
    glow(1601, 543, 571, "ff9241", 0.255)
    sparkle(t, 123, 33)


def title(t, *, disc_alpha=1.0):
    v = t / 5
    heaven(t, 6, 1276 + 8 * t, 151 + 9 * v, 96, 722, disc_alpha=disc_alpha)
    mountains(t, 6, 672)
    hutongs(-210 + 9 * t, 528, 0.91, 49, 1)
    brickhall("bell", 953 + t * 3, 727, 0.354)
    k = 0.678 + 0.037 * v
    X = 1254 + 7 * t
    Y = 758 + 21 * v
    brickhall("drum", X, Y, k)
    for level, wt in [(-450, 790), (-649, 737), (-735, 756)]:
        for i in range(49):
            x = X + (i / 48 - 0.5) * wt * k
            y = Y + k * (level - 17 * abs(i / 24 - 1) ** 5)
            dot(x, y, 2, "ffefae")
            glow(x, y, 11, "ff8b0c", 0.69)
    for sg in [-1, 1]:
        for j in range(3):
            lantern(X + sg * (133 + 85 * j) * k, Y - 439 * k, 0.68, t, True)
    hutongs(-449 + 31 * t, 632, 0.923, 517, 1)
    with move(-330 + 37 * t, 859, 1.31, 1.31, -4.1):
        foregroundtiles(False, w=2123, h=433)
    branch(t, True, -831 + 9 * t, -285, 0.93, 173, 1)
    group(t, 1731 - 157 * t, 189, 0.13, -1, 6, 341)
    rect(0, 0, 1011, 615, rad(496, 316, 489, ("07192d", 0.46), ("052036", 0)))
    sparkle(t, 873, 41)
    with move(517, 337, 1, 1, -3.4):
        for j, c in enumerate("听见北京"):
            op = smooth((t - 0.12 - j * 0.192) / 0.73)
            label(
                c,
                [-375, -191, -2, 181][j],
                [-2, 16, -10, -1][j] + 12 * (1 - op),
                0,
                [193, 179, 201, 197][j],
                "ffedc3",
                op,
                0,
                False,
                0.49,
                0.34,
            )
        seal(406, -63, 1.18, smooth((t - 1.19) / 0.57), "京华")
        a = smooth((t - 1.08) / 0.79)
        line(-172, 68, -21, 68, "f9c977", 1.45, a * 0.88)
        line(19, 68, 168, 68, "f9c977", 1.45, a * 0.88)
        poly([(0, 61), (7, 68), (0, 75), (-7, 68)], "ffd57c", a)
        label(
            "一声鸽哨，一座京城。",
            2,
            139 + 12 * (1 - a),
            1,
            40,
            "fff4d7",
            smooth((t - 1.37) / 0.94),
            8,
            True,
            0.74,
        )
