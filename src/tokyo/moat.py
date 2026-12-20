"""Chidorigafuchi. One stroke, one rigid oar, two hand positions."""

from blossom import *
from faces import face


def grove(x, y, r, c, seed):
    # Layered spring foliage; independent seed so the blossom banks stay put.
    rng = random.Random(seed)
    lit = mix(c, "cad865", 0.37)
    base = mix(c, "1d5161", 0.38)
    oval(x, y, 0.93 * r, 0.92 * r, vert(y - r, y + r, lit, c, base))
    for j in range(28):
        a = TAU * j / 28
        R = r * rng.uniform(0.67, 0.89)
        x0 = x + R * cos(a)
        y0 = y + R * sin(a)
        size = r * rng.uniform(0.13, 0.28)
        col = mix(base, lit, 0.46 - 0.36 * sin(a) + rng.uniform(-0.17, 0.16))
        dot(x0, y0, size, col)
        for n in range(6):
            b = rng.uniform(0, TAU)
            dot(
                x0 + 0.93 * size * cos(b),
                y0 + size * sin(b),
                0.28 * size,
                mix(col, lit, rng.uniform(0.0, 0.65)),
                0.86,
            )
    for j in range(63):
        a = rng.uniform(0, TAU)
        d = r * rng.uniform(0.1, 0.9)
        oval(
            x + d * cos(a),
            y + d * sin(a),
            0.082 * r,
            0.043 * r,
            lit if j % 4 else base,
            0.3,
        )


@lru_cache(1)
def bank():
    def paintbank():
        r = random.Random(2913)
        rect(0, 0, 1600, 900, vert(0, 440, "298eae", "92d9dd", "fff5cb"))
        clouds(4)
        for j in range(18):
            x = 90 * j - 27
            y = 80 + r.random() * 182
            rect(x, y, 88, 288, "98b7be")
            for i in range(12):
                rect(x + 6, y + 15 + i * 17, 70, 9, "628ea8", 0.58)
        for i in range(3):
            line(1051, 40 + 56 * i, 1051, 200, "cc7762" if i % 2 else "efe3ce", 6)
        for j in range(10):
            grove(
                530 + j * 48,
                168 + 27 * sin(0.37 * j),
                80 + 14 * cos(2 * j),
                "3d7757",
                310 + j,
            )
        for j in range(31):
            x = 302 + 18 * j
            y = 122 + 25 * cos(j * 0.74)
            for i in range(3):
                grove(
                    x + r.uniform(-31, 31),
                    y + r.uniform(-19, 38),
                    r.uniform(19, 53),
                    r.choice(["407461", "578c58", "386951"]),
                    j * 3 + i,
                )
        for j in range(71):
            x = r.uniform(0, 1600)
            grove(
                x,
                264 + 38 * sin(0.008 * x),
                r.uniform(54, 112),
                r.choice(["22665a", "2e7465", "134d56", "5e8e5b"]),
                105 + j,
            )
        poly(
            [
                (-20, 194),
                (323, 255, 588, 376, 793, 360),
                (1142, 350, 1211, 168, 1648, 185),
                (1625, 494),
                (-25, 459),
            ],
            vert(213, 477, "304f49", "68a351", "bcbd54", "4b8057"),
        )
        for j in range(58):
            x = j * 31 - 56
            y = 402 - 93 * abs(x / 800 - 1) ** 1.8 + 9 * sin(4 * j)
            z = 0.25 + 0.71 * abs(x / 825 - 1)
            for d in (-1, 1):
                curve(
                    [
                        (x, y),
                        (
                            x - 18 * z,
                            y - 41 * z,
                            x + 57 * z * d,
                            y - 137 * z,
                            x + d * 121 * z,
                            y - 129 * z,
                        ),
                    ],
                    "543640",
                    z * 13,
                )
            for h in range(7):
                X = x - 113 * z + r.uniform(-97, 103) * z
                Y = y - z * (207 + r.uniform(-61, 88))
                blit(bath(r.randrange(8)), X, Y, z * 216, z * 164)
        rect(0, 399, 1600, 510, vert(391, 892, "84bf9a", "49a7a2", "127e85", "15536d"))
        for j in range(248):
            y = r.uniform(399, 541)
            x = r.random() * 1600
            oval(
                x,
                y,
                63,
                3.2,
                r.choice(("527d6e", "155c5c", "ffbcbd", "cce3c8")),
                0.32 * (554 - y) / 166,
            )
        for side in [-1, 1]:
            with move(800, 0, side, 1):
                poly(
                    [
                        (203, 398),
                        (330, 384, 635, 342, 816, 308),
                        (850, 513),
                        (636, 446, 398, 440, 203, 398),
                    ],
                    vert(323, 475, "96b44a", "729d45", "447e55"),
                )
                for i in range(144):
                    x = r.uniform(261, 859)
                    y = 391 + 0.000229 * (x - 234) ** 2
                    oval(
                        x, y, 23, 11, r.choice(("276653", "4c9051", "749b4c", "79a333"))
                    )
                for j in range(8):
                    x = j * 83 + 300
                    d = (x - 242) / 588
                    y = 393 + 68 * d * d
                    with move(
                        x, y, -0.25 - 0.58 * d, 0.25 + 0.58 * d, rot=6 * (j % 3 - 1)
                    ):
                        curve([(0, 0), (-9, -148, -49, -122, -155, -193)], "4a3543", 16)
                        for n in range(4):
                            curve(
                                [(-39, -112), (-65, -140, -114 + 62 * n, -219)],
                                "67454a",
                                9,
                            )
                            blit(
                                bath(n + 1),
                                -264 + 76 * n,
                                -341 + 73 * cos(j + n),
                                259,
                                208,
                            )
        for j in range(1380):
            y = r.uniform(414, 910)
            x = r.uniform(0, 1600)
            d = (y - 385) / 500
            if y < 411 + 0.00014 * (x - 800) ** 2:
                continue
            c = r.choice(("ffefe8", "fbaeb7", "fff7bd", "bfd8c7", "a5dfd0"))
            if abs(x - 800) > 380 and j % 3 == 0:
                oval(x, y, 27 + 31 * d, 3, "ffb9ca", 0.19)
            oval(x, y, d * r.uniform(1.7, 12), 0.27 + d * 2.8, c, r.uniform(0.41, 0.87))
        glow(409, 263, 394, "fff4b3", 0.61)

    return plate(1600, 900, paintbank)


def state(t):
    # Free glide between drives. Hands draw towards the torso as the blades move aft.
    p = (t / 1.75 + 0.058) % 1
    x = 499 + 191 * t - 14.5 * cos(TAU * (p - 0.02))
    y = 651 + 4 * sin(t * 3.18)
    a = cos(TAU * p)
    lift = max(0, -sin(TAU * p))
    return x, y, a, lift


def rower(x, y, flip, j, t, slope):
    c = ("1a5d80", "c3433e")[j]
    with move(x, y, flip, 1, rot=slope):
        poly(
            [(-43, 87), (-56, 10, -32, -4, 3, -4), (41, 1, 44, 25, 58, 99)],
            lin(-30, 22, 33, 81, c, "103255" if not j else "832539"),
        )
        with move(0, -31, 0.497, rot=3 * cos(t * 3 + j)):
            if j:
                oval(-36, -12, 47, 92, "342039")
                face(1, t - 1.61, 0, 0.7, 0.84, True, True)
                bloom(-17, -46, 15, "ffbe41", "ff841e")
            else:
                head(t, 0, True, 1, 0.79)
        curve([(-17, 11), (13, 29, 35, 9)], ivory, 7, 0.83)
        if j:
            curve([(-26, 21), (-9, 57, 17, 56)], "e26953", 20)
            line(12, 56, 23, 57, "ffc193", 12)
            oval(27, 57, 8, 6, "ffe0b0")
            for z in range(3):
                line(26 + z * 3, 56, 26 + z * 3, 60, "d7896a", 0.84)
            curve([(-30, 20), (-17, 53, 11, 53)], "ffb078", 1.8)
        else:
            for i in range(7):
                dot(-20 + 18 * (i % 3), 18 + i * 7, 2.5, "ffefcd")


def hardware(t, side):
    _, _, a, lift = state(t)
    # Project the near and far sweeps around their own locks. Both inboard ends
    # rise during the catch. Feathering happens only after the blades lift.
    pivot = (2, -34) if side == 1 else (0, -73)
    dx = 142 * a
    dy = 108 - lift * 52 - 8 * a * a if side == 1 else -17 - 22 * lift + 4 * a * a
    x, y = pivot
    ratio = 0.334
    return pivot, (x - dx * ratio, y - dy * ratio), (x + dx, y + dy)


def shaft(t, side):
    pivot, H, B = hardware(t, side)
    lift = state(t)[3]
    X, Y = pivot
    bx, by = B
    high = side == 1
    seg(H, B, "663d36", 8.1)
    seg((H[0], H[1] - 1.5), (bx, by - 1.5), "efad58", 4.6)
    A = (lerp(X, bx, 0.68), lerp(Y, by, 0.68))
    length = hypot(bx - A[0], by - A[1])
    k = 1 - 0.48 * e(lift, 0.13, 0.81)
    if not high:
        # At the far gunwale the foreshortened blade turns edge-on.
        k *= 0.29 + 0.60 * e(abs(bx - X), 6, 96)
        wet = 1 - e(lift, 0.025, 0.36)
        oval(bx, by + 1, 25, 3.1, "114f59", 0.47 * wet)
        curve(
            [(bx - 27, by + 1), (bx - 7, by - 6, bx + 18, by - 1)],
            "fff8d8",
            1.6,
            0.77 * wet,
        )
    with move(*A, max(3, length) / 48, k, rot=degrees(atan2(by - Y, bx - X))):
        p = [
            (0, -3),
            (13, -4, 18, -11, 43, -10),
            (51, -9, 51, 9, 43, 10),
            (20, 11, 12, 5, 0, 3),
        ]
        poly(p, vert(-10, 9, "fff3b9", "f7ab47", "99452c"))
        curve(p, "93492e", 1.8, 0.91)
        curve([(0, -1), (24, -2, 41, -5)], "ffebb5", 1.9)
        curve([(8, 1), (22, 2, 40, 5)], "bd632a", 1.2, 0.9)
    if high:
        line(X - 10, Y, X + 12, Y, "4c3c37", 6)
        dot(X, Y, 7, "57382d")
        ring(X, Y, 6, "f8d5a1", 2)
        dot(X, Y, 2.4, "ffe3a2")
        a = 1 - e(lift, 0.02, 0.29)
        wet = 0.5 + 0.5 * sin(3.6 * t + 0.34) ** 2
        # The reflection meets the blade at contact. The wake stays on
        # the water while the blade travels above it on the return stroke.
        for m in range(8):
            z = m / 8
            u = bx + z * (9 * cos(1.84 * m + 4.2 * t) - 0.19 * (bx - X))
            oval(
                u,
                by + 3 + m * 2.33,
                10 - 6 * z,
                0.93,
                "c8833e" if m % 3 else "ffd899",
                0.51 * (1 - z) * a,
            )
        oval(bx, by + 2, 25, 4.4, "376f75", 0.84 * a)
        for side0 in (-1, 1):
            with move(bx, by, side0, 1):
                curve(
                    [(0, 3), (9, 5, 26 + 6 * wet, 2, 38 + 11 * wet, -1)],
                    "fffcdf",
                    1.37,
                    0.62 * a,
                )
        oval(bx, by + 1, 29, 4.6, "efffea", a * 0.92, 1.7)
        for q in range(5):
            u = (t * 4.2 + q * 0.349) % 1
            dot(
                bx - 17 * u - 5 * q,
                by + 3 - 11 * sin(pi * u),
                1.9 - u,
                "fffedd",
                a * sin(pi * u),
            )
        p = (t / 1.75 + 0.058) % 1
        for q in range(4):
            v = (p - 0.52 - q * 0.051) * 5.8
            if 0 < v < 1:
                when = t - v * 1.75 / 5.8
                sx, sy, _, _ = state(when)
                x0, y0, _, _ = state(t)
                p0 = hardware(when, 1)[2]
                xx = p0[0] + (sx - x0) / 1.24 + 5 * q
                yy = lerp(p0[1] + (sy - y0) / 1.24, 74 + q, v * v)
                oval(xx, yy, 1.6, 2.4, "e2fff9", sin(pi * v) ** 0.4)


def pull(t, side, cx):
    _, (x, y), _ = hardware(t, side)
    shoulder = (cx + side * 10, -94 + side * 3)
    sx, sy = shoulder
    dx = x - sx
    dy = y - sy
    d = hypot(dx, dy)
    h = sqrt(max(0, 47**2 - 0.25 * d * d))
    # Bend down and back. The far shoulder and the grip are behind the coat.
    w = clamp((92 - d) / 75)
    elbow = ((sx + x) * 0.5 + dy * h / d, (sy + y) * 0.5 - dx * h / d)
    ex, ey = elbow
    a, b = ("1c6886", "1a3756") if side == 1 else ("215068", "152c43")
    line(sx, sy, ex, ey, b, 25)
    line(sx, sy - 3, ex, ey - 3, a, 19.5)
    wx, wy = (lerp(ex, x, 0.79), lerp(ey, y, 0.79))
    line(ex, ey, x, y, "e39266", 13)
    line(ex, ey - 2, x, y - 2, "ffcc97", 10)
    line(ex, ey, wx, wy, b, 22)
    line(ex, ey - 2, wx, wy - 2, lin(ex, ey, wx, wy, a, "398198"), 18.7)
    with move(wx, wy, rot=degrees(atan2(y - ey, x - ex))):
        line(-1, -8, -1, 7, "7db5bc", 3)
        line(-5, -7, -5, 5, "184a70", 2)
        dot(-8, -4, 1.65, "ffdd91")
    with move(x, y, rot=8 * side):
        oval(0, 0, 10.2, 8.8, "c9794d")
        oval(0, -1.5, 9.7, 8.3, vert(-9, 7, "ffe3b8", "efa772"))
        for q in range(3):
            xx = 4 * q - 7
            curve([(xx, -3), (xx - 2, 2, xx, 5)], "be714f", 1, 0.69)
        curve([(-4, -6), (4, -11, 7, -3)], "ffe2aa", 4.7)


def craft(t, a):
    poly(
        [(-242, -55), (-66, -91, 111, -86, 248, -47), (11, 20), (-211, 3)],
        vert(-74, 10, "ce803d", "ffcc64", "a85329"),
    )
    curve([(-234, -51), (-95, -86, 164, -84, 250, -48)], "ffefcf", 10)
    for xx in (-143, 49, 141):
        poly([(xx - 24, -73), (xx + 11, -73), (xx + 31, -12), (xx - 23, -11)], "bb7137")
        line(xx - 19, -69, xx + 9, -69, "ffe495", 3)
    rower(-145, -116, 1, 1, t, 2.8 * sin(t * 2))
    cx = 54 - 23 * a
    pivot, H, B = hardware(t, -1)
    seg(H, pivot, "d99943", 6.7)
    dot(*pivot, 5.4, "73513e")
    pull(t, -1, cx)
    rower(cx, -113 + 2 * a * a, -1, 0, t, -12 * a)
    hull = [
        (-243, -54),
        (-95, -25, 123, -23, 255, -48),
        (231, -8, 200, 19, 146, 28),
        (-178, 26),
        (-214, 1, -238, -25, -243, -54),
    ]
    poly(hull, vert(-50, 29, "fff9d9", "ffc254", "db762b"))
    curve([(-239, -53), (-70, -24, 147, -25, 253, -48)], "fff6d9", 12)
    curve([(-215, -12), (51, 5, 212, -9)], "ce6031", 6)
    curve([(-174, 24), (94, 36, 181, 18)], "e4ffda", 4)
    for i in range(8):
        dot(-166 + i * 47, -18 - 4 * ((i - 4) / 4) ** 2, 1.81, "a85b36", 0.7)
    return cx


def boat_reflection(t, a):
    # Reflect this frame's hull and both passengers. Narrow bands sample
    # successively higher rows as the reflected image recedes from the hull.
    def plate_boat():
        with move(300, 224):
            craft(t, a)

    scene = plate(600, 260, plate_boat)
    with move(0, 28, 1, -1):
        y = 0
        while y < 140:
            r = y / 140
            h = 1.05 + 2.82 * r
            wave = sin(y * 0.51 + t * 3.2) + 0.6 * sin(y * 1.7 - t * 4.3)
            dx = (1.5 + 17 * r) * wave
            sy = 252 - y * 1.78 - h * 1.84 + wave * (0.64 + 3 * r)
            if sy > 0:
                alpha = (0.56 - 0.38 * r) * (0.76 + 0.23 * cos(y * 1.91 + 2.6 * t))
                blit(
                    scene,
                    -300 + dx,
                    -y - h,
                    600,
                    h + 0.4,
                    alpha,
                    (0, sy, 600, h * 1.85),
                )
            y += h
    for j in range(23):
        phase = 1.52 * t + j * 1.77
        d = j / 23
        x = 143 * sin(1.31 * j) + 18 * sin(phase)
        y = 31 + 122 * d**1.37 + 1.5 * sin(phase)
        oval(
            x,
            y,
            22 + 18 * cos(phase),
            0.89 + 0.63 * sin(0.56 * phase),
            ("ffe2a1" if j % 3 else "a0ddc8"),
            0.53 - 0.36 * d,
        )
    curve([(-182, 27), (-105, 33, 52, 34, 161, 27)], "115967", 4.3, 0.63)


def skiff(t):
    x, y, a, lift = state(t)
    for lap in range(-1, 3):
        for i in range(5):
            ts = 1.75 * (lap + i * 0.094 - 0.058)
            age = t - ts
            if 0 < age < 1.79:
                ox, oy = state(ts)[:2]
                bx, by = hardware(ts, 1)[2]
                fac = sin(pi * min(1, age / 0.31) * 0.5) * (1 - age / 1.79) ** 1.6
                for r in (0, 1):
                    rx = 13 + age * 98 + 13 * r
                    oval(
                        ox + bx * 1.24,
                        oy + 1.24 * by,
                        rx,
                        rx * 0.169,
                        "e6fff8",
                        0.77 * fac,
                        2.4 - r,
                    )
    with move(x, y, 1.24):
        for n in range(18):
            v = (t * 0.57 + n / 18) % 1
            oval(
                -178 - v * 358,
                24 + 47 * v + 9 * sin(21 * n),
                55 + 48 * v,
                2,
                "d0fff2",
                0.58 * (1 - v),
            )
        oval(5, 32, 217, 11, "123c59", 0.32)
        boat_reflection(t, a)
        shaft(t, -1)
        cx = craft(t, a)
        shaft(t, 1)
        pull(t, 1, cx)
        for n in range(13):
            v = (t + 7 * n / 13) % 1
            oval(
                215 - v * 130,
                2 + 28 * v + 3 * sin(9 * n),
                21 * v,
                2,
                "efffd8",
                0.94 * (1 - v),
            )


def moat(t):
    with camera(1 + 0.048 * t / 3.375, 792, 479):
        blit(bank(), 0, 0)
        with clip(
            path(
                [(-12, 488), (475, 360, 1118, 384, 1612, 484), (1615, 898), (-12, 898)]
            )
        ):
            mirror_water(bank(), t, 422, 289, 0.44, 0.94)
        for j in range(97):
            x = 797 + 763 * sin(51.3 * j) + 16 * sin(t * 2 + j)
            y = 689 + 181 * cos(21 * j)
            oval(
                x, y, 8 + 7 * sin(j * 2.3), 1.8, "ffeeda", 0.24 + 0.22 * cos(t * 3 + j)
            )
            if j % 5 == 0:
                glint(x, y, 0.77 + 0.24 * sin(j), max(0, cos(t * 3 + j)) ** 2)
        skiff(t)
    for side in (-1, 1):
        with move(806 + side * (857 + 24 * t), 67, -side, 1, rot=4 * sin(1.7 * t)):
            bough(0, 0, 1.27, 1)
            # Drooping sprays cover the ends of the close branches.
            for j in range(4):
                x, y = 378 + 22 * j, 126 + 19 * j
                curve([(327, 47), (x - 17, y - 61, x, y)], "69404a", 2.2)
                for q in range(4):
                    sakura(
                        x + 14 * sin(q * 3.4 + j),
                        y - 6 * q,
                        0.45 + 0.36 * cos(1.1 * q + j) ** 2,
                        37 * q + 31 * j,
                    )
    petals(t, 54)
    petals(t, 13, True)
    name(t, 0, "千鸟渊", "春", 3.37)
