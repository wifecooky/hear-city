"""Roof figures, Hall of Supreme Harmony, moat and Jingshan."""

from math import cos, pi, sin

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

from . import walk
from .architecture import (
    frieze,
    hallbody,
    imperial,
    marble,
    palette,
    roof,
)
from .art import (
    branch,
    bricks,
    glints,
    grove,
    heaven,
    mountains,
    scatter,
    sparkle,
)
from .morning import copse, hutongs
from .pigeon import fly, group


def littlelion(x, y, z, i):
    # Gold glaze along the ridgeline. Swirling mane, brow, legs and raised tail.
    with move(x, y, z, z, 1.6):
        gold = vert(-107, 0, "ffffae", "f7ad24", "be5309", "75300b")
        edge = "ffdc67"
        poly([(-51, -32), (-91, -68, -37, -75, -65, -96), (-25, -74, -87, -64, -41, -32)], gold)
        poly([(-50, -31), (-84, -60, -41, -74, -63, -92)], edge, 0.88, 3.2)
        for j in [-1, 1]:
            X = 34 * j
            poly(
                [
                    (X - 13, -46),
                    (X + 14, -44),
                    (X + 8, -16),
                    (X + 20, -7, X + 10, -5),
                    (X - 11, -6),
                ],
                gold,
            )
            line(X + 8, -29, X + 7, -14, edge, 3)
        poly(
            [
                (-53, -16),
                (-76, -59, -37, -76, -12, -58),
                (2, -45, 12, -74, 22, -80),
                (42, -89, 66, -53, 49, -31),
                (8, -16, -34, -9, -53, -16),
            ],
            gold,
        )
        poly([(-59, -46), (-51, -75, -18, -62, -11, -57), (1, -47, 9, -70, 19, -78)], edge, 0.97, 4)
        oval(-33, -33, 21, 18, rad(-26, -43, 32, "ffc537", "cd600c", "993e09"))
        if i % 3 == 2:
            poly([(-7, -47), (-49, -99, -46, -80, -63, -81), (-43, -54, -43, -38, -7, -32)], gold)
        for j in range(5):
            poly(
                [(-6, -36 + j * 2), (-27, -39 - j * 1, -30, -47 - j * 4, -41, -43 - j * 5)],
                edge,
                0.74,
                2.03,
            )
        for j in range(7):
            a = j * 0.58 + 0.91
            dot(
                27 + cos(a) * 24,
                -68 + 22 * sin(a),
                10,
                rad(27 + cos(a) * 24, -70 + 22 * sin(a), 9, "ffbe21", "a94a08"),
            )
        if i % 2 == 0:
            poly([(25, -77), (-9, -123, 6, -109, -17, -123), (21, -119, 19, -107, 40, -91)], gold)
        poly(
            [
                (13, -79),
                (11, -103, 52, -106, 54, -82),
                (54, -76, 65, -84, 68, -76),
                (65, -64),
                (55, -63),
                (55, -46, 33, -51, 17, -67),
            ],
            gold,
        )
        poly([(12, -86), (34, -114, 53, -99, 55, -82), (63, -78, 67, -85, 68, -76)], edge, 1, 3)
        dot(43, -82, 6, "ffc737")
        dot(44, -82, 3, "793318")
        poly([(44, -65), (55, -69, 61, -64, 67, -67)], "913908", 1, 3)
        line(43, -92, 53, -88, "ffe987", 3)
        for j in range(4):
            x = j * 21 - 40
            dot(x, -33, 4, "ffe065", 0.74)
        # Haunches, paws, mane and bronze scrolls on the seat
        oval(-32, -24, 16, 17, rad(-29, -34, 22, "ffda52", "cc640e", "8a3406"))
        for xx in (-34, 34):
            oval(xx + 8, -9, 16, 5, "db8215")
            line(xx + 1, -9, xx + 20, -10, "ffe483", 2)
        for j in range(6):
            q = 0.68 * j
            X = 22 + cos(q) * 16
            Y = -73 + sin(q) * 18
            poly(
                [
                    (X, Y),
                    (X + 12, Y - 15, X - 1, Y - 19, X - 6, Y - 7),
                    (X - 9, Y - 2, X - 4, Y + 5, X, Y),
                ],
                "933b09",
                0.76,
                2,
            )
            dot(X, Y, 3, "ffd441")
        if i % 3 == 1:
            poly([(14, -78), (-13, -107, -37, -99, -27, -123), (-40, -91, -9, -83, 16, -65)], gold)
            poly([(16, -66), (-33, -21, -40, -36, -61, -44), (2, -42, -12, -61, 16, -66)], gold)
        if i % 3 != 2:
            poly([(52, -67), (80, -66, 56, -87, 90, -81)], "ffcc60", 1, 3.2)
            poly(
                [(57, -61), (78, -60, 76, -41, 59, -43), (35, -45, 38, -59, 30, -55)],
                "b25109",
                0.89,
                4.4,
            )
        for j in range(3):
            poly([(10 + j * 6, -73), (22 + j * 6, -53, 15 + j * 5, -39)], edge, 0.74, 1.53)
        rect(-62, -7, 129, 12, vert(-7, 5, "ffe467", "ea920e", "89340d"), 1, 4)


@cached
def eaveclose():
    with move(-62, 55, 1, 1, 13):
        rect(0, 134, 2200, 640, vert(154, 701, "ae5006", "fcb31b", "cd6310", "ffc638"))
        for j in range(87):
            X = 16 + j * 29
            x = X - 392
            line(X, 137, x, 774, "8d320e", 24)
            line(X + 3, 137, x + 3, 775, "d77a0c", 17)
            line(X + 8, 137, x + 8, 775, "ffdb51", 5)
            for i in range(1, 11):
                x1 = X - 32 * i
                poly(
                    [(x1 - 7, 137 + 52 * i), (x1, 131 + 52 * i, x1 + 18, 137 + 52 * i)],
                    "a0490a",
                    0.83,
                    3,
                )
        rect(0, 82, 2101, 86, vert(82, 175, "ffef90", "e2850b", "9e3606", "f1a01b", "8e3707"))
        for j in range(21):
            rect(j * 104 + 1, 86, 4, 77, "843714")
            line(j * 104 + 6, 90, j * 104 + 6, 162, "ffbf30", 3)
            for k in range(3):
                oval(j * 104 + 24 + k * 24, 117, 14, 17, "f8b938", 0.71, 3)
        for j in range(10):
            littlelion(283 + j * 174, 85, 1.02 + 0.128 * cos(j * 5), j)
        for x in range(241, 1930, 219):
            oval(x, 153, 57, 8, "803209", 0.31)


def guardians(t, *, disc_alpha=1.0):
    k = t / 4.2
    heaven(t, 2, 1276 - 28 * k, 242, 85, disc_alpha=disc_alpha)
    mountains(t, 2, 654)
    hutongs(-113 - 16 * t, 583, 0.8, 212)
    rect(0, 524, 1600, 390, vert(530, 796, ("ffc660", 0), ("ffb654", 0.7)))
    group(t, 921 + 227 * t, 146, 0.193, 1, 8, 71)
    eaveclose(x=-79 - 411 * k, y=281 + 37 * k, w=2122, h=924, z=1.03, scale=1.44)
    glow(1231, 280, 491, "ffdc67", 0.28)
    fly(
        -310 + 508 * t,
        241 + 66 * sin(t * 1.6) + 29 * t,
        1.17 + 0.66 * sin(pi * k),
        t + 0.137,
        1.56,
        1,
        6,
        bank=0.19,
        wh=True,
    )
    sparkle(t, 43)
    scatter(t, 4, 10)


@cached
def flank():
    rect(0, 470, 2260, 75, "9f291a")
    r = RNG(187)
    for j in range(33):
        grove(j * 69, 438, r.uniform(34, 71), r.choice([0, 1, 2, 4]), r)
    for x in (130, 2100):
        hallbody(x, 526, 512, 112, 7)
        roof(x, 417, 622, 87, "gold", "hip", 0.7)
    roof(1130, 490, 2128, 60, "gold", "hut", 0.98)
    marble(0, 570, 2260, 0.8)
    rect(0, 571, 2260, 51, vert(580, 625, "916352", "daa469"))


@cached
def urn():
    with move(132, 299):
        oval(0, -16, 113, 24, "694032")
        oval(0, -23, 105, 19, "cca063")
        rect(-95, -57, 190, 35, lin(-95, 0, 95, 0, "542d26", "8d6142", "d79d52", "54301f"))
        for j in range(-4, 5):
            oval(j * 19, -47, 9, 14, "402b29")
            dot(j * 19, -52, 3, "ddb569")
        oval(0, -62, 92, 20, "60442e")
        bronze = lin(-92, 0, 103, 0, "312327", "784122", "dd8e32", "b37322", "f9ce70", "77441a")
        for d in (-1, 1):
            line(d * 46, -139, d * 63, -61, "683419", 23)
            line(d * 46 + 3, -142, d * 62 + 3, -66, "da9d47", 9)
        poly([(-98, -193), (-90, -101, -29, -96, 0, -98), (36, -98, 88, -104, 98, -193)], bronze)
        for i in range(21):
            x = (i - 10) * 8
            line(x, -183, x * 0.81, -137, "692b14", 2)
            dot(x * 0.81, -140, 2, "ffe16c")
        for d in (-1, 1):
            oval(93 * d, -192, 16, 28, "c7822c", 1, 10)
        oval(0, -196, 102, 21, "f6c762")
        oval(0, -196, 95, 18, "603323")
        poly(
            [(-87, -196), (-60, -261, 56, -260, 86, -196), (62, -177, -62, -177, -87, -196)], bronze
        )
        for i in range(-6, 7):
            oval(i * 11, -210, 4, 7, "4c2d28")
        oval(0, -237, 50, 8, "ebaf3f")
        dot(0, -253, 15, rad(6, -256, 19, "ffffae", "cd7919", "723923"))
        poly([(-5, -267), (11, -293, -4, -267, 3, -277), (9, -274, 13, -267, 4, -263)], "ffce54")


def palace(t, *, disc_alpha=1.0, flock=True):
    u = t / 5.5
    heaven(t, 2, 1245, 131, 64, disc_alpha=disc_alpha)
    mountains(t, 2, 517)
    flank(x=-330 + 18 * u, y=96, w=2260, h=633, z=1)
    rect(0, 695, 1600, 300, vert(696, 920, "ab8670", "f8d399", "cb9f85"))
    # Keep paving and passersby under the same camera push-in.
    dolly = 1 + 0.202 * u
    with move(800, 800 + 71 * u, dolly):
        for j in range(-13, 14):
            line(-3, -252, 138 * j, 174, "624347", 1.32, 0.62)
        for j in range(17):
            line(
                -951,
                -105 + 189 * (j / 15) ** 1.72,
                951,
                -105 + 189 * (j / 15) ** 1.72,
                "68443d",
                1.1,
                0.64,
            )
    z = 0.886 + 0.214 * u
    imperial(x=800 - 725 * z, y=437 - 338 * z, w=1450, h=743, z=z, scale=1.43)
    if flock:
        group(t, 165 + 391 * t, 122 + 24 * sin(t), 0.19, 1, 8, 15)
    with move(800 - 800 * dolly, 800 + 71 * u - 800 * dolly, dolly):
        walk.visitors(t, walk.COURT)
    glow(1255, 162, 501, "ffbe52", 0.18)
    for j in (-1, 1):
        k = 1.25 + 0.74 * u
        urn(
            x=800 + j * (605 + 224 * u) - 130 * k,
            y=862 - 295 * k + 97 * u,
            w=270,
            h=315,
            z=k,
            scale=2.04,
        )
    sparkle(t)
    scatter(t, 212, 8)


@cached
def turret():
    # Outer walls of the north-west turret and covered galleries.
    r = RNG(52)
    for k in [-1, 1]:
        with move(1190, 619, k, 1):
            poly([(87, -66), (1210, -36), (1210, -118), (87, -221)], "501d26")
            poly([(103, -10), (1209, -10), (1209, -100), (103, -158)], "ac2c1a")
            poly([(137, -10), (1209, -10), (1209, -25), (137, -42)], "463b3b")
            poly(
                [(70, -129), (1209, -92), (1209, -132), (70, -222)],
                vert(-220, -112, "f5ae1d", "d78c16", "a1551a"),
            )
            for j in range(130):
                x = 151 + j * 8.3
                line(
                    x,
                    -216 + (x - 142) * 0.079,
                    x + 12,
                    -130 + (x - 142) * 0.037,
                    "fff07e",
                    2.44,
                    0.67,
                )
            line(72, -220, 1207, -134, "f9cb44", 5)
            line(77, -133, 1209, -95, "514028", 9)
    with move(1190, 618):
        rect(-308, -160, 616, 158, "36262f")
        bricks(-293, -115, 578, 110, 26, "451f25", "cc4024", r, 0.77)
        marble(-292, -127, 584, 0.94)
        hallbody(0, -156, 420, 121, 5)
        for sg in [-1, 1]:
            hallbody(176 * sg, -154, 172, 111, 3)
            roof(215 * sg, -259, 279, 96, "gold", "hip", 0.52)
        roof(0, -271, 650, 82, "gold", "lower", 0.62)
        hallbody(0, -326, 398, 56, 5)
        for sg in [-1, 1]:
            roof(166 * sg, -368, 244, 72, "gold", "hip", 0.46)
        roof(0, -365, 365, 111, "gold", "hip", 0.45)
        hallbody(0, -428, 250, 53, 3)
        roof(0, -464, 464, 83, "gold", "hip", 0.42)
        roof(0, -446, 275, 137, "gold", "hip", 0.034)
        for y0, v in [(-578, 17), (-587, 11), (-597, 6)]:
            oval(
                0,
                y0,
                v,
                v * 0.83,
                rad(v * 0.24, y0 - v * 0.54, v * 1.6, "fff695", "e5a419", "8f3308"),
            )
        line(0, -591, 0, -609, "ffc655", 3)


@cached
def willows(seed):
    rng = RNG(seed)
    for i in range(10):
        x = 44 + i * 133
        h = rng.uniform(107, 280)
        line(x, 381, x - 12, 382 - h, "3c3335", 10)
        for j in range(6):
            dx = rng.uniform(-78, 89)
            y = 395 - h * rng.uniform(0.61, 1.11)
            line(x, 337, x + dx, y, "442f26", 6)
            grove(x + dx, y, rng.uniform(30, 85), rng.choice([0, 1, 2, 3]), rng, 0.65)
    bricks(0, 363, 1324, 52, 27, "725548", "49292b", rng)


def corner(t, *, disc_alpha=1.0, flock=True):
    k = t / 4
    heaven(t, 3, 1131 - 16 * k, 232 + 10 * k, 82, 554, disc_alpha=disc_alpha)
    mountains(t, 3, 468)
    h = 567
    copse(53, False, x=-52 - 45 * k, y=203, w=2260, h=402)
    X = 700 - 105 * k
    z = 0.741 + 0.064 * k
    turret(x=X - 1190 * z, y=h - 618 * z, w=2391, h=624, z=z, scale=1.31)
    for sg in (-1, 1):
        with move(2143 if sg > 0 else -606, h - 204, -sg, 1):
            willows(343, x=0, y=-81, w=1404, h=427, z=0.698)
    rect(0, h, 1600, 360, vert(h, 922, "f2b879", "668893", "074360"))
    f.water(h, t * 0.8, 1141 - 21 * k, 1.03, 0.99, 0, 1.18)
    glints(t, 1126, h, 361)
    for x, y in [(405, 727), (121, 749), (732, 824), (1316, 609)]:
        f.ripple(x - 37 * t, y, (t + x * 0.1) % 3.77, 158, 0.146, "fff6c9", 0.64, 0.57)
    glow(1181, 203, 469, "ffe89c", 0.31)
    if flock:
        group(t, 1603 - 291 * t, 219 - 28 * t, 0.209, -1, 9, 79)
    f.willow(-64 - k * 116, 0, 1.11, t, 33, 21)
    branch(t, False, -469 - k * 82, -132, 0.94, 222, 1)
    scatter(t, 18, 10)


# Foreshortened courts and galleries seen southwards from the summit.
def top_house(x, y, w, d, kind, rr, tier=1):
    # y is the centre of the roof ridge
    h = min(w * 0.166, d * 0.77)
    a, b, c, e, g, _ = palette[kind]
    shadow = "75261c" if kind == "gold" else "42272f"
    r = w * 0.5
    oval(x, y + d * 0.72, w * 0.65, d * 0.66, "652e21", 0.29)
    poly(
        [(x - r, y), (x + r, y), (x + r * 0.92, y + d * 0.6 + h), (x - r * 0.92, y + d * 0.6 + h)],
        shadow,
    )
    for j in range(11):
        X = x + r * (j / 5 - 0.99)
        line(X, y + d * 0.47, X, y + d * 0.57 + h, "cc6132", max(0.7, w * 0.012))
    for k in range(tier):
        z = 1 - k * 0.106
        K = y - h * k * 0.71
        R = r * z
        H = d * z
        pts = [
            (x - R, K + H * 0.41),
            (x - R * 0.91, K - H * 0.47),
            (x + R * 0.91, K - H * 0.47),
            (x + R, K + H * 0.41),
            (x + R * 0.59, K + H * 0.57, x - R * 0.59, K + H * 0.57, x - R, K + H * 0.41),
        ]
        poly(pts, vert(K - H * 0.5, K + H * 0.52, g, c, b, e))
        poly(
            [
                (x - R * 0.91, K - H * 0.47),
                (x + R * 0.91, K - H * 0.47),
                (x + R * 0.65, K - H * 0.28),
                (x - R * 0.65, K - H * 0.28),
            ],
            g,
            0.86,
        )
        for j in range(int(w / 6) + 1):
            u = 2 * j / max(1, int(w / 6)) - 1
            line(
                x + R * 0.675 * u,
                K - H * 0.29,
                x + R * u,
                K + H * 0.52 - 0.11 * H * abs(u) ** 4,
                g if j % 3 else b,
                max(0.61, w * 0.0047),
                rr.uniform(0.3, 0.91),
            )
        for sg in [-1, 1]:
            line(x + sg * R * 0.627, K - 0.28 * H, x + sg * R, K + H * 0.4, g, max(0.98, w * 0.012))
            line(
                x + sg * R * 0.627,
                K - 0.28 * H,
                x + sg * R * 0.912,
                K - 0.49 * H,
                e,
                max(0.61, w * 0.011),
            )
        line(x - R * 0.67, K - 0.29 * H, x + R * 0.67, K - 0.29 * H, g, max(0.91, h * 0.127))
        for X in (x - R * 0.67, x + R * 0.67):
            line(X, K - 0.27 * H, X, K - 0.44 * H, g, max(0.78, h * 0.12))
        poly(
            [
                (x - R, K + H * 0.41),
                (x - R * 0.68, K + H * 0.6, x + R * 0.68, K + H * 0.6, x + R, K + H * 0.41),
            ],
            e,
            0.88,
            max(1, h * 0.116),
        )


@cached
def citadel():
    r = RNG(86)
    with move(1500, 0):

        def outer(y):
            return 305 + 0.555 * y

        def inner(y):
            return 91 + 0.173 * y

        rect(-1500, 0, 3000, 1003, vert(0, 890, "876852", "af7257", "7f4a3a"))
        # streets, narrow side courtyards, paired halls
        for sg in (-1, 1):
            poly(
                [(sg * outer(0), 0), (1500 * sg, 0), (1500 * sg, 1010), (sg * outer(1010), 1010)],
                "564c43",
            )
            poly(
                [
                    (sg * (outer(0) + 8), 0),
                    (sg * (outer(0) + 23), 0),
                    (sg * (outer(1010) + 111), 1010),
                    (sg * (outer(1010) + 25), 1010),
                ],
                "428281",
            )
            rear = RNG(119 + sg)
            for _ in range(288):
                v = rear.random()
                y = 920 * v
                x = sg * (outer(y) + v * 107 + 34 + rear.uniform(0, 689))
                if abs(x) < 1490:
                    grove(
                        x,
                        y,
                        (13 + 42 * v) * rear.uniform(0.49, 1.48),
                        rear.choice([0, 0, 1, 2, 4, 4, 4]),
                        rear,
                        0.40,
                    )
            for j in range(36):
                v = j / 35
                Y = 5 + v**1.52 * 970
                w = 20 + 92 * v**1.3
                for i in range(17):
                    X = sg * (r.uniform(0, 1) * 1180 + outer(Y) + w * 0.83)
                    if abs(X) > 1455:
                        continue
                    if i % 5 in [1, 3]:
                        grove(X, Y, w * 0.53, r.choice([0, 1, 2, 4, 4]), r, 0.46)
                    else:
                        top_house(
                            X,
                            Y + rear.uniform(-0.21, 0.25) * w,
                            w * r.uniform(0.65, 1.54),
                            w * 0.33,
                            "slate",
                            r,
                        )
            for j in range(7):
                line(
                    sg * (outer(0) - j * 2),
                    0,
                    sg * (outer(1001) - j * 6),
                    1001,
                    "8a3420" if j < 5 else "eb9b3b",
                    5.3,
                )
        # The broad central court is deliberately quieter than the side courts.
        poly(
            [(-91, 0), (91, 0), (257, 990), (-257, 990)], vert(0, 920, "d4bb92", "d29969", "c08a65")
        )
        poly([(-8, 0), (8, 0), (44, 1010), (-44, 1010)], "ffe4af", 0.89)
        for sg in (-1, 1):
            for j in range(6):
                a, b = inner(0) + 42 * j, inner(984) + 89 * j
                line(a * sg, 0, b * sg, 991, "762b23", 10)
                line(a * sg, 0, b * sg, 991, "ffc762", 3)
            for i in range(211):
                Y = rear.uniform(107, 980)
                X = sg * rear.uniform(inner(Y) + 9, outer(Y) - 9)
                grove(
                    X,
                    Y,
                    (Y / 989 + 0.3) * rear.uniform(11, 31),
                    rear.choice([4, 0, 4, 1, 2]),
                    rear,
                    0.54,
                )
        for j in range(25):
            Y = 8 + 971 * (j / 24) ** 1.51
            u = (Y / 1000) ** 0.76
            w = 31 + 71 * u
            for sg in [-1, 1]:
                line(sg * inner(Y), Y, sg * outer(Y), Y, "90311b", 0.139 * w)
                for b in range(4):
                    X = sg * (inner(Y) + w * (0.54 + b * 1.31))
                    if abs(X) > outer(Y) - w * 0.42:
                        continue
                    if j % 5 == 0 and b % 2 == 0 or r.random() > 0.85:
                        grove(X, Y, w * r.uniform(0.27, 0.51), r.choice([0, 1, 3, 4]), r, 0.57)
                    else:
                        top_house(
                            X,
                            Y + rear.uniform(-0.16, 0.19) * w,
                            w * r.uniform(0.87, 1.53),
                            w * r.uniform(0.31, 0.56),
                            "gold" if r.random() < 0.85 else "green",
                            r,
                        )
                top_house(sg * (inner(Y) - w * 0.14), Y, w * 0.36, w * 0.65, "gold", r)
                if j % 4 == 0:
                    top_house(sg * (outer(Y) - w * 0.22), Y, 1.29 * w, w * 0.64, "gold", r)
            if j % 3 == 1:
                for _ in range(28):
                    x = r.uniform(-0.74, 0.74) * inner(Y)
                    y = Y + r.uniform(-0.14, 0.29) * w
                    oval(x, y, w * 0.012, w * 0.024, "401f25", 0.76)
        for sg in (-1, 1):
            for j in range(26):
                y = 8 + j * 34
                width = 25 + 50 * y / 950
                top_house(sg * (outer(y) - 0.19 * width), y, width * 0.53, 49, "green", r)
            for j in range(9):
                y = 6 + j * 108
                top_house(sg * (outer(y) - width * 0.71), y, width * 1.99, 41, "gold", r)
        for i, (yy, ww, d, layers) in enumerate(
            [
                (44, 93, 28, 1),
                (101, 160, 42, 2),
                (177, 77, 43, 1),
                (246, 183, 54, 2),
                (349, 227, 63, 2),
                (458, 99, 61, 1),
                (557, 269, 69, 2),
                (693, 298, 96, 2),
                (868, 356, 111, 2),
            ]
        ):
            K = inner(yy)
            if i not in (2, 5):
                rect(-K, yy, 2 * K, d * 0.47, "93361a")
                rect(-K, yy - d * 0.12, 2 * K, d * 0.17, "ed9221")
                for sg in (-1, 1):
                    top_house(K * sg, yy, d * 1.16, d * 0.58, "gold", r)
            rect(-ww * 0.53, yy + d * 0.31, ww * 1.09, d * 1.18, "eec08d")
            for k in range(4):
                line(
                    -ww * 0.53,
                    yy + d * (1.04 + 0.13 * k),
                    ww * 0.56,
                    yy + d * (1.04 + 0.13 * k),
                    "f9e0ae",
                    1.4,
                )
            top_house(0, yy, ww, d, "gold", r, layers)
        rect(-1500, -2, 3000, 408, vert(0, 404, ("ffdc96", 0.74), ("ffdb92", 0.21), ("ffdb80", 0)))


def overlook(t, *, disc_alpha=1.0):
    k = smooth((t + 0.8) / 8) * 0.63 + 0.37 * t / 6.5
    heaven(t, 3, 1048, 129 + 33 * k, 81, 343, disc_alpha=disc_alpha)
    mountains(t, 3, 284 + 82 * k)
    z = 0.888 - 0.23 * k
    y = 238 + 69 * k
    citadel(x=800 - 1500 * z + 31 * (0.5 - k), y=y, w=3000, h=1004, z=z, scale=1.27)
    rect(
        0, y - 86, 1600, 210, vert(y - 83, y + 121, ("fed298", 0), ("ffe1a6", 0.62), ("fad096", 0))
    )
    glow(1066, 239, 563, "ffcf69", 0.42)
    group(t, 1717 - 350 * t, 281 + 53 * sin(t), 0.274, -1, 11, 87)
    for j in range(2):
        fly(
            2110 - 460 * t + 307 * j,
            537 - 47 * t + 69 * sin(t * 0.77 + j) + j * 58,
            0.57 + 0.3 * j,
            t,
            1.8 + j * 3.4,
            -1,
            -4,
            white=not j,
            wh=bool(j),
        )
    with move(-320, 703 + 274 * k, 1.23):
        copse(797, False, w=2291, h=452)
    for s in (-1, 1):
        with move(800 + s * (543 + 642 * k), 0, s, 1):
            rect(-96, 0, 314, 936, lin(-95, 0, 217, 0, "421323", "bc3019", "5e1221", "351726"))
            line(-81, 0, -81, 916, "f98338", 4)
            rect(-153, 749, 419, 171, vert(749, 925, "ffa939", "ac351e", "361a1e"))
    with move(-427, -20 - 351 * k):
        rect(0, 0, 2456, 153, "16283a")
        frieze(0, 27, 2466, 111, 24)
    branch(t, True, -467 + 139 * k, -242 + 113 * k, 1.01, 107)
    scatter(t, 288, 13)
