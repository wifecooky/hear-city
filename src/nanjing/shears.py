"""Three small pieces of waste separate from a single vermilion sheet.
The thumb and fingers travel on their respective handles, in pivot coordinates."""

from light import *
from math import radians

snaptimes = (0.88, 1.89, 2.87)
# For each final cut one side of the waste is already free. The second is the cut line.
tips = ((191, -143), (183, 128), (84, 4))
rim = ((295, -168), (286, 158), (333, 64))
end = ((317, -110), (311, 97), (335, -58))
L = 260


def turn(t):
    u = sum(e(t, r - 0.419, r) - e(t, r + 0.065, r + 0.406) for r in snaptimes)
    return 12.45 - 12.45 * u


def frame(t):
    return (
        491 + 8 * sin(3.1 * t) - 12 * e(t, 2, 2.67),
        442 + 14 * sin(2.6 * t) + 19 * e(t, 1, 2.2),
        seq(
            t,
            (0, -1),
            (0.73, 4),
            (1.12, 4),
            (1.69, -5),
            (2.07, -5),
            (2.69, 2),
            (3.04, 2),
            (3.66, -1),
        ),
    )


def rotxy(point, angle):
    x, y = point
    a = radians(angle)
    return (x * cos(a) - y * sin(a), x * sin(a) + y * cos(a))


def direction(k):
    px, py = tips[k]
    ex, ey = end[k]
    return degrees(atan2(ey - py, ex - px))


def blade_tip(t):
    # Angle always follows the cut in the moving sheet, not the frame of the picture.
    q = e(t, 1.069, 1.598)
    w = e(t, 2.022, 2.58)
    ax, ay, aa = frame(t)
    pitch = aa + lerp(lerp(direction(0), direction(1), q), direction(2), w)
    hit = sum(e(t, r - 0.55, r - 0.011) - e(t, r + 0.061, r + 0.395) for r in snaptimes)
    reach = (
        L
        + 79 * (1 - hit)
        + 33 * cos(t * 5) ** 2 * (1 - hit)
        + 91 * (sin(q * pi) ** 2 + sin(w * pi) ** 2)
    )
    sx, sy = rotxy(
        [lerp(lerp(tips[0][i], tips[1][i], q), tips[2][i], w) for i in (0, 1)], aa
    )
    bx, by = rotxy((reach, 0), pitch)
    return (
        ax + sx + bx + 828 * e(t, 3.012, 3.99),
        ay + sy + by + 93 * e(t, 3.16, 4.03),
        pitch + 14 * e(t, 3.11, 3.84),
    )


def cutpose(t):
    return (*blade_tip(t)[:2], turn(t))


def blade(upper, angle):
    a = 1 if upper else -1
    with move(0, 0, 1, a, rot=a * angle):
        steel = [
            (-L, 0),
            (-249, -14, -134, -31, -35, -24),
            (12, -21),
            (78, 9),
            (66, 30),
            (-15, 4),
        ]
        poly(
            steel,
            lin(-200, -21, -197, 1, "5c6b71", "a6c0cd", "fffbe9", "b3c0c9")
            if upper
            else lin(-190, -21, -190, 4, "604147", "c7aa88", "fff4d9", "817783"),
        )
        curve([(-L, 0), (-170, -5, -91, -4, -9, 0)], "fffadf", 3.4)
        curve([(-L + 4, -2), (-151, -17, -102, -22, -34, -18)], "fff4cf", 1.6, 0.85)
        curve([(-L, 0), (-90, 1), (-3, 1)], "3c4757", 1.75, 0.96)
        curve([(-142, -13), (-73, -18, -8, -13)], "727d88", 1.9, 0.8)
        for j in range(4):
            line(-83 + j * 6, -19, -78 + j * 6, -8, "fcf7dd", 1, 0.69)


def palm_tone(g):
    return lin(
        443,
        -79 - 21 * g / 12.45,
        410,
        176 + 23 * g / 12.45,
        "fff0c7",
        "ffdbab",
        "f6b584",
        "e79468",
    )


def handrest(t, g):
    f = g / 12.45
    # The far side of the palm bridges all four knuckles, with no independent
    # colour boundary or round cap where a finger joins the metacarpals.
    p = [
        (372, -46),
        (392, -68, 418, -68 - 25 * f, 480, -53 - 8 * f),
        (538, -38, 574, -50, 635, -55),
        (649, 131),
        (575, 132),
        (496, 133, 484, 174 + 24 * f, 414, 176 + 23 * f),
        (381, 177 + 24 * f, 341, 169 + 30 * f, 325, 141 + 36 * f),
        (306, 107 + 34 * f, 317, 49 + 35 * f, 356, 27 + 12 * f),
        (379, 6, 349, -22, 372, -46),
    ]
    draw(path(p), palm_tone(g))
    web = [
        (326, -21 - 45 * f),
        (348, 5 - 39 * f, 349, 19 + 18 * f, 302, 31 + 28 * f),
        (315, 65 + 30 * f),
        (417, 42 + 14 * f),
        (397, -34 - 37 * f),
    ]
    poly(web, vert(-41 - 29 * f, 56 + 22 * f, "efa46c", "dd875c", "efaa71"))
    with move(545, 43, rot=-6 + 1.3 * cos(t * 2.4)):
        rect(-3, -106, 455, 219, vert(-100, 113, "ffeaa8", "fab237", "bd5a25"), 1, 19)


def nail(x, y, s, rot=0):
    with move(x, y, s, rot=rot):
        mask = [
            (-17, -9),
            (-16, -16, 6, -17, 14, -12),
            (25, -5, 21, 11, 13, 13),
            (-2, 17, -16, 12, -17, 9),
            (-20, 0, -17, -9),
        ]
        poly(mask, vert(-12, 16, "ffefd5", "ffdbb4", "f6ae86"))
        curve([(-14, -7), (-9, -11, 3, -12, 10, -9)], "fff6e1", 2.3, 0.89)
        curve([(-13, 10), (-5, 15, 10, 16, 16, 8)], "cf825e", 1.55, 0.64)


def ringpos(j, a):
    return rotxy((244 if j < 0 else 256, j * (62 if j < 0 else 69)), j * a)


def anchors(g):
    # Joint coordinates in the two independent frames. The fingertips sit
    # against the inside rims even when the two blades have closed.
    def top(x, y):
        return rotxy((244 + x, -62 + y), -g)

    def low(x, y):
        return rotxy((256 + x, 69 + y), g)

    return top, low


def shank(j, a):
    x = 244 if j < 0 else 256
    y = 62 if j < 0 else 69
    rx = 69 if j < 0 else 94
    with move(0, 0, 1, j, rot=j * a):
        pts = [(11, 4), (74, 8, 93, 58, x - rx + 4, y)]
        for w, c in [(30, "231e2d"), (24, "43313a"), (12, "754336")]:
            curve(pts, c, w)
        curve([(20, 0), (68, 5, 115, 54, x - rx + 4, y - 5)], "f8cb7d", 2.25)
        curve([(28, 11), (75, 17, 107, 63, x - rx + 2, y + 9)], "b76641", 2, 0.88)


def ring_eye(j, a, front=False):
    # Both passes use exactly the same ellipse, with no cut or capped ends.
    rx, ry = (69, 51) if j < 0 else (94, 49)
    x, y = ringpos(j, a)

    def hoop():
        oval(0, 0, rx, ry, "241e2c", 1, 23)
        oval(
            0,
            0,
            rx,
            ry,
            vert(-ry - 11, ry + 10, "956044", "553340", "342231", "683b36"),
            1,
            17,
        )
        oval(0, 0, rx + 5, ry + 5, "cc824a", 1, 2.3)
        oval(0, 0, rx - 6, ry - 6, "e4a865", 1, 1.8)
        for A, B in [(-2.94, -2.01), (0.87, 1.63)]:
            curve(
                [
                    ((rx + 5) * cos(u), (ry + 5) * sin(u))
                    for u in [lerp(A, B, k / 28) for k in range(29)]
                ],
                "ffebaf",
                2.4,
            )

    with move(x, y, rot=j * a):
        if not front:
            hoop()
        elif front == "lip":
            with clip(
                path(
                    [
                        (-116, -68),
                        (-85, -61),
                        (-65, -15),
                        (-42, 8),
                        (-16, 30),
                        (-16, 77),
                        (-116, 77),
                    ]
                )
            ):
                hoop()
        else:
            with clip(
                path(
                    [
                        (-116, -65),
                        (-86, -65),
                        (-66, -5),
                        (116, -24),
                        (116, 78),
                        (-116, 78),
                    ]
                )
            ):
                hoop()


def thumbgrip(g):
    top, _ = anchors(g)
    f = g / 12.45
    ax, ay = top(0, 0)
    p = [
        top(-56, -8),
        (*top(-55, -27), *top(-36, -37), *top(-10, -37)),
        (*top(17, -37), *top(25, -31), *top(51, -32)),
        (*top(77, -33), 369, -91 - 40 * f, 418, -78 - 19 * f),
        (471, -68 - 11 * f, 513, -33, 584, -48),
        (591, 118),
        (531, 132, 474, 166 + 22 * f, 410, 144 + 17 * f),
        (388, 106 + 22 * f, 391, 65, 366, 23 + 12 * f),
        (350, -4 - 7 * f, *top(79, 30), *top(53, 27)),
        (*top(22, 24), *top(2, 34), *top(-27, 24)),
        (*top(-47, 19), *top(-57, 7), *top(-56, -8)),
    ]
    shape = path(p)
    draw(shape, palm_tone(g))
    with clip(shape):
        glow(ax + 7, ay - 15, 93, "fff6d8", 0.74, 0.68)
        glow(429, 27 - 12 * f, 116, "ffc992", 0.71, 0.94)
        curve(
            [top(47, 24), (*top(82, 24), 349, -3 - 9 * f, 379, 27 + 9 * f)],
            "c56947",
            12,
            0.20,
        )
    curve(
        [
            top(-52, 5),
            (*top(-37, 36), *top(1, 25), *top(41, 26)),
            (*top(79, 28), 355, -8 - 7 * f, 379, 27 + 9 * f),
        ],
        "aa563e",
        2.2,
        0.8,
    )
    curve(
        [top(-44, -25), (*top(-22, -42), *top(5, -34), *top(18, -32))],
        "fff7d5",
        2.4,
        0.81,
    )
    with move(ax, ay, rot=-g):
        nail(-22, -9, 1.03, -4)
        for x in (24, 31):
            curve(
                [(x, -20), (x - 6, -13, x - 6, -2, x + 1, 4 if x == 24 else -2)],
                "c67554",
                2 if x == 24 else 1.45,
                0.65,
            )

    curve([(421, -13), (453, 4, 472, 27, 489, 44)], "ba684c", 1.85, 0.34)
    curve([(485, 91), (506, 81, 521, 86)], "cb7854", 2, 0.41)


def resting_index(g):
    _, h = anchors(g)
    f = g / 12.45
    # The pad balances on the lower shank, outside the eye, as the hand closes.
    first = h(-151, -28)
    p = [
        first,
        (*h(-155, -46), *h(-143, -58), *h(-124, -60)),
        (*h(-84, -67), *h(-39, -78), *h(-13, -75)),
        (*h(17, -74), 339, -6 + 19 * f, 381, -3 + 10 * f),
        (423, -1, 462, 29, 478, 66),
        (438, 70 + 25 * f, 364, 57 + 20 * f, *h(4, -18)),
        (*h(-22, -23), *h(-53, -18), *h(-89, -12)),
        (*h(-118, -7), *h(-144, -4), *first),
    ]
    p = path(p)
    draw(p, palm_tone(g))
    with clip(p):
        glow(*h(-108, -52), 119, "fff7d2", 0.91, 0.44)
        curve(
            [h(-153, -22), (*h(-122, 11), *h(-45, -8), *h(-20, -42))],
            "be6846",
            14,
            0.36,
        )
    with clip(p):
        glow(406, 34 + 30 * f, 111, "f6b07d", 0.84, 0.81)
    with move(*h(0, 0), rot=g - 3):
        nail(-126, -42, 0.91, -10)
        curve([(-149, -30), (-145, -11, -130, -12, -91, -17)], "b06149", 2.2, 0.72)
        for x in [-93, -87]:
            curve(
                [(x, -56), (x - 4, -51, x - 5, -43, x - 2, -38)], "c57b58", 1.75, 0.76
            )
        curve([(-65, -54), (-30, -64, 1, -60)], "fff2cd", 2.15, 0.68)


def folded_fingers(g):
    f = g / 12.45
    _, h = anchors(g)
    # Fingers form one connected mass. Only the pads inside the eye travel
    # the full arc. The knuckles flex into a much shorter arc at the palm.
    xx, yy = h(0, 0)
    pink = [
        h(52, 53),
        (*h(58, 31), 370, 102 + 29 * f, 395, 102 + 27 * f),
        (427, 100 + 23 * f, 462, 121 + 21 * f, 483, 130 + 17 * f),
        (466, 160 + 17 * f, 442, 176 + 21 * f, 405, 177 + 23 * f),
        (371, 177 + 25 * f, *h(113, 87), *h(78, 76)),
        (*h(57, 70), *h(46, 63), *h(52, 53)),
    ]
    poly(pink, palm_tone(g))
    with clip(path(pink)):
        glow(371, 140 + 32 * f, 80, "ffe6b7", 0.7, 0.6)
    curve(
        [h(66, 71), (*h(83, 84), 382, 182 + 23 * f, 411, 177 + 23 * f)],
        "a4503d",
        2.1,
        0.66,
    )
    # Ring finger bends inward under the middle finger.
    ring = [
        h(-1, 8),
        (*h(-3, -7), *h(15, -19), *h(41, -18)),
        (*h(61, -17), 339, 61 + 46 * f, 370, 55 + 42 * f),
        (397, 51 + 36 * f, 453, 66 + 26 * f, 482, 81 + 16 * f),
        (510, 100 + 10 * f, 509, 116 + 16 * f, 485, 132 + 15 * f),
        (455, 149 + 14 * f, 407, 152 + 21 * f, 374, 142 + 27 * f),
        (338, 135 + 28 * f, *h(48, 57), *h(24, 46)),
        (*h(8, 40), *h(-5, 30), *h(-1, 8)),
    ]
    draw(path(ring), palm_tone(g))
    with clip(path(ring)):
        glow(357, 112 + 37 * f, 114, "ffe3b3", 0.81, 0.49)
        curve(
            [h(20, 38), (355, 117 + 35 * f, 402, 150 + 22 * f, 444, 135 + 18 * f)],
            "d67e5a",
            12,
            0.28,
        )
    with (
        move(xx + 2, yy + 6, rot=g),
        clip(path([(-73, 18), (85, -7), (90, 70), (-73, 70)])),
    ):
        oval(0, 0, 94, 49, "9e432e", 0.26, 23, 4)
    ring_eye(1, g, True)
    curve(
        [h(83, 51), (365, 139 + 32 * f, 404, 167 + 19 * f, 451, 143 + 19 * f)],
        "b35b47",
        2.3,
        0.77,
    )
    curve(
        [
            (392, 133 + 29 * f),
            (385, 128 + 29 * f, 383, 119 + 29 * f, 384, 115 + 29 * f),
        ],
        "bd674e",
        2,
        0.58,
    )
    # The middle fingertip disappears under the lip of the lower loop.
    mid = [
        h(-80, 8),
        (*h(-84, -11), *h(-64, -25), *h(-43, -26)),
        (*h(-20, -27), *h(-13, -22), *h(9, -26)),
        (*h(48, -33), 320, 13 + 44 * f, 352, 10 + 38 * f),
        (386, 3 + 23 * f, 422, 22 + 17 * f, 458, 36 + 8 * f),
        (485, 46 + 8 * f, 478, 74 + 12 * f, 457, 90 + 13 * f),
        (433, 107 + 14 * f, 392, 99 + 25 * f, 354, 95 + 30 * f),
        (332, 93 + 40 * f, *h(69, 18), *h(40, 23)),
        (*h(14, 28), *h(-46, 44), *h(-67, 29)),
        (*h(-75, 24), *h(-80, 16), *h(-80, 8)),
    ]
    shape = path(mid)
    with clip(path(ring)):
        with move(-7, 6):
            draw(shape, lin(332, 102, 452, 104, "8d3925", ("8d3925", 0)), 0.39, blur=5)
    draw(shape, palm_tone(g))
    with clip(shape):
        glow(xx - 39, yy - 6, 97, "ffdfab", 0.94, 0.67)
        glow(348, 42 + 37 * f, 88, "ffefc6", 0.75, 0.71)
        curve(
            [
                h(-68, 20),
                (*h(-38, 38), *h(32, 17), *h(56, 17)),
                (354, 84 + 29 * f, 392, 104 + 21 * f, 430, 98 + 18 * f),
            ],
            "cd704c",
            11,
            0.27,
        )
        curve([h(-71, -11), (*h(-54, -30), *h(-23, -20), *h(-5, -25))], "ffefce", 2.9)
    curve(
        [
            h(-72, 23),
            (*h(-45, 46), *h(18, 24), *h(49, 21)),
            (360, 81 + 31 * f, 410, 117 + 17 * f, 450, 92 + 13 * f),
        ],
        "ab5341",
        2.22,
        0.74,
    )
    with move(xx, yy, rot=g):
        nail(-51, 4, 0.9, -8)
        for x in [-12, -6]:
            curve([(x, -14), (x - 4, -9, x - 5, 2, x, 7)], "bc6c4d", 1.8, 0.74)
        curve([(16, -14), (35, -20, 52, -24, 66, -25)], "ffefbd", 2, 0.62)
    curve(
        [(339, 45 + 37 * f), (335, 39 + 37 * f, 338, 30 + 37 * f, 344, 22 + 37 * f)],
        "d28760",
        1.95,
        0.73,
    )
    curve(
        [(347, 42 + 37 * f), (345, 37 + 37 * f, 347, 30 + 37 * f, 349, 27 + 37 * f)],
        "df8b68",
        1.76,
        0.52,
    )


def grip(t, g):
    shank(-1, g)
    shank(1, g)
    ring_eye(-1, g)
    thumbgrip(g)
    resting_index(g)
    ring_eye(1, g)
    folded_fingers(g)
    ring_eye(1, g, "lip")
    with move(545, 43, rot=-6 + 1.3 * cos(t * 2.4)):
        rect(
            -6,
            -110,
            96,
            225,
            lin(-9, -110, 46, 117, "ffe090", "ffb53b", "c66a29"),
            1,
            14,
        )
        for x in (4, 15, 78):
            line(x, -106, x, 109, "a65229", 3.1)
            line(x + 3.5, -105, x + 3.5, 106, "ffde83", 2.5)
        bloom(47, -36, 13, "ffefb3", "c45b27", 16)
        dot(47, 46, 7, "c26126")
        dot(45, 43, 4.6, "ffe9a4")
    for radius, col in [(26, "322332"), (23, "ad5b2b"), (19, radial())]:
        dot(0, 0, radius, col)
    with move(rot=g):
        line(-11, -8, 11, 8, "773321", 4.7)
        line(-10, -10, 12, 6, "ffe4a5", 1.85)


def radial():
    return rad(-7, -7, 24, "fffbd3", "edb44c", "bb632d")


def card(t, bird):
    # Red folded paper. Five little hinges along the uncut left margin.
    p = [(-302, 248), (-330, 42), (-301, -279), (-112, -300), (191, -272), (265, -221)]
    for i in (0, 2, 1):
        order = (0, 1) if i == 0 else (1, 0)
        a, b = [(rim[i], end[i])[j] for j in order]
        p += [a, tips[i], b]
    p += [(254, 234), (173, 288), (-240, 271)]
    with move(7, 13):
        poly(p, "772333")
    with move(3, 6):
        poly(p, "ff6b36")
    red = lin(-231, -275, 196, 238, "fa3b26", "e41e20", "ca1424", "a30f24")
    poly(p, red)
    with clip(path(p)):
        for s in (-1, 1):
            with move(0, 0, 1, s):
                curve([(-257, -49), (-202, -248, 158, -275, 224, -149)], "ffdc98", 8)
                curve([(-256, -57), (-219, -263, 151, -295, 228, -159)], "fff2b6", 3)
                for j in range(10):
                    a = -1.12 + j * 0.214
                    with move(278 * sin(a), -245 * cos(a), rot=42 + 42 * a):
                        oval(0, 0, 8, 23, "ffe4aa")
                        poly([(-10, -29), (-4, -42), (7, -32), (2, -25)], "ffe4aa")
                for j in range(4):
                    with move(-232 + 48 * j, -152 - 15 * j, rot=37):
                        for a in range(5):
                            with move(rot=72 * a):
                                oval(0, 10, 3, 7, "ffe6ae")
                        dot(0, 0, 2.6, "ffce7e")
        # Through-cut pockets, leaving a connected red swallow and fork.
        oval(-7, 0, 213, 169, rad(-68, -48, 219, "fff5cd", "ffe6a6", "f3ba77"))
        with move(-34, -9, -1.37, 1.33, rot=9):
            bird(0, 0, 1.47, "c51925", True)
        poly(
            [
                (57, -10),
                (108, -18, 199, -84, 342, -71),
                (334, 76),
                (240, 64, 126, 26, 57, 13),
            ],
            red,
        )
        curve([(-178, 34), (-92, 108, 68, 36, 119, 172)], "d11925", 6)
        for j in range(10):
            with move(-118 + j * 22, 65 + j * j * 0.879, 0.89, rot=35 + 4 * j):
                oval(0, 0, 6, 15, "bd1428")
        line(-237, -288, -210, 292, "ffae6c", 2.5, 0.57)
        line(-233, -288, -206, 292, "981427", 2.2, 0.47)
        line(-290, -101, -282, 104, "ad1822", 3, 0.75)
        for j in range(9):
            oval(-268, 109 - j * 25, 7, 9, "ffe4b8")
    # The uncut waste remains in place until the blade tips meet.
    for i, r in enumerate(snaptimes):
        a, b, c = tips[i], end[i], rim[i]
        if t < r:
            poly([a, b, c], red)
            seg(a, c, "7c2339", 3)
            seg(a, b, "ff9981", 1.6, 0.42)
    for i, r in enumerate(snaptimes):
        u = t - r
        if not (0 <= u <= 1.3):
            continue
        A = [tips[i], rim[i], end[i]]
        x = sum(a for a, _ in A) / 3
        y = sum(b for _, b in A) / 3
        v = sin(u * 6.42)
        with move(
            x + 91 * u + 26 * v,
            y - 24 * u + 534 * u * u,
            1,
            cos(5.2 * u),
            rot=(1 - 2 * (i % 2)) * (59 * u + 134 * u * u),
        ):
            b = [(q - x, p - y) for q, p in A]
            poly(b, lin(-49, -22, 54, 37, "fe6e42", "bd1727", "931129"))
            curve(b, "ffac6a", 1.7, 0.85)


def leftgrip(t, front):
    if not front:
        with move(-294, -45):
            poly(
                [
                    (-232, 96),
                    (-155, 23, -133, -5, -68, -32),
                    (47, -60, 92, 50, 31, 103),
                    (-23, 160, -159, 183, -259, 208),
                ],
                lin(-151, 36, 9, 116, "bd6846", "ed9d68", "c57048"),
            )
            for i in range(4):
                with move(-32, 7 - i * 45, 0.94, rot=-23 + 6 * i):
                    rect(
                        -12,
                        -24,
                        162 - i * 8,
                        47,
                        vert(-24, 21, "ffda9d", "dd875a"),
                        1,
                        22,
                    )
        return
    with move(-304, -19, rot=-3 + 3 * sin(t * 3.2)):
        p = [
            (-251, 180),
            (-177, 83, -117, 3, -61, -41),
            (-34, -62, -25, -79, -3, -94),
            (14, -106, 62, -148, 81, -122),
            (111, -89, 57, -58, 43, -34),
            (29, -13, 17, -2, 12, 19),
            (-3, 59, -21, 90, -64, 121),
            (-144, 197),
        ]
        with move(6, 9):
            poly(p, "7d3427", 0.29)
        poly(p, lin(-121, 126, 24, -85, "c77a54", "e59a67", "ffd29a", "ffdeb6"))
        curve([(-18, 25), (6, 3, 1, -26, 29, -44)], "bc6844", 3, 0.56)
        curve([(-13, -53), (3, -51, 8, -38, 11, -25)], "ca774e", 2.4)
        curve([(-7, -61), (6, -56, 9, -47, 14, -39)], "de9764", 2)
        nail(56, -100, 1.41, -42)
        with move(-118, 87, rot=47):
            rect(
                -105, -28, 208, 325, vert(-21, 231, "f7b83a", "db8225", "c66029"), 1, 23
            )
            rect(
                -107,
                -48,
                212,
                88,
                lin(-95, 0, 91, 0, "fff09b", "ec992b", "d57128"),
                1,
                14,
            )
            for j in (-35, -29, 29):
                line(-101, j, 101, j, "ad5025", 3)
            line(-101, -22, 101, -22, "ffeeae", 4)
            bloom(5, 7, 13, "ffeea2")


def snip_scene(t, bird, wood):
    wood(t)
    rect(17, 15, 1566, 870, rad(579, 405, 910, "fff4c4", "ffc570", "b36546"), 1, 22)
    for i in range(7):
        poly(
            [
                (i * 201, 14),
                (96 + 201 * i, 14),
                (-223 + 201 * i, 884),
                (-329 + 201 * i, 884),
            ],
            "80333c",
            0.059,
        )
    for j in range(2):
        curve([(0, 739 + 13 * j), (73, 728, 105, 785, 580, 804)], "c56632", 2, 0.35)
    x, y, aa = frame(t)
    px, py, pitch = blade_tip(t)
    g = turn(t)
    with move(x, y, rot=aa):
        oval(21, 259, 386, 77, "844031", 0.22, 0, 19)
        leftgrip(t, False)
    with move(px, py, rot=pitch):
        oval(300, 111, 382, 102, "932c1a", 0.21, 0, 20)
        handrest(t, g)
        blade(False, g)
    with move(x, y, rot=aa):
        card(t, bird)
        leftgrip(t, True)
    with move(px, py, rot=pitch):
        curve([(-247, -0.85 * g * 4), (0, 9)], "661323", 9, 0.17)
        blade(True, g)
        grip(t, g)
        hi = sin(pi * (t % 1)) ** 6
        glow(-83, -15 - 1.39 * g, 40, "fff9d7", 0.29 * hi, 0.5)
