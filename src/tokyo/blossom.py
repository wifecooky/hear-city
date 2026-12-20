"""Spring on Meguro River. A vanishing point under lanterns and flowering branches."""

from city import *
from lettering import location
from contextlib import contextmanager


@contextmanager
def camera(z, cx=800, cy=450):
    with move(cx * (1 - z), cy * (1 - z), z):
        yield


def name(t, start, word, season, duration=4.35):
    a = e(t, start + 0.07, start + 0.64) * (
        1 - e(t, start + duration - 0.65, start + duration - 0.09)
    )
    location(word, season, a)


def sakura(x, y, k, rot=0):
    with move(x, y, k, rot=rot):
        for i in range(5):
            with move(rot=i * 72):
                poly(
                    [
                        (0, 1),
                        (-23, -12, -14, -28, -4, -29),
                        (0, -24),
                        (4, -29),
                        (16, -28, 22, -10, 0, 1),
                    ],
                    vert(-30, 0, "fffbe1", "ffd6d6", "ef879f"),
                )
                line(0, 0, -3, -14, "df7583", 0.86)
                dot(-3, -14, 1.53, "fcbd68")
                dot(2, -10, 1.7, "fff598")
        dot(0, 0, 2, "ffd57b")


@lru_cache(9)
def bath(i):
    r = random.Random(i * 1781)

    def gen():
        for j in range(85):
            x = r.gauss(123, 51)
            y = r.gauss(103, 31)
            if x < 10 or x > 236 or y < 11 or y > 182:
                continue
            cc = r.choice(
                [
                    "e5839b",
                    "f2a4af",
                    "ffe0d3",
                    "ffa3a9",
                    "ffd1cd",
                    "ffcccb",
                    "fff6df",
                    "fff4e5",
                    "ffdfdf",
                ]
            )
            dot(x, y, r.uniform(9, 24), cc, 0.83)
        for j in range(65):
            x = r.uniform(15, 229)
            y = r.uniform(48, 162)
            k = r.uniform(0.11, 0.41)
            if ((x - 121) / 111) ** 2 + ((y - 104) / 61) ** 2 < r.uniform(0.94, 1.4):
                sakura(x, y, k, j * 35)

    return plate(250, 204, gen)


def bough(x, y, k, i=0):
    with move(x, y, k):
        cs = "54303e"
        for n in range(5):
            v = n * 73
            curve(
                [(0, 52), (48, -24, 95, -18, 197 + v, -53 + 18 * n)], cs, 11 - n * 1.8
            )
            curve([(95, -13), (113, -22, 171 + v, -105 + 25 * n)], cs, 3.4)
            curve(
                [(137 + v * 0.44, -47 + 13 * n), (246 + v * 0.56, 47 + 17 * n)], cs, 3
            )
        for j in range(9):
            px = (j * 94) % 426
            py = 47 * cos(7.21 * j + i)
            blit(bath((j + i) % 8), px - 76, py - 118 + 13 * i)
        for j in range(11):
            sakura(58 + j * 38, sin(j * 4) * 43 + 24, 0.42 + 0.27 * cos(j), 43 * j)


def petal(x, y, k, ang, shade="ffe9dd", alpha=1):
    f = 0.64 + 0.33 * cos(ang * 0.028)
    with move(x, y, k, k * f, rot=ang):
        leaf = [
            (-13, 0),
            (-8, -10, 6, -15, 13, -4),
            (9, -1),
            (14, 2),
            (11, 11, -4, 12, -13, 0),
        ]
        poly(leaf, lin(-9, 0, 8, 5, "ef9ba8", shade, "fff9e9"), alpha)
        poly(
            [(-13, 0), (-6, 4, 5, 2, 9, -1), (14, 2), (10, 10, -4, 12, -13, 0)],
            "f69aaa",
            alpha * 0.35,
        )
        curve([(-10, -0.5), (-3, 3, 5, 0)], "f6a4a4", 0.85, 0.69 * alpha)
        curve([(-6, -6), (7, -14, 13, -4)], "fffbe9", 1.08, 0.77 * alpha)


def petals(t, n=64, near=False):
    r = random.Random(443 + (3 if near else 0))
    for j in range(n):
        k = r.uniform(0.21, 0.82) if not near else r.uniform(0.85, 1.74)
        ph = t * r.uniform(1.3, 2.34) + j * 2.73
        gust = 19 * sin(0.98 * t + 0.63 * j)
        x = (
            r.uniform(0, 1820) + t * (39 + 51 * k) + 42 * k * sin(ph) + gust
        ) % 1810 - 104
        y = (
            r.uniform(0, 1080)
            + t * (35 + 39 * k)
            + 16 * sin(1.38 * ph)
            + 5 * cos(ph * 1.7)
        ) % 1060 - 80
        angle = (
            83 * cos(ph + 0.29)
            + j * 189
            + 21 * sin(ph * 0.52)
            + t * (19 if j % 5 else 82)
        )
        petal(
            x,
            y,
            k,
            angle,
            ("ffc2cc", "ffe4de", "fff6e9")[j % 3],
            (0.65 if near else 0.89) + 0.10 * cos(ph),
        )


def bonbori(x, y, k, ang):
    with move(x, y, k, rot=ang):
        line(0, -12, 0, 8, "3b2841", 2)
        glow(0, 26, 88, "ff8d78", 0.66)
        poly(
            [(-26, 2), (26, 2), (14, 50), (-14, 50)],
            vert(0, 53, "ff566c", "ffb8c3", "ffebbc"),
        )
        for j in [-1, 0, 1]:
            line(j * 19, 2, j * 10, 48, "d76e75", 1.4, 0.6)
        rect(-28, -2, 56, 6, "5d2846", 1, 2)
        rect(-16, 48, 32, 5, "6f3241")
        bloom(0, 23, 8, "fff3d9", "ffaa6c")


@lru_cache(1)
def meguro():
    def bg():
        r = random.Random(8)
        rect(0, 0, 1600, 900, vert(0, 545, "43659b", "e9a7b6", "ffddaf"))
        for j in range(35):
            x = j * 50
            y = r.randint(198, 367)
            rect(x, y, 48, 550 - y, "705776", 0.62)
            for q in range(6):
                for i in range(3):
                    rect(
                        x + 4 + i * 13,
                        y + 14 + 19 * q,
                        8,
                        10,
                        "ffd392",
                        0.83 if r.random() > 0.47 else 0.28,
                    )
        glow(738, 284, 353, "ffdb99", 0.76)
        rect(0, 479, 1600, 430, vert(479, 899, "ffb995", "ca8ba4", "63638a", "153e61"))
        for j in range(550):
            x = r.randint(0, 1600)
            y = r.randint(481, 898)
            oval(
                x,
                y,
                r.uniform(5, 48),
                r.uniform(0.5, 3.1),
                "ffafae" if j % 2 else "734971",
                r.random() * 0.38,
            )
        for side in (1, -1):
            with move(800, 0, side, 1):
                poly(
                    [(120, 399), (851, 142), (851, 868), (122, 527)],
                    lin(99, 451, 700, 600, "b27279", "51374e", "32263a"),
                )
                for j in range(6):
                    line(130, 409 + j * 19, 911, 384 + j * 93, "947280", 2, 0.46)
                for j in range(32):
                    s = j / 32
                    x = 115 + 772 * s * s
                    line(
                        x,
                        420 - 40 * s * s,
                        x + 21 * s,
                        505 + 350 * s * s,
                        "886175",
                        0.66 + s * 2.7,
                        0.42,
                    )
                for j in range(19):
                    d = 0.13 + ((j + 0.5) / 18) ** 1.94
                    x = 127 + 681 * d
                    y = 404 - 44 * d
                    with move(x, y, d * 1.36):
                        line(0, 0, 42, -328, "4e2c3f", 38)
                        curve(
                            [(27, -124), (7, -223, -84, -204, -171, -275)], "5b3040", 24
                        )
                        curve(
                            [(49, -231), (-165, -255, -118, -413, -286, -368)],
                            "503244",
                            14,
                        )
                        curve(
                            [(0, -19), (-138, -116, -232, -109, -262, -51)],
                            "5d3246",
                            10,
                        )
                        for q in range(8):
                            xx = -312 + q * 34
                            yy = -201 + 127 * sin(q * 3 + j * 1.61)
                            blit(bath((q + j) % 8), xx - 70, yy - 104, 252, 202)
                        for q in [0, 1]:
                            blit(
                                bath((j + q) % 8),
                                -280 + q * 159,
                                -202 + q * 54,
                                237,
                                180,
                            )
                    line(x, y - 14, x, y - 95 * d, "552436", 4 + 5 * d)
                for q in range(3):
                    line(97, 417 - q * 11, 885, 380 - q * 67, "643346", 4 + q)
                curve([(67, 390), (447, 375, 898, 200)], "4f253d", 4)
                for j in range(15):
                    u = ((j + 0.5) / 15) ** 1.44
                    x = 67 + 831 * u
                    bonbori(x, 390 - 30 * u - 160 * u * u, 0.36 + 1.25 * u, -3 * sin(j))
                for j in range(300):
                    d = r.random()
                    x = 94 + 782 * d
                    y = 506 + 344 * d
                    oval(
                        x - r.random() * 110,
                        y + r.uniform(-6, 52),
                        3 + 15 * d,
                        1 + 2 * d,
                        "f1b4b5",
                        r.random() * 0.45,
                    )
        with move(803, 470):
            p = [
                (-344, -12),
                (344, -12),
                (344, 99),
                (238, 57, 180, 4, 0, 8),
                (-152, 4, -235, 53, -344, 98),
            ]
            poly(p, vert(-8, 95, "df452f", "85233c", "5c203b"))
            curve([(-348, 87), (-122, -22, 122, -22, 348, 87)], "481e3e", 8)
            for x in range(-348, 349, 15):
                line(x, -55, x, -7, "9e2836", 7)
                if x % 5 == 2 and (x + 348) % 75 == 0:
                    rect(x - 6, -63, 13, 61, "d9392b")
                    dot(x, -64, 8, "472e43")
            for h in (-56, -37, -12):
                line(-366, h, 366, h, "da382e", 9)
                line(-366, h - 4, 366, h - 4, "ffb980", 2)
            for x in (-317, 312):
                rect(x - 6, -132, 12, 74, "432844")
                rect(x - 15, -143, 30, 31, "ffeb8c", 1, 3)
                poly([(x - 22, -144), (x, -164), (x + 22, -144)], "4e2840")
                glow(x, -126, 82, "ffcb77", 0.74)
        for s in (1, -1):
            with move(800 + 812 * s, 54, -s * 0.94, 0.94, rot=6 * s):
                bough(0, -40, 1.36, 1)
        for side in (-1, 1):
            with move(800, 0, side, 1):
                for h in range(6):
                    d = (h + 1) / 6
                    x = 315 + 492 * d
                    y = 400 - 79 * d
                    blit(bath(h), x - 95 * d, y - 13 * d, 206 * d, 127 * d)
                for j in range(18):
                    x = 369 + 27 * j
                    line(x, 343 - j * 2, x + 14, 444 - j * 4, "311d32", 3, 0.56)
                    for m in range(4):
                        dot(x + 16 + m * 3, 343 - 2 * j + m * 19, 6, "c44d6b", 0.51)
        glow(810, 220, 406, "fff3a8", 0.17)

    return plate(1600, 900, bg)


def river(t, close=False):
    z = 1.38 if close else 1 + 0.103 * e(t, 0, 5.6)
    with camera(z, 784, 461):
        blit(meguro(), 0, 0)
        with clip(path([(17, 902), (674, 514), (778, 481, 939, 501), (1584, 902)])):
            mirror_water(meguro(), t, 484, 420, 0.31, 1.05, 1.7)
            for side in (-1, 1):
                for j in range(45):
                    y = 633 + j * 5.9
                    x = (
                        804
                        + side * (317 + 0.07 * j)
                        + sin(j * 3.117 + t * 3) * (3 + 0.32 * j)
                    )
                    oval(
                        x,
                        y,
                        6 + (15 + 7 * cos(0.53 * j + 2 * t)) * j / 54,
                        1.3,
                        "ffaf79",
                        0.24 + 0.18 * sin(t * 1.9 + j),
                    )
        for x in (486, 1115):
            glow(x, 346, 65, "ffdc7c", 0.31 + 0.08 * sin(t * 1.63 + x))
        r = random.Random(971)
        for j in range(155):
            u = r.random()
            x = r.uniform(700 - 740 * u, 904 + 765 * u)
            y = 489 + 425 * u
            x += sin(1.54 * t + j * 2.2) * 21
            a = 0.29 + 0.27 * sin(t * 2 + j)
            oval(
                x,
                y + 1.6 * sin(t * 2 + j),
                3 + 23 * u,
                0.6 + 2.5 * u,
                "ffdbc1" if j % 3 else "f9758e",
                a,
            )
            if j % 3 == 0:
                oval(x + 8, y + 2, 5 * u + 1, 1.9 * u + 0.33, "fff3e5", 0.88)
        for side in (-1, 1):
            for h in range(8):
                dd = 0.19 + h * 0.105
                for m in range(16):
                    x = (
                        800
                        + side * (95 + 668 * dd)
                        + sin(1.9 * t + 2 * m + h) * 21 * dd
                    )
                    y = 487 + 335 * dd + 6 * m
                    oval(
                        x,
                        y,
                        4 + dd * (5 + 10 * sin(t * 3 + m)),
                        1.5,
                        "ffab85" if m % 3 else "fff4ac",
                        0.64 * (1 - m / 17),
                    )
        for j in range(15):
            x = 794 + 31 * sin(j * 22 + t)
            y = 500 + j * 24
            glint(x, y, 0.47 + 0.33 * cos(t * 2.13 + j), 0.85)
    for side in (-1, 1):
        with move(
            800 + side * (876 + 12 * t),
            101 + 8 * cos(t),
            -side * 1.08,
            1.08,
            rot=side * (2 * sin(t) - 6),
        ):
            bough(0, 4, 1.03, 1 if side == 1 else 2)
    glow(1084, 168, 509, "ffc278", 0.22)
    petals(t)
    if not close:
        petals(t, 13, True)
        name(t, 1.06, "目黑川", "春", 2.93)
