from light import *


def leaf(x, y, s, angle, k=0, turn=1):
    # plane leaf viewed as two hinged facets with five palmate veins
    if abs(turn) < 0.02 or s < 0.003:
        return
    with move(x, y, s * turn, s, rot=angle):
        pts = [
            (0, -57),
            (5, -33),
            (11, -20),
            (16, -27),
            (15, -12),
            (23, -11),
            (46, -35),
            (43, -19),
            (49, -17),
            (45, -12),
            (58, -10),
            (38, 1),
            (30, 10),
            (46, 16),
            (41, 20),
            (49, 27),
            (25, 26),
            (19, 31),
            (6, 29),
            (0, 25),
            (-13, 31),
            (-21, 28),
            (-36, 33),
            (-34, 24),
            (-52, 18),
            (-33, 9),
            (-28, 4),
            (-53, -6),
            (-44, -10),
            (-49, -22),
            (-41, -21),
            (-46, -31),
            (-22, -12),
            (-13, -10),
            (-16, -24),
            (-10, -20),
        ]
        rim, hot, base, edge = [
            ("fff494", "fec031", "d55525", "b5431f"),
            ("ffd672", "f69724", "df5929", "ac401e"),
            ("fff8ab", "ffd65e", "f89822", "bc582c"),
            ("ffb147", "f57927", "b43a22", "842834"),
            ("ffdb6e", "ec8e39", "c92e1a", "742832"),
        ][k % 5]
        p = path(pts)
        draw(p, lin(-11, -49, 9, 32, rim, hot, base))
        with clip(p):
            poly([(0, -62), (61, -39), (63, 42), (0, 38), (-2, 11)], edge, 0.16)
            if s > 0.125:
                for j in (-1, 1):
                    for xx, yy in [(43, -31), (44, 24), (13, -22)]:
                        vec = xx * j
                        curve(
                            [(0, 24), (vec * 0.41, 18 + (yy - 19) * 0.55, vec, yy)],
                            rim,
                            1.25,
                            0.9,
                        )
                        if s > 0.25:
                            for i in (1, 2, 3):
                                a = i * 0.192
                                line(
                                    vec * a,
                                    23 + (yy - 23) * a,
                                    vec * a + j * (7 + i),
                                    14 + (yy - 22) * a,
                                    "ffe6a1",
                                    0.66,
                                    0.82,
                                )
                for i in range(5):
                    line(
                        0,
                        -39 + 11 * i,
                        (-1) ** i * (4 + i),
                        -45 + 11 * i,
                        edge,
                        0.62,
                        0.6,
                    )
                curve([(-0.8, -51), (-3, 8, 0, 32)], rim, 1.3, 0.93)
            if s > 0.28:
                for j in range(13):
                    dot(
                        35 * sin(j * 11),
                        7 + 18 * cos(j * 3.7),
                        0.5 + (j % 3) * 0.35,
                        edge,
                        0.39,
                    )
        draw(p, rim, 0.77, 0.75)
        curve([(0, 18), (0, 35, 6, 45, 10, 54)], edge, 2.2, 0.9)
        curve([(0, 19), (1, 39, 6, 43, 11, 54)], rim, 0.86, 0.9)


def drift(t, count=25, near=0.3):
    g = random.Random(4549)
    for j in range(count):
        k = g.uniform(0.53, 1.35)
        a = g.uniform(0, 2 * pi) + (1.84 + g.random() * 0.73) * t
        fall = g.uniform(0, 1240) + 115 * t * k
        x = (
            g.uniform(0, 1980) + 32 * t * k + 64 * sin(a) + 24 * cos(0.4 * a + j)
        ) % 1980 - 160
        y = fall % 1240 - 165 + 18 * sin(2 * a) - 9 * cos(a)
        turn = cos(0.73 * a + 0.7 * sin(a) + 0.7 * j)
        if -65 < x < 1665 and -75 < y < 962:
            r = k * near * (0.94 + 0.19 * sin(a))
            leaf(x, y, r, 39 * sin(a) + 27 * cos(a * 0.35) + j * 35 + 32 * t, j, turn)
    # Two leaves tumbling in front of the longer and cooler background drift.
    if near > 0.2:
        for j in (0, 1):
            u = (t + 0.87 * j) / (5.35 - j * 0.83)
            dx = 1 if j == 0 else -1
            x = 800 + dx * (
                -449 + 325 * u + 131 * sin(7 * u + j) + 58 * cos(13 * u + j)
            )
            y = -183 + 1274 * u + 23 * sin(u * 15)
            if -100 < y < 975:
                leaf(
                    x,
                    y,
                    near * (1.7 + u * 0.48),
                    40 + 119 * u + 49 * sin(11 * u + j),
                    1 + j,
                    cos(u * 9.4 + j),
                )


def leafbridge(t):
    if 4.62 < t < 6.72:
        x = 800 + 800 * (t - 6) + 54 * sin((t - 6) * 7) + 570 * e(t, 6.12, 6.7)
        y = 450 + 161 * (t - 6) - 72 * sin(5 * (t - 6))
        depth = abs(t - 6)
        scale = 0.56 + 1.5 * e(t, 4.66, 5.88) + 45 / (1 + (depth / 0.132) ** 3)
        a = e(t, 5.69, 5.99) * (1 - e(t, 6.04, 6.28))
        blade = 1 - 0.86 * sin((t - 6) * 4.3) ** 2 * (1 - a)
        leaf(x, y, scale, 56 + (t - 6) * 85, 1, blade)
        if a > 0:
            rect(
                0,
                0,
                1600,
                900,
                rad(348, 120, 1448, "fff1a8", "ffc946", "e35d23"),
                0.64 * a,
            )
