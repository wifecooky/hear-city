"""Original character drawings. Hair, clip and ears use the same head transform."""

from light import *

# Deep, fabric, sunlit edge, scarf, binding
FAB = [
    ("16404b", "277774", "65af9c", "f8d48b", "be974c"),
    ("802338", "bf3831", "fa6a39", "da2c27", "f3be62"),
    ("803540", "b62636", "fc6644", "d11e23", "ffcd68"),
]


def hair(a):
    return ("3d3140", "272132", "64505a") if a != 0 else ("49343b", "322431", "765052")


def smile(x, y, amount, side=1):
    with move(x, y, side, 1):
        if amount > 0.72:
            poly([(-14, 0), (0, 9, 15, -1), (11, 17, -11, 19, -14, 0)], "893340")
            curve([(-5, 9), (0, 6, 6, 9)], "f07b72", 4)
        else:
            curve([(-11, 0), (1, 7 + amount * 8, 12, -2)], "8c3336", 3)
        oval(0, 12, 7, 1.7, "ffb897", 0.62)


def eye(x, y, scale, look, blink, happy=False):
    with move(x, y, scale, scale):
        curve([(-12, -17), (-4, -23, 9, -21, 13, -19)], "603238", 3.1)
        if blink > 0.87 or happy:
            curve([(-10, 2), (-5, -7, 5, -7, 12, 2)], "481d29", 3.4)
            return
        with move(0, 0, 1, 1 - blink):
            oval(0, 0, 11, 11, "fff7d9")
            oval(look * 3.7, 0, 8.1, 11.6, "482331")
            oval(look * 3.7, -2, 6, 8.9, "291b2c")
            dot(look * 3.7 - 2.3, -4, 3.3, "fffbe4")
            dot(look * 3.7 + 2.3, 4.8, 1.95, "ffc15a")
            curve([(-10, -5), (-1, -15, 11, -8, 13, -4)], "421e2e", 3.1)


def backhair(t, yaw, lit):
    # Rounded lobes behind the ears, open at the nape. Keep the neck clear.
    for side in (-1, 1):
        with move(0, 0, side, 1):
            air = side * (
                1.82 * sin(2.71 * t - 0.36 * side) + 0.81 * sin(4.32 * t + 0.77 * side)
            )
            w = 81 + air - 2 * side * yaw
            tip = 65 + air
            shape = path(
                [
                    (46, -67),
                    (70, -57, 80, -39, 79, -7),
                    (79, 25, w + 9, 40, w - 3, 60),
                    (w - 8, 68, tip, 71, tip - 10, 71),
                    (tip - 4, 69, tip - 1, 65, tip, 62),
                    (53, 72, 44, 74, 29, 70),
                    (39, 67, 42, 60, 40, 48),
                    (43, 7, 38, -34, 46, -67),
                ]
            )
            draw(shape, lin(40, -30, w, 51, "282033", "382235", "533043"))
            with clip(shape):
                for j in range(5):
                    q = w - 3.7 * j
                    curve(
                        [
                            (72 - 2 * j, 1),
                            (q + 4, 36, q + 6, 56, tip - 6 * j, 69 + j * 0.77),
                        ],
                        "94605e",
                        1.12 if j % 2 else 2.4,
                        0.16,
                    )
                curve([(49, 53), (63, 52, 66, 39, 71, 17)], "22172b", 3, 0.37)
            curve(
                [(77, 10), (w + 2, 40, w + 10, 58, tip + 2, 66)], "532d40", 0.93, 0.76
            )
            curve(
                [(79, 17), (w + 7, 50, tip + 10, 62)], "ffad79", 1.11, 0.13 + 0.31 * lit
            )
            poly(
                [(57, 58), (58, 64, 50, 73, 44, 75), (55, 75, 64, 65, 68, 54)], "462637"
            )


def fringe(t, yaw, lit):
    # The part, cheek-side wisps and the two flowers share the skull rotation.
    part = -31 + 5 * yaw
    air = 1.02 * sin(2.2 * t + 0.35) + 0.57 * sin(t * 4.28)
    side = 62 + air * 0.63
    fringe = [
        (-68, 29),
        (-81, 5, -87, -39, -61, -67),
        (-39, -97, 19, -104, 50, -76),
        (75, -58, 87, -29, 70, 14),
        (67, 1, 62, -19, 48, -34),
        (34, -26, part + 23, -34, part, -56),
        (part - 5, -45, -60, -41, -64, -18),
        (-69, 0, -62, 18, -68, 29),
    ]
    poly(fringe, rad(-13, -70, 93, "533448", "342238", "281e31"))
    # A thin line of light, pulled to a point instead of a band around the head.
    poly(
        [(-77, -18), (-76, -67, -31, -105, 19, -94), (-26, -98, -72, -69, -77, -18)],
        "ffdaaa",
        0.36 + 0.34 * lit,
    )
    # Side part opens onto the forehead. The smaller strands follow the same sweep.
    poly(
        [
            (part - 5, -72),
            (part + 13, -43, 18, -31, 54, -44),
            (40, -26, part + 25, -23, part - 2, -55),
        ],
        vert(-75, -32, "40273f", "302035"),
    )
    poly(
        [
            (part - 3, -70),
            (part + 1, -54, -13 + air, -35, 10 + air, -33),
            (-5, -29, part + 6, -38, part - 4, -56),
        ],
        "342138",
    )
    poly(
        [
            (part, -63),
            (part - 3, -37, -64, -49, -68 + air, -8),
            (-75, -44, -45, -55, part, -63),
        ],
        "312037",
    )
    poly(
        [(45, -41), (70, -32, 71, -10, 65, 21), (side + 5, 1, 58, -28, 40, -34)],
        "302035",
    )
    curve([(-62, -24), (-68, -9, -61 + air, 11, -66 + air, 23)], "44293e", 1.24, 0.82)
    curve([(57, -29), (63, -19, 61, 6, 68 + air, 17)], "3d263b", 1.05, 0.91)
    curve(
        [(part - 2, -57), (part + 11, -35, -1, -30, 10 + air, -33)],
        "b06e64",
        0.68,
        0.41,
    )
    curve([(part - 4, -60), (-36, -43, -55, -46, -59, -31)], "6b4450", 1.07, 0.76)
    # Restrained, broken sheen on the crown, following the flow of the locks.
    poly(
        [
            (part + 3, -73),
            (-5, -92, 33, -75, 47, -56),
            (18, -71, -3, -76, part + 3, -73),
        ],
        "d5957e",
        0.129 + 0.1 * lit,
    )
    poly(
        [(-62, -48), (-58, -66, -39, -75, part, -76), (-41, -72, -55, -58, -62, -48)],
        "efaf88",
        0.18,
    )
    for j in range(4):
        curve(
            [
                (part - 2 + j * 0.7, -76 - 2 * j),
                (-6, -83 - 2 * j, 30, -69 - j * 3, 48, -52 - j * 3),
            ],
            "b77c73",
            0.91 + 0.44 * (j == 1),
            0.18 + 0.09 * (j == 0),
        )
    curve([(part + 2, -77), (part + 14, -57, 17, -36, 43, -48)], "89606a", 1.4, 0.49)
    curve([(part + 4, -75), (part + 20, -57, 19, -44, 34, -47)], "aa6963", 0.74, 0.3)
    curve([(-65, -40), (-61, -55, -42, -60, part, -70)], "ba7f6a", 0.95, 0.36)
    # Pair of plum ornaments set into the side hair.
    with move(55 + 2 * yaw, -43, rot=-7):
        curve([(-10, -14), (-1, -10, 15, 16)], "ca823e", 3.8)
        poly(
            [(-8, 0), (-29, -3, -25, -13, -21, -17), (-12, -17, -5, -11, -8, 0)],
            "cca356",
        )
        curve([(-9, 0), (-15, -11, -21, -15)], "ffeda3", 1)
        oval(1, 3, 18, 13, "3b2136", 0.34, 0, 1.4)
        bloom(0, 0, 16.3, "ffb63f", "fff0ae", -6)
        bloom(14, 14, 9.6, "ff7140", "ffedbb", 24)
        dot(-1, -1, 2.76, "fffada")
        for a in range(3):
            dot(20 - a * 3.5, 6 - a * 4, 1.29, "fff0cb")


def portrait_eye(x, y, scale, look, blink, grin):
    # Ease the smile into the closed eyelids, including the countdown.
    with move(x, y, scale):
        curve([(-12, -17), (-4, -23, 9, -21, 13, -19)], "603238", 2.94)
        f = max(e(blink, 0.01, 0.92), e(grin, 0.87, 0.958))
        # The lids travel across a round iris. Both rims meet on the same
        # curve, including at the slow smile before the autumn portrait.
        x0, y0 = -10.8, -4.65 + 6.65 * f
        x1, y1 = 11.55, -4.21 + 6.21 * f
        top = [(x0, y0), (-6, -13.12 + 6.21 * f, 6.1, -13.34 + 6.43 * f, x1, y1)]
        if f < 0.998:
            low = 16.2 - 23.11 * f
            lid = path(top + [(11.1 - 5 * f, low, -10.7 + 4.7 * f, low, x0, y0)])
            draw(lid, "fff8e4")
            with clip(lid):
                cx = look * 3.42
                oval(cx, 0.48, 8.25, 11.64, "572635")
                oval(cx, -1.61, 6.86, 9.12, "2e1d30")
                dot(cx - 2.3, -4, 3.37, "fffbe9")
                dot(cx + 2.3, 4.8, 1.95, "ffcc76")
        curve(top, "421e2e", 3.04 + 0.26 * f)


def portrait_smile(x, y, grin):
    with move(x, y):
        op = e(grin, 0.655, 0.792)
        w = 11 + 3.3 * op
        line_y = 11 - 2.2 * op
        if op > 0.003:
            p = path(
                [
                    (-w, 0),
                    (0, line_y, w, -1),
                    (w - 3 * op, 5 + 12 * op, -w + 3 * op, 6 + 13 * op, -w, 0),
                ]
            )
            draw(p, "8c323d")
            with clip(p):
                oval(0, 12, 7.2, 4.5, "ef7977", op)
        curve([(-w, 0), (0, line_y, w, -1)], "8d333c", 2.8 - 1.75 * op)
        oval(0, 12 + op * 4, 7, 1.3, "ffb897", 0.36)


def face(
    role,
    t,
    tilt=0,
    look=0,
    grin=0.68,
    young=False,
    profile=False,
    lit=0,
    yaw=0,
    pitch=0,
):
    child = role == 2
    mom = role == 0
    old = mom and not young
    hi, dk, shine = hair(role)
    if old:
        hi, dk, shine = "70616a", "463949", "b7acac"
    blink = max(0, 1 - abs(((t + role * 0.71 + 0.45) % 3.93) - 1.2) / 0.115)
    with move(0, 0, 1, 1, rot=tilt):
        if profile:
            with move(-25, 0, 0.98):
                oval(-5, -14, 72, 83, dk)
                if mom:
                    dot(-53, -60, 37, hi)
                else:
                    oval(-71, -18, 26, 52, dk)
                p = [
                    (-36, -26),
                    (-31, -97, 78, -73, 78, -18),
                    (78, 5, 85, 6, 91, 14),
                    (94, 18, 88, 21, 83, 21),
                    (82, 50, 63, 67, 40, 68),
                    (12, 68, -23, 52, -36, 20),
                ]
                poly(p, rad(60, 3, 105, "fff1c9", "ffc78f", "d37452"))
                oval(19, 20, 21, 16, "ee7563", 0.4)
                eye(53, 3, 0.88, 1, blink, 6.52 < t < 7.31)
                curve([(64, 39), (72, 42 + 5 * e(t, 5.9, 6.41), 80, 35)], "8a3733", 2.6)
                poly(
                    [
                        (-5, 41),
                        (-78, 54, -101, -42, -45, -82),
                        (-3, -122, 74, -94, 84, -38),
                        (48, -43, 29, -61, 29, -61),
                        (8, -23, 5, -10, -5, 41),
                    ],
                    lin(-22, -81, 22, 14, hi, dk),
                )
                curve([(-46, -62), (-16, -94, 34, -85, 61, -59)], shine, 7, 0.6)
                curve([(-60, -48), (-20, -100, 41, -80, 71, -55)], shine, 2, 0.9)
                if old:
                    for i in range(3):
                        curve(
                            [
                                (24 - i * 4, -61),
                                (19 - i * 5, -24, 4 - i * 3, -19, 0 - i * 5, -7),
                            ],
                            "f2dfca",
                            4 - i,
                            0.75,
                        )
                oval(-5, 18, 13, 17, "efa26e")
                dot(-2, 32, 4.6, "ffe383")
                if not mom:
                    bloom(-10, -29, 19, "fff1cc", "fdf7bf", 16)
                if mom:
                    line(-60, -64, -30, -54, "dba262", 5)
                    dot(-62, -65, 6, "e3b76f")
            return
        if mom:
            oval(8, -71, 60, 46, lin(0, -112, 0, -51, hi, dk))
            curve([(-31, -96), (6, -118, 37, -98, 52, -80)], shine, 6)
            line(-30, -95, 46, -70, "daa450", 4)
            dot(-36, -96, 6.8, "fff0a6")
        else:
            if not child:
                backhair(t, yaw, lit)
            else:
                for i in (-1, 1):
                    oval(i * 78, -49, 27, 31, dk)
                    with move(i * 75, -35, rot=i * 15):
                        rect(-10, -6, 20, 11, "cb222b", 1, 5)
                        curve([(0, 0), (i * 22, 37, i * 17, 58)], "bf2131", 5)
        # The cap ends behind the cheeks. A full oval would protrude below the chin.
        poly(
            [
                (-78, 18),
                (-94, -44, -58, -96, -6, -97),
                (53, -101, 94, -49, 78, 17),
                (75, 31, 68, 36, 60, 39),
                (31, 42, -38, 47, -59, 39),
                (-73, 35, -76, 28, -78, 18),
            ],
            vert(-90, 26, hi, dk),
        )
        for sd in (-1, 1):
            oval(sd * 69, 12, 14, 20, "eda16d")
            oval(sd * 73, 13, 7, 10, "c86a4e", 0.63)
        p = path(
            [
                (-68, -35),
                (-65, -73, 53, -83, 68, -41),
                (72, -21, 73, 16, 63, 35),
                (53, 60, 20, 74, 0, 75),
                (-30, 75, -63, 52, -68, 27),
                (-73, 9, -73, -21, -68, -35),
            ]
        )
        draw(p, rad(12, -8, 98, "ffeed4", "ffcd98", "e28559"))
        with clip(p):
            if lit:
                rect(
                    -90, -10, 180, 90, vert(8, 80, ("ffc649", 0), "ffe866"), 0.34 * lit
                )
            for side in (-1, 1):
                glow(42 * side, 26, 26, "ff5b51", 0.43, 0.7)
                oval(44 * side, 26, 10, 5, "ec604e", 0.23)
                if old:
                    curve(
                        [(side * 51, 11), (side * 55, 14, side * 59, 12)],
                        "a35b42",
                        1.7,
                        0.64,
                    )
                portrait_eye(
                    (30 - 4 * abs(yaw)) * side + 20 * yaw,
                    4 - 5 * pitch,
                    1 - 0.12 * max(0, side * yaw),
                    look,
                    blink,
                    grin,
                )
                if old:
                    curve(
                        [(side * 28, 17), (side * 33, 19, side * 39, 16)],
                        "ae5946",
                        1.5,
                        0.59,
                    )
            curve(
                [
                    (-1 + 3 * look + 25 * yaw, 13 - 5 * pitch),
                    (
                        -4 + 3 * look + 26 * yaw,
                        22 - 5 * pitch,
                        -3 + 3 * look + 25 * yaw,
                        23 - 5 * pitch,
                        3 + 3 * look + 25 * yaw,
                        23 - 5 * pitch,
                    ),
                ],
                "bf684d",
                2.1,
                0.85,
            )
            portrait_smile(3 * look + 19 * yaw, 37 - 5 * pitch, grin)
        curve(
            [(-36, 65), (-21, 73, -9, 75, 0, 75), (10, 75, 23, 71, 35, 65)],
            "c75e4a",
            0.8,
            0.38,
        )
        if old or mom:
            poly(
                [
                    (-73, 21),
                    (-88, -46, -49, -95, 0, -85),
                    (46, -92, 88, -50, 72, 15),
                    (68, -13, 48, -19, 24, -49),
                    (-2, -20, -62, -27, -73, 21),
                ],
                lin(-5, -70, 0, -22, hi, dk),
            )
            for i in range(4):
                curve(
                    [
                        (-73 + i * 6, 0 - i * 7),
                        (-46, -48 - i * 5, 10, -23 - i * 7, 23, -60 - i * 3),
                    ],
                    shine,
                    5 - i * 0.9,
                    0.95 if old else 0.47,
                )
            for i in (0, 1, 2):
                curve(
                    [
                        (24, -53 - i * 4),
                        (47, -22 - i * 6, 61, -25 - i * 7, 73, -2 - i * 9),
                    ],
                    shine,
                    4 - i,
                    0.84,
                )
            for k in (-1, 1):
                dot(k * 71, 28, 4.5, "fff2ad")
                dot(k * 71, 35, 3.6, "8ce2c7")
            curve([(-78, -21), (-75, -67, -49, -84, -22, -89)], "ffe698", 2.2, 0.51)
        else:
            fringe(t, yaw, lit)


def feet(phase, stride=112):
    """Foot sole, relative to a hip travelling 2*stride per cycle."""
    u = phase % 1
    if u <= 0.55:
        return (stride * (0.55 - 2 * u), 0.0, 0.0)
    v = (u - 0.55) / 0.45
    # Cubic swing with matching backward speed at both ground contacts.
    dx = stride * (2 * smooth(v) - 0.55 - 0.9 * v)
    lift = sin(pi * v) ** 1.46
    return (
        dx,
        -stride * 0.264 * lift * (1.1 + 0.28 * cos(pi * v)),
        lift * (22 * cos(pi * v) + 1.7),
    )


def trouser(phase, stride, hip, height, bob, cloth, shoe, scale=1, dirx=1, diry=0):
    dx, dy, roll = feet(phase, stride)
    u = phase % 1
    swing = max(0, -dy / (stride * 0.264))
    tx, ty = dx * dirx, dy + diry * dx
    ankle = (tx, ty - 13 * scale)
    knee = (
        lerp(hip, tx, 0.52) + (12 + 27 * swing) * scale * dirx,
        lerp(-height + bob, ty, 0.44) - swing * 7 * scale,
    )
    shade = mix(cloth, "160f2a", 0.23)
    seg((hip, -height + bob), knee, cloth, 41 * scale)
    seg(knee, ankle, shade, 31 * scale)
    seg(knee, ankle, cloth, 24 * scale)
    with move(tx, ty, scale, rot=roll):
        poly([(-15, -24), (10, -22), (16, -14, 34, -13, 32, -2), (-15, -2)], shoe)
        line(-14, -2, 30, -2, "1b1834", 5)
        line(11, -15, 21, -12, "ffe7b8", 2, 0.62)
