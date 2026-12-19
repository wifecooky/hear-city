"""Original character drawings. Hair, clip and ears use the same head transform."""

from light import *
from traveller import reader, profile_reader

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


def face(role, t, tilt=0, look=0, grin=0.68, young=False, profile=False, lit=0):
    child = role == 2
    mom = role == 0
    old = mom and not young
    hi, dk, shine = hair(role)
    if old:
        hi, dk, shine = "70616a", "463949", "b7acac"
    blink = max(0, 1 - abs(((t + role * 0.71 + 0.45) % 3.93) - 1.2) / 0.115)
    if role == 1:
        if profile:
            return profile_reader(t, tilt, blink)
        return reader(t, tilt, look, grin, blink)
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
                eye(53, 3, 0.88, 1, blink)
                curve([(64, 39), (72, 42, 80, 35)], "8a3733", 2.6)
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
                poly(
                    [
                        (-69, -22),
                        (-91, 16, -78, 56, -93, 80),
                        (-30, 106, 23, 80, 77, 95),
                        (103, 74, 83, 10, 69, -33),
                    ],
                    lin(0, -4, 0, 95, dk, "593448"),
                )
            else:
                for i in (-1, 1):
                    oval(i * 78, -49, 27, 31, dk)
                    with move(i * 75, -35, rot=i * 15):
                        rect(-10, -6, 20, 11, "cb222b", 1, 5)
                        curve([(0, 0), (i * 22, 37, i * 17, 58)], "bf2131", 5)
        oval(0, -6, 82, 91, vert(-72, 69, hi, dk))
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
                eye(
                    (30 if not child else 31) * side,
                    4 if not child else 10,
                    1 if not child else 1.15,
                    look,
                    blink,
                    grin > 0.92,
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
                    (-1 + 3 * look, 13),
                    (-4 + 3 * look, 22, -3 + 3 * look, 23, 3 + 3 * look, 23),
                ],
                "bf684d",
                2.1,
                0.85,
            )
            smile(3 * look, 37, grin)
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
        else:
            poly(
                [
                    (-68, 40),
                    (-85, 4, -87, -71, -29, -87),
                    (34, -107, 106, -47, 68, 39),
                    (60, 9, 59, -27, 47, -37),
                    (27, -29, -9, -34, -23, -57),
                    (-17, -36, 0, -31, 3, -29),
                    (-29, -27, -35, -50, -41, -59),
                    (-62, -43, -62, -2, -68, 40),
                ],
                vert(-83, 1, hi, dk),
            )
            for i in range(3):
                curve(
                    [(-65, -56 + i * 8), (-24, -101, 27, -81 + i * 3, 53, -57 + i * 3)],
                    shine,
                    4.9 - 1.4 * i,
                    0.54,
                )
            line(40, -50, 65, -27, "ffce62", 5)
            bloom(60, -43, 20, "ffad39", "fff5b0", -3)
            bloom(73, -28, 10, "ff682a", "fff5b0", 6)
        curve([(-79, -21), (-75, -67, -49, -84, -22, -89)], "ffe698", 3, 0.55)


def torso(role, t, pr=False):
    deep, mid, lit, neck, gold = FAB[role]
    if role == 0:
        fabric = lin(-87, 204, 86, 215, deep, mid, lit)
    else:
        fabric = lin(-72, 213, 90, 282, deep, mid, lit)
    pw = 75 if pr else 93
    p = path(
        [
            (-pw, 298),
            (-pw + 20, 190, -pw - 4, 129, -pw + 29, 105),
            (-31, 80, 39, 80, pw - 28, 102),
            (pw - 7, 117, pw - 22, 230, pw, 299),
            (37, 314, -41, 315, -pw, 298),
        ]
    )
    draw(p, fabric)
    with clip(p):
        for i in range(4):
            curve(
                [(-98, 157 + 40 * i), (-5, 178 + 40 * i, 108, 155 + 40 * i)],
                deep,
                1.7,
                0.28,
            )
        curve([(-110, 280), (-40, 305, 37, 306, 106, 280)], gold, 5, 0.86)
        curve([(-110, 274), (-40, 299, 37, 300, 106, 274)], gold, 2, 0.81)
        for i in range(-3, 4):
            if i % 2:
                bloom(i * 24, 265 - abs(i) * 2.4, 6, gold, "ffefc0")
        x = 52 if pr else 5
        line(x, 122, x, 293, deep, 3, 0.5)
        for j in range(4):
            y = 148 + 34 * j
            rect(x - 13, y - 3, 27, 6, "ffd986", 1, 3)
            dot(x + 5, y, 5, "9f472b")
            dot(x + 4, y - 2, 2.5, "ffeeb2")
    if role == 1 and pr:
        poly(
            [
                (-27, 26),
                (21, 26),
                (14, 62, 18, 69, 30, 80),
                (-40, 87),
                (-23, 69, -25, 60, -27, 26),
            ],
            vert(45, 83, "c3674c", "ffbc81"),
        )
        poly(
            [
                (-61, 66),
                (-40, 60, 8, 77, 38, 68),
                (56, 65, 59, 92, 43, 97),
                (2, 108, -41, 90, -64, 103),
                (-82, 102, -80, 71, -61, 66),
            ],
            vert(65, 104, "33918b", "105053"),
        )
        curve([(-71, 84), (-44, 72, -9, 92, 50, 81)], "ffefb7", 4.5)
        curve([(-63, 71), (-38, 67, 11, 81, 45, 73)], "9ee4c3", 1.9, 0.6)
        curve([(-67, 107), (-52, 77, -1, 72, 40, 255)], "993f32", 17)
        curve([(-67, 107), (-52, 77, -1, 72, 40, 255)], "d3693e", 11)
        rect(-105, 129, 60, 111, vert(129, 245, "e17542", "9b3627"), 1, 19)
        rect(-108, 175, 23, 50, "ba4d31", 1, 8)
        rect(-108, 185, 19, 8, "ffcd6c", 1, 3)
        return
    rect(-23, 44, 53, 62, "cd794e", 1, 12)
    # Knotted wool scarf with moving loose end.
    if pr:
        with move(-34, 90, 1, 1, rot=4 * sin(t * 5)):
            poly(
                [
                    (0, 0),
                    (-62, -7, -78, 58, -145, 34),
                    (-144, 60),
                    (-70, 89, -51, 33, 0, 33),
                ],
                neck,
            )
            for q in range(4):
                line(-143, 37 + q * 7, -156, 36 + q * 7, neck, 3)
    else:
        with move(-44, 111, 1, 1, rot=3 * sin(t * 2.5)):
            rect(-19, 0, 42, 119, vert(0, 130, deep, neck), 1, 8)
            for q in range(-2, 3):
                line(q * 8, 118, q * 8, 125, neck, 4)
            rect(-19, 100, 42, 5, gold)
            bloom(1, 81, 11, "f9bc67")
    for j in range(2):
        rect(
            -71 + j * 5,
            78 - j * 18,
            146 - j * 5,
            45,
            vert(
                68,
                130,
                "ffe693" if role == 0 else "ff7043",
                neck,
                "8a3029" if role else "d98d3e",
            ),
            1,
            22,
        )
    curve([(-51, 95), (-19, 109, 34, 97, 57, 86)], "fff1b6", 2.5, 0.7)


def arm(a, b, c, role, w=49):
    dp, mid, hi, _, gold = FAB[role]
    seg(a, b, dp, w + 6)
    seg(b, c, dp, w + 6)
    seg(a, b, mid, w)
    seg(b, c, mid, w)
    for d, f in ((a, b), (b, c)):
        seg((d[0] + 5, d[1] - 7), (f[0] + 5, f[1] - 7), hi, w * 0.62, 0.57)
    angle = degrees(atan2(c[1] - b[1], c[0] - b[0]))
    with move(*c, w / 49, rot=angle):
        rect(-24, -49 * 0.55, 28, 49 * 1.1, dp, 1, 6)
        rect(-17, -49 * 0.55, 7, 49 * 1.1, gold, 1, 2)
        rect(-6, -49 * 0.54, 2, 49 * 1.08, "ffecaf")
        bloom(-36, 0, 7, gold)


def palm(x, y, s, side=1, opening=0, slant=0):
    """Dorsal view of a hand curled over a short horizontal grip."""
    with move(x, y, side * s, s, rot=slant):
        skin = vert(-31, 22, "fff1c9", "ffcf9e", "e68d60")
        p = [
            (-54, -12),
            (-42, -14, -35, -22, -23, -25),
            (-5, -33, 12, -31, 22, -17),
            (28, -8, 19, 2, 14, 9),
            (-2, 26, -30, 15, -51, 18),
        ]
        poly(p, skin)
        for j in [3, 2, 1, 0]:
            xx = 17 - 11 * j
            yy = -19 - 3 * sin(j) + 4 * (j == 3)
            with move(xx, yy, 1, 1, rot=-opening * (59 - j * 6) - 9 + j * 5):
                pts = [
                    (-7, 1),
                    (-6, -9, 7, -10, 7, -1),
                    (8, 5, 8, 16, 6, 24 - j * 2),
                    (4, 31 - j * 2, -6, 31 - j * 2, -6, 22 - j * 2),
                ]
                poly(pts, vert(-5, 26, "ffeac5", "ffcc96", "e49669"))
                curve(
                    [(-6, 0), (-6, 15, -7, 25 - j * 2, 0, 26 - j * 2)],
                    "b76550",
                    1.15,
                    0.74,
                )
                oval(1, 17 - j * 2, 3.7, 4.6, "ffebcf", 0.67)
        # thumb folds under from the near side
        with move(-23, 7, 1, 1, rot=-18 * opening):
            poly(
                [
                    (-13, 2),
                    (-13, 16, 4, 14, 16, 9),
                    (25, 6, 21, -4, 14, -4),
                    (3, -3, 0, 0, -4, -4),
                ],
                skin,
            )
            curve([(-12, 9), (-2, 19, 15, 8)], "b96854", 1.3, 0.75)


def portrait(
    role, x, y, s, t, young=False, tilt=0, look=0, grin=0.6, lit=0, lean=0, busy=0
):
    with move(x, y, s):
        with move(0, 260, rot=lean):
            with move(0, -260):
                for k in (-1, 1):
                    if k == busy:
                        continue
                    arm((k * 61, 125), (k * 84, 195), (k * 73, 257), role, 52)
                torso(role, t)
                with move(0, 1.7 * sin(t * 2 + role)):
                    face(role, t, tilt, look, grin, young, False, lit)


def armto(x, y, s, role, side, gx, gy, hold=True):
    ax, ay = x + side * 61 * s, y + 130 * s
    wx, wy = gx - side * 37 * s, gy + 3 * s
    bx, by = ax + (wx - ax) * 0.35, max(ay + 59 * s, wy + 32 * s)
    arm((ax, ay), (bx, by), (wx, wy), role, s * 48)
    if hold:
        palm(gx, gy, s, side)


# A stance foot's world position stays constant. Swing moves continuously through the knee.

STEP = {"stone": 196.0, "lane": 192.0, "bazaar": 1120.0 / 6, "cross": 208.0}


def feet(phase, stride=112, rest=0):
    # Advance on a cubic in world space. Both ends of a swing have zero world speed.
    u = (phase + 1e-10) % 1
    if rest > 0 and abs(u - 0.5) < 0.00002:
        return (
            -stride * 0.5 + (stride - 34) * rest,
            -16 * sin(pi * rest),
            7 * sin(2 * pi * rest),
        )
    if u < 0.5:
        return (stride * (0.5 - 2 * u), 0, 0)
    v = 2 * u - 1
    sq = sin(pi * v)
    return (
        stride * (2 * smooth(v) - 0.5 - v),
        -34 * sq**1.24,
        (21 - 35 * v) * sin(pi * v) ** 1.18,
    )


def legsolve(phase, side, settle=0, grade=0, pace=1, stride=196):
    u = phase + side * 0.5
    dx, dy, r = feet(u, stride * pace, settle)
    base = grade * dx
    aa = atan2(grade, 1)
    ankle = (dx + 24 * sin(aa), base - 24 * cos(aa) + dy * pace)
    bob = (6.55 * cos(phase * TAU * 2) - 1.6) * pace * (1 - settle) - 5.1 * settle
    # Lift / lower the belt over the stance foot when crossing an inclined span.
    bob += grade * stride * 0.5 * cos(phase * TAU * 2) * (1 - settle) * 0.24
    center = (stride * 0.5 - 21) * settle
    for index in range(2):
        ex, ey, _ = feet(phase + 0.5 * index, stride * pace, settle)
        gy = ex * grade + ey - 24 * cos(aa)
        dd = ex + 24 * sin(aa) - 5.5 * (2 * index - 1) - center
        limit = gy + 215.25 - sqrt(max(1, 207**2 - dd**2))
        bob = 0.5 * (bob + limit + sqrt((bob - limit) ** 2 + 3.2))
    hx = 5.5 * (2 * side - 1) + center
    hy = -215.25 + bob
    vx = ankle[0] - hx
    vy = ankle[1] - hy
    ll = hypot(vx, vy)
    bend = sqrt(max(10, (101.2 - 2.45 * settle) ** 2 - 0.25 * ll * ll))
    return (
        (hx, hy),
        (hx + vx * 0.5 + bend * vy / ll, hy + vy * 0.5 - bend * vx / ll),
        ankle,
        r * pace + degrees(aa),
        bob,
    )


def boots(far):
    upper = "3a2334" if far else "693140"
    poly(
        [
            (-21, -14),
            (-4, -9, 11, -10, 19, -14),
            (21, 1),
            (31, 6, 56, 4, 53, 18),
            (50, 22),
            (-20, 21),
            (-23, 6),
        ],
        vert(-11, 20, upper, "452736", "392038"),
    )
    rect(-23, -18, 44, 10, "b95d38", 1, 4)
    line(-19, -13, 19, -13, "ffcb7f", 2)
    curve([(4, -6), (11, 7, 20, 14, 35, 15)], "c47a52", 2, 0.87)
    curve([(-20, 17), (11, 21, 45, 18, 51, 15)], "ffe1a2", 4)
    rect(-22, 19, 76, 5, "542039", 1, 2)
    rect(-21, 20, 26, 4, "301e31", 1, 2)
    for i in range(3):
        line(12 + 5 * i, -3 + 4 * i, 21 + 5 * i, -5 + 4 * i, "ffdfaa", 2.6)
    dot(-9, 3, 3.1, "d9864f")


def littlehand(x, y, angle):
    with move(x, y, rot=angle):
        poly(
            [
                (-11, -12),
                (-14, -1, -18, 13, -14, 20),
                (-9, 28, 6, 30, 12, 23),
                (16, 14, 10, -1, 11, -11),
            ],
            lin(-15, 2, 11, 4, "da845b", "ffd092", "ffdfae"),
        )
        for i in range(3):
            xx = -9 + i * 7
            curve([(xx, 15), (xx - 1, 23, xx + 1, 26)], "b96447", 1.3, 0.76)
        curve([(7, 1), (17, 10, 15, 17)], "dfa06b", 8)
        curve([(8, 2), (14, 10, 14, 13)], "ffe3b4", 5)


def walker(
    role, x, y, s, phase, t, hold=False, look=0, pace=1, settle=0, grade=0, stride=196
):
    with move(x, y, s):
        for j in (0, 1):
            hip, knee, foot, roll, bob = legsolve(phase, j, settle, grade, pace, stride)
            ax, ay = foot
            with move(ax, ax * grade, rot=degrees(atan2(grade, 1))):
                oval(
                    12,
                    -0.6,
                    46,
                    5.2,
                    "2b1522",
                    max(0, 0.55 + 0.015 * (ay - ax * grade + 24)),
                )
            pants = "28233a" if j == 0 else "42304b"
            seg(hip, knee, pants, 53)
            seg(knee, (ax, ay - 10), pants, 44)
            curve(
                [
                    (hip[0] + 12, hip[1]),
                    (knee[0] + 17, knee[1] - 12, knee[0] + 12, knee[1] + 5),
                    (ax + 11, ay - 18),
                ],
                "896074",
                5,
                0.43,
            )
            curve(
                [
                    (knee[0] - 16, knee[1] + 6),
                    (knee[0] - 3, knee[1] + 8, knee[0] + 7, knee[1] + 4),
                ],
                "211f35",
                3.5,
                0.54,
            )
            with move(ax, ay, rot=roll):
                boots(not j)
        swing = cos(phase * TAU - 0.19) * pace * (1 - settle)
        with move((stride * 0.5 - 21) * settle, -507 + bob, rot=1.35 * swing):
            with move(0, 0, 1, 1, rot=4.6 * swing):
                arm((23, 127), (51, 195), (96, 215), role, 42)
                with move(110, 209, 0.84, rot=-9):
                    rect(-33, -76, 63, 113, "113c44", 1, 5)
                    rect(-29, -72, 57, 109, "f6d89e", 1, 4)
                    rect(-26, -70, 58, 110, "196562", 1, 3)
                    rect(-21, -65, 47, 100, "338478", 1, 3)
                    rect(-21, -42, 48, 20, "fce5b0", 1, 2)
                    for i in range(3):
                        line(-15 + i * 7, -38, -15 + i * 7, -27, "a5673d", 2)
                    line(-22, 30, 28, 30, "f8ce84", 2)
                    with move(-16, 11, 0.68, 0.68, rot=7):
                        palm(0, 0, 1)
            torso(role, t, True)
            with move(5 - 1.7 * swing, 2 - 1.7 * cos(phase * TAU * 2) * (1 - settle)):
                face(
                    role,
                    t,
                    look + 1.6 * sin(phase * TAU * 2 - 0.46) * (1 - settle),
                    0,
                    0.5,
                    False,
                    True,
                )
            elbow = (-13 + 35 * swing, 192 - 7 * swing * swing)
            wrist = (
                -3 + 75 * swing + 16 * settle,
                256 - 20 * swing * swing - 11 * swing,
            )
            angle = degrees(atan2(wrist[1] - elbow[1], wrist[0] - elbow[0])) - 90
            with move(*wrist, 1.12, rot=angle):
                littlehand(0, 18, 0)
            arm((-12, 129), elbow, wrist, role, 48)


def walkphase(t, speed, s):
    return t * speed / (2 * s * STEP["cross"])
