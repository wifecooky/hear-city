"""Green maple branches at the eaves of the Sumida wind-bell shot."""

from math import sin, cos, hypot
from light import move, lin, path, draw, curve, clip, dot, mix, poly

# The petiole joins all five main veins at (0, 0). Different lengths on the
# two sides and small teeth on the outer edges keep the tips irregular.
BLADE = [
    (0, 0),
    (-12, -5, -25, -2, -36, -9),
    (-33, -3, -30, 0),
    (-34, 0),
    (-31, 6, -24, 9, -19, 10),
    (-30, 10, -36, 14, -45, 13),
    (-41, 16),
    (-49, 20, -54, 20, -62, 21),
    (-52, 24, -49, 28, -43, 29),
    (-46, 31),
    (-37, 33, -30, 34, -21, 30),
    (-30, 39, -31, 45, -37, 49),
    (-32, 48),
    (-35, 54, -36, 60, -44, 69),
    (-35, 62, -26, 61, -23, 56),
    (-23, 60),
    (-14, 56, -10, 47, -8, 40),
    (-10, 52, -6, 60, -8, 65),
    (-5, 62),
    (-5, 69, 1, 76, 1, 89),
    (4, 78, 9, 73, 9, 66),
    (12, 69),
    (10, 60, 14, 53, 10, 39),
    (17, 50, 20, 55, 27, 58),
    (26, 54),
    (33, 61, 39, 58, 47, 65),
    (40, 57, 39, 51, 34, 46),
    (38, 47),
    (35, 39, 28, 35, 22, 29),
    (32, 33, 37, 31, 45, 30),
    (42, 28),
    (48, 28, 54, 22, 60, 22),
    (51, 20, 49, 17, 42, 16),
    (45, 14),
    (38, 14, 32, 10, 21, 12),
    (28, 9, 31, 7, 35, 2),
    (31, 3),
    (32, -1, 36, -4, 38, -8),
    (26, -4, 12, -6, 0, 0),
]
# Shadow, body and light transmitted through the leaf.
GREENS = [
    ("103e40", "246154", "72a26a"),
    ("125344", "388159", "99bc60"),
    ("286749", "6fa346", "cedb68"),
    ("54712d", "aec84c", "f6da65"),
]


def maple(scale, flat, angle, bend, tone, light):
    base, mid, tip = GREENS[tone]
    mid = mix(mid, "ffee85", 0.038 + 0.048 * light)

    def point(x, y):
        # A curl at the tip and a little roll. The vein junction stays pinned.
        return x + bend * (y / 89) ** 2, y + 0.15 * bend * (x / 57) ** 2

    def warp(pts):
        return [
            sum((point(p[j], p[j + 1]) for j in range(0, len(p), 2)), ()) for p in pts
        ]

    with move(0, 0, scale * flat, scale, rot=angle):
        p = path(warp(BLADE))
        draw(p, lin(-22, -8, 32, 69, base, mid, tip))
        with clip(p):
            for x, y in ((-60, 21), (-43, 68), (1, 87), (46, 64), (59, 22)):
                k = 1 if x >= 0 else -1
                # A folded, shaded face on one side of each rib.
                poly(
                    warp(
                        [
                            (0, 0),
                            (x * 0.51 - 2, y * 0.46, x, y),
                            (x * 0.59 - 10, y * 0.67 + 4 * k),
                            (0, 0),
                        ]
                    ),
                    "0a4a43",
                    0.15,
                )
                curve(
                    warp([(0, 0), (x * 0.51 - 2, y * 0.46, x * 0.90, y * 0.91)]),
                    "f6ef97",
                    1.13,
                    0.51,
                )
                if y > 40 and scale > 0.58:
                    for j in (0.31, 0.49, 0.64):
                        for side in (-1, 1):
                            a = x * j - 1
                            b = y * j
                            w = 11 * side * (1.34 - j)
                            curve(
                                warp(
                                    [
                                        (a, b),
                                        (
                                            a + w * 0.3 + x * 0.12,
                                            b + y * 0.1,
                                            a + w + x * 0.16,
                                            b + y * 0.16 - w * x / y,
                                        ),
                                    ]
                                ),
                                "fff6a9",
                                0.79,
                                0.34,
                            )
            for k in (-1, 1):
                curve([(0, 0), (k * 19, 2, k * 34, -5)], "fff9ba", 1.08, 0.4)
            # Light catches the edge facing the open sky.
            draw(
                p,
                lin(-54, 0, 56, 8, ("f5d16c", 0.08), ("ffe286", 0.35), ("fff3a2", 0.9)),
                0.78,
                2.24,
            )
        dot(0, 0, 1.69, "f3d770", 0.7)


def breeze(t):
    # The same gust driving the bell's paper strip, with a slower return.
    return (
        0.66 * sin(4.56 * t - 0.43)
        + 0.27 * sin(2.55 * t + 0.19)
        + 0.12 * sin(6.31 * t + 0.28)
    )


def canopy(t, side):
    clock = t - 20.75 - (0.14 if side == 1 else 0)

    def anchor(x, y):
        d = max(0, x + 35) / 330
        h = (y - 110) / 220
        gust = breeze(clock - 0.19 * d - 0.09 * h)
        return (
            x - side * (0.85 + 8.2 * d * h + 3.3 * h * h) * gust,
            y + (7.7 * d * d + 2.3 * h) * gust + 1.12 * d * sin(clock * 3.1 + h),
        )

    def wood(*nodes):
        # A node is shared by parent and child. Taper the wood between nodes.
        for (x, y, w), (a, b, r) in zip(nodes, nodes[1:]):
            X, Y = anchor(x, y)
            A, B = anchor(a, b)
            n = hypot(A - X, B - Y)
            dx, dy = (Y - B) / n, (A - X) / n
            cx, cy = (X + A) / 2 + (B - Y) * 0.05, (Y + B) / 2 - (A - X) * 0.061
            m = 0.25 * (w + r)
            poly(
                [
                    (X - dx * w / 2, Y - dy * w / 2),
                    (cx - m * dx, cy - m * dy, A - dx * r / 2, B - dy * r / 2),
                    (A + dx * r / 2, B + dy * r / 2),
                    (cx + m * dx, cy + m * dy, X + dx * w / 2, Y + dy * w / 2),
                ],
                lin(X, Y, A, B, "492637", "6d3d34", "755132" if r < 5 else "573135"),
            )
            dot(X, Y, w * 0.5, "502c31")
            dot(A, B, r * 0.5, "70432e")
            curve(
                [
                    (X - 0.29 * w * dx, Y - 0.29 * w * dy),
                    (
                        cx - 0.57 * m * dx,
                        cy - 0.57 * m * dy,
                        A - 0.26 * r * dx,
                        B - 0.26 * r * dy,
                    ),
                ],
                "ffb768",
                min(1.8, r * 0.42),
                0.61,
            )

    def leaf(x, y, dx, dy, turn, size, flat, tone):
        X, Y = anchor(x, y)
        phase = sin(0.108 * x + 0.22 * y + turn)
        u = clock - 0.13 - 0.0005 * x - 0.075 * phase
        wind = breeze(u)
        twitch = sin(7.4 * u + phase * 3.7)
        rot = side * wind * (6.4 + 1.4 * phase) + 1.45 * twitch
        with move(X, Y, rot=rot * 0.72):
            stem = [(0, 0), (dx * 0.54 + 3, dy * 0.37, dx, dy)]
            curve(stem, "6b512b", 2.36 * size + 0.32)
            curve(stem, "e5b449", 1.24 * size, 0.85)
            with move(dx, dy):
                roll = flat + 0.073 * twitch + 0.056 * sin(4.56 * u + phase)
                bend = 6 * phase + side * 5.1 * breeze(u - 0.16)
                maple(size, roll, turn + rot * 0.34, bend, tone, twitch)

    if side == 1:
        wood((-35, 94, 18), (37, 114, 12), (106, 123, 8), (177, 148, 4), (214, 151, 2))
        wood((37, 114, 8), (60, 163, 5), (71, 215, 3), (58, 244, 1.7))
        wood((60, 163, 4), (112, 187, 3), (146, 219, 1.7))
        wood((106, 123, 5), (143, 104, 2.6), (166, 86, 1.4))
        wood((177, 148, 2.8), (188, 180, 1.8))
        leaf(37, 114, -12, -5, 57, 1.15, 0.86, 0)
        leaf(60, 163, -32, 18, 19, 1.12, 0.79, 0)
        leaf(106, 123, 8, -11, -57, 0.87, 0.61, 1)
        leaf(166, 86, 16, -11, -81, 0.72, 0.70, 2)
        leaf(143, 104, 25, -7, -48, 0.75, 0.63, 1)
        leaf(214, 151, 17, -2, -63, 0.67, 0.67, 3)
        leaf(188, 180, 17, 11, -20, 0.76, 0.92, 2)
        leaf(177, 148, -10, 18, 17, 0.85, 0.67, 1)
        leaf(71, 215, 21, 12, -31, 0.82, 0.61, 2)
        leaf(58, 244, -14, 18, 24, 1.03, 0.78, 1)
        leaf(58, 244, 9, 26, -7, 0.73, 0.66, 3)
        leaf(146, 219, 16, 14, -18, 0.81, 0.81, 2)
        leaf(112, 187, -12, 21, 18, 0.86, 0.87, 1)
        leaf(37, 114, 21, 5, -23, 1.09, 0.89, 0)
    else:
        wood(
            (-35, 111, 19),
            (46, 134, 12),
            (119, 170, 8),
            (178, 180, 6),
            (239, 210, 3),
            (266, 238, 1.5),
        )
        wood((119, 170, 6), (151, 139, 4), (208, 116, 2.3), (229, 118, 1.2))
        wood((178, 180, 4), (185, 213, 2.3), (206, 251, 1.4))
        wood((46, 134, 9), (53, 194, 6), (98, 227, 4), (120, 270, 2.6), (113, 301, 1.2))
        wood((53, 194, 4), (24, 244, 3), (19, 293, 1.5))
        leaf(46, 134, -12, -13, 68, 1.28, 0.82, 0)
        leaf(208, 116, -25, -12, 70, 0.66, 0.72, 1)
        leaf(229, 118, 18, -7, -66, 0.71, 0.56, 2)
        leaf(151, 139, 24, -4, -41, 0.98, 0.63, 1)
        leaf(239, 210, 16, -15, -52, 0.69, 0.64, 2)
        leaf(266, 238, 14, 8, -30, 0.73, 0.68, 3)
        leaf(206, 251, 14, 16, -23, 0.69, 0.92, 2)
        leaf(185, 213, -13, 16, 16, 0.96, 0.76, 1)
        leaf(119, 170, 9, 14, -27, 0.86, 0.85, 0)
        leaf(53, 194, -21, -4, 43, 0.94, 0.59, 0)
        leaf(24, 244, 13, 22, -4, 1.03, 0.88, 1)
        leaf(19, 293, -18, 26, 11, 0.85, 0.69, 2)
        leaf(120, 270, 13, 7, -38, 0.62, 0.72, 2)
        leaf(113, 301, -1, 18, 9, 0.75, 0.92, 2)
        leaf(98, 227, -16, 19, 8, 0.93, 0.78, 1)
        leaf(46, 134, 30, 1, -47, 1.02, 0.79, 2)
        leaf(46, 134, 3, 11, 2, 1.13, 0.87, 0)


def eaves(t):
    canopy(t, 1)
    with move(1600, 0, -1, 1):
        canopy(t, -1)


def temple_tree(t, side):
    """A smaller, denser tree behind the Asakusa wall and clear of the pagoda."""
    time = 0.83 * t + 0.21 * side

    # The broad masses in the shade have the same taper as the sunlit sprays.
    def shade(x, y, r, turn, high):
        sway = 1.55 * breeze(time - 0.002 * y)
        with move(x, y, r, r, rot=turn + sway):
            p = [
                (-111, 35),
                (-91, 21, -97, -6, -78, -5),
                (-86, -13, -70, -23, -57, -23),
                (-65, -39, -35, -61, -22, -53),
                (-15, -69, 8, -61, 24, -60),
                (38, -78, 62, -64, 64, -53),
                (76, -63, 92, -53, 92, -35),
                (115, -27, 112, -7, 106, -1),
                (113, 11, 106, 24, 85, 30),
                (81, 51, 47, 57, 39, 52),
                (13, 74, -27, 64, -44, 55),
                (-57, 66, -94, 47, -111, 35),
            ]
            poly(p, lin(-12, 60, 31, -61, "103d40", "185a4d", high))
            for j in range(23):
                a = j * 2.4
                x0, y0 = 96 * sin(a), 55 * cos(a)
                with move(
                    x0, y0, 0.22 + 0.09 * cos(j * 8), rot=18 + 54 * sin(2 * a) + sway
                ):
                    poly(BLADE, mix("103f40", high, 0.46 - 0.35 * cos(a)), 0.89)

    for k, (x, y, r, rot, colour) in enumerate(
        (
            (23, 224, 1.07, -13, "80a74a"),
            (60, 304, 0.92, 12, "689e51"),
            (47, 387, 1.02, -22, "87a74f"),
            (20, 464, 0.97, -6, "4a824e"),
        )
    ):
        shade(x + side * 4, y + side * 6, r, rot, colour)
    # The trunk starts inside the wall silhouette. Smaller branches end at
    # the local pivots of their own moving clusters.
    foot = 90 - 11 * side
    poly(
        [
            (foot - 19, 580),
            (foot - 9, 517, 27, 494, 28, 407),
            (47, 450, 64, 486, foot - 6, 491),
            (foot + 8, 467, foot + 12, 431, 137, 420),
            (foot + 19, 457, foot + 9, 483, foot + 4, 504),
            (foot + 11, 521, foot + 12, 565, foot + 19, 580),
        ],
        lin(foot - 24, 498, foot + 19, 502, "392635", "633a32", "95583b"),
    )
    curve([(foot + 6, 560), (foot + 3, 488, 58, 506, 43, 445)], "ee9a57", 2.3, 0.57)
    curve([(foot - 11, 546), (foot - 14, 511, 63, 502, 36, 436)], "311f33", 3.5, 0.65)
    for j, (x, y, turn, k) in enumerate(
        (
            (10, 229, -35, 0.41),
            (22, 232, 2, 0.435),
            (5, 295, -9, 0.46),
            (35, 343, 5, 0.452),
            (9, 409, -19, 0.42),
            (32, 439, -3, 0.389),
        )
    ):
        s = 1 if j % 2 else -1
        curve([(50, 465), (18, 359, x - 21, y + 50, x, y)], "513032", 7 - j * 0.6)
        with move(x, y, k, rot=turn + 1.36 * side * breeze(time - 0.072 * j)):
            with move(35, -94 if s == 1 else -111):
                canopy(time + 0.09 * j + 0.25 * side, s)
    shade(-51, 341, 1.07, 8, "498e51")
