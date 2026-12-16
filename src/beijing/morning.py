"""Courtyard, shadows on the wall, Yongdingmen and the tram."""

from math import cos, pi, sin

import skia as sk

import film as f
from film import (
    RNG,
    cached,
    dot,
    glow,
    lerp,
    lin,
    line,
    move,
    oval,
    poly,
    rect,
    smooth,
    vert,
)
from finish import label

from . import walk
from .architecture import (
    brickhall,
    frieze,
    palette,
    roof,
    tablet,
)
from .art import (
    branch,
    bricks,
    grove,
    heaven,
    lantern,
    leaf,
    mountains,
    scatter,
    sparkle,
)
from .pigeon import fly, group


@cached
def row(seed, night, density):
    rng = RNG(seed)
    for i in range(24):
        x = i * 111
        y = rng.uniform(109, 151)
        grove(x, y, rng.uniform(29, 108), rng.choice([0, 1, 2, 4]) if not night else 5, rng, 0.79)
    if night:
        rect(0, 135, 2513, 246, "172133")
    for j in range(3):
        for i in range(17):
            x = i * 157 + rng.uniform(-40, 31)
            y = 133 + j * 79 + rng.uniform(-19, 19)
            w = rng.uniform(128, 205)
            rect(x - w * 0.47, y, w * 0.94, 96, "24313a" if not night else "101623")
            for k in range(7):
                X = x + (k - 3) * 0.109 * w
                rect(
                    X - w * 0.042,
                    y + 9,
                    w * 0.079,
                    41,
                    rng.choice(["d57641", "ffbd55", "ea5527"])
                    if night and rng.random() < 0.59
                    else "422330",
                )
                line(X, y + 10, X, y + 50, "41212a", 1)
                line(X + 10, y, X + 10, y + 64, "882818" if not night else "612635", 4)
            roof(
                x,
                y,
                w,
                w * rng.uniform(0.19, 0.27),
                "slate" if not night else "night",
                "hut",
                0.915,
                i + j * 173,
            )
            if rng.random() > 0.62:
                grove(
                    x + w * 0.48,
                    y + 28,
                    rng.uniform(31, 74),
                    rng.choice([0, 1, 2, 3, 4]) if not night else 5,
                    rng,
                    0.66,
                )
    rect(0, 357, 2560, 41, "27343a" if not night else "10202e")


def hutongs(x, y, z, seed=15, night=0):
    row(seed, night, 1, x=x, y=y, w=2572, h=409, z=z, scale=1.28)


@cached
def stone(seed):
    rng = RNG(seed)
    bricks(0, 0, 2200, 720, 128, "84756b", "433d44", rng)
    for j in range(1149):
        x = rng.uniform(0, 2200)
        y = rng.uniform(0, 731)
        line(
            x,
            y,
            x + rng.uniform(-9, 43),
            y + rng.uniform(-2, 2),
            rng.choice(["f0d49b", "100f19"]),
            rng.uniform(1, 3.1),
            0.088,
        )


@cached
def caps(seed, gold):
    tone = palette["gold" if gold else "slate"]
    a, b, c, d, e, g = tone
    for j in range(-1, 61):
        x = j * 42
        X = x - 0.15 * (x - 939)
        poly([(x - 21, 197), (x + 21, 197), (X + 21, 18), (X - 21, 18)], vert(0, 197, d, c, b))
        line(x, 198, X, 19, b, 27)
        line(x, 198, X, 19, c, 23)
        line(x + 4, 198, X + 4, 19, d, 13)
        line(x + 8, 198, X + 8, 19, e, 3.3, 0.87)
        for m in range(5):
            Y = m * 35 + 23
            X0 = lerp(X, x, (Y - 20) / 177)
            poly([(X0 - 14, Y + 1), (X0, Y - 7, X0 + 18, Y + 3)], a, 0.76, 2.9)
            poly([(X0 - 14, Y + 2), (X0, Y - 5, X0 + 18, Y + 4)], e, 0.68, 1.73)
        dot(x, 200, 18, a)
        dot(x, 197, 16, lin(x - 19, 194, x + 17, 194, b, c, d, e))
        dot(x, 197, 12, b)
        for k in range(8):
            q = k * pi / 4
            with move(x + 7 * cos(q), 197 + 7 * sin(q), 1, 1, k * 45):
                oval(0, 0, 4, 2.55, d)
        dot(x, 197, 3.1, e)
        poly([(x - 17, 203), (x - 20, 218, x - 23, 226), (x - 32, 212, x - 29, 205)], c)
    for j in range(4):
        rect(0, j * 7, 2399, 7, [e, c, b, d][j])


@cached
def yard():
    stone(91, x=0, y=252, w=2200, h=720)
    rect(0, 260, 2200, 640, lin(0, 220, 2040, 830, "232435", ("473538", 0.04), "b4794c"), 0.85)
    for i in range(4):
        X = i * 398 + 37
        rect(X - 12, 294, 405, 586, "48161d")
        rect(X - 4, 282, 390, 585, "972b1e")
        for j in range(4):
            x = X + j * 97
            rect(x, 320, 90, 538, lin(x, 0, x + 90, 0, "471516", "952d1b", "591b1e"))
            rect(x + 6, 348, 77, 329, vert(340, 668, "271820", "a45135", "ed9f5e"))
            for p in range(6):
                line(x + 12 + p * 13, 349, x + 12 + p * 13, 677, "41151c", 4)
            for p in range(21):
                line(x + 6, 354 + p * 16, x + 83, 354 + p * 16, "541b17", 3)
            for p in range(4):
                for q in range(4):
                    Y = 359 + p * 86
                    U = x + 13 + q * 20
                    poly(
                        [
                            (U, Y + 12),
                            (U + 9, Y - 1),
                            (U + 18, Y + 12),
                            (U + 9, Y + 25),
                            (U, Y + 12),
                        ],
                        "ef8a39",
                        0.74,
                        1.62,
                    )
        rect(
            X - 28, 273, 39, 609, lin(X - 28, 0, X + 11, 0, "360e15", "77201a", "b33c1f", "4b1619")
        )
    rect(0, 244, 2200, 466, vert(261, 694, "251522", ("1a0b1d", 0.65), ("5e191c", 0)))
    frieze(0, 202, 2200, 101, 21)
    caps(65, False, x=-89, y=0, w=2340, h=235)


@cached
def foregroundtiles(gold):
    caps(71, gold, x=-128, y=8, w=2300, h=230)
    rect(0, 221, 2200, 219, "2c2331")
    caps(46, gold, x=-97, y=112, w=2300, h=230)
    rect(0, 330, 2200, 88, "271c28")
    for i in range(113):
        x = i * 20
        line(x, 343, x + 7, 400, "602e23", 8)
        dot(x + 7, 400, 4, "c38343")
    rect(0, 391, 2200, 43, vert(392, 435, "5c281d", "a54323", "441623"))


def morning(t):
    return 28 * t + 64 * smooth(t / 3.3)


def dawn(t, *, disc_alpha=1.0):
    u = t / 3
    heaven(t, 0, 1121 - 11 * t, 99 + 36 * u, 72, disc_alpha=disc_alpha)
    mountains(t, 0, 348)
    hutongs(-220 - 8 * t, 189 + 23 * u, 0.88)
    yard(x=-374 + 24 * t, y=158 + 37 * u, w=2190, h=897, z=0.922 + 0.016 * u)
    lantern(654 + 25 * t, 419 + 39 * u, 2.91, t, True)
    lantern(248 + 25 * t, 416 + 40 * u, 2.32, t, True)
    glow(1112 - 11 * t, 105, 517, "ffb749", 0.55)
    for i in range(5):
        x = 1054 + i * 69 - 7 * t
        poly(
            [(x, 60), (x + 22, 76), (x - 300 - i * 63, 962), (x - 381 - i * 63, 962)],
            vert(90, 897, "fff4b7", ("ffd99a", 0)),
            0.08 + 0.046 * sin(t + 1.9 * i),
        )
    with move(-263 + morning(t), 668 + 54 * u, 1.22, 1.22, -4.1):
        foregroundtiles(False, w=2146, h=430)
        for j in range(6):
            leaf(503 + j * 163, 116 + 24 * cos(j * 49), 1.37, 50 + j * 111, "fcc639")
    branch(t, True, -149 + u * 64, -95 - u * 17, 1.14, 18)
    branch(t, False, -404 - u * 20, -58, 1.08, 51)
    sparkle(t, 199, 99)
    scatter(t, 118, 13)


@cached
def redwall():
    r = RNG(337)
    rect(0, 0, 2340, 670, lin(0, 0, 1827, 631, "591923", "a4221d", "cd351b", "e24b21", "8c171d"))
    for i in range(1558):
        x = r.uniform(0, 2230)
        y = r.uniform(0, 654)
        oval(
            x,
            y,
            r.uniform(1, 11),
            r.uniform(0.24, 4),
            r.choice(["421023", "ffd080"]),
            r.uniform(0.03, 0.104),
        )
    rect(0, 0, 2340, 240, vert(0, 240, ("3a1022", 0.8), ("600e18", 0)))


@cached
def shade():
    rng = RNG(230)
    for i in range(12):
        x = rng.uniform(40, 789)
        poly([(-71, 698), (18, 336, x - 186, 393, x, -63)], "1b1530", 0.72, rng.uniform(5, 28), 6)
    for i in range(550):
        x = rng.uniform(-100, 775)
        y = rng.uniform(-41, 567)
        if x + y * 0.64 > rng.uniform(501, 1049):
            continue
        oval(x, y, rng.uniform(7, 29), rng.uniform(3, 15), "2d1629", rng.uniform(0.18, 0.73), 0, 5)


def shadowpass(t, *, disc_alpha=1.0):
    a = smooth((t - 0.79) / 2.6)
    Y = 112 + 515 * a
    heaven(t, 0, 1160, 233, 80, disc_alpha=disc_alpha)
    mountains(t, 0, 515)
    hutongs(-112 - 19 * t, 340, 0.821)
    group(t, 790 + (t - 2.2) * 395, 237 - 31 * t, 0.164, 1, 8, 82)
    with move(-180 - 83 * t, Y, 1, 1, 2 - 2 * a):
        rect(0, 638, 2340, 431, "961f19")
        redwall(x=0, y=47, w=2310, h=662)
        frieze(0, 0, 2310, 70, 30)
        shade(x=-33 + 8 * sin(2 * t), y=95, w=1120, h=641, opacity=0.56)
        f.C.saveLayer(None, sk.Paint(Alphaf=0.52))
        for i in range(7):
            X = -221 + 753 * (t + 0.016) - i * 239
            if -321 < X < 2050:
                fly(
                    X,
                    384 + 107 * sin(i * 3.17 + 0.87) + 24 * sin(i + t * 3) - 84 * t,
                    1.41 - 0.11 * i,
                    t,
                    i * 4.1,
                    ang=-7,
                    shadow=True,
                )
        f.C.restore()
        with move(0, -119, 1.1, 0.595):
            caps(91, True, x=-68, w=2322, h=236)
        glow(1770, 291, 548, "ff9041", 0.24)
    branch(t, False, -326 + 71 * t, -62 + 110 * a, 0.948, 37)
    scatter(t, 330, 11)


@cached
def copse(seed, night):
    rng = RNG(seed)
    for k in range(19):
        x = 135 * k + 51
        y = 212 + rng.uniform(-66, 64)
        grove(
            x, y, rng.uniform(63, 155), rng.choice([0, 1, 1, 2, 3, 4]) if not night else 5, rng, 1.4
        )
    rect(0, 286, 2440, 230, "172836" if night else "40342c")


def axes(t, *, disc_alpha=1.0):
    k = t / 4.6
    heaven(t, 0, 1188 - 16 * k, 213 - 27 * k, 91, disc_alpha=disc_alpha)
    mountains(t, 0, 468 + 51 * k)
    with move(1411 - t * 3, 491 + 52 * k, 0.54):
        poly(
            [(-54, 0), (-27, -154, -41, -337), (41, -337), (24, -161, 54, 0)],
            vert(-337, 0, "546379", "b19b81"),
        )
        poly(
            [(-16, 0), (-4, -157, -18, -337), (41, -337), (24, -161, 54, 0)],
            vert(-337, 0, "ac9082", "f8c990"),
            0.69,
        )
        for i in range(32):
            line(-33, -i * 10, 34, -i * 10, "f2b56f", 1.24, 0.52)
    hutongs(-206 - t * 3, 352 + 73 * k, 1.015)
    rect(0, 350, 1600, 369, vert(350, 640, ("f6a03c", 0), ("ffc788", 0.54)))
    copse(101, False, x=-87 - 18 * t, y=353 + 131 * k, w=2366, h=446)
    z = 0.717 + 0.069 * k
    y = 758 + 48 * k
    brickhall("yongding", 799 + 16 * k, y, z)
    glow(1181, 232, 480, "ffb24b", 0.30)
    copse(34, False, x=-566 - 35 * t, y=567 + 109 * k, w=2262, h=485)
    hutongs(-244 - 53 * t, 604 + 139 * k, 1.075, 86)
    with move(-426 - 139 * t, 739 + 221 * k, 1.38, 1.38, -4.8):
        foregroundtiles(False, w=2146, h=430)
    group(t, 1091 + 200 * t, 138 + 0.2 * t, 0.139, 1, 10, 82)
    group(t, -57 + 430 * t, 303 - 31 * t, 0.38, 1, 6, 165)
    fly(
        -342 + 493 * t,
        458 - 44 * t + 29 * sin(t * 1.51),
        0.69 + 0.319 * sin(k * pi),
        t + 0.47,
        2.45,
        1,
        -6,
        bank=-0.14,
        wh=True,
    )
    branch(t, False, -140 - t * 75, -206, 0.86, 96)
    sparkle(t, 6)


@cached
def streetfront(sg):
    rr = RNG(192 + sg)
    for j in range(7):
        x = j * 430
        h = rr.choice([544, 528, 615, 596])
        with move(x, 641 - h):
            bricks(0, 0, 430, h, 37, "79564e", "37323e", rr)
            for i in range(5):
                X = i * 80 + 27
                rect(X, 54, 64, h - 56, "352531")
                rect(X + 3, 74, 54, 144, vert(76, 213, "36262e", "c8975a", "586676"))
                for k in range(4):
                    line(X + 8 + k * 13, 70, X + 8 + k * 13, 220, "68221a", 5)
                rect(X, 257, 56, h - 267, vert(257, h, "2d1826", "dd934d", "652722"))
                for k in range(4):
                    line(X + 8 + k * 14, 258, X + 8 + k * 14, h, "531919", 5)
                for k in range(6):
                    line(X, 237 + 49 * k, X + 62, 237 + 49 * k, "56231d", 8)
                rect(X - 10, 39, 14, h - 50, lin(X - 10, 0, X + 5, 0, "611a15", "de4725", "661722"))
            frieze(0, 219, 430, 32, 8)
            roof(215, 44, 441, 39, "slate", "hut", 0.94)
            roof(216, 259, 460, 58, "green" if j % 2 else "slate", "hut", 0.91)
            with move(215, 298, sg * 2.36, 2.36):
                tablet(
                    0,
                    0,
                    (
                        ["松云茶庄", "瑞春堂", "绸缎庄", "京味斋", "书局", "文房", "布庄"]
                        if sg == 1
                        else ["春和饼铺", "书局", "银楼", "德祥号", "布庄", "文房", "茶园"]
                    )[j],
                )
            with move(369, 326, sg, 1):
                rect(-26, -44, 52, 183, "8f251d", 1, 3)
                rect(-21, -40, 42, 172, "41232b")
                for k, ch in enumerate(["茗茶", "糕点", "布艺", "面馆", "书局", "文房", "绸缎"][j]):
                    label(ch, 0, 26 + k * 58, 0, 40, "ffce62", 1, 0, True)
            lantern(45, 279, 1.91, 1, True)
            lantern(301, 288, 1.4, 2, True)
            rect(0, h - 33, 430, 32, "30242b")
            line(0, h - 33, 428, h - 33, "f3bb76", 4)
            rect(0, 26, 430, h - 24, lin(0, 0, 430, 0, ("412335", 0.14), ("190f19", 0.04)), 0.6)


@cached
def trolley():
    # green and cream streetcar, foreshortened saloon and a glazed cab
    with move(32, 37):
        poly([(11, 174), (387, 101), (611, 144), (611, 411), (390, 470), (11, 311)], "1a202a")
        for x, y, r in [(68, 341, 24), (295, 419, 34), (503, 423, 33)]:
            oval(x, y, r * 0.78, r, "141923")
            oval(x, y, r * 0.56, r * 0.83, "453338")
            dot(x, y, r * 0.3, "141627")
        poly(
            [(0, 92), (389, 17), (602, 29), (615, 394), (378, 438), (0, 315)],
            vert(98, 414, "075349", "147666", "0c372e"),
        )
        poly([(0, 92), (389, 17), (379, 273), (0, 213)], "efd197")
        for i in range(10):
            q = i / 10
            r = (i + 0.93) / 10
            x = 389 * q
            X = 389 * r
            poly(
                [(x, 95 - 64 * q), (X, 95 - 64 * r), (X, 201 + 36 * r), (x, 201 + 36 * q)], "653522"
            )
            poly(
                [
                    (x + 4, 101 - 62 * q),
                    (X - 3, 101 - 62 * r),
                    (X - 3, 194 + 33 * r),
                    (x + 4, 194 + 33 * q),
                ],
                vert(66, 235, "142e39", "52666b", "b99366"),
            )
            poly(
                [(x + 4, 107 - 63 * q), (X - 3, 108 - 61 * r), (x + 9, 151 + 9 * q)], "add9cc", 0.26
            )
            if i in (0, 1, 8, 9):
                line(x + 9, 202 + 34 * q, x + 8, 296 + 99 * q, "cf9143", 2)
                line(X - 7, 205 + 35 * r, X - 8, 296 + 102 * r, "cf9143", 2)
            elif i in (2, 4, 6, 7):
                xx = (x + X) / 2
                yy = 169 + 20 * q
                oval(xx, yy, 9 + q * 4, 14 + q * 3, "29252b")
                oval(xx, yy + 25, 13 + q * 3, 22, "312732")
        for Y, y in [(87, 13), (215, 263), (238, 309), (298, 411), (308, 422)]:
            line(0, Y, 383, y, "e9b754", 4)
        with move(144, 251, 1.04, 1.04, 10):
            label("北 京", 0, 14, 1, 26, "ffe3a4", 1, 1.1, False)
        poly(
            [(384, 27), (599, 39), (610, 392), (384, 436)],
            lin(382, 0, 611, 0, "006153", "209675", "074236"),
        )
        poly([(387, 24), (597, 29), (601, 254), (387, 273)], "ffe4a3")
        for i in range(3):
            X = 394 + i * 69
            rect(X, 78, 64, 128, "512e20", 1, 5)
            rect(X + 4, 83, 56, 119, vert(84, 211, "153943", "52777a", "e2ab6c"), 1, 4)
            poly([(X + 8, 88), (X + 58, 85), (X + 6, 153)], "cce6dd", 0.23)
            line(X + 2, 114, X + 61, 114, "92512e", 4)
        rect(433, 35, 120, 36, "282530", 1, 3)
        label("前 门", 493, 62, 1, 23, "ffe092", 1, 3, True)
        line(388, 267, 605, 247, "f3b452", 3)
        line(388, 284, 605, 265, "ffcf56", 3)
        for x in (386, 605):
            line(x, 223, x + 1, 361, "c59450", 6)
        dot(498, 293, 36, "543420")
        dot(498, 293, 31, "ffc463")
        dot(498, 293, 23, "fff6c2")
        glow(498, 293, 74, "ffce55", 0.56)
        for i in range(5):
            line(377, 389 + i * 11, 625, 350 + i * 10, "15202b", 7)
        line(363, 383, 622, 344, "f7ac4e", 7)
        poly(
            [(-9, 92), (15, 61, 369, -11, 525, 1), (604, 3, 614, 14, 629, 38), (386, 29), (0, 109)],
            "183238",
        )
        poly(
            [
                (-8, 92),
                (240, 42, 425, -1, 610, 19),
                (600, 7, 536, 0, 484, -3),
                (91, 48, 30, 69, -8, 92),
            ],
            "7f7657",
        )
        line(386, 28, 624, 38, "f5ca67", 5)
        dot(498, 10, 11, "c0954a")
        line(191, 43, 34, -31, "342c34", 5)
        line(344, 19, 184, -13, "342c34", 6)
        line(183, -16, 32, -33, "342c34", 5)
        line(184, -14, 69, 57, "342c34", 5)
        line(34, -33, 66, 62, "342c34", 4)


def qianmen(t, *, disc_alpha=1.0):
    u = t / 5
    sx = 772 - 22 * u
    heaven(t, 1, 1324, 148, 79, 597, disc_alpha=disc_alpha)
    mountains(t, 1, 483)
    rect(0, 551, 1600, 368, vert(550, 900, "ba9883", "e3c399", "957a67"))
    for j in range(-14, 15):
        line(795, 567, 805 + 185 * j, 928, "5d5962", 1.28, 0.48)
    for j in range(20):
        y = 565 + 355 * (j / 20) ** 2
        line(0, y, 1600, y, "6f5751", 1, 0.54)
    for slope in (2.52, 3.16):
        x = 555 + 373 * slope
        line(555, 560, x, 933, "423839", 7)
        line(555, 561, x - 7, 934, "fff0cd", 2.5)
    brickhall("arrow", sx, 582, 0.481 + 0.02 * u)
    for sg in (-1, 1):
        a = 0.00167 - 0.00018 * u
        with move(800, 560, sg, 1):
            f.C.concat(sk.Matrix.MakeAll(0, 0, 871 + 104 * u, 0, 1, -413, a, 0, 1))
            streetfront(-sg, w=3010, h=650, scale=1.26)
    for x in [319, 525, 1073, 1260]:
        k = abs(x - 800) / 510
        with move(x, 574 + 78 * k, k):
            rect(-4, -320, 8, 320, "252737")
            rect(-8, -49, 16, 49, "302934")
            poly([(0, -275), (-3, -333, 59, -321, 73, -296)], "352e39", 1, 6)
            dot(73, -284, 18, "ffe4a3")
            oval(73, -301, 18, 8, "252b32")
            glow(73, -274, 63, "ffbd41", 0.65)
    glow(820, 541, 322, "ffcd7b", 0.34, 0.44)
    walk.visitors(t, walk.STREET)
    k = 0.354 + 0.61 * (0.6 * u + 0.4 * u * u)
    xx = 555 + 925 * k
    yy = 560 + 326 * k
    with move(xx - 103 * k, yy - 34 * k, 1, 1, 18):
        oval(0, 0, 327 * k, 45 * k, "211b2a", 0.51, 0, 7)
    trolley(x=xx - k * 431, y=yy - k * 492, w=703, h=529, z=k, scale=1.5)
    walk.foreground(t)
    group(t, 221 + 228 * t, 107 + 11 * t, 0.171, 1, 8, 12)
    branch(t, True, -337 - 23 * t, -155, 0.93, 64)
    branch(t, False, -352 - 21 * t, -111, 0.87, 37)
    scatter(t, 408, 13)
