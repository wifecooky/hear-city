"""Spring terraces, tea leaves in suspension, lotus and the waterways of Xixi."""

from math import atan2, cos, degrees, exp, sin, tau

import film as f
from film import (
    RNG,
    cached,
    clamp,
    clip,
    dot,
    draw,
    glow,
    lerp,
    lin,
    line,
    mix,
    move,
    oval,
    path,
    poly,
    rad,
    rect,
    smooth,
    vert,
)

from .edit import BASE
from .lake import pavilion
from .look import caption, focus, ridges, shimmer, sky, specks

POND = f.ct.CDLL(str(BASE / "pond.so"))


def rise(x, i):
    return (
        82
        + i * 37
        + i * i * 3.9
        + (51 + 5 * i) * sin(0.0053 * x - 0.221 * i + 1.31)
        + 42 * sin(0.0027 * x - 0.55 * i)
        - 92 * exp(-(((x - 1830) / 372) ** 2))
        + 16 * cos(x * 0.0073 + 0.17 * i)
    )


@cached
def field(first, last):
    q = RNG(414 + first)
    for i in range(first, last):
        pts = [(x, rise(x, i)) for x in range(0, 2448, 6)]
        top = mix("b7d93d", "5ea834", i / 11)
        dark = mix("396e31", "073e36", i / 11)
        poly(pts + [(2460, 1490), (0, 1490)], dark)
        for x in range(0, 2440, 10):
            y = rise(x, i)
            r = 17 + i * 2.54
            light = mix(top, "f8e66c", 0.44 + 0.22 * sin(x * 0.017) + q.uniform(-0.19, 0.14))
            oval(
                x,
                y + r * 0.54,
                r * 1.1,
                r,
                vert(y - r * 0.49, y + r * 1.44, light, top, "2c7039", dark),
            )
            for k in range(32):
                u = x + r * q.uniform(-0.79, 0.79)
                v = y + r * q.uniform(-0.41, 0.97)
                w = q.uniform(0.79, 6.43)
                h = q.uniform(-0.91, 0.89) * w
                c = mix(
                    q.choice([light, "f8e397", "84aa2d"]),
                    dark,
                    0.2 + 0.42 * (v - y) / r + 0.21 * q.random(),
                )
                poly(
                    [
                        (u - w, v + h),
                        (u - 0.33 * w, v - 0.79 * w, u + w, v - h),
                        (u + w * 0.37, v + 0.72 * w, u - w, v + h),
                    ],
                    c,
                    0.78,
                )


def ridge(t, picker=f.picker):
    sky(t, ("458e9d", "f8efb9", "ffefb5", "f2de89"), 1264 - 11 * t, 163, 73)
    ridges(
        t,
        [
            (203, 105, "82bbaa", "f1edb8"),
            (247, 129, "509b88", "daeab7"),
            (311, 113, "24796d", "b4c88a"),
        ],
    )
    f.village(x=-176 - 18 * t, y=84 - 13 * t, w=2220, h=524)
    glow(1175 - 37 * t, 258, 823, "fffacb", 0.49, 0.29)
    glow(499 - 31 * t, 376, 581, "f5f9c6", 0.42, 0.14)
    f.birds(t, 314, 92, 0.71, 8, "37514a")
    xx = -106 - 91 * t
    yy = 348 - 23 * t
    with move(xx, yy):
        field(0, 3, w=2442, h=1120)
        for j, x in enumerate([447, 726, 1054, 1723, 1945]):
            picker(
                x,
                rise(x, 3) - 4,
                0.55 + 0.13 * sin(j),
                t * (0.96 + 0.21 * cos(j)),
                ["bc5037", "ecab44", "218473"][j % 3],
                (-1) ** j,
                0.46 * j,
            )
        field(3, 5, w=2442, h=1120)
        for j, x in enumerate([391, 746, 1672, 2021]):
            picker(
                x,
                rise(x, 5) - 4,
                0.97 + 0.083 * sin(j),
                t + 0.5 * j,
                ["e0964e", "217574", "b6462b", "d5953c"][j],
                (-1) ** j,
                0.33 * j,
            )
        field(5, 7, w=2442, h=1120)
        x = 1210
        picker(x, rise(x, 7) - 11, 1.93, t + 0.4, "cd4e31", 1, 0.21)
        field(7, 10, w=2442, h=1120)
        q = RNG(32)
        for j in range(85):
            u = q.uniform(1284, 1560)
            f.small_leaf(
                u,
                rise(u, 7) + q.uniform(1, 9),
                q.uniform(20, 52),
                q.uniform(11, 23),
                q.uniform(-70, 63),
                "76a131",
                "c5db5b",
            )
    for j in range(4):
        x = 1192 - j * 261 - 6 * t
        poly(
            [(x, 0), (x + 91 + j * 41, 0), (x - 314, 831), (x - 533 - j * 51, 877)],
            vert(0, 812, ("fff7c8", 0.143), ("fee59e", 0)),
        )
    glow(1230, 191, 516, "ffec97", 0.32)
    for j in range(25):
        x = 116 * j - 424 - 159 * t
        f.sprig(
            x,
            992 + 63 * sin(j + 1),
            1.03 + 0.24 * sin(j * 17),
            j * 83 % 67 - 33 + 4 * cos(t * 2 + j),
            j % 4 == 1,
        )
    specks(t, 28, 57)
    caption(t, 5, "龙井村")


@cached
def tray():
    q = RNG(918)
    rect(0, 0, 2050, 564, vert(0, 485, "784125", "bd7744", "75432c", "3f2a23"))
    for _ in range(960):
        x = q.uniform(-55, 1821)
        y = q.uniform(0, 502)
        oval(
            x,
            y,
            q.uniform(38, 317),
            q.uniform(0.5, 2.6),
            "f4c580" if _ % 3 else "2a1511",
            q.uniform(0.027, 0.19),
        )
    for j in range(6):
        line(0, j * 112, 1830, j * 112, "3c2016", 2)
        line(0, j * 112 + 2, 1855, j * 112 + 2, "edaa50", 2.7)
    for j in range(3):
        poly(
            [(420 + j * 156, 0), (502 + j * 156, 0), (117 + j * 156, 500), (-42 + j * 156, 500)],
            "ffdea2",
            0.21,
        )


@cached
def kettle():
    # A burnished copper gooseneck, seen against the tea fields.
    p = path(
        [
            (0, 226),
            (98, 287, 154, 298, 249, 224),
            (332, 154, 392, 46, 520, 10),
            (620, 183),
            (393, 168, 393, 362, 205, 363),
            (127, 369, 36, 275, 0, 239),
        ]
    )
    draw(p, lin(60, 200, 137, 355, "271910", "945a2f", "d99455", "4b291c", "2b1b1b"))
    with clip(p):
        for i in range(90):
            y = i * 1.51
            poly(
                [
                    (0, 212 + y * 0.1),
                    (111, 301 + y * 0.42, 144, 295 + y * 0.62, 268, 205 + y),
                    (374, 99 + y, 404, 58 + y, 579, 25 + y),
                ],
                "ffc883",
                0.27 if i % 4 else 0.47,
                1.5,
            )
    poly(
        [(6, 229), (137, 320, 183, 278, 276, 201), (391, 81, 428, 61, 516, 19)], "ffecaf", 0.81, 5.3
    )
    poly([(1, 239), (110, 357, 223, 416, 345, 286)], "f8b364", 0.71, 3.6)
    oval(819, -52, 378, 362, rad(553, 199, 438, "efbe78", "a06136", "532f20", "1f181c"))
    oval(819, -52, 376, 362, "fdc981", 0.8, 4)
    for j in range(6):
        oval(819, -59 - j * 9, 374, 332, "5f3721", 0.61, 2)
    oval(32, 244, 37, 14, "fad199", 0.96)
    oval(30, 245, 31, 10, "351919")


def tea(t):
    rect(0, 0, 1600, 900, vert(0, 842, "8eaa6a", "ffeca9", "6e9e3a", "173c2a"))
    f.village(x=-342 - 7 * t, y=58, w=2220, h=520)
    field(0, 3, x=-400 - 17 * t, y=371, w=2442, h=670, scale=0.9)
    for x in (32, 242, 1355, 1492):
        rect(x, -42, 36, 860, "3f271e")
        rect(x + 30, -1, 6, 995, "bb7134")
    rect(0, 535, 1600, 104, "593827")
    q = RNG(45)
    for j in range(86):
        x = q.uniform(0, 1650)
        y = q.uniform(0, 591)
        r = q.uniform(7, 36)
        dot(x, y, r, q.choice(["fffbc1", "edff75", "fffcd8"]), q.uniform(0.16, 0.62))
    glow(421, 269, 640, "fee39f", 0.62)
    focus(14)
    tray(x=-65 - 14 * t, y=559, w=2020, h=458)
    x = 746 + t * 26
    z = 1 + 0.06 * t
    with move(x, 714, z):
        oval(-23, 18, 296, 61, "361d18", 0.69, 0, 9)
        oval(0, 13, 251, 55, "804621")
        oval(0, 1, 253, 52, lin(-272, 0, 221, 0, "f9c868", "be7842", "dfae54", "864526"))
        for j in range(13):
            oval(0, 0, 158 + j * 7, 32 + j * 1.44, "703721", 0.62, 1.29)
        rect(-141, -19, 282, 30, vert(-21, 18, "e7f6c1", "6e8570", "f9f9d8"), 0.93)
        oval(0, 6, 141, 27, "daedce", 0.84)
        oval(0, -11, 133, 25, "838b49", 0.75)
        shell = path(
            [
                (-161, -397),
                (-142, -11),
                (-102, 20, 99, 25, 142, -11),
                (161, -397),
                (101, -447, -94, -447, -161, -397),
            ]
        )
        draw(shell, lin(-161, 0, 161, 0, "f1fff2", "e2f5cc", "abc19b", "718e5d", "f3ffcf"), 0.57)
        fill = smooth((t - 0.44) / 1.85)
        y = -91 - 243 * fill
        with clip(shell):
            rect(
                -164,
                y,
                328,
                407,
                lin(-159, -250, 152, -50, "9a952c", "e4d136", "ffe887", "d2ca37", "77782e"),
                0.88,
            )
            for j in range(54):
                a = q.uniform(0, 6.28) + t * 0.42 + 0.9 * fill
                yp = -19 + (y + 21) * q.random() ** 1.82 + sin(j + 2 * t) * 11
                xx = cos(a) * q.uniform(27, 146)
                with move(xx, yp, 0.67 + 0.26 * sin(j), rot=69 * cos(a) - 8 * t):
                    f.loose(0, -7, q.uniform(42, 107), q.uniform(6, 16), 17, "577224", "b6c22e")
            for j in range(78):
                xx = q.uniform(-152, 152)
                yy = -10 + (y + 6) * ((q.random() + t * 0.24) % 1)
                dot(xx, yy, q.uniform(0.71, 3.67), "ffffef", 0.77, 0.74)
            oval(0, y, 158, 29, "efe879", 0.81)
            oval(0, y, 153, 30, "fff6cf", 0.87, 2.68)
            for j in range(6):
                age = (2.2 * t + j * 0.345) % 1
                oval(20, y, 125 * age, 22 * age, "fffcdc", (1 - age) * fill, 2)
            for u, w, alpha in [
                (-145, 17, 0.59),
                (-98, 8, 0.56),
                (-84, 12, 0.34),
                (91, 9, 0.47),
                (123, 16, 0.55),
            ]:
                poly([(u, -424), (u + w, -422), (0.86 * u + w, 3), (0.86 * u, 4)], "fffdee", alpha)
            glow(-13, -34, 170, "fff181", 0.61, 0.42)
        draw(shell, "f7f7d6", 0.87, 2.5)
        oval(0, -397, 161, 34, "f6fbd8", 0.31)
        oval(0, -397, 161, 34, "fffadc", 0.92, 4)
        oval(0, -397, 156, 30, "385a52", 0.49, 2)
        for j in range(4):
            xx = -86 + j * 55
            pts = [
                (xx + 22 * sin(i * 0.27 + j + t * 2.81) + i * sin(i * 0.08 + t), y - 16 - i * 9)
                for i in range(42)
            ]
            poly(pts, vert(y - 392, y, ("fffef5", 0), "fffede"), (0.16 + fill * 0.3), 7, 6)
        spout = -560 + 21 * sin(t * 1.5)
        pour = smooth((t - 0.12) / 0.35) * (1 - smooth((t - 2.08) / 0.26))
        if pour > 0.005:
            end = y - spout
            length = end * smooth((t - 0.117) / 0.33)
            for j in range(7):
                X = 17 + 3 * j
                pt = [
                    (X + 13 * pow(i / 26, 2) + 2 * sin(i * 0.79 - t * 24), spout + length * i / 26)
                    for i in range(27)
                ]
                poly(pt, "fff9cc" if j % 2 else "cce5c8", 0.88 * pour, 3.44 * pour)
        if 2.34 < t < 2.52:
            f.bead(31, spout + 206 * ((t - 2.34) / 0.18) ** 2, 7, 1.25)
        kettle(
            x=-4 + 238 * smooth((t - 2.48) / 0.57),
            y=spout - 245 - 146 * smooth((t - 2.43) / 0.49),
            w=1230,
            h=421,
            scale=1.25,
        )
    for j in range(6):
        f.sprig(1340 + j * 71 - 63 * t, 856 + 37 * sin(j), 1.14, j * 21 - 52, j % 3 == 0)
    f.sprig(110 - 43 * t, 210, 1.54, 126 + 3 * sin(t), False)
    specks(t, 481, 47)


def koi(x, y, z, angle, t, color, seed, shadow):
    # Integrate along the curved spine so the caudal fin follows the turn.
    q = RNG(seed)
    with move(x, y, z, rot=angle):
        cols = ["fff2d6", "ffad33", "f9511c", "efdbad"]
        base = cols[color]
        alphas = [1, 1, 0.95, 0.92]
        tint = ["da2914", "eb4f18", "ffc546", "2c2532"][color]
        pts = [(170, 0)]
        for i in range(1, 40):
            u = i / 39
            a = -0.045 * sin(t) + (0.112 + 0.75 * u**2.2) * sin(4.13 * t - 4.43 * u)
            X, Y = pts[-1]
            pts.append((X - 10.5 * cos(a), Y - 10.5 * sin(a)))

        def at(u, v=0):
            j = clamp(u * 38, 0, 37.999)
            n = int(j)
            x0, y0 = pts[n]
            x1, y1 = pts[n + 1]
            return (
                lerp(x0, x1, j - n) + v * (y1 - y0) / 10.5,
                lerp(y0, y1, j - n) - v * (x1 - x0) / 10.5,
            )

        def width(u):
            h = u / 0.798
            return 52 * max(0.0, 1 - (2 * h - 1) ** 2) ** 0.57 * (1.22 - 0.81 * h) + 7.5

        def points(side):
            return [at(j * 0.02, side * width(j * 0.02)) for j in range(1, 40)]

        p = path([at(0), *points(1), at(0.813), *points(-1)[::-1]])
        tail = path(
            [
                at(0.726, 8),
                at(0.99, 53),
                at(0.96, 23),
                at(0.88),
                at(0.97, -24),
                at(0.986, -49),
                at(0.717, -9),
            ]
        )
        if shadow:
            draw(p, "021926", 0.54, 0, 7)
            draw(tail, "021926", 0.45, 0, 5)
            return
        draw(tail, lin(-226, 0, -85, 0, "fff7c4", tint, base), 0.89)
        for j in range(21):
            h = (j - 10) / 10
            line(*at(0.734, 9 * h), *at(0.882 + 0.098 * abs(h), h * 46), "ffefbc", 1.29, 0.77)
        for side in [1, -1]:
            b = 0.48 + 0.21 * cos(t * 3.41 + side)
            for s, k in [(0.232, 1), (0.511, 0.53)]:
                X, Y = at(s, side * (width(s) - 12))
                with move(X, Y, k, k * side, -side * (12 + 23 * b)):
                    poly(
                        [(0, 0), (-8, 72, -52, 75, -95, 50), (-52, 24, -88, 8, -76, 0)],
                        lin(-13, 72, -35, -3, "ffefae", tint, base),
                        0.88,
                    )
                    for j in range(9):
                        line(-4, 6, -27 - 7 * j, 48 + 7 * sin(j * 0.39), "fff1ca", 1.3, 0.71)
        draw(
            p,
            vert(
                -53,
                56,
                mix(base, "48252d", 0.28),
                base,
                mix(base, "fff9db", 0.64),
                mix(base, "bf742b", 0.44),
            ),
        )
        with clip(p):
            for j in range(9):
                a, b = at(q.uniform(0.14, 0.76), q.uniform(-41, 42))
                c = tint if j % 4 or color < 2 else "332333"
                r = q.uniform(13, 45)
                oval(a, b, r, r * 0.82, c, alphas[color])
                for k in range(9):
                    dot(
                        a + r * 0.89 * cos(k * 0.63),
                        b + r * 0.67 * sin(k * 0.63),
                        r * q.uniform(0.08, 0.34),
                        c,
                        0.94,
                    )
            for j in range(18):
                for k in range(-3, 4):
                    X, Y = at(0.258 + 0.031 * j + 0.01 * (k % 2), k * 13)
                    poly([(X, Y - 6), (X - 9, Y, X, Y + 6)], "fff9d4", 0.39, 1.8)
            glow(28, -37, 118, "fff8cb", 0.36, 0.47)
            dot(121, 1, 26, tint, 0.91)
            poly([at(0.29), at(0.49, 4), at(0.62), at(0.49, -7)], "fff6cf", 0.54)
        for side in (-1, 1):
            xx, yy = at(0.094, side * 34)
            dot(xx, yy, 7, "f2b53f")
            dot(xx + 1, yy, 5.6, "132a32")
            dot(xx + 2, yy - 2, 1.88, "fff7d4")
            poly(
                [at(0.193, side * 7), at(0.221, side * 29) + at(0.176, side * 48)],
                "7b4220",
                0.74,
                2,
            )
            poly(
                [at(0.021, side * 11), at(0.028, side * 27) + at(0.103, side * 55)], base, 0.8, 1.8
            )
        poly([at(0.016, -12), at(-0.012, 0) + at(0.017, 12)], "ac5034", 0.8, 1.9)


@cached
def lilytop(seed):
    q = RNG(seed)
    with move(182, 182):

        def uv(a, k):
            r = k * (155 + 8 * sin(6 * a) + 6 * sin(11 * a + 0.7) + 2 * cos(a * 29))
            return r * cos(a), r * sin(a)

        shape = path([(4, 2)] + [uv(0.16 + 5.98 * j / 139, 1) for j in range(140)])
        draw(shape, rad(38, -48, 216, "91b847", "5cac52", "118466", "075946"))
        draw(shape, "c4e769", 0.82, 1.5)
        with clip(shape):
            for i in range(19):
                r = i * tau / 19
                poly([(0, 0), uv(r - 0.08, 0.51) + uv(r, 0.984)], "e3ed72", 0.613, 1.41)
                for j in range(7):
                    a = uv(r - 0.029, 0.27 + 0.11 * j)
                    b = uv(r + 0.14, 0.48 + 0.11 * j)
                    line(*a, *b, "d2ee92", 1.04, 0.52)
            glow(-111, -50, 148, "b0ce5d", 0.41)
        for i in range(11):
            X, Y = uv(q.uniform(0.52, 5.89), q.uniform(0.09, 0.83))
            f.bead(X, Y, q.uniform(1.41, 6.4))


def pad(x, y, z, angle, n):
    with move(x, y, z, rot=angle):
        dot(14, 18, 152, "011a2d", 0.54, 0, 13)
        lilytop(n, x=-182, y=-182, w=365, h=365, scale=1.32)


def carp(t):
    rect(0, 0, 1600, 900, rad(461, 588, 1136, "449e86", "126563", "063d4c", "032e43"))
    q = RNG(2111)
    for j in range(199):
        X = q.uniform(-51, 1692)
        Y = q.uniform(11, 987)
        oval(X, Y, q.uniform(7, 39), q.uniform(2, 19), "9ccb6a", 0.064)
    for j in range(6):
        glow(1321 - 246 * j + 65 * sin(t + j), 211 + 413 * (j % 2), 452, "78edbc", 0.125)
    for layer in (True, False):
        shoal = [
            (552, 182, 0.68, 196, 7, 39, 1),
            (352, 578, 1.06, 224, -48, 45, 0),
            (-34, 123, 0.52, 184, 26, 52, 2),
            (1502, 748, 0.74, -229, -1, 34, 3),
            (-217, 406, 0.58, 217, -11, 77, 2),
        ]
        for j, (x, y, z, vx, vy, r, c) in enumerate(shoal):
            phase = t * 1.52 + 3.4 * j
            X = x + vx * t
            Y = y + r * sin(phase) + vy * t
            a = degrees(atan2(1.52 * r * cos(phase) + vy, vx))
            koi(X + 19 * layer, Y + 34 * layer, z, a, t * 1.18 + 0.63 * j, c, 42 + j, layer)
    f.C.flush()
    POND.pond(f.ptr(f.A), f.A.shape[1], f.A.shape[0], f.fl(t))
    for j, (x, y, z) in enumerate(
        [
            (1362, 53, 0.91),
            (1600, 211, 1.03),
            (1078, -39, 0.78),
            (1184, 58, 0.56),
            (213, 825, 1.24),
            (370, 926, 1.03),
            (85, 636, 0.84),
            (510, 821, 0.58),
            (28, 91, 1.29),
            (1701, 717, 1.61),
            (1391, 858, 0.65),
        ]
    ):
        pad(x - 36 * t, y + 9 * sin(j + t), z, 33 * j + t * 4, j % 2)
    for j in range(37):
        x = q.uniform(0, 1794) - t * 33
        y = q.uniform(21, 861) + 13 * sin(t + j)
        with move(x, y, q.uniform(0.22, 0.62), rot=64 * j + t * 26):
            poly(
                [(0, 0), (-21, -33, -5, -42, 8, -58), (21, -29, 18, -9, 0, 0)],
                vert(-59, 0, "f56a89", "ffcec8"),
            )
    f.ripple(783, 413, t, 318, 1, "d3ffe1", 0.81, 0.81)
    f.ripple(290, 332, t - 1.82, 196, 0.94, "fffccb", 0.93, 0.54)
    glow(394, 186, 591, "f5ffc4", 0.15)
    caption(t, 3.75, "花港观鱼", 1)


@cached
def walkway():
    q = RNG(4315)
    for j in range(156):
        x = q.uniform(0, 2270)
        f.tree(x, 418, q.uniform(95, 325), "084d47", "99b54a", q)
    for j in range(95):
        x = q.uniform(0, 2200)
        f.foliage(x, 389, 62, "184a36", "87b049", q, 39)
    for i in range(22):
        x = 99 * i
        for j in range(2):
            rect(x + 91 * j, 290, 8, 156, "762829")
            rect(x + 91 * j + 2, 293, 2, 149, "e98250")
        rect(x, 316, 96, 12, "6e271e")
        rect(x, 302, 101, 16, "283936")
        rect(x - 1, 298, 104, 5, "e8d39a")
        for j in range(18):
            line(x + j * 5.5, 305, x + j * 5.5 + 4, 288, "bec4a8", 2.5)
        for j in range(8):
            rect(x + 12 * j, 395, 5, 43, "752020")
        rect(x, 391, 98, 6, "da5827")
        rect(x, 436, 102, 14, "73261c")
        rect(x, 450, 99, 6, "341b19")
    pavilion(1467, 444, 2.37)
    pavilion(271, 445, 1.4)
    for j in range(52):
        x = q.uniform(0, 2200)
        if abs(x - 1460) < 211 or abs(x - 1013) < 147:
            continue
        f.foliage(x, 458, q.uniform(11, 47), "18704a", "afce4a", q, 43)


@cached
def floating(seed):
    q = RNG(seed)
    for j in range(80):
        x = q.uniform(0, 2247)
        k = q.uniform(0.17, 0.48)
        f.pad(x, 140 + 34 * sin(x * 0.008) + j * 0.77, k, q.uniform(-8, 8), j, j % 3 == 1)
        if j % 4 == 0:
            f.lotus(x, 127 + 32 * sin(x * 0.008) + j * 0.65, k * 0.85, j, j % 3 == 2)


def lotus(t):
    sky(t, ("378db1", "b2e1d8", "fff7c5", "fdf5b8"), 487, 219, 61)
    ridges(t, [(250, 128, "81b6af", "daf1bf"), (314, 89, "54897d", "d4e1a6")])
    walkway(x=-83 - t * 52, y=38, w=2240, h=488)
    glow(501, 281, 526, "f6f9b3", 0.31)
    glow(1430, 136, 652, "d5e889", 0.25)
    rect(0, 495, 1600, 426, vert(495, 923, "98c598", "3b9c86", "0b4654"))
    f.water(495, 0.8 * t, 403, 0.64, 0.81, 0, 1.11)
    floating(42, x=-106 - t * 76, y=389, w=2240, h=345)
    f.willow(1889 - 19 * t, -116, -1.28, t, 46, 13)
    f.willow(82 - 61 * t, -147, 0.97, t + 3, 58, 7)
    shimmer(t, 524, 311, 406, 121, 0.81)
    # Focus moves past the petals to the far bank.
    if t < 2.04:
        f.C.flush()
        clear = f.A.copy()
        focus(4.8)
        f.fx.join(
            f.ptr(f.A), f.ptr(clear), f.A.shape[1], f.A.shape[0], f.fl(smooth((t - 0.77) / 1.27)), 0
        )
    q = RNG(324)
    for j in range(26):
        x = q.uniform(-92, 2523) - t * 121
        y = q.uniform(617, 795)
        s = q.uniform(0.43, 0.79)
        if j % 3 == 0:
            f.lotus(x, y - 67, s, t + j, j % 2 == 0)
        f.pad(x, y + 21, s, 5 * cos(t + j), 72 + j, j % 3 == 2)
    x = 874 - 141 * t
    s = 2.27 - 0.177 * t
    y = 668 + 9 * sin(t * 1.7)
    f.lotus(x + 337, y - 46, 1.29, t + 0.65, True)
    f.lotus(x - 321, y - 132, 1.08, t, True)
    f.lotus(x, y, s, t)
    for j in range(12):
        xx = 234 * j - 27 - t * 168
        f.pad(
            xx,
            785 + 71 * sin(j * 1.31) + 4 * cos(t * 1.96 + j),
            1.57 + 0.27 * sin(j + 142),
            sin(j) * 9 + 2 * cos(t + j),
            91 + j,
            j % 2 == 1,
        )
        if j % 2 == 1:
            f.bead(xx + 33, 781 + 71 * sin(j * 1.31) + 4 * cos(t * 1.96 + j), 11, 0.79)
    f.dragonfly(
        x
        - 74
        + 105 * t
        + 133 * sin(t * 1.49)
        - 249 * (1 - smooth(t / 1.7))
        + 527 * smooth((t - 2.7) / 1.93),
        y - s * 179 + 27 * sin(4 * t) - 187 * smooth((t - 3.3) / 1.36),
        1.44,
        t,
    )
    f.lotus(1939 - 169 * t, 904, 1.96, t + 3)
    specks(t, 43)
    caption(t, 4.5, "曲院风荷")


@cached
def wetland():
    q = RNG(837)
    rect(0, 0, 2540, 1960, lin(600, 185, 1200, 1629, "57b0a0", "1a736c", "1f8a7c", "0c535b"))
    for j in range(13093):
        xx = q.uniform(0, 2550)
        yy = q.uniform(0, 1932)
        line(
            xx,
            yy,
            xx + q.uniform(1, 16),
            yy + 0.41,
            "8cd4b6",
            q.uniform(0.4, 1.71),
            q.uniform(0.05, 0.35),
        )

    def island(cx, cy, a, b, rot, style=0):
        with move(cx, cy, 1, rot=rot):
            pts = []
            for j in range(150):
                r = 1 + 0.041 * sin(j * 0.25) + 0.063 * cos(j * 0.176) + q.uniform(-0.019, 0.019)
                pts.append((a * r * cos(tau * j / 150), b * r * sin(tau * j / 150)))
            p = path(pts)
            for x, y, c, w, alpha in [
                (9, 18, "063945", 41, 0.44),
                (8, 11, "0a4b49", 38, 0.54),
                (0, 0, "67a55d", 27, 0.88),
                (0, 0, "afbe54", 11, 1),
            ]:
                with move(x, y):
                    draw(p, c, alpha, w)
            draw(p, "377434")
            for u, v in pts[::2]:
                for j in range(7):
                    dot(
                        u + q.uniform(-22, 24),
                        v + q.uniform(-16, 16),
                        q.uniform(0.71, 4),
                        "b6cd57",
                        q.uniform(0.27, 0.83),
                    )
            pts = []
            for j in range(round(a * b * 0.0098)):
                x = q.uniform(-a, a)
                y = q.uniform(-b, b)
                r = (x / a) ** 2 + (y / b) ** 2
                if r > 1:
                    continue
                k = q.uniform(12, 32) * (1 - 0.6 * r * r)
                if style == 1:
                    k *= 0.54
                pts.append((x, y, k))
            for x, y, k in sorted(pts, key=lambda p: p[1]):
                c = mix(
                    "074c39" if not style else "617e2c",
                    "70ab36" if not style else "a1bd45",
                    q.uniform(0.03, 0.84),
                )
                oval(x + 6, y + 17, k * 1.22, k * 1.05, "083d35", 0.71)
                dot(
                    x,
                    y,
                    k,
                    rad(x - 0.55 * k, y - 0.5 * k, k * 1.31, mix(c, "edeb65", 0.48), c, "124c34"),
                )
                for i in range(8):
                    u = q.uniform(-0.85, 0.51) * k
                    v = q.uniform(-0.93, 0.43) * k
                    dot(x + u, y + v, q.uniform(1.4, 0.29 * k), "e4f57c", 0.21)

    for args in [
        (285, 296, 392, 457, -26),
        (913, 168, 307, 352, -32),
        (1764, 251, 397, 272, 6),
        (2240, 504, 437, 345, -46),
        (1609, 684, 276, 119, 7, 1),
        (1221, 293, 109, 167, 2, 1),
        (703, 795, 384, 173, 19),
        (39, 1046, 191, 342, -40),
        (2054, 1002, 427, 172, -16),
        (1918, 1450, 366, 226, 26),
        (583, 1432, 396, 283, -16),
        (1384, 1643, 206, 318, 44, 1),
        (348, 1830, 346, 96, -15, 1),
        (2493, 1611, 293, 448, -17),
        (905, 1722, 180, 187, 15),
        (872, 1097, 115, 28, 11, 1),
        (1420, 1171, 166, 38, -31, 1),
        (1619, 1268, 86, 33, 17),
        (514, 1109, 132, 38, -14, 1),
        (1991, 773, 121, 45, -16),
        (1369, 629, 44, 36, -8),
        (742, 423, 77, 57, -53),
        (1164, 522, 93, 21, 43, 1),
        (181, 914, 45, 31, 0),
    ]:
        island(*args)
    for x, y, z, ang in [
        (748, 743, 1.11, 13),
        (1814, 954, 0.8, -18),
        (774, 1293, 0.77, -12),
        (1706, 253, 1.29, 12),
    ]:
        with move(x, y, z, rot=ang):
            for j in range(4 if x == 748 else 2 if x == 1814 else 3):
                xx = (j % 2) * 118
                yy = 87 * (j // 2) + 13 * sin(j)
                rect(xx + 12, yy + 32, 104, 64, "16412d", 0.96)
                rect(xx - 36, yy + 14, 106, 44, "ffedcb")
                rect(xx - 44, yy - 24, 123, 61, "223e45")
                rect(xx - 44, yy + 33, 133, 5, "94a49a")
                for i in range(27):
                    line(xx - 43 + i * 5, yy - 24, xx - 43 + i * 5, yy + 31, "768686", 1.65, 0.89)
                rect(xx - 44, yy, 133, 4, "152b35")
                rect(xx - 43, yy, 133, 1.54, "d7d1a0")
                for side in (-1, 1):
                    U = xx + 22 + side * 55
                    poly([(U, yy), (U + side * 11, yy - 26), (U + side * 12, yy + 34)], "38474a")
                    line(U + side * 12, yy + 34, U, yy, "dbdaaf", 2.5)
                for i in range(5):
                    rect(xx - 15 + i * 19, yy + 38, 9, 14, "274747")
            for j in range(23):
                X = q.uniform(-36, 239)
                Y = q.uniform(93, 152)
                if j % 2:
                    Y += 42
                f.foliage(X, Y, q.uniform(8, 29), "20582f", "83ac3c", q, 24)


def skiff(x, y, z, t, rot):
    with move(x, y, z, rot=rot):
        for sg in (-1, 1):
            for j in range(24):
                d = (t * 0.46 + j / 24) % 1
                x0 = sg * (d**0.81 * 98 + 3)
                y0 = -78 + d * 344
                oval(x0, y0, 6 + 12 * d, 2.6, "d9fff2", 0.67 * (1 - d), 1.8)
        oval(6, 12, 38, 107, "083746", 0.92)
        poly(
            [(0, -102), (-31, -73, -51, 18, -18, 95), (17, 95), (51, 18, 31, -73, 0, -102)],
            "71381e",
        )
        oval(0, -5, 26, 81, "d79647")
        for j in range(17):
            line(-19, -54 + j * 8, 19, -54 + j * 8, "814027", 1.7)
        rect(-33, -54, 66, 91, lin(-33, 0, 34, 0, "854124", "ffcb6a", "c8772e", "753617"), 1, 5)
        for j in range(9):
            line(-32, -51 + j * 10, 33, -51 + j * 10, "73392e", 1.24)
        line(-6, 56, -66, 108 + 27 * sin(4 * t), "f6c083", 5)
        dot(-1, 62, 14, "dd4f1c")
        dot(-1, 61, 11, "f8c25b")


def heron(x, y, z, t, ang, shade=False):
    with move(x, y, z, rot=ang):
        c = "fffbe1" if not shade else "27554a"
        for j in (-1, 1):
            phi = t * 7.6 + j * 0.12
            ext = 0.72 + 0.27 * sin(phi)
            with move(0, -11, j * ext, 1):
                poly(
                    [
                        (3, -6),
                        (16, -14, 59, -29, 78, -21 + 8 * cos(phi)),
                        (92, -15 + 8 * cos(phi), 111, -12 + 17 * cos(phi)),
                        (92, 16, 38, 25, 0, 11),
                    ],
                    c,
                )
                poly(
                    [
                        (6, 7),
                        (32, -5, 67, -6 + 6 * cos(phi), 91, -9 + 9 * cos(phi)),
                        (83, 8, 42, 19, 15, 11),
                    ],
                    "153f51",
                    0.23,
                )
                for i in range(11):
                    with move(
                        88 - i * 6,
                        3 + 2.5 * sin(i * 0.31),
                        1,
                        rot=i * 7.28 - 22 + 19 * cos(phi - 0.081 * i),
                    ):
                        poly(
                            [(-14, 3), (-2, -13, 19, -11, 36 - i * 1.4, -8), (28, 4, 8, 8, -14, 3)],
                            c,
                        )
                        line(2, 0, 29 - i, -6, "664632", 1.6, 0.38)
        for s in (-1, 1):
            line(s * 2, 9, s * 4, 51, "263839", 1.67)
        oval(0, 1, 8, 29, c)
        line(0, -3, 1, -36, c, 6)
        oval(1, -32, 6, 8, c)
        poly([(-2, -39), (1, -59), (4, -39)], "ef9e26")


def reed(t):
    k = 0.97 - 0.049 * t
    with move(800, 450, k, k * 0.88, rot=-5 + 2 * t):
        with move(-1262, -1272 + t * 94):
            wetland(w=2540, h=1960, scale=1.26)
            skiff(1195 + 29 * t, 1286 - 91 * t, 0.87, t, 17)
            skiff(1447 + 48 * t, 919 - 4 * t, 0.53, t + 1, 85)
            for j in range(4):
                f.ripple(
                    1061 + j * 116,
                    1078 - j * 51,
                    (t + j * 0.586) % 2.7,
                    73,
                    0.75,
                    "e9fff3",
                    0.81,
                    0.51,
                )
    for sh in (True, False):
        if sh:
            f.C.saveLayer(None, f.sk.Paint(Alphaf=0.3))
        for j in [0, 1, 2, 3, 4, 6, 7]:
            u = 1 + 146 * j + 122 * t + 26 * sin(j + t * 1.4)
            v = 1142 + 101 * abs(4 - j) - t * 293 + 51 * sin(j * 1.45)
            heron(
                u + 46 * sh,
                v + 65 * sh,
                0.49 + 0.12 * (j % 4),
                t * (1 + 0.046 * j) + j * 2,
                23 + 3 * sin(t + j),
                sh,
            )
        if sh:
            f.C.restore()
    q = RNG(445)
    for j in range(177):
        x = q.uniform(581, 1556)
        y = q.uniform(21, 862)
        k = 0.5 + 0.49 * sin(t * 3 + j)
        if k > 0.75:
            oval(x, y, 4.88 * k, 1.5, "fffad1", 1.73 * (k - 0.75))
    rect(0, 0, 1600, 444, vert(0, 432, ("fffad5", 0.48), ("fff5db", 0)))
    glow(142, 146, 698, "fff5ac", 0.34)
    for j in range(7):
        X = 121 + 93 * j - 26 * t
        poly(
            [(X - 75, 0), (X, 0), (X + 422, 895), (X + 231, 897)],
            vert(0, 882, ("fff0a8", 0.14), ("fff3d3", 0)),
        )
    caption(t, 5, "西溪湿地")
