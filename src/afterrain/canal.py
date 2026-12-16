"""One vermilion parasol, wet shopfronts, the old canal and osmanthus bells."""

from math import cos, exp, pi, sin, tau

import film as f
from film import (
    RNG,
    cached,
    clamp,
    dot,
    glow,
    lin,
    line,
    mix,
    move,
    oval,
    poly,
    rad,
    rect,
    smooth,
    vert,
)
from finish import label

from .lake import boat
from .look import (
    blossom,
    caption,
    falling,
    focus,
    poem,
    rain,
    ridges,
    shimmer,
    sky,
    specks,
    spray,
)


@cached
def lacquer():
    q = RNG(123)
    with move(480, 480):
        for i in range(48):
            a, b = i * tau / 48, (i + 1) * tau / 48
            u = (a + b) * 0.5
            k = 0.5 + 0.5 * cos(u * 3 + 0.35)
            L = (461 * cos(a), 461 * sin(a))
            R = (461 * cos(b), 461 * sin(b))
            p = [(0, 0), L, (447 * cos(u), 447 * sin(u), *R)]
            poly(
                p,
                lin(
                    0,
                    0,
                    461 * cos(u),
                    461 * sin(u),
                    "86191d",
                    "db2517",
                    mix("c81917", "ff5433", k),
                    "b1151b",
                ),
            )
            line(0, 0, *L, "7e2117", 6, 0.59)
            line(0, 0, *L, "ffb25e", 1.3, 0.66)
            line(281 * cos(a), 281 * sin(a), *L, "ffca64", 2.6, 0.46)
            dot(*L, 3.9, "fac675")
            poly([L, (447 * cos(u), 447 * sin(u), *R)], "ffce7d", 0.89, 2.4)
        for r in [71, 84, 266, 423, 430]:
            dot(0, 0, r, "ffd987", 0.8, 1.25)
        f.C.save()
        f.C.clipPath(f.sk.Path().addCircle(0, 0, 423), True)
        for k in range(3):
            with move(0, 0, 1, rot=k * 120):
                for i in range(5):
                    with move(-156 + i * 51, -329 + 4 * i, 1, rot=i * 20 - 42):
                        poly([(0, 31), (7, 9, 54, -18, 45, -112)], "602127", 0.94, 5.6)
                        poly([(33, -27), (8, -43, -5, -78)], "82252c", 1, 3.2)
                        for j in range(14):
                            x = q.uniform(-19, 60)
                            y = q.uniform(-81, -28)
                            blossom(
                                x,
                                y,
                                q.uniform(0.48, 1.81),
                                q.uniform(-120, 120),
                                q.choice(["ffc776", "fff1b7", "ffe8ad", "f09448"]),
                            )
        f.C.restore()
        for i in range(195):
            r = q.uniform(82, 418)
            blossom(r * cos(i), r * sin(i), q.uniform(0.18, 0.55), i * 12, "ffde77", 0.78)
        dot(0, 0, 49, rad(-20, -18, 72, "ffae4b", "de311c", "861a1a"))
        for i in range(27):
            line(
                42 * cos(i * 0.233),
                42 * sin(i * 0.233),
                48 * cos(i * 0.233),
                48 * sin(i * 0.233),
                "ffc978",
                2,
            )
        dot(0, 0, 35, rad(-14, -18, 43, "f4bd6c", "8a3323", "53151c"))
        dot(0, 0, 25, "dcab51", 1, 3)
        dot(0, 0, 18, rad(-12, -9, 35, "ffc974", "84341b", "4d1919"))
        glow(-179, -289, 432, "ffde87", 0.32)


@cached
def flags():
    q = RNG(319)
    rect(0, 0, 2100, 1400, vert(0, 1400, "507481", "273f47", "122c35"))
    for j in range(12):
        for i in range(-1, 8):
            x = 307 * i - (j % 2) * 149
            y = j * 124
            col = mix("224453", "77999a", q.random() * 0.61)
            rect(x, y, 303, 120, lin(x + 11, y, x + 190, y + 140, col, "1a3841", col), 1, 6)
            line(x + 4, y + 3, x + 298, y + 3, "dae5cf", 1.6, 0.47)
            for v in range(50):
                oval(
                    x + q.random() * 300,
                    y + q.random() * 119,
                    q.uniform(1, 8),
                    q.uniform(0.3, 3),
                    "8baba5",
                    q.uniform(0.03, 0.25),
                )
    for i in range(61):
        x = q.random() * 2100
        y = q.random() * 1400
        r = q.uniform(20, 181)
        glow(x, y, r, "bfe6d6", 0.23, 0.69)


def silk(t):
    k = smooth((t - 0.035) / 0.64)
    z = 0.23 + 0.71 * k + 0.19 * t + 0.036 * sin(17 * (t - 0.67)) * exp(-max(t - 0.67, 0) * 6) * k
    with move(800, 450 + 86 * t, 1, rot=-16):
        flags(x=-1020, y=-827, w=2100, h=1400)
    for i in range(4):
        x = [174, 1261, 1497, 373][i]
        y = [467, 172, 692, 132][i] + t * 45
        glow(x, y, 202, "ffc16e", 0.43, 0.92)
        for j in range(3):
            f.ripple(
                x + j * 67, y - 64 * j, (t + 0.4 * j + 0.51 * i) % 2.2, 202, 0.89, "d9fff3", 1, 0.38
            )
    focus(3)
    xx = 849 - 50 * t
    yy = 505 - 39 * t + 7 * cos(t * 7)
    with move(
        xx, yy, z, z * (0.975 - 0.29 * smooth((t - 1.66) / 0.83)), rot=-21 + 24 * t + 6 * sin(t * 2)
    ):
        dot(29, 28, 470, "071b21", 0.61, 0, 17)
        lacquer(x=-480, y=-480, w=960, h=960, scale=1.69)
        q = RNG(242)
        for j in range(440):
            a = tau * q.random()
            u = (q.random() + t * 0.59) % 1
            r = (43 + 395 * q.random()) * (0.979 + 0.052 * u)
            X = r * cos(a)
            Y = r * sin(a)
            s = q.uniform(0.76, 3.57)
            dot(X, Y, s * 1.31, "801827", 0.49)
            dot(X - 0.24 * s, Y - 0.21 * s, s, "ffc782", 0.55)
            dot(X - 0.34 * s, Y - 0.51 * s, s * 0.52, "fff6e4", 0.93)
            if u < 0.29:
                dot(X, Y, 59 * u, "ffe0bb", 0.69 * (1 - u / 0.29), 1.27)
    rain(t, 246, 0.54)


def shade(t, near=False):
    with move(0, 0, 1, rot=-6 + 2.5 * sin(t * 2.1)):
        line(0, 0, 5, 177, "70341a", 6)
        line(2, 0, 7, 176, "fbcc67", 1.25)
        oval(0, 76, 182, 38, "831c22")
        for j in range(18):
            x = 182 * cos(pi * j / 17)
            line(0, 99, x, 76 + 28 * sin(pi * j / 17), "f9a264", 1.4, 0.59)
        for j in range(-16, 16):

            def tip(k):
                a = k * pi / 32
                return 183 * sin(a), 75 + 39 * cos(a)

            a, b = tip(j), tip(j + 1)
            poly(
                [(0, 0), a, ((a[0] + b[0]) * 0.5, (a[1] + b[1]) * 0.5 - 4, *b)],
                vert(0, 119, "9c1b1d", "fa4c1c", "c1191a", "891621"),
            )
            line(0, 0, *a, "ffc45f", 1, 0.67)
            line(*a, *b, "ffc36d", 1.18, 0.85)
            line(a[0] * 0.86, a[1] * 0.86, b[0] * 0.86, b[1] * 0.86, "ffd475", 1, 0.81)
            dot(*a, 1.49, "f9c478")
        rect(-4, -10, 8, 17, "7e361b", 1, 3)
        oval(0, -7, 5, 3, "edba5e")
        for x, y, z in [
            (74, 53, 0.54),
            (98, 63, 0.49),
            (-128, 76, 0.36),
            (-112, 77, 0.61),
            (-86, 69, 0.53),
            (65, 68, 0.39),
            (-69, 74, 0.48),
            (54, 61, 0.72),
            (-95, 79, 0.31),
        ]:
            blossom(x, y, z, x, "ffdd80")
        for side in (-1, 1):
            for j in range(3):
                x = side * (173 + j * 4)
                y = 88 + 6 * j + 2 * sin(t * 6 + j)
                line(x, 82, x, y, "f4ba57", 0.88)
                oval(x, y, 1.8, 3.6, "e6261a")


def traveller(t, paper=True):
    # Back view. The shoes alternate on a wet lane as the skirt follows.
    wave = sin(t * tau - 0.98)
    shift = 5.6 * wave
    bob = 3.1 * sin(2 * tau * t + 0.36)
    for side in (-1, 1):
        p = (t - 0.154 + 0.25 * (1 - side)) % 1
        lift = sin(pi * clamp((p - 0.58) / 0.42))
        delta = 19 * (p - smooth((p - 0.58) / 0.42))
        with move(side * 16 + 2 * wave, delta - 11 - 12 * lift):
            rect(-8, -79, 16, 76, "63322b", 1, 3)
            rect(-9, -35, 18, 34, "f6e8ca", 1, 4)
            oval(0, -3, 11, 6, "261f28")
            line(-8, -1, 7, -1, "826249", 1.8)
    with move(shift, bob):
        w = sin(6.28 * t - 1.47)
        poly(
            [
                (-33, -201),
                (-43, -129, -74 + 10 * w, -45),
                (-27 + 6 * w, -18, 36 + 8 * w, -24, 70 + 6 * w, -43),
                (43, -144, 31, -202),
            ],
            lin(-60, -40, 61, -41, "0b504e", "338881", "14585c", "082f3c"),
        )
        for j in range(15):
            x = (j - 7) * 8.66
            y = -29 - 0.0035 * x * x
            poly(
                [(x * 0.43, -182), (x * 0.51, -104, x + 8 * w, y)],
                "87b59a" if j % 3 else "07414c",
                0.51,
                2 if j % 3 else 5,
            )
        poly(
            [(-62 + 10 * w, -50), (-26 + 7 * w, -24, 34 + 7 * w, -28, 64 + 7 * w, -49)],
            "d5b064",
            0.82,
            1.4,
        )
        for side in (-1, 1):
            with move(side * 32, -251, side, 1, side * 4 * sin(t * 6.28)):
                poly(
                    [(0, -7), (29, 8, 37, 71, 26, 119), (4, 117, -14, 102), (-27, 43)],
                    vert(-20, 126, "fee6a3", "ffcf75", "c77538"),
                )
                poly([(1, 2), (10, 44, 8, 85, 23, 103)], "fff5cf", 0.66, 2.8)
        poly(
            [
                (-19, -273),
                (-44, -261, -45, -226, -33, -171),
                (-54, -142),
                (-6, -132, 43, -148),
                (32, -172),
                (44, -243, 40, -267, 18, -273),
            ],
            lin(-36, -221, 37, -172, "ce843a", "ffe59f", "fcca68", "d98232"),
        )
        rect(-35, -186, 71, 10, "ad4526")
        rect(-35, -184, 71, 3, "ffb14e")
        for j in range(2):
            poly(
                [
                    (8 + j * 3, -182),
                    (-6, -162, 6 + 25 * w, -112, 19 + 14 * w + j * 14, -74 - j * 15),
                    (26 + 14 * w + j * 14, -76 - j * 14),
                    (6, -144, 30, -166, 17, -182),
                ],
                "b64c29" if j else "eb8446",
            )
        oval(0, -285, 32, 40, "241f25")
        oval(-2, -249, 25, 20, "201d23")
        for j in range(15):
            line(j * 2 - 17, -262, j * 1.6 - 15, -239, "8f5e41", 0.86, 0.33)
        for j in range(3):
            blossom(18 + 7 * j, -248 - 5 * j, 0.78, j * 30, "fff4d8")
        line(32, -241, 32 + w * 4, -216, "fbd78a", 1.38)
        dot(32 + w * 4, -216, 3, "fff4dc")
        with move(-58, -395):
            if paper:
                shade(t)
            else:
                with move(rot=-6 + 2.5 * sin(t * 2.1)):
                    line(0, 0, 5, 177, "70341a", 6)
                    line(2, 0, 7, 176, "fbcc67", 1.25)


def lantern(x, y, z, t, lit=True):
    with move(x, y, z, rot=2.1 * sin(2.4 * t + x * 0.0012)):
        line(0, -106, 0, -53, "39271c", 2)
        glow(-5, 0, 128, "ff8b2e", 0.41)
        oval(0, 0, 58, 60, rad(5, 2, 69, "fff2a4", "ff9b32", "e63015", "751822"))
        for j in range(-5, 6):
            poly([(j * 4, -55), (j * 14, -29, j * 14, 28, j * 4, 55)], "aa3318", 0.54, 1.06)
        for i in (-1, 1):
            rect(-26, i * 54 - 5, 52, 11, "4e2117", 1, 3)
            rect(-22, i * 54, 44, 2.5, "eaa746")
        for j in range(9):
            line(j - 4, 60, j * 1.8 - 8, 107 + 4 * sin(j), "ed461d", 2)
        rect(-7, 68, 14, 9, "ffbd3c", 1, 2)


def front(side, i, s, t, flat):
    # The geometry of a row of narrow bays recedes toward one common vanishing point.
    with move(800, 424, side * s, s):
        dark = "2b2423" if side == 1 else "253237"
        paper = "f0e2c1" if i % 3 else "cbcdbb"
        shadow = "473334" if side == 1 else "374345"

        def face(h, z, c, op=1, x=465):
            poly([(x, h), (x * 1.535, h * 1.535), (x * 1.535, z * 1.535), (x, z)], c, op)

        if not flat:
            face(-731, 173, vert(-365, 169, paper, "bba58b", paper))
            for h in [-546, -263]:
                face(h - 25, h + 29, shadow, 1, 409)
                face(h - 51, h - 16, "13272b", 1, 403)
                face(h - 21, h, "262d2c", 1, 397)
                face(h, h + 9, "a2987f", 1, 404)
                face(h + 9, h + 21, dark, 1, 416)
                face(h + 14, h + 33, shadow, 1, 445)
                for j in range(29):
                    p = 1 + 0.535 * j / 28
                    line(398 * p, (h - 26) * p, 421 * p, (h - 57) * p, "4d605e", 5 * p)
                    dot(398 * p, (h - 20) * p, 5 * p, "152832")
                    dot(398 * p, (h - 20) * p, 3.4 * p, "b2a789", 0.8, 1)
            face(-481, -315, shadow)
            face(-455, -341, "ffcb71" if i % 2 else "8b7460")
            for h in [-469, -346, -329]:
                face(h, h + 6, dark)
            for j in range(35):
                p = 1 + 0.535 * j / 34
                line(462 * p, -481 * p, 462 * p, -315 * p, dark, 6 if j % 6 else 14)
            face(-204, 161, lin(480, -2, 677, -2, "241e1e", "6c402a", dark))
            face(-162, 29, lin(468, 0, 622, 0, "b4502a", "ffd777", "ef8a3c"), 0.92)
            if (i + side) % 3 == 0:
                face(-158, 48, shadow, 0.92)
            for j in range(30):
                p = 1 + 0.535 * j / 29
                line(464 * p, -172 * p, 464 * p, 109 * p, dark, 6 if j % 5 else 11)
                line(461 * p, 48 * p, 461 * p, 103 * p, "ab7448", 1.3, 0.62)
            for h in [-169, -109, -87, 17, 39, 114, 139]:
                face(h, h + 6, dark)
            face(128, 165, "5d615b", 1, 426)
            face(124, 129, "b7ac93", 1, 426)
            face(158, 183, "3b5150", 1, 408)
            face(154, 160, "acac8b", 1, 408)
            for x in [453, 469]:
                rect(x, -505, 18, 641, dark)
                rect(x + 1, -245, 2, 361, "c38444")
            rect(448, 107, 42, 37, "616660")
            if (i % 2) == 0:
                line(471, -226, 317, -226, "342825", 11)
                rect(361, -222, 54, 151, "3c201b", 1, 3)
                rect(367, -217, 42, 139, "8a4225", 1, 2)
                rect(369, -213, 38, 131, "402921", 1, 1)
                name = (
                    ["茶馆", "绸庄", "酒家", "糕团", "书局", "茶楼", "茶坊"]
                    if side > 0
                    else ["布庄", "药铺", "茶楼", "面馆", "酱园", "香铺", "绣坊"]
                )[i % 7]
                for j, ch in enumerate(name):
                    with move(389, -161 + j * 52, side, 1):
                        label(ch, 0, 0, 0, 39, "ffdf90", 1, 0, True)
        else:
            line(465, -225, 361, -225, dark, 7)
            if i % 2 == 1:
                lantern(383, -155, 0.66, t + i * 1.32)


def planters(x, y, z, t):
    with move(x, y, z):
        poly(
            [(-51, 0), (-36, 58), (-28, 67, 31, 64), (53, 0)],
            lin(-47, 0, 52, 0, "4a3833", "846050", "312c33"),
        )
        oval(0, 0, 56, 12, "3b2c26")
        oval(0, 0, 55, 12, "b7844d", 0.8, 2)
        q = RNG(91)
        for j in range(41):
            u = q.uniform(-83, 83)
            v = q.uniform(-116, -26)
            line(0, 0, u, v, "384b2c", 2)
            f.small_leaf(
                u,
                v,
                q.uniform(31, 68),
                q.uniform(14, 23),
                u + sin(j + t * 2) * 5,
                "356349",
                "adba60",
            )
        for j in range(13):
            u = q.uniform(-72, 72)
            v = q.uniform(-152, -56)
            for _ in range(10):
                blossom(
                    u + q.uniform(-12, 12),
                    v + q.uniform(-13, 11),
                    1.06,
                    j * 24,
                    "ffc0a4" if j % 2 else "ee6b67",
                )


def lane(t, paper=True):
    rect(0, 0, 1600, 900, vert(0, 723, "508c96", "d7e9cb", "f7d9a3", "668984"))
    f.rangeart(147, 311, 94, "7c9e92", "d6dcc2", 0.79, x=-143, w=2100, h=642)
    q = RNG(527)
    for i in range(7):
        x = 530 + i * 97
        f.tree(x, 461, q.uniform(80, 286), "2c644c", "809e49", q)
        f.home(x, 469, 0.52)
    # Wet ground, long joints and reflections, then the actual shop fronts.
    z = 1.05 + 0.069 * t
    rect(0, 463, 1600, 458, vert(463, 907, "e0d4ad", "55817d", "1f4950"))
    for side in (-1, 1):
        for i in range(7):
            k = (0.164 if side > 0 else 0.206) * 1.53**i * z
            if k > 3.11:
                continue
            with move(0, 848 + 362 * k, 1, -1):
                front(side, i, k, t, False)
                front(side, i, k, t, True)
    rect(0, 443, 1600, 470, vert(450, 914, "5f968e", "466463", "0c313d"), 0.59)
    glow(808, 507, 406, "fff4cb", 0.8, 1.83)
    for j in range(227):
        x = q.uniform(0, 1600)
        y = q.uniform(455, 913)
        oval(x, y, q.uniform(7, 69), q.uniform(0.29, 3.47), "fff5da", 0.19)
    focus(5)
    for side in (-1, 1):
        for i in range(7):
            k = (0.164 if side > 0 else 0.206) * 1.53**i * z
            if k > 3.11:
                continue
            front(side, i, k, t, False)
            front(side, i, k, t, True)
            if i in (3, 5, 6):
                planters(800 + side * k * 414, 424 + 184 * k, k * 0.55, t)
    for j in range(18):
        y = 39 * z * 1.166**j
        if y > 595:
            break
        y1 = y * 1.166
        w = 2.12 * y
        line(800 - w, 424 + y, 800 + w, 424 + y, "193938", 1.3 + y / 175, 0.76)
        line(800 - w, 424 + y + 2, 800 + w, 424 + y + 2, "cce8c9", 1, 0.53)
        for k in range(-2, 3):
            v = 0.85 * (k + 0.5 * (j % 2))
            line(800 + v * y, 424 + y, 800 + v * y1, 424 + y1, "213a39", 0.78 + y / 265, 0.7)
    glow(786, 412, 312, "ffeed1", 0.61)
    for j in range(3):
        X = 677 - 9 * t - j * 26 if j < 2 else 949 + t * 9
        with move(X, 486 + 12 * j + 0.9 * sin(t * 9 + j), 0.47 + 0.025 * j):
            for side in [-1, 1]:
                line(side * 7, -39, side * 8, -3 + 3 * side * sin(t * 6 + j), "304145", 6)
            poly([(-13, -86), (-19, -31), (17, -31), (12, -86)], ["835136", "21444c", "913831"][j])
            dot(0, -89, 10, "322326")
            f.oilpaper((10, -62), -6, ["eaa447", "947743", "196256"][j], "f9be77", t)
    glow(799, 441, 247, "ffead2", 0.27)
    glow(769, 364, 138, "fff5c8", 0.51)
    for j in range(34):
        x = q.uniform(0, 1600)
        y = q.uniform(500, 929)
        oval(x, y, q.uniform(4, 11), 1.58, "e8bd61", 0.79)
    rain(t, 327, 0.94)
    spray(t, 534, 1.64)
    x = 809 - 16 * t
    y = 824 - 18 * t
    z = 1.15 - 0.052 * t
    oval(x, y + 6, 87 * z, 11, "132029", 0.7, 0, 5)
    glow(x, y + 105, 137, "153441", 0.6, 1.38)
    with move(x, y + 4, z):
        traveller(t, paper)
    for j in range(8):
        p = t - 0.156 - j * 0.5
        if 0 < p < 0.65:
            f.ripple(x - 16 * (-1) ** j, y + 3 + p * 62, p, 71, 0.24, "ffefd3", 2.4, 0.69)
    f.willow(-93 - t * 45, -112, 1.23, t, 751, 12)
    q = RNG(38)
    for j in range(6):
        f.foliage(1282 + j * 83 + 26 * t, 42 - 11 * j, 149, "153d37", "588039", q, 82)
    lantern(1456 + 33 * t, 157 - 21 * t, 1.54, t)
    rain(t, 108, 0.84)
    caption(t, 4.25, "小河直街")


def bridge(t):
    sky(t, ("468e9b", "cce5cc", "ffe1af", "ffb168"), 617 - 12 * t, 283, 75)
    ridges(t, [(389, 114, "8aa599", "e6ddbc"), (478, 85, "5c8173", "fed28e")])
    f.blocks(131, 0.79, x=-140 + 12 * t, y=238, w=2100, h=330)
    glow(689, 454, 615, "fff4cb", 0.7, 0.6)
    z = 0.77 + 0.085 * t
    x = 883 - 59 * t - 850 * z
    y = 558 - 404 * z
    with move(x, y, z):
        f.walker(630 + t * 39, 0.974, t, 1, 39, 0.09, "rose", "e53220")
        f.walker(1067 - 34 * t, 0.89, t, -1, 34, 0.32, "friend", "215549")
        f.walker(1113 - 35 * t, 0.84, t, -1, 35, 0.19, "ivory", "b16b48")
    f.gongchen(x=x, y=y, w=1701, h=405, z=z)
    rect(0, 558, 1600, 350, vert(558, 917, "a5b796", "277274", "113d4a"))
    f.water(558, t + 3, 626, 0.48, 0.946, 0, 0.934)
    shimmer(t, 571, 563, 341, 90, 0.81)
    boat(1047 + t * 35, 608, 0.49, t * 1.4)
    f.barge(923 - t * 102, 671 + t * 16, 0.75 + 0.142 * t, t)
    f.willow(1769 - 51 * t, -124, -1.43, t + 4, 291, 14)
    f.willow(-49 - 28 * t, -72, 1.21, t, 125, 14)
    f.birds(t, 525, 114, 0.79, 6, "264c4a")
    glow(437, 350, 592, "ffd075", 0.165)
    spray(t, 581, 1.27)
    specks(t, 37, 29)
    caption(t, 4.5, "拱宸桥", 1)


@cached
def sanctuary():
    q = RNG(415)
    # Yellow walls, charcoal tiles and red lattices in the forest.
    for i in range(93):
        x = q.uniform(4, 1961)
        f.tree(x, 459, q.uniform(183, 456), "133e3a", "8b9835" if i % 9 else "d48536", q)
    for i in range(80):
        x = q.uniform(0, 1996)
        f.foliage(x, 417, q.uniform(17, 87), "123e35", "9fa040", q, 38)

    def hall(x, y, z):
        with move(x, y, z):
            rect(-398, -38, 796, 172, "bd6924")
            rect(-389, -49, 778, 172, vert(-37, 139, "5d3022", "de7e23", "ffad2c"))
            rect(-397, 103, 800, 25, "47281e")
            for i in range(-5, 6):
                X = i * 67
                rect(X - 26, -16, 54, 136, "471e19")
                rect(X - 21, 6, 43, 84, vert(5, 91, "e38227", "ffc951", "f08921"))
                for j in range(7):
                    rect(X - 21 + 7 * j, 4, 2.68, 87, "7a3922")
                for j in range(7):
                    rect(X - 21, 4 + 14 * j, 44, 2.45, "7a3922")
                rect(X - 39, -43, 14, 179, lin(X - 39, 0, X - 21, 0, "64291c", "e34c21", "7a2f25"))
                rect(X - 38, 117, 14, 5, "d49238")
                if i % 2:
                    lantern(X - 8, 17, 0.354, i)
            rect(-397, -56, 793, 54, "412520")
            for j in range(39):
                X = (j - 19) * 20
                poly([(X - 14, -43), (X - 6, -29), (X + 6, -29), (X + 14, -43)], "95512a")
                rect(X - 3, -41, 7, 22, "e49744")
            for k in range(2):
                with move(0, -41 - 96 * k, 1 - 0.143 * k):
                    if k:
                        rect(-293, -24, 586, 91, "60271a")
                    if k:
                        for j in range(-20, 21):
                            rect(j * 14, 0, 7, 34, "ffb239")

                    def end(v):
                        return (488 * v, -63 * abs(v) ** 6)

                    def top(v):
                        return (307 * v, -121 - 14 * v**4)

                    poly(
                        [
                            top(-1),
                            top(1),
                            (380, -48, *end(1)),
                            *[end(j / 40) for j in range(39, -41, -1)],
                            (-381, -48, *top(-1)),
                        ],
                        vert(-155, 0, "1b2628", "3c4d47", "16232b"),
                    )
                    for j in range(-76, 77):
                        a = j / 76
                        poly(
                            [top(a), (330 * a, -43, *end(a))],
                            "ab9c78" if j % 3 else "0a1a1a",
                            0.64,
                            1.47,
                        )
                        dot(*end(a), 2.86, "d8a761", 0.86)
                    for sg in (-1, 1):
                        poly([top(sg), (sg * 376, -41, *end(sg))], "e1ba70", 1, 4)
                        poly(
                            [
                                end(sg),
                                (sg * 488, -70, sg * 483, -81),
                                (sg * 492, -75, sg * 493, -59),
                            ],
                            "312b27",
                            1,
                            6,
                        )
                        line(464 * sg, -48, 464 * sg, -7, "ce9558", 1.8)
                        dot(464 * sg, -5, 4.73, "e4a63c")
                    poly(
                        [
                            (-362, -156),
                            (-319, -116, -151, -124, 0, -124),
                            (151, -124, 319, -116, 362, -156),
                        ],
                        "1d292c",
                        1,
                        12,
                    )
                    poly(
                        [
                            (-362, -160),
                            (-319, -120, -151, -130, 0, -130),
                            (151, -130, 319, -120, 362, -160),
                        ],
                        "af946b",
                        1,
                        4,
                    )
                    if k:
                        for j in range(5):
                            dot(0, -140 - j * 6, 9 - j * 1.48, "ebb34e")
            rect(-82, -39, 164, 58, "d5943e", 1, 2)
            rect(-77, -35, 154, 49, "152d2b")
            if z > 1:
                label("大雄宝殿", 0, 1, 0, 34, "ffdc70", 1, 2, True)
            for j in range(15):
                rect(-427 - j * 2, 128 + j * 9, 858 + j * 4, 10, "402e2b")
                rect(-427 - j * 2, 128 + j * 9, 858 + j * 4, 5, "bd895d")

    rect(0, 441, 2034, 457, vert(441, 837, "826b39", "092c2c"))
    hall(1477, 391, 0.71)
    hall(118, 391, 0.7)
    hall(747, 411, 1.06)
    for j in range(161):
        x = q.uniform(33, 1961)
        a = q.uniform(45, 131)
        y = 624 - 123 * abs(sin(x * 0.0041 - 2.99))
        if abs(x - 748) < 296:
            y += 130
        f.foliage(x, y, a, "0b2e2d", "6e822b" if j % 5 else "d1852d", q, 41)


@cached
def cluster(seed):
    q = RNG(seed)
    for j in range(168):
        x = q.uniform(0, 770)
        y = q.uniform(0, 316) + 0.31 * x
        c = q.choice(["103934", "274729", "336334", "6c832c"])
        f.small_leaf(x, y, q.uniform(60, 147), q.uniform(21, 46), q.uniform(-121, 121), c, "96a13a")
    for i in range(42):
        x = q.uniform(38, 734)
        y = q.uniform(54, 301) + 0.31 * x
        for j in range(q.randrange(12, 29)):
            a = q.random() * tau
            r = q.uniform(0, 39)
            blossom(
                x + r * cos(a),
                y + r * sin(a),
                q.uniform(0.44, 1.28),
                q.random() * 93,
                q.choice(["fff7a6", "fab53c", "ef8617", "ffcd4b"]),
            )


def chime(t):
    with move(0, 0, 1, rot=3.5 * sin(t * 3.5)):
        line(0, -226, 0, 61, "62391f", 9)
        line(-1, -226, -1, 41, "ffe393", 2.1)
        for j in range(4):
            oval(0, j * 18 - 36, 8, 16, "feb548", 1, 3.4)
        metal = lin(
            -100, 0, 107, 0, "865128", "fad479", "ce812f", "543621", "2f271c", "936127", "e29537"
        )
        dot(0, 39, 22, metal)
        with move(0, 131, 1, rot=19 * sin(t * 3.5 - 0.93) + 4 * sin(t * 8)):
            line(0, -48, 0, 146, "a56a3c", 4)
            dot(0, 48, 12, "713e19")
            poly(
                [
                    (0, 107),
                    (-17, 161, -78, 163, -33, 224),
                    (0, 279),
                    (39, 232, 61, 187, 34, 161),
                    (0, 107),
                ],
                lin(-47, 174, 40, 174, "79472a", "f7c76b", "a8662f", "c79038"),
            )
            line(0, 137, 0, 255, "ffe6a1", 1.4)
            for k in range(5):
                line(0, 189 + 12 * k, -19, 157 + 14 * k, "61421e", 1.3)
                line(0, 189 + 12 * k, 23, 156 + 14 * k, "745631", 1.3)
        poly(
            [
                (-117, 161),
                (-110, 112, -61, 86, -69, 58),
                (-57, 16, 57, 16, 69, 58),
                (61, 86, 110, 112, 117, 161),
            ],
            metal,
        )
        for y, r in [(55, 66), (82, 74), (126, 101), (136, 109), (145, 112)]:
            oval(0, y, r, 6, "522e19", 1, 5.41)
            oval(0, y - 2, r, 6, metal, 1, 4.23)
        for j in range(-4, 5):
            dot(j * 15, 65, 4.39, "d99634")
            dot(j * 15 - 1, 64, 1.93, "ffe29a")
        for j in range(-3, 4):
            with move(22 * j, 106, 0.86):
                blossom(0, 0, 1.58, 45, "ffc662", 0.93)
        oval(0, 158, 118, 13, "36241c")
        oval(0, 157, 119, 13, metal, 1, 6)
        glow(-39, 44, 103, "ffb443", 0.22)


def belfry(t):
    sky(t, ("122d51", "564f6e", "ffac5f", "e37629"), 786 + 8 * t, 209 - 12 * t, 85, True)
    ridges(
        t,
        [
            (287, 97, "655767", "e9bd8e"),
            (331, 80, "2a4349", "e29457"),
            (391, 121, "173636", "ad8852"),
        ],
    )
    sanctuary(x=-144 + t * 12, y=202 - 6 * t, w=2020, h=940, z=0.995 + 0.012 * t)
    glow(796, 291, 618, "ffd579", 0.35, 0.39)
    glow(901, 558, 521, "fe8e35", 0.19)
    for i in range(5):
        X = 479 + 135 * i
        pts = [
            (X + sin(j * 0.14 + t) * j * 0.64 + sin(j * 0.07 - 0.5 * t) * j, 792 - 8 * j)
            for j in range(57)
        ]
        poly(pts, vert(332, 794, ("ffe9ca", 0), "ffe6c8"), 0.23, 21, 9)
    # Closer, warmer leaves drift across the cool forest.
    cluster(83, x=-513 - 36 * t, y=446 + 25 * t, w=878, h=615, z=1.23)
    cluster(64, x=1016 - 23 * t, y=-352 + 8 * sin(t), w=876, h=615, z=1.16)
    with move(1410 - 36 * t, 82 + 18 * t, 1.04 + 0.056 * t):
        chime(t)
    cluster(46, x=1258 - 37 * t, y=559 - 7 * t, w=878, h=615, z=1.27)
    falling(t, 73)
    specks(t, 8, 75, True)
    poem(t, 6, "山寺月中寻桂子", 161, 183, size=62)
    caption(t, 6, "灵隐")
