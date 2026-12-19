"""Carved & gilded relief for the Qinhuai screen wall.
One painted assembly per bank, reused both above the waterline and by the reflection pass.
"""

from light import *
from bisect import bisect_left

dark = "691828"
amber = "b34318"
ivory = "fff3a6"
gold = "ffc341"


def chased(p, fill, edge=dark, weight=1.45):
    draw(path(p), edge, 1, weight * 2)
    poly(p, fill)


def thread(p, w=2.6, c="ffe483", edge="992d18"):
    curve(p, edge, w + 2.1)
    curve(p, c, w)


def curlcloud(x, y, s, d=1):
    with move(x, y, s * d, s):
        p = [
            (-57, 6),
            (-41, 5, -43, -4, -26, -4),
            (-23, -14, -11, -15, -6, -10),
            (2, -27, 27, -22, 25, -6),
            (42, -11, 42, 9, 63, 1),
            (42, 19, 28, 6, 15, 12),
            (5, 16, -3, 11, -12, 10),
            (-24, 10, -36, 20, -57, 6),
        ]
        poly(p, vert(-19, 12, "df6625", "a4221c", "751629"), 0.73)
        draw(path(p), "feae39", 0.84, 1.7)
        curve(
            [(-48, 7), (-29, 11, -24, -10, -10, 0), (-7, 7, -17, 9, -16, 3)],
            "f99031",
            1.9,
        )
        curve(
            [
                (-5, 5),
                (-5, -14, 18, -17, 18, -5),
                (18, 7, 2, 6, 6, -2),
                (8, -6, 13, -5, 12, -2),
            ],
            "ffd459",
            2,
        )
        curve([(23, 2), (28, -6, 40, 9, 50, 6)], "e57a1c", 2)
        curve([(-33, 20), (-20, 13, -6, 15, -4, 23)], "ef902f", 1.35)
        for u, v in [(-38, -5), (30, 14)]:
            dot(u, v, 1.7, "ffb041")


def mane(p, q, feather=False):
    base = vert(-66, 54, "fff497", "ffb628", "f26e1e", "c94519")
    chased(p, base, "9c2c16", 1.13)
    curve(p[:2], "ffde61", 1.86)
    curve(q, "fff8b3" if feather else "d95c18", 1.45)


def tail():
    with move(286, 387, rot=-13):
        for a, sz in [(54, 0.94), (18, 1.15), (-32, 1.14), (-74, 0.81)]:
            with move(0, 0, sz, sz, rot=a):
                p = [
                    (14, -4),
                    (-9, -4, -29, -6, -34, -30),
                    (-37, -12, -25, 3, -3, 5),
                    (8, 3),
                ]
                chased(p, vert(-27, 6, "ffec65", "ff9b18", "e65815"), "9d2b13", 1.0)
                curve([(4, 0), (-19, -2, -28, -10, -33, -24)], "fff1a0", 1.77)


def build_spine():
    # Hand-shaped cubic profile, resampled by arc length. No crease where a curve turns back.
    cubics = [
        (290, 391),
        (310, 421, 342, 425, 365, 383),
        (395, 324, 422, 347, 451, 389),
        (479, 433, 502, 408, 516, 367),
        (535, 316, 564, 330, 579, 380),
        (591, 424, 617, 435, 642, 390),
        (652, 370, 657, 365, 670, 364),
    ]
    pts = [cubics[0]]
    for x, y, X, Y, a, b in cubics[1:]:
        x0, y0 = pts[-1]
        for j in range(1, 49):
            t = j / 48.0
            v = 1 - t
            pts.append(
                (
                    x0 * v**3 + 3 * x * t * v * v + 3 * X * t * t * v + a * t**3,
                    y0 * v**3 + 3 * y * t * v * v + 3 * Y * t * t * v + b * t**3,
                )
            )
    dist = [0]
    for (x0, y0), (x, y) in zip(pts, pts[1:]):
        dist.append(dist[-1] + hypot(x - x0, y - y0))
    L = dist[-1]

    def sample(s):
        idx = min(len(dist) - 1, max(1, bisect_left(dist, s)))
        z = clamp((s - dist[idx - 1]) / (dist[idx] - dist[idx - 1]))
        return [lerp(pts[idx - 1][i], pts[idx][i], z) for i in [0, 1]]

    def frame(s):
        x, y = sample(s)
        a, b = sample(max(0, s - 2.5))
        u, v = sample(min(L, s + 2.5))
        r = 4.9 + 9.4 * e(s, 0, 157) + 6.7 * e(s, 143, L) + 0.9 * sin(s * 0.036)
        return x, y, r, atan2(v - b, u - a)

    def shell(s, d):
        x, y, r, a = frame(s)
        return (x - d * r * sin(a), y + d * r * cos(a))

    return L, frame, shell


def claws(x, y, size, angle=0, flip=1, reverse=1):
    # Elbow, cuffs, back of the paw, four splayed and hooked talons.
    with move(x, y, size * flip, size * reverse, rot=angle):
        p = [
            (-3, -4),
            (18, -1, 23, 12, 26, 28),
            (33, 34, 43, 31, 53, 33),
            (59, 38, 59, 44, 52, 48),
            (39, 46, 27, 49, 17, 44),
            (7, 39, 17, 25, 3, 20),
            (-16, 11, -11, 2, -3, -4),
        ]
        chased(p, vert(-4, 45, "ffed7b", "d8760d", "ffb927", "e48819"))
        curve([(-3, 2), (19, 8, 21, 24, 21, 32), (25, 41, 45, 34, 55, 39)], ivory, 3.3)
        for j in range(3):
            curve(
                [
                    (6 + 4 * j, 10 + 4 * j),
                    (14 + 3 * j, 13 + 3 * j, 12 + 4 * j, 18 + 5 * j),
                ],
                "c75612",
                1.83,
            )
        for j in range(3):
            a = -1 + j * 4
            curve(
                [
                    (6 + a, 5 + j * 6),
                    (0 + a, 11 + j * 6, 1 + a, 12 + j * 6, -3 + a, 16 + j * 6),
                ],
                "b04212",
                1.18,
            )
            curve(
                [
                    (3 + a, 3 + j * 6),
                    (-1 + a, 6 + j * 6, -3 + a, 7 + j * 6, -6 + a, 13 + j * 6),
                ],
                "ffff9d",
                1.29,
            )
        for y0 in (28, 31, 35):
            curve([(23, y0), (6, y0 - 8, 10, y0 + 13, -16, y0 + 4)], "ffbd24", 2.7)
        with move(51, 38, rot=-9):
            oval(0, 1, 13, 9, "efa619")
            for i, (a, r) in enumerate([(-105, 17), (-44, 23), (-2, 27), (43, 22)]):
                with move(0, (i - 1.5) * 3.8, rot=a):
                    finger = [
                        (-2, -3),
                        (11, -9, r - 6, -8, r - 3, -5),
                        (r + 2, -3, r + 3, 5, r + 2, 7),
                        (r, 2, r - 2, 0, r - 6, 0),
                        (7, 0, 1, 8, -2, 3),
                    ]
                    chased(finger, vert(-7, 4, "ffe87d", "ed9616"), "882122", 1.15)
                    poly(
                        [
                            (r - 6, -6),
                            (r + 2, -6, r + 6, 1, r + 2, 9),
                            (r + 1, 3, r - 3, 0, r - 5, -1),
                        ],
                        "fff4ac",
                    )
                    curve([(1, -1), (9, -5, r - 7, -5)], "fff198", 1.7)


def body():
    L, frame, shell = build_spine()
    count = int(L / 2)
    run = [L * j / count for j in range(count + 1)]

    def strip(a, b):
        return [shell(s, a) for s in run] + [shell(s, b) for s in reversed(run)]

    out = strip(-1, 1)
    with move(1, 5):
        draw(path(out), "48112a", 0.84, 6, 3.8)
    draw(path(out), "ffad23", 0.52, 10, 7)
    # Irregular flame tips, retreating towards the tail.
    d = 13.0
    i = 0
    while d < L - 26:
        x, y = shell(d, -0.75)
        _, _, r, a = frame(d)
        k = (r / 15) * (0.83 + 0.18 * cos(i * 2.7))
        with move(x, y, k, rot=degrees(a)):
            p = [
                (10, 6),
                (11, -7, -5, -12, -13, -19),
                (-14, -9, -8, -9, -12, -6),
                (-16, -4, -16, -5, -21, -6),
                (-19, 1, -7, 3, -4, 8),
            ]
            chased(p, vert(-17, 5, "ffe878", "ffae24", "ed501c"), "ae321c", 0.92)
            curve([(5, 2), (4, -5, -7, -7, -11, -15)], ivory, 1.48)
        d += max(8, 13 * k)
        i += 1
    draw(path(out), dark, 1, 5)
    poly(out, vert(332, 428, "ef9917", "b84511", "d5640f", "a33513"))
    with clip(path(out)):
        # Rows of overlapping lenticular cells. Scale orientation and spacing follow the curve.
        for row in range(4):
            z = -0.82 + row * 0.355
            s = (row % 2) * 5.5
            while s < L - 1:
                x, y, r, a = frame(s)
                pitch = max(5.3, r * 0.71)
                s1 = min(L, s + pitch)
                sc = [
                    shell(s, z),
                    shell(s + 0.22 * pitch, z - 0.27)
                    + shell(s1, z - 0.23)
                    + shell(s1, z),
                    shell(s1, z + 0.24)
                    + shell(s + 0.21 * pitch, z + 0.35)
                    + shell(s, z),
                ]
                poly(sc, ["ffeb77", "ffbb23", "ff9c19", "f8b01c"][row])
                curve(sc, "bd4a14", 1.17, 0.98)
                curve(
                    [
                        shell(s + 0.15 * pitch, z - 0.06),
                        shell(s + 0.31 * pitch, z - 0.17)
                        + shell(s + 0.8 * pitch, z - 0.14),
                    ],
                    "fff69d",
                    1.48,
                )
                if (int(s / 9) + row) % 4 == 0:
                    dot(*shell(s + 0.49 * pitch, z), 1.1, "ffffd9")
                s = s1
        poly(strip(0.41, 1), vert(336, 445, "ffb428", "ffed7c", "ffba30", "ef7f13"))
        for j in range(5, int(L), 7):
            curve(
                [shell(j, 0.4), shell(j - 1, 0.59) + shell(j - 3, 0.95)], "aa4514", 1.31
            )
            curve(
                [shell(j + 1, 0.44), shell(j, 0.63) + shell(j - 2, 0.94)],
                "fff8ac",
                1.19,
            )
    for n, c, w in [
        (-0.93, "ffffa4", 2.5),
        (-0.82, "fff498", 1.21),
        (0.4, "a22a0f", 2.08),
        (0.47, "fff69b", 1.45),
        (0.96, "ffe66b", 2.73),
    ]:
        curve([shell(s, n) for s in run], c, w)
    for j in range(21, int(L), 42):
        x, y = shell(j, -0.51)
        glow(x, y, 14, "ffec3b", 0.31)


def horn(x, y, s, rot):
    with move(x, y, s, rot=rot):
        p = [
            (5, 2),
            (-3, -7, -23, -10, -34, -19),
            (-41, -24, -37, -36, -45, -41),
            (-46, -36, -43, -29, -46, -25),
            (-53, -26, -59, -30, -64, -38),
            (-64, -21, -46, -21, -40, -14),
            (-43, -11, -57, -9, -62, -16),
            (-60, -3, -45, -6, -31, -8),
            (-20, -4, -10, 3, -7, 10),
        ]
        chased(p, vert(-33, 7, "fff294", "f99525", "e96717"))
        curve([(-4, 2), (-12, -7, -48, -15, -60, -31)], "fff5a1", 1.9)
        curve([(-40, -20), (-42, -23, -41, -35, -44, -39)], "fff3ba", 1.3)


def head():
    # Backlit relief in side view, snout toward the central pearl.
    with move(674, 369, 0.953, rot=1):
        horn(6, -22, 0.91, 23)
        for i, (a, s) in enumerate(
            [
                (-39, 0.89),
                (-21, 1.15),
                (-7, 1.14),
                (15, 1.08),
                (27, 1.1),
                (43, 0.83),
                (59, 0.71),
            ]
        ):
            with move(-3, 0, s, s, rot=a):
                p = [
                    (-4, 5),
                    (-24, 3, -29, -17, -46, -13),
                    (-60, -11, -71, -19, -81, -26),
                    (-73, -11, -63, -5, -47, -3),
                    (-56, -2, -61, 0, -67, 2),
                    (-40, 14, -36, 5, -27, 12),
                    (-19, 19, -3, 13, -4, 5),
                ]
                mane(p, [(-71, -17), (-49, 1, -45, -18, -17, 3)], i % 2 == 0)
        horn(-11, -25, 1.03, -3)
        # Ear and cheek feathers
        ear = [(-7, -19), (-26, -39, -43, -25, -58, -34), (-44, -14, -32, -9, -17, -6)]
        chased(ear, "ffc538")
        curve([(-12, -14), (-31, -32, -38, -22, -52, -30)], "a5391c", 3)
        curve([(-18, -12), (-30, -22, -43, -24)], "ffeb91", 2)
        # Flowing chin beard, visible below an open jaw.
        for i, a in enumerate([-13, 10, 33, 51, 68]):
            with move(24 + i * 4, 27, 0.97 - 0.068 * i, rot=a):
                p = [
                    (-11, -1),
                    (-19, 21, -5, 26, -28, 45),
                    (-11, 43, -6, 37, 0, 25),
                    (4, 33, -1, 43, -2, 45),
                    (16, 34, 7, 14, 9, 3),
                ]
                mane(p, [(-18, 39), (3, 24, -11, 25, 0, 0)])
        palate = [
            (-5, -23),
            (22, -21, 42, -5, 67, -5),
            (64, 10, 46, 22, 54, 27),
            (26, 39, -19, 26, -5, -23),
        ]
        chased(palate, vert(-9, 33, "390e25", "791623", "b62d1a"))
        # Raised red tongue, lower gilded jaw, curved incisors and canine.
        tongue = [
            (11, 9),
            (24, 7, 27, 23, 45, 15),
            (59, 8, 56, 4, 69, 8),
            (58, 10, 65, 15, 51, 17),
            (37, 26, 18, 20, 11, 9),
        ]
        chased(tongue, "f14b24", "7e1924", 0.8)
        curve([(19, 11), (28, 15, 39, 22, 51, 13)], "ff8361", 1.85)
        jaw = [
            (-14, 7),
            (5, 5, 23, 22, 39, 21),
            (55, 22, 59, 14, 64, 13),
            (71, 15, 69, 26, 62, 29),
            (55, 32, 51, 31, 46, 35),
            (32, 45, 19, 31, 5, 28),
            (-7, 25, -15, 17, -14, 7),
        ]
        chased(jaw, vert(11, 39, "ffff9a", "ffbe27", "e77715"))
        curve([(12, 22), (34, 32, 41, 31, 64, 21)], "fff687", 2.6)
        for xx, yy, r in [(55, 21, 9), (39, 21, 4), (44, 21, 5), (51, 20, 5)]:
            chased(
                [
                    (xx, yy),
                    (xx + 3, yy - 1, xx + 4, yy - r),
                    (xx + 7, yy - 3, xx + 5, yy + 1),
                ],
                "fffaaf",
                "bd571b",
                0.47,
            )
        # Broad golden forehead, lifted nose and curling upper lip.
        mask = [
            (-25, -8),
            (-34, -20, -18, -30, -1, -28),
            (13, -36, 20, -26, 25, -19),
            (40, -22, 38, -9, 48, -16),
            (52, -31, 67, -27, 71, -19),
            (86, -25, 89, -7, 80, -4),
            (77, 3, 67, 1, 61, 0),
            (42, 0, 32, -2, 25, 6),
            (19, 12, 23, 19, 12, 24),
            (3, 33, -12, 23, -17, 14),
            (-23, 17, -32, 3, -25, -8),
        ]
        chased(mask, lin(-8, -27, 7, 26, "fff189", "ffbf24", "ed7919", "ffc22d"))
        draw(path(mask), "ffe585", 0.95, 2.1)
        for i in range(3):
            with move(-2, 11, rot=16 * i - 17):
                p = [
                    (10, -8),
                    (-15, -2, -19, -8, -42, -9),
                    (-32, -2, -33, 10, -45, 13),
                    (-20, 17, -1, 15, 10, -8),
                ]
                chased(p, vert(-7, 12, "fb9614", "ffda4e", "da5610"), "a53711", 0.96)
                curve([(-36, 10), (-12, 9, -24, 2, 1, -1)], "ffed80", 1.85)
        # Serpentine cheek, open muzzle, nostril in relief.
        curve(
            [(10, 22), (24, 10, 10, -6, 48, -5), (65, -5, 79, 4, 81, -13)],
            "932611",
            3.2,
        )
        curve(
            [(13, 23), (27, 9, 13, -2, 51, -3), (66, -2, 77, 4, 81, -6)], "fff7a2", 2.64
        )
        curve([(31, -16), (48, -9, 53, -13, 55, -20)], "ffef8c", 3.2)
        with move(64, -15, rot=11):
            oval(0, 0, 9.5, 7.5, "ffe688")
            oval(0, 1, 6.3, 4.2, "a03613")
            oval(2, 2, 3.9, 2.9, "542326")
            curve([(-4, -1), (0, -7, 6, -2)], "ffab22", 1.7)
        for x, r in [(35, 5), (43, 6), (50, 5), (58, 14), (71, 6)]:
            chased(
                [
                    (x, -1),
                    (x + 1, r * 0.5, x + 3, r, x + 7, r + 1),
                    (x + 5, r * 0.32, x + 8, -1),
                ],
                "fffad5",
                "b44a16",
                0.69,
            )
        # Jade iris, luminous cornea, upright swept eyebrow.
        eye = [
            (-7, -18),
            (7, -14, 8, -19, 18, -11),
            (19, 4, 5, 5, -1, -3),
            (-6, -9, -2, -13, -7, -18),
        ]
        chased(eye, "ffffc0", "602227", 2.25)
        dot(11, -8, 7.25, "14625b")
        dot(11.7, -8, 5.48, "181c28")
        dot(13, -10, 2.43, "fffdfa")
        curve([(-6, -3), (4, 8, 18, 3, 19, -1)], "8b3a14", 1.95)
        brow = [
            (26, -9),
            (20, -14, 18, -27, 8, -28),
            (-7, -31, -9, -18, -34, -33),
            (-25, -17, -18, -17, -10, -16),
            (-14, -13, -20, -11, -26, -12),
            (-9, -3, 0, -19, 10, -16),
            (16, -16, 20, -9, 26, -9),
        ]
        chased(brow, vert(-29, -11, "fff88c", "ffc234", "fff797"), "a3330c", 1.4)
        curve([(-26, -26), (-5, -14, 5, -37, 20, -15)], "fffcbe", 2)
        # Two whiskers clear the outline at cinema and phone scale.
        thread(
            [
                (52, -12),
                (45, -34, 81, -38, 64, -51),
                (51, -61, 36, -40, 28, -46),
                (14, -53, 25, -65, 32, -59),
            ],
            1.95,
            "ffffa9",
        )
        thread(
            [(65, 1), (105, 6, 99, 30, 81, 37), (64, 44, 91, 60, 100, 46)],
            2.2,
            "ffeb75",
        )
        thread([(37, 31), (40, 65, -2, 43, -17, 66)], 2.3, "ffda63")
        for x, y in [(77, -16), (71, -14), (-15, 20), (-8, 22), (28, 29), (55, 26)]:
            dot(x, y, 1.34, "fff7b1")


def jewel():
    with move(800, 376):
        glow(0, 0, 90, "ffb21d", 0.49)
        # Spiralling tongues of fire wrap the pearl in two layers.
        for i in range(8):
            with move(rot=45 * i + 5):
                p = [
                    (-10, -22),
                    (-24, -40, 0, -49, -3, -62),
                    (10, -50, -4, -41, 5, -38),
                    (11, -37, 15, -48, 22, -46),
                    (10, -42, 30, -22, 6, -14),
                ]
                chased(p, vert(-62, -21, "ffe077", "ff7621", "f0391c"), "ac201c", 1.2)
                curve([(-6, -24), (-17, -41, 2, -46, -2, -57)], "fff197", 1.66)
        dot(0, 0, 32, "b4211d")
        ring(0, 0, 29, "ffca3d", 2.65)
        dot(0, 0, 25, rad(-6, -10, 34, "fffeb6", "ffca30", "ff6b15", "df2d1b"))
        ring(0, 0, 24.4, "fff798", 1.76)
        curve(
            [
                (-18, 4),
                (-19, -20, 5, -25, 14, -12),
                (23, 4, 0, 13, -1, 2),
                (0, -6, 9, -6, 9, -1),
            ],
            "fff293",
            2.67,
        )
        oval(-9, -10, 6, 4, "ffffd0")


def golden_pair():
    for sign in (1, -1):
        with move(0 if sign == 1 else 1600, 0, sign, 1):
            claws(354, 395, 0.77, -8, -1, 1)
            claws(505, 391, 0.79, 9, 1, 1)
            tail()
            body()
            claws(474, 397, 0.81, -2, -1, 1)
            claws(602, 408, 0.99, -11, 1, 1)
            head()
    jewel()


def decorated_wall():
    # Baked shadow and the fine, repeated ceramic fret at top and bottom.
    rect(
        227,
        294,
        1146,
        178,
        vert(294, 475, "581830", "a42124", "bf301e", "891726", "481831"),
    )
    for i in range(12):
        for j in range(29):
            x = 232 + j * 41 - (i % 2) * 19
            y = 299 + i * 14
            line(x, y, x + 40, y, "fd8054", 0.57, 0.13)
            line(x, y, x, y + 12, "410f27", 0.75, 0.16)
    for x in (254, 483, 661, 939, 1117, 1346):
        glow(x, 371, 140, "ff6727", 0.27, 0.79)
    for sign in [-1, 1]:
        with move(0 if sign == 1 else 1600, 0, sign, 1):
            for i, (x, y, u) in enumerate(
                [
                    (327, 332, 0.69),
                    (405, 408, 0.4),
                    (471, 337, 0.61),
                    (559, 427, 0.47),
                    (712, 442, 0.33),
                    (258, 439, 0.32),
                ]
            ):
                curlcloud(x, y, u, (-1) ** i)
    for x in range(234, 1360, 31):
        for i in range(2):
            with move(x, 462 - 2 * i):
                curve(
                    [
                        (0, 0),
                        (6, -8, 18, -8, 21, -5),
                        (25, -2, 20, 1, 14, -2),
                        (26, 2, 27, -5, 32, -4),
                    ],
                    "ef7925",
                    1.27,
                    0.75,
                )
        with move(x, 302, 0.96, 0.89):
            curve(
                [(0, 8), (0, 0), (23, 0), (23, 6), (9, 6), (9, 4), (17, 4)],
                "fbb947",
                1.5,
                0.88,
            )
    for y in [298, 312, 467]:
        line(220, y, 1380, y, "6e1423", 3)
        line(220, y, 1380, y - 1, "f49728", 1.15, 0.85)
    golden_pair()
