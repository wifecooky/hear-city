"""Dusk on the Jialing River, then a long hold on the Yangtze from the south bank."""

from math import cos, pi, sin, tau
from random import Random

from ink import dot, glow, lin, line, mix, move, oval, poly, rect, vert

import streets as st
from passage import bridge
from scenery import (
    E,
    cream,
    gold,
    inkblue,
    layer,
    letter,
    navy,
    rail,
    ridge,
    seal,
    ship,
    sky,
    skyline,
    strip,
    tower,
    tree,
    water,
)
from traveller import back


def roof(x, y, w, lit):
    with move(x, y):
        poly(
            [
                (-24, -36),
                (-15, -17, 22, -26),
                (w - 23, -26),
                (w + 21, -23, w + 29, -42),
                (w + 16, -8, w - 8, 5),
                (14, 5),
                (-22, -4, -24, -36),
            ],
            "0b162e",
        )
        for j in range(6, int(w) - 3, 12):
            line(j, -24, j - 5 * (w * 0.5 - j) / w, -8, "425061", 2, 0.84)
        top = [
            (-31, -44),
            (-23, -21, -12, -23, 23, -23),
            (w - 29, -23),
            (w + 10, -23, w + 19, -21, w + 30, -48),
        ]
        edge = [
            (-30, -20),
            (-19, -1, 1, -2, 20, -2),
            (w - 21, -2),
            (w + 7, -2, w + 16, -4, w + 29, -21),
        ]
        for j in range(9, int(w) - 6, 14):
            dot(j, -6, 3.15, "ae6135", 0.39 + 0.57 * lit)
        for i in range(2):
            with move(0 if i == 0 else w, 0, 1 if i == 0 else -1, 1):
                poly(
                    [(-30, -42), (-25, -53, -32, -57), (-26, -55, -21, -45, -20, -39)],
                    "152035",
                )
                if lit:
                    dot(-26, -45, 3.1, "ffd380", lit)
                    line(-20, -12, -20, 4, gold, 1.2, lit)
                    oval(-20, 6, 4, 6, "f85b1f", lit)
                    dot(-20, 5, 2.7, "ffdd6c", lit)
        poly(top, "202d41", 1, 8)
        poly(edge, "653733", 1, 9)
        if lit > 0.01:
            poly(top, "ffc656", lit, 4)
            poly(edge, "ff8936", lit, 8)
            poly(edge, "fff18b", lit, 3.4)
            for a in [-26, w + 24]:
                glow(a, -26, 34, "ff7f33", lit * 0.43)


def lodge(x, y, w, levels, t, seed):
    # x and y are a facade's left and bottom points.
    r = Random(seed)
    h = levels * 60
    n = max(2, round(w / 47))
    k = w / n
    a = t - 54.9 - x * 0.00237 - 0.00191 * (666 - y)
    base = E(-0.28, 0.87, a)
    with move(x, y):
        poly([(w, -h), (w + 36, -h - 19), (w + 36, -21), (w, 0)], "431c27")
        for q in range(levels):
            b = -60 * q
            for z in [5, 17, 28]:
                rect(
                    w + z,
                    b - 47 - z / 2,
                    7,
                    24,
                    "ff992d",
                    0.63 * E(q * 0.26 + 0.29, q * 0.26 + 1, a),
                )
            line(w, b - 4, w + 35, b - 21, "af5527", 4)
            line(w, b - 6, w + 35, b - 23, "ffd489", 1.9, base)
        rect(0, -h, w, h, "421e27")
        for j in range(0, round(w) + 5, 32):
            line(j, -1, j, 272, "181933", 11)
            line(j, 3, j + 35, 78, "381e29", 5)
            line(j + 4, 0, j - 26, 76, "261b2a", 6)
            line(j + 2, 6, j + 25, 62, "bf5c2b", 2, 0.57 * base)
            line(j + 3, -4, j + 3, 272, "f88435", 3, 0.62 * base)
        for floor in range(levels):
            z = -60 * (floor + 1)
            k1 = a - floor * 0.34
            li = E(0.03, 0.9, k1)
            rect(0, z, w, 60, "af3e1e", li * 0.72)
            for j in range(n):
                u = E(r.uniform(0.08, 0.54), 1.01, k1)
                win = j * k
                rect(win + 1, z + 4, k - 3, 37, "271932")
                rect(
                    j * k + 5,
                    z + 9,
                    k - 9,
                    33,
                    mix(
                        "20223c",
                        r.choice(["ffcc59", "ff7930", "ff9432", "ffb949", "ffe681"]),
                        u,
                    ),
                )
                for v in range(3):
                    rect(j * k + 5 + (k - 10) * v / 3, z + 9, 2.8, 34, "712c20")
                line(j * k, z + 24, j * k + k, z + 24, "842e24", 3)
                rect(j * k, z - 3, 6, 60, "311c21")
                rect(j * k + 1, z - 3, 2, 60, "ff9b33", u)
                rect(j * k + 3, z + 6, k - 8, 3, "fbe09d", u * 0.82)
                rect(j * k + 4, z + 32, k - 8, 2, "652c22")
                for z2 in [-5, 5]:
                    a0 = j * k + k * 0.5 + z2
                    line(a0, z + 12, a0 - z2, z + 17, "84281f", 1.8)
                    line(a0, z + 22, a0 - z2, z + 17, "84281f", 1.8)
                if j % 2 == 0 and u > 0.05:
                    glow(j * k + 4, z + 21, 42, "ff8928", 0.73 * u)
                    oval(j * k + 5, z + 21, 7, 12, "ff4223", u)
                    oval(j * k + 5, z + 21, 3, 12, "ffb248", u)
            # Diners on the veranda, smaller than a window, with the railing in front.
            if floor % 2 == 0:
                for k0 in range(1 + (seed + floor) % 4):
                    u = (
                        w * 0.5
                        + 0.36 * w * sin(k0 * 73 + seed + floor)
                        + 7 * sin(0.69 * t + k0)
                    )
                    v = z + 29 + 2 * cos(k0 + seed)
                    dot(u, v, 3.8, "47232a")
                    oval(u, v + 10, 5.2, 9, "311e2b")
                    line(u, v + 6, u + 6, v + 9 - 4 * sin(t + k0), "3a2128", 2.7)
            rect(-8, z + 40, w + 16, 19, "47212b")
            for j in range(0, int(w), 12):
                rect(j, z + 38, 4, 15, "e15627", li)
            for v in [39, 52]:
                rect(-7, z + v, w + 14, 3, "ffc853", li)
            if floor % 2 != 0:
                roof(0, z, w, li)
        roof(0, -h, w, E(-0.4, 0.38, a - levels * 0.26))
        for j in range(-1, round(w / 15) + 1):
            dot(j * 15, -h - 3, 2.6, "fff3af", E(0.28, 0.95, a - levels * 0.25))
        glow(w * 0.5, -h * 0.45, w * 0.81, "ff6e21", base * 0.20, 0.5)


def boat_pos(t):
    return 196 + 124 * (t - 54.25)


def oldtown(t):
    x = (t - 54.25) * 32
    d = 0.74 + 0.26 * E(54.25, 59.4, t)
    sky(t, 1242, 408, d, 1)
    ridge(t, 532, x * 0.5, d)
    skyline(-100 - x * 0.18, 576, 1912, 349, 1, d, 0.72)
    skyline(-66 - x * 0.22, 480, 1273, 321, 27, d, 0.27)
    for j in range(8):
        tower(
            90 + j * 125 - x * 0.37,
            495,
            91,
            341 + 104 * sin(j * 5),
            navy,
            "414673",
            d,
            3 + j,
        )
    bridge(1534 - x * 0.46, 660, 1.39, t, d)
    with move(-x, 0):
        poly(
            [
                (-420, 145),
                (494, 244),
                (912, 278),
                (1040, 392),
                (1257, 627),
                (1258, 662),
                (-413, 662),
            ],
            "132035",
        )
        for j in range(11):
            tree(100 * j, 408 + 89 * sin(7 * j), 0.61, 9 + j, 0.81)
        for j, (a, b, c, n) in enumerate(
            [
                (-37, 365, 213, 2),
                (213, 377, 156, 3),
                (411, 340, 198, 2),
                (635, 361, 209, 2),
                (856, 432, 167, 2),
                (978, 551, 171, 3),
                (-16, 524, 305, 3),
                (345, 485, 281, 3),
                (652, 531, 251, 3),
                (156, 552, 179, 2),
                (477, 583, 162, 3),
                (769, 613, 248, 2),
                (1055, 624, 153, 2),
                (191, 616, 261, 1),
                (552, 629, 175, 1),
            ]
        ):
            lodge(a, b, c, n, t - 0.08 * (j % 3), 15 + j)
        with move(849, 297):
            a = E(57.24, 58.36, t)
            rect(-43, -89, 86, 223, "521825", 1, 5)
            rect(-37, -84, 74, 212, mix("491e24", "b4291d", a), 1, 4)
            for j in [-32, 32]:
                rect(j, -76, 3, 195, gold, a)
            glow(0, 28, 109, "ff6832", 0.67 * a)
            strip("洪崖洞", 0, -19, 55, mix("6f3f30", "fff6b0", a))
        for i in range(14):
            tree(73 * i + 203, 728, 0.48, 324 + i, 0.67)
        # A lit riverside walk. Each walker has an individual pace.
        for j in range(37):
            u = ((41 * j + 11 * t * (1 if j % 2 else -1)) % 1210) - 22
            with move(u, 619, 0.36 + 0.03 * (j % 4)):
                st.walker(0, 0, 1, t + 3 * j, j)
        rail(-100, 606, 1355, 22, inkblue, 34)
        rect(-235, 622, 1514, 54, "1f2233")
        for i in range(45):
            a = E(56.2 + 0.05 * i, 56.92 + 0.05 * i, t)
            u = 30 * i - 69
            rect(u, 628, 15, 18, "ff8945", a)
            rect(u - 1, 627, 16, 4, "ffee94", a)
            rect(u, 648, 30, 4, "ffc33c", a)
            glow(u, 632, 42, "ff7039", a * 0.55)
    water(657, t, d, 1408)
    ship(boat_pos(t), 770, 1.13, t, d)


def crystal(x, y, s, t):
    with move(x, y, s):
        # The four middle towers carry a gently arched observation deck.
        for i in [0, 5, 1, 4, 2, 3]:
            offset = [-281, -194, -83, 31, 135, 241][i]
            h = [443, 328, 324, 324, 328, 462][i]
            lean = [-21, -24, -13, 0, 16, 28][i]
            b = [77, 65, 68, 68, 65, 74][i]
            with move(offset, 0):
                c = ["ff8558", "7eaeef", "fcb269", "ff9b68", "f48060", "88c2ff"][i]
                corners = [(0, 0), (lean, -h), (lean + b, -h - 8), (b, 0)]
                poly(corners, lin(0, -h, b, -h, "304b79", "1b3158", "14274b"))
                for y0 in range(12, h - 11, 11):
                    u = lean * y0 / h
                    rect(
                        u + 5,
                        -y0,
                        b - 11,
                        3,
                        c,
                        0.38 + 0.37 * sin(i * 7 - 0.014 * y0 + t * 0.92),
                    )
                    for j in range(1, 6):
                        if cos(i * 971 + j * 815 + y0 * 175) > 0.48:
                            rect(u + j * 9.7, -y0, 8, 4, cream, 0.66)
                for k in range(5):
                    line(
                        k * (b - 4) / 4,
                        0,
                        lean + k * (b - 4) / 4,
                        -h - 2 * k,
                        c,
                        3 if k % 4 == 0 else 1,
                        0.98 if k % 4 == 0 else 0.38,
                    )
                for j2 in [0, 1]:
                    v = (t * 0.12 + i * 0.31 + j2 * 0.23) % 1
                    glow(lean + b * 0.65, -h + v * h, 55, c, 0.41 * sin(pi * v), 0.37)
                line(lean, -h, lean + b, -h - 8, cream, 5)
                glow(lean + b, -h - 8, 55, c, 0.36)
        poly(
            [
                (-247, -357),
                (-90, -380, 122, -380, 260, -354),
                (262, -320),
                (152, -335, -92, -338, -247, -319),
            ],
            "679abe",
        )
        for j in range(-240, 260, 9):
            a = 0.00029 * j * j
            line(j, -371 + a, j + 4, -334 + a, inkblue, 3, 0.8)
            line(j + 1, -368 + a, j + 4, -349 + a, "fff7cf", 3, 0.76)
        for j in range(8):
            a = -245 + 62 * j
            u = E(62 + j * 0.3, 63.6 + j * 0.3, t)
            glow(a, -353 + 0.00029 * a * a, 51, "ffeab3", u * 0.37, 0.52)
        for j in [-374, -340, -332]:
            poly(
                [(-248, j + 18), (0, j - 19, 261, j + 19)],
                "ffc680" if j != -340 else cream,
                1,
                4,
            )
        rect(-301, -72, 650, 77, navy)
        for j in range(4):
            rect(-314, -61 + j * 13, 668, 4, "ff9862")
            for i in range(-310, 345, 18):
                rect(i, -65 + j * 13, 12, 4, "fce5a7", 0.57)


def south(t):
    pull = E(61.75, 70.8, t)
    sky(t, 1221, 453, 1, 1)
    rect(0, 0, 1600, 446, vert(0, 446, "07172f", ("0d2554", 0)), 0.71)
    ridge(t, 529, pull * 62, 1)
    skyline(-74 + 22 * pull, 617, 1891, 321, 221, 1, 0.75)
    skyline(-65 + 45 * pull, 623, 1932, 232, 317, 1, 0.32)
    for j in range(5):
        h = 232 + 157 * sin(j * 2.57) ** 2
        ix = 57 + j * 123 + 57 * pull
        tower(ix, 641, 91, h, "15263e", "274368", 0.94, j + 15)
        line(ix, 642 - h, ix, 619, "fd9269", 3)
    crystal(1066 + 73 * pull, 630, 0.91 - 0.18 * pull, t)
    skyline(-72 + 144 * pull, 642, 1899, 119, 33, 1, 0.15)
    bridge(515 + 132 * pull, 658, 0.74, t, 1)
    rect(-1, 633, 1602, 25, navy)
    for j in range(78):
        x = (j * 21 + 172 * pull) % 1620 - 14
        line(x, 638, x + 14, 638, "ffe499", 5)
        line(x, 650, x + 21, 650, "ff8251", 5)
        if j % 3 == 1:
            glow(x, 641, 39, gold, 0.76)
    for i in range(24):
        pos = (i * 137 + (-1 if i % 2 else 1) * t * (34.6 + 5 * cos(i))) % 1650 - 24
        h = 629 - 4 * (i % 2)
        rect(pos, h, 11, 4, "de7825" if i % 3 != 0 else "fcc494")
        dot(pos + 6, h + 1, 2, cream)
        glow(pos + 5, h + 2, 16, "ffb059", 0.54)
    water(657, t, 1, 1300)
    ship(boat_pos(t), 770, 1.13, t, 1)
    # A small, more distant vessel travels toward the headland.
    ship(231 + (t - 61.75) * 55, 689, 0.4, t, 1)
    rect(-20, 718, 1640, 212, vert(718, 910, ("081326", 0), "071630"), 0.75)
    u = E(61.81, 65.57, t)
    with move(813, 980 - 62 * pull, 1.5 - 0.5 * pull):
        rail(-922, -112, 1830, 137, "0a1c30", 122)
        line(-973, -119, 945, -119, "142436", 16)
        line(-973, -125, 945, -125, "ecb576", 2)
    bounce = sin((t - 62.08) * tau / 0.612) * sin(u * pi)
    # Let her arrive from beyond the left edge, then settle into the view.
    back(
        t,
        -123 + 519 * u,
        1012 - 118 * u + 7 * bounce,
        3.15 - 0.99 * u,
        -5 * E(64, 67, t) + 1.5 * sin(t * 1.35),
        sin(u * pi),
    )
    glow(-21, 576, 353, "ec9a59", 0.14)
    if t > 66.7:
        with layer(E(66.8, 68.46, t)):
            with move(799, 191 - 16 * E(66.75, 69.68, t)):
                for j, ch in enumerate("听见重庆"):
                    x = -243 + j * 155
                    letter(ch, x + 3, 11, 157, "152752", True)
                    letter(ch, x, 6, 157, "fff0c2", True)
                seal("渝", 337, 1, 26)
    if t > 72.62:
        rect(0, 0, 1600, 900, "071222", E(72.62, 74.92, t))


def night(t):
    if t < 61.75:
        oldtown(t)
    else:
        south(t)
