"""Ten beats, four connected camera moves. Logical plane 1600 x 900."""

from functools import lru_cache
from math import sin, cos, tau, pi
from contextlib import contextmanager
from random import Random
import ink as f
import aperture
from course import route
import skiff
import banks
from garden_detail import gallery, rock, walkway
import water
from walk import girl, girl_pos
from ink import (
    line,
    poly,
    path,
    clip,
    rect,
    move,
    dot,
    oval,
    vert,
    lin,
    glow,
    mix,
    lerp as L,
    clamp,
    smooth,
    sk,
    text,
)

PAPER = "fff5db"
INK = "173442"
SEAL = "bf4333"


def e(a, b, x):
    return smooth((x - a) / (b - a))


def circ(x, y, r):
    return sk.Path().addCircle(x, y, r)


@contextmanager
def fade(a):
    if a < 0.9999:
        f.C.saveLayerAlpha(None, round(255 * clamp(a)))
    yield
    if a < 0.9999:
        f.C.restore()


@contextmanager
def lens(x, y, s, tx=800, ty=420):
    water.camera = (s, tx - x * s, ty - y * s)
    with move(tx, ty, s):
        with move(-x, -y):
            yield


def motif(x, y, r, col, word):
    rect(x - r, y - r, r * 2, r * 2, col, 1, 3)
    text(word, x, y + 0.58 * r, 1.62 * r, PAPER, True, brush=True)


def caption(t, lo, hi, label):
    a = e(lo, lo + 0.6, t) * e(hi, hi - 0.55, t)
    if a < 0.01:
        return
    with fade(a), move(118, 155 + 8 * (1 - a)):
        rect(-30, -17, 61, 50 * len(label) + 75, "fff3d2", 0.94, 30)
        for k, ch in enumerate(label):
            text(ch, 0, 32 + 50 * k, 42, INK, True, brush=True)
        motif(0, 50 * len(label) + 22, 15, SEAL, "苏")


def foliage(x, y, r, col, lit, seed):
    place = banks.place
    place(crown(col, lit, seed), x - 1.61 * r, y - 1.43 * r, r * 3.22, r * 2.54)


@lru_cache(136)
def crown(col, lit, seed):
    return banks.image(cluster, -161, -143, 322, 254, 1.58, col, lit, seed)


def cluster(col, lit, seed):
    x = y = 0
    r = 100
    a = Random(seed)
    for j in range(22):
        k = a.uniform(-1, 1)
        h = a.uniform(-0.4, 0.5) - 0.45 * (1 - k * k)
        w = a.uniform(0.14, 0.4)
        color = mix(col, lit, clamp(0.18 - h + a.uniform(-0.34, 0.08)))
        oval(x + r * k, y + h * r, r * w, r * w * 0.84, color)
        for i in range(3):
            oval(
                x + r * (k + a.uniform(-w, w)),
                y + (h - 0.4 * w) * r,
                r * w * 0.44,
                r * w * 0.35,
                color,
            )
    # Broken silhouette, small intermittent flecks of light inside the canopy.
    for i in range(32):
        u = a.uniform(-1, 1)
        v = a.uniform(-0.45, 0.56) - 0.4 * (1 - u * u)
        paint = mix(col, lit, min(0.96, max(0, 0.31 - v + a.uniform(-0.28, 0.35))))
        for k in range(7):
            X = u * 98 + a.uniform(-19, 16)
            Y = v * 90 + a.uniform(-10, 17)
            s = a.uniform(1.7, 6.3)
            b = a.choice([1, -1])
            poly(
                [
                    (X - b * 1.5 * s, Y + s * 0.5),
                    (
                        X - b * s,
                        Y - s,
                        X + b * s * 0.61,
                        Y - 0.83 * s,
                        X + b * 1.65 * s,
                        Y - 1.1 * s,
                    ),
                    (
                        X + b * 0.84 * s,
                        Y + 0.26 * s,
                        X,
                        Y + 0.5 * s,
                        X - b * 1.5 * s,
                        Y + s * 0.5,
                    ),
                ],
                paint,
                a.uniform(0.36, 0.96),
            )


def willow(x, y, s, t, night=0, n=13):
    a = Random(86)
    with move(x, y, s):
        poly(
            [
                (-70, 64),
                (173, 3, 390, -8),
                (488, -12, 574, -70),
                (427, 8, 330, 14),
                (142, 44, -44, 129),
            ],
            mix("334f43", "13263a", night),
        )
        for j in range(n):
            X = 450 * j / n + a.uniform(-14, 14)
            Y = 68 - X * 0.17
            length = a.uniform(160, 480) - X * 0.23
            c = mix(
                a.choice(["6d984d", "a4b651", "487e55", "346652", "c4c75d"]),
                "143548",
                night * 0.92,
            )
            u0, v0 = X, Y
            for k in range(14):
                v = (k + 1) / 14
                u1 = X + v * (33 * sin(t * 1.64 + j * 0.23 + v) + 34 * v)
                v1 = Y + length * v
                line(u0, v0, u1, v1, c, 1.55)
                side = 1 if (k + j) % 2 == 0 else -1
                dx = (19 + 8 * sin(12 * j + k + t)) * side
                dy = 25 + 8 * cos(k + j)
                poly(
                    [
                        (u1, v1),
                        (u1 + dx * 0.9, v1 + 8, u1 + dx, v1 + dy),
                        (u1 + dx * 0.21, v1 + 18, u1, v1),
                    ],
                    c,
                    0.96,
                )
                u0, v0 = u1, v1


def lamp(x, y, s, t, lit=0):
    with move(x, y, s, rot=2.8 * sin(2.2 * t + x)):
        if lit:
            glow(0, 31, 103, "ffac47", lit * 0.54)
        line(0, -29, 0, 3, "593529", 3)
        oval(
            0,
            31,
            27,
            33,
            lin(
                -29,
                0,
                28,
                0,
                "9b261a",
                mix("f77737", "ffdf76", lit),
                "df4c22",
                "862e20",
            ),
        )
        for k in [-17, -8, 8, 17]:
            poly([(k * 0.6, 5), (k * 1.55, 29, k * 0.6, 57)], "a73516", 0.62, 1.4)
        for i in [1, 60]:
            rect(-15, i - 3, 30, 6, "62332c", 1, 1)
            line(-14, i - 3, 14, i - 3, "ffd374", 1.9)
        line(0, 64, 0, 76, "eb973b", 3)
        poly([(-3, 73), (3, 73), (6, 95), (-6, 95)], "dc5525")
        if lit:
            glow(0, 29, 38, "ffcf5c", 0.55 * lit)


def eaves(x, y, w, h, c, rim):
    # A lifted edge and rows of narrow, overlapping grey tiles.
    with move(x, y):
        poly(
            [
                (-20, 0),
                (17, -0.08 * h, 38, -h),
                (w - 35, -h),
                (w - 30, -0.21 * h, w + 22, -3),
                (w + 16, 5),
                (w * 0.59, 0.32 * h, w * 0.29, 0.3 * h, -19, 7),
            ],
            c,
        )
        line(30, -h, w - 27, -h, rim, 4)
        for xx in range(10, int(w - 2), 15):
            b = xx / w
            line(36 + b * (w - 72), -h + 3, xx, 4 + 8 * sin(pi * b), rim, 1.6, 0.47)
            dot(xx, 7 + 8 * sin(pi * b), 3, c)
        poly([(-17, 5), (w * 0.42, 0.38 * h, w + 18, 1)], rim, 0.91, 2.4)


def house(x, y, w, h, t, d=0, seed=0):
    banks.house(x, y, w, h, t, d, seed)
    if h > 200 and seed % 2 == 0 and seed % 3 != 1:
        lamp(x + w * 0.2, y - h * 0.48, 0.66, t, d)


def shimmer(t, level, night=0, seed=330, n=375):
    a = Random(seed)
    for i in range(n):
        v = a.random()
        y = level + v * 465
        x = a.uniform(-160, 1800)
        ph = t * (1.3 + v) + i * 8
        w = (9 + v * 85) * a.uniform(0.3, 1.4) * (0.78 + 0.28 * cos(ph))
        h = (1.5 + v * 2.7) * a.uniform(0.45, 1.05)
        col = a.choice(("fff9d6", "e2f6d2", "4e9491", "13414e"))
        if night:
            col = mix(col, "214359" if i % 2 else "f5b667", night * 0.67)
        alpha = 0.09 + 0.18 * sin(ph * 0.52 + 0.6) ** 2
        oval(x + sin(ph * 0.71) * v * 20, y + 2 * sin(ph * 0.68), w, h, col, alpha)


def streak(x, y, t, r, c, a=1):
    for k in range(27):
        v = k / 27
        w = r * (0.3 + sin(t * 1.57 + k * 17) ** 2) * (0.4 + v)
        oval(
            x + sin(k * 9 + t * 1.7) * (3 + v * 16),
            y + v * 185 + v * 3 * sin(t * 2 + k),
            w,
            2 + 2.2 * v,
            c,
            (1 - v) ** 0.7 * a * (0.3 + 0.38 * cos(1.4 * t + 45 * k) ** 2),
        )


def top(y):
    return 255 + 157 * (1 - cos(min(1, abs(y - 800) / 510) * pi)) * 0.5


def archpath():
    return (
        [(276, 488)]
        + [(x, top(x) + 47) for x in range(280, 1321, 8)]
        + [(1324, 488), (1028, 488), (1006, 261, 594, 261, 572, 488)]
    )


def bridge(d):
    # Elliptical soffit, stone courses and the sloping parapet.
    c = mix("95a69b", "465574", d)
    edge = mix("ffe7ba", "b3886e", d)
    deep = mix("435961", "192e48", d)
    poly(
        [
            (330, 488),
            (460, 355),
            (800, 275),
            (1125, 367),
            (1270, 488),
            (1001, 488),
            (985, 291, 615, 291, 599, 488),
        ],
        deep,
    )
    poly(archpath(), vert(289, 490, mix("e9d7b6", "817577", d), c, deep))
    with clip(path(archpath())):
        rand = Random(671)
        for i in range(190):
            x = rand.uniform(411, 1188)
            y = rand.uniform(306, 484)
            u = rand.uniform(1, 19)
            poly(
                [
                    (x, y),
                    (x + u, y + 1),
                    (x + 0.45 * u, y + rand.uniform(1, 7)),
                    (x + 2, y + 2),
                ],
                deep if i % 3 else edge,
                rand.uniform(0.05, 0.23),
            )
        for i in range(11):
            y = 302 + i * 19
            line(270, y, 1320, y, deep, 1.5, 0.72)
            for x in range(290 + 21 * (i % 2), 1360, 57):
                line(x, y, x, y + 19, deep, 1.4, 0.65)
                if (x + 13 * i) % 5 == 0:
                    rect(x, y + 1, 52, 15, edge, 0.12)
    for j in range(25):
        p = j * pi / 25
        q = p + pi / 25

        def pt(a, z):
            return (800 + (224 + z) * cos(a), 489 - (167 + z) * sin(a))

        poly(
            [pt(p, 0), pt(p, 21), pt(q, 21), pt(q, 0)],
            mix(c, edge, 0.29 + 0.2 * sin(j * 41)),
        )
        line(*pt(p, 0), *pt(p, 21), deep, 1.8)
        line(*pt(p, 20), *pt(q, 20), edge, 1.7, 0.84)
        line(*pt(p, 3), *pt(q, 3), deep, 2, 0.52)
        line(*pt(p + 0.011, 6), *pt(p + 0.011, 20), edge, 1.2, 0.89)
    for a0, w, col in [(41, 11, deep), (39, 5, edge), (1, 13, deep), (-3, 6, edge)]:
        poly([(x, top(x) + a0) for x in range(287, 1314, 5)], col, 1, w)
    for xx in range(305, 1310, 45):
        y = top(xx)
        line(xx, y, xx, y + 41, c, 12)
        line(xx - 4, y, xx - 4, y + 40, edge, 3)
        if (xx - 305) % 135 == 0:
            line(xx, y - 9, xx, y + 43, deep, 15)
            rect(xx - 10, y - 8, 20, 5, c)
            rect(xx - 11, y - 10, 22, 3, edge)
            dot(xx, y - 16, 7, deep)
            dot(xx - 1.6, y - 18, 5.8, mix(edge, c, 0.37))
            dot(xx - 3, y - 19, 2.2, edge)
        else:
            rect(xx - 7, y - 5, 14, 6, edge)
            rect(xx - 6, y + 4, 12, 3, deep, 0.53)
    rect(773, 289, 54, 13, deep)
    for i in [-1, 0, 1]:
        dot(800 + 14 * i, 295, 3.6, edge)


def river(t, d):
    sky = vert(
        -50,
        460,
        mix("75b9bd", "24365c", d),
        mix("ffe5b0", "bb7374", d),
        mix("fff4d3", "ffc37f", d),
    )
    rect(-420, -420, 2510, 928, sky)
    cx, cy = (1004, 167) if not d else (1159, 123)
    glow(cx, cy, 238, "ffca79", 0.62)
    dot(cx, cy, 45, "fff1bf", 0.96)
    a = Random(975)
    for i in range(21):
        u = a.uniform(-200, 1750) + t * 1.2
        v = a.uniform(85, 315)
        oval(u, v, a.uniform(37, 210), a.uniform(1, 9), "ffffdc", 0.15)
    for i in range(10):
        x = 60 + 167 * i
        yy = 338 + a.uniform(-32, 43)
        rect(x - 65, yy, 159, 176, mix("81aba3", "53526c", d))
        eaves(x - 65, yy, 159, 30, mix("789899", "505069", d), "788d97")
    # The far canal continues through the opening, out of direct sunlight.
    rect(
        505,
        293,
        603,
        150,
        vert(298, 440, mix("b5cfc1", "b27c83", d), mix("ffeabd", "ffb871", d)),
    )
    for j in range(2):
        with move(1600 * j, 0, 1 - 2 * j, 1):
            for i in range(4):
                x = 731 - 56 * i
                h = 33 + i * 17 + j * 7
                c = mix("a6b9a4", "605872", d)
                rect(x - 39, 443 - h, 66, h, mix("f7e3bb", "bb8581", d))
                eaves(x - 39, 443 - h, 66, 13, c, mix("f8e8bd", "d78b65", d))
                for k in range(4):
                    rect(
                        x - 28 + k * 12,
                        449 - h,
                        6,
                        h * 0.4,
                        c if (j + k) % 3 else "ffcd73",
                    )
                line(x - 39, 441, x + 25, 441, c, 5)
            foliage(
                638,
                397,
                41,
                mix("689980", "564760", d),
                mix("a8bb73", "7d6158", d),
                j + 3,
            )
    for i in range(5):
        y = 368 + i * 15
        rect(802 - 2 * i, y, 17 + i * 4, 16, mix("dad2af", "a37566", d))
        poly(
            [(791 - 3 * i, y), (811, y - 9), (831 + 3 * i, y), (812, y + 3)],
            mix("718a7d", "785165", d),
        )
        c = mix("748777", "684b63", d)
        for n in [-1, 0, 1]:
            line(811 + n * (6 + i), y + 3, 811 + n * (6 + i), y + 10, c, 2)
        line(801 - i * 2, y + 10, 821 + i * 2, y + 10, c, 1.5)
        for b in [-1, 1]:
            poly(
                [
                    (811, y - 9),
                    (811 + b * (13 + 2 * i), y, 811 + b * (21 + 3 * i), y - 2),
                ],
                c,
                1,
                1.35,
            )
        line(811, y + 4, 811, y + 9, mix("8f9881", "f5af52", d), 2)
    line(811, 366, 811, 347, "856765", 2)
    for j in (774, 858):
        foliage(j, 439, 25, mix("a0af84", "865c61", d), mix("b7bd89", "a26a5a", d), j)
    poly(
        [(588, 424), (743, 441), (870, 441), (1012, 417), (1008, 449), (588, 450)],
        mix("9ba782", "695168", d),
    )
    rect(
        -450,
        443,
        2600,
        876,
        vert(
            443,
            965,
            mix("fbe6b0", "ffb874", d),
            mix("7fc1ae", "544e70", d),
            mix("2b7478", "122f49", d),
        ),
    )

    def bank(ref=False):
        for j in range(2):
            with move(1600 * j, 0, 1 - 2 * j, 1):
                for i in range(4):
                    x = 600 - 80 * i
                    foliage(
                        x,
                        367 - i * 17,
                        75,
                        mix("3c7564", "23394f", d),
                        mix("acd175", "627172", d),
                        i + 5 * j,
                    )
        bridge(d)
        for j in range(2):
            with move(1600 * j, 0, 1 - 2 * j, 1):
                for i, (x, w, h) in enumerate(
                    [
                        (362, 132, 181),
                        (201, 173, 251),
                        (-19, 226, 325),
                        (-311, 303, 395),
                    ]
                ):
                    house(
                        x, 489, w, h + (j * 31 if i % 2 else -j * 21), t, d, i + 5 * j
                    )
                lamp(358, 360, 0.9, t, d)
                lamp(72, 347, 1.19, t, d)

    with move(0, 489, 1, -0.83), move(0, -489), fade(0.62):
        bank(True)
    rect(
        -450,
        486,
        2500,
        660,
        vert(
            486,
            860,
            (mix("96c8b3", "315373", d), 0.12),
            (mix("155463", "0e2d4d", d), 0.84),
        ),
    )
    ferry = route(t, d)

    for j in (0, 1):
        with move(1600 * j, 0, 1 - 2 * j, 1):
            for x0, y0, r0 in [(81, 608, 57), (340, 548, 21), (496, 480, 15)]:
                streak(x0, y0, t, r0, "ffac4e", d * 0.87 + 0.15)
    streak(848, 458, t, 54, "ffe9a5", 0.59)
    skiff.render(ferry, lamp, fade, True)
    # The bottom step and wet face continue into a subdued reflection.
    poly(
        [(212, 602), (337, 595), (351, 624), (227, 661), (186, 661)],
        mix("415c53", "1b2d48", d),
        0.55,
    )
    for j in range(4):
        line(
            227 - 8 * j,
            620 + 7 * j,
            331 - 9 * j,
            604 + 7 * j,
            mix("81937d", "544f56", d),
            3,
            0.51,
        )
    water.water(444, t, d, ferry)
    bank()
    shimmer(t, 485, d, n=105)
    for j in [0, 1]:
        with move(1600 * j, 0, 1 - j * 2, 1):
            banks.port(d, j)
            for index in range(14):
                xx = 47 + index * 31
                yy = 516 + 0.275 * (472 - xx) + 1.9 * sin(3 * t + index * 3)
                line(
                    xx,
                    yy,
                    xx + 18 + 7 * cos(t * 3 + index),
                    yy - 4,
                    mix("ffeed1", "f6ac72", d),
                    1.4,
                    0.55,
                )
            if not j:
                for index in range(4):
                    xx = 238 + index * 25
                    yy = 619 - 4 * index + 1.4 * sin(3 * t + index)
                    line(xx, yy, xx + 18, yy - 3, mix("ffeed1", "f6ac72", d), 2, 0.54)
            willow(-153, 9, 1.14, t + j, d)
    skiff.render(ferry, lamp, fade, False)
    # Plants next to the window are nearer than the water.
    if t < 12 or t > 41:
        for side in [0, 1]:
            with move(1600 * side, 0, 1 - side * 2, 1):
                for i in range(5):
                    foliage(
                        52 * i,
                        804 + 76 * sin(i * 2 + side),
                        87,
                        mix("143f3e", "13283b", d),
                        mix("68a762", "38576a", d),
                        9 + i,
                    )


def panel(x, y, w, h, flip, t, d):
    ink = mix("31282a", "101e2f", d)
    with move(x, y, flip, 1):
        rect(-w, 0, w, h, ink, 0.33)
        for xx in [-w, 0]:
            rect(xx - 30, 0, 60, h, lin(xx - 30, 0, xx + 30, 0, ink, "6c3b2c", ink))
            line(xx + 23 * flip, 0, xx + 23 * flip, h, "eda867", 3, 0.75)
        for yy in (33, h - 28):
            rect(-w, yy, w, 34, ink)
        for i in range(1, 6):
            xx = -i * w / 6
            rect(xx - 7, 0, 15, h, ink)
            for k in range(6):
                yy = 104 + k * 154
                poly(
                    [
                        (xx, yy - 64),
                        (xx - 39, yy),
                        (xx, yy + 64),
                        (xx + 39, yy),
                        (xx, yy - 64),
                    ],
                    ink,
                    1,
                    9,
                )
                dot(xx, yy, 13, ink)
                dot(xx, yy, 5, "ac7941")
        rect(-37, 426, 56, 103, ink, 1, 6)
        rect(-31, 440, 42, 69, "a4693b", 1, 6)
        dot(-10, 474, 10, "f9c776")


def window(t, d):
    k = e(0.48, 3.98, t) if not d else 1
    shift = 72 + 721 * k + 151 * e(4.6, 7.1, t) if not d else 816
    for i in [-1, 1]:
        panel(800 + i * shift, -61, 810, 978, -i, t, d)
    if t < 6.2 or d:
        y = 733 + 116 * e(0, 5, t) + 174 * e(4.4, 5.8, t) if not d else 816
        rect(-190, y, 2060, 197, vert(y, y + 62, "975130", "693626", "261e23"))
        line(0, y + 10, 1600, y + 10, "ffb360", 3, 0.6)
        if not d:
            with move(1083 + 24 * k, y - 22, 1, 0.35, rot=7):
                silk(0, 0, 167, t, -90)


def silk(x, y, r, t, rot=0, tassel=True):
    with move(x, y, r / 250, rot=rot):
        line(0, 178, 0, 479, "67311e", 32)
        line(-4, 197, -4, 471, "d2894c", 11)
        for yy in [256, 267, 457, 464, 475]:
            line(-14, yy, 14, yy, "ffc577", 5)
        if tassel:
            with move(0, 479, rot=3 * cos(t * 4)):
                line(0, 0, 0, 67, "9b3621", 5)
                dot(0, 37, 13, "e45825")
                for n in range(-4, 5):
                    line(
                        n * 2,
                        60,
                        n * 5,
                        150 + n % 3 * 3,
                        "c83918" if n % 2 else "f78b3a",
                        6,
                    )
                line(-11, 61, 11, 61, "ffc263", 7)
        dot(0, 0, 251, "662e24")
        dot(
            0, 0, 244, lin(-170, -164, 188, 233, "f4dbab", "fff9e7", "fff6db", "f2ce93")
        )
        dot(0, 0, 246, "ce7f39", 1, 5)
        dot(0, 0, 234, "a67539", 0.78, 1.4)
        for j in range(80):
            a = j * tau / 80
            dot(cos(a) * 240, sin(a) * 240, 2, "ba803c", 0.63)


def dawn(t, d):
    zoom = 1.0 + 0.39 * e(2.8, 10.8, t) if not d else 1.13 - 0.13 * e(52, 63, t)
    focus = 743 + 0.48 * (route(t).x - 722) if not d else 800
    with lens(focus, 420 + 0.615 * (route(t).y - 456) if not d else 420, zoom):
        river(t, d)
    window(t, d)


def draw(plan, row, u, t):
    water.aperture = water.left = 0
    if t < 15.34:
        wipe(t)
        caption(t, 5.1, 9.8, "平江河")
    elif t < 33.08:
        garden(t)
    elif t < 50.64:
        painting(t)
    else:
        evening(t)


def lane(t):
    X, Y, q, stop = girl_pos(t)
    with lens(*aperture.sightline(t)[0]):
        rect(-670, -200, 2950, 1320, vert(-50, 550, "a8d3c2", "ffe3a8"))
        rect(-670, 302, 2950, 192, "d8dcca")

        def quay():
            with move(0.45 * (X - 393), 0):
                for i in range(1, 12):
                    house(-615 + 199 * i, 495, 202, 197 + 48 * sin(17 * i), t, 0, i + 7)

        quay()
        rect(-670, 495, 3000, 195, vert(492, 630, "ffe197", "64ada1", "33636b"))
        with move(0, 495, 1, -0.72), move(0, -495), fade(0.51):
            quay()
        ferry = route(t, False, True)
        skiff.render(ferry, lamp, fade, True)
        water.water(495, t, 0, ferry, 685)
        skiff.render(ferry, lamp, fade, False)
        if t >= 11.86:
            water.soften(0.22 + 4.3 * e(13.95, 15.94, t))
        for i in range(11):
            a = -772 + 273 * i
            rect(a, 520, 37, 119, "798986", 1, 3)
            rect(a - 4, 517, 44, 10, "c7bea6")
            rect(a, 527, 8, 77, "bdbea5")
            rect(a + 30, 527, 7, 77, "455751")
            rect(a + 13, 535, 13, 24, "526863", 1, 4)
            line(a + 1, 530, a + 36, 530, "4d5d56", 2)
            line(a + 1, 598, a + 36, 598, "f3dbae", 2)
            poly([(a + 15, 549), (a + 135, 618, a + 288, 549)], "635649", 1, 6)
        rect(-690, 604, 3000, 299, vert(600, 860, "d9cdac", "ccc7aa", "a7a995"))
        for a in range(-772, 2100, 273):
            poly(
                [(a, 604), (a + 29, 605), (a + 115, 647), (a + 60, 640)], "645d49", 0.25
            )
        stone = Random(57)
        for j in range(5):
            y = 621 + 62 * j
            line(-640, y, 1711, y, "908a76", 2)
            for z in range(8):
                x = -524 + 310 * z + 122 * (j % 2)
                block = [
                    (x + 2, y + 2),
                    (x + 309, y + 2),
                    (x + 332, y + 61),
                    (x + 24, y + 61),
                ]
                poly(
                    block,
                    "fff9cb" if stone.random() < 0.5 else "625a39",
                    stone.uniform(0.01, 0.106),
                )
                line(x, y, x + 24, y + 63, "969882", 2.3)
                line(x + 3, y + 1, x + 308, y + 1, "fff2c8", 1.45)
                for _ in range(18):
                    qx = x + stone.uniform(24, 288)
                    qy = y + stone.uniform(3, 59)
                    oval(
                        qx,
                        qy,
                        stone.uniform(1, 9),
                        stone.uniform(0.56, 1.6),
                        "776c50",
                        stone.uniform(0.06, 0.28),
                    )
        for i in range(18):
            if i % 3 == 0:
                foliage(142 * i - 703, 39, 155, "2c765b", "98ad57", i)
        willow(-162, -31, 1.13, t)
        willow(897, -132, 1.04, t + 1)
        oval(X - 62, 696, 149, 14, "455955", 0.25)
        rect(-264, 55, 29, 647, "575b50")
        rect(-331, 229, 168, 66, "31564f", 1, 5)
        rect(-324, 235, 154, 53, "f4e3bc")
        text("平江路", -248, 275, 36, "3b5042", True)
        girl(t, silk)


def wipe(t):
    x = L(2070, -490, e(10.14, 11.91, t))
    if t < 11.91:
        dawn(t, 0)
    if t <= 10.14:
        return
    if t >= 11.91:
        lane(t)
        return
    water.left = max(0, x)
    with clip(path([(x, -10), (2110, -10), (2110, 970), (x, 970)])):
        lane(t)
    # Two sides of a near door jamb hide the cut to the riverside view.
    with move(x, 0):
        rect(
            -257,
            -8,
            518,
            920,
            lin(-257, 0, 261, 0, "301b20", "673927", "482722", "502d25", "281921"),
        )
        for sign in (-1, 1):
            with move(0, 0, sign, 1):
                rect(
                    214,
                    -10,
                    102,
                    930,
                    lin(214, 0, 316, 0, "2d1b1f", "492424", ("603126", 0)),
                )
                rect(
                    186, -10, 29, 930, lin(186, 0, 215, 0, "331b19", "985336", "713e2c")
                )
                rect(
                    161, -10, 21, 931, lin(161, 0, 182, 0, "311617", "9b5130", "321816")
                )
                rect(83, -10, 72, 931, lin(83, 0, 155, 0, "6b3d31", "704232", "472724"))
                line(171, -10, 171, 938, "f8ac62", 3.7, 0.54)
                for j in range(6):
                    v = -123 + j * 212
                    poly(
                        [(6, v + 6), (104, v + 108), (6, v + 208)], "301b1c", 1, 23, 4.8
                    )
                    poly(
                        [(7, v + 1), (108, v + 108), (7, v + 210)],
                        "c37b4d",
                        0.53,
                        3.6,
                        2.2,
                    )
                    dot(13, v + 108, 8, "ca8950", 0.47, 0, 2.5)
                rect(
                    254,
                    -20,
                    91,
                    973,
                    lin(254, 0, 345, 0, ("291a20", 0.41), ("241421", 0)),
                )
        glow(-174, 245, 322, "ffb250", 0.16, 2.2)


def pavilion(x, y, r):
    with move(x, y, r):
        rect(-160, -21, 320, 21, "374f4a")
        rect(-149, -32, 298, 14, "eee0ac")
        for k in range(9):
            line(-157 + k * 37, -20, -157 + k * 37, -3, "adb6a7", 1.1, 0.74)
        for j in [-1, 1]:
            with move(0, 0, j, 1):
                for x0 in range(65, 118, 11):
                    line(x0, -140, x0, -70, "694427", 1.95)
                    for y0 in range(-137, -82, 14):
                        poly(
                            [
                                (x0, y0),
                                (x0 + 5, y0 + 7),
                                (x0, y0 + 14),
                                (x0 - 5, y0 + 7),
                                (x0, y0),
                            ],
                            "57331f",
                            1,
                            1.45,
                        )
                poly([(61, -113), (46, -115, 56, -135, 24, -136)], "833f22", 1, 4.5)
                poly([(62, -102), (41, -112, 50, -133, 23, -132)], "a76033", 1, 2.2)
        for u in [-121, -63, 63, 121]:
            rect(u - 5, -173, 11, 149, "5b372d")
            line(u - 3, -162, u - 3, -30, "c36839", 3)
            rect(u - 10, -39, 20, 8, "9da593")
            rect(u - 8, -46, 16, 7, "354740")
            for n in range(3):
                rect(u - 8 - 4 * n, -129 - 5 * n, 16 + 8 * n, 6, "6f3325")
                line(
                    u - 8 - 4 * n,
                    -124 - 5 * n,
                    u + 8 + 4 * n,
                    -124 - 5 * n,
                    "ffbc63",
                    1.25,
                )
            poly([(u, -123), (u - 28, -147), (u + 28, -147)], "4b362e", 1, 6)
        for u in range(-117, 129, 16):
            line(u, -68, u, -29, "703823", 4)
        line(-131, -69, 131, -69, "ae5735", 9)
        line(-133, -51, 132, -51, "6f4322", 4)
        rect(-139, -167, 280, 27, "753521")
        for u in range(-127, 139, 9):
            rect(u, -159, 5, 10, "efa956")
        for direction in [1, -1]:
            with move(0, 0, direction, 1):
                poly(
                    [
                        (0, -292),
                        (51, -230, 116, -165, 202, -202),
                        (184, -179, 123, -143),
                        (0, -149),
                    ],
                    "25484c",
                )
                for i in range(13):
                    v = i / 12
                    poly(
                        [
                            (0, -289),
                            (123 * v, -151 - 45 * v * v, 188 * v, -158 - 27 * v * v),
                        ],
                        "739389",
                        0.83,
                        2,
                    )
                poly([(0, -296), (47, -246, 117, -161, 201, -201)], "152f3a", 1, 8)
                poly([(0, -293), (47, -239, 117, -158, 201, -197)], "7a9885", 1, 2)
                poly(
                    [
                        (0, -164),
                        (121, -145, 200, -199),
                        (193, -183, 154, -152),
                        (0, -147),
                    ],
                    "19333e",
                )
                poly([(0, -154), (116, -141, 193, -191)], "c38c4b", 1, 2)
                for j in range(24):
                    u = j / 24
                    xx = 232 * u - 39 * u * u
                    yy = -154 + 26 * u - 63 * u * u
                    dot(xx, yy + 3, 3.1, "283838")
                    dot(xx, yy + 3, 1.8, "c18550")
                poly([(185, -194), (194, -211, 209, -202, 206, -226)], "1e383c", 1, 5)
        line(0, -299, 0, -319, "264348", 6)
        dot(0, -302, 10, "395249")
        dot(0, -318, 5, "715331")
        rect(-36, -139, 72, 25, "253438")
        rect(-29, -136, 58, 19, "132b30", 1, 2)
        text("荷风", 0, -120, 18, "f9d282", True, 1, True)


def lotus(x, y, s, t, bud=False):
    with move(x, y, s, rot=1.7 * sin(t * 1.7)):
        if bud:
            poly(
                [(0, 2), (-33, -22, -4, -58, 0, -81), (1, -49, 44, -21, 0, 2)],
                vert(-71, 0, "c72845", "ff9c96", "ffefd0"),
            )
            poly(
                [
                    (-23, -29),
                    (-14, -7, 0, -1),
                    (14, -10, 18, -25),
                    (12, 0, 0, 5),
                    (-17, -2, -23, -29),
                ],
                "668738",
            )
            return
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                for i, (X, Y) in enumerate(
                    [(29, -83), (56, -86), (79, -73), (107, -41)]
                ):
                    col = ["e65068", "d83d60", "f36172", "f58883"][i]
                    pet = [
                        (2, 0),
                        (-24 + X * 0.18, Y * 0.4, X * 0.57, Y * 0.69, X, Y),
                        (X - 6, Y + 22, X + 1, -3, 2, 0),
                    ]
                    poly(pet, lin(0, 0, X, Y, "fbe9a6", "ffe4cb", col))
                    poly(pet, "cc4a56", 0.55, 0.84)
                    for k in range(1, 4):
                        poly(
                            [
                                (X * k * 0.014, -1),
                                (X * 0.55 + 4 * k - 3, Y * 0.26, X - 2 * k, Y + 13),
                            ],
                            "ca4d54",
                            0.5,
                            0.82,
                        )
        poly(
            [(0, -106), (-9, -77, -51, -56, 0, -13), (46, -42, 14, -76, 0, -106)],
            vert(-105, -23, "ea4a65", "ffbcae", "fff3d8"),
        )
        for j in (-1, 1):
            poly([(0, -101), (j * 22, -51, j * 14, -26)], "cf5961", 0.45, 0.9)
        dot(0, -22, 15, "ef9731")
        for j in range(11):
            a = j * pi / 10
            line(0, -11, 26 * cos(a), -21 - 12 * sin(a), "fbd468", 2)
            dot(26 * cos(a), -21 - 12 * sin(a), 2, "ad5c2f")
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                poly(
                    [(-3, -3), (12, -28, 61, -25, 93, -18), (66, -8, 41, 19, -3, -3)],
                    lin(0, 0, 73, -14, "fbbe86", "ffe7c8", "ff7a7f"),
                )
                poly(
                    [(-4, 2), (21, -1, 21, -28, 49, -37), (45, 2, 25, 17, -4, 2)],
                    vert(-36, 5, "ef4864", "ffc8a5", "ffde9b"),
                )
        poly([(-11, 1), (-20, -9, -3, -21, 2, -27), (23, -11, 17, 6, 2, 7)], "ffc495")


def leafpad(x, y, s, seed, t):
    with move(
        x, y + 3 * sin(t + seed), s, s * 0.35, rot=6 * cos(1.7 * seed + t * 0.68)
    ):
        c = ["39917c", "136661", "418d64", "658d42", "145862"][seed % 5]
        p = [(0, 1)]
        for k in range(55):
            a = 2.29 + seed * 0.33 + k * 0.104
            v = 100 + 8 * sin(a * 6 + seed) + 4 * sin(13 * a)
            p.append((v * cos(a), v * sin(a)))
        poly(p, lin(-95, -95, 26, 119, mix(c, "d7e36b", 0.42), c, mix(c, INK, 0.38)))
        poly(p, "e4d779", 0.6, 2)
        for i, j in p[2::4]:
            poly([(0, 0), (i * 0.41 + 12, j * 0.4, i, j)], "f6e79e", 0.35, 1.7)
        dot(0, 0, 7, "d0cd63", 0.7)


def yard(t):
    rect(-920, -500, 3240, 2050, vert(-63, 491, "85c6bf", "e1e6ba", "fce5ae"))
    glow(565, 135, 251, "fff7ba", 0.94)
    dot(565, 135, 53, "fffae3", 0.78)

    def static_bank():
        for j in range(13):
            foliage(
                -463 + 211 * j, 314 + 51 * sin(j * 18), 156, "71a394", "bcca92", j + 100
            )
        gallery()
        for i, (xx, r) in enumerate(
            [(9, 255), (295, 160), (908, 147), (1186, 186), (1544, 270), (1755, 207)]
        ):
            a = Random(602 + i)
            poly(
                [
                    (xx - 47, 446),
                    (xx, 385, xx - 16, 329, xx + 18, 302),
                    (xx + 21, 377, xx + 26, 412, xx + 55, 448),
                ],
                "364b3b",
            )
            for j in range(4):
                u = xx + a.uniform(-125, 125)
                v = 332 - r * 0.3 - a.uniform(-13, r * 0.49)
                poly([(xx, 381), (xx, 314, u, v + 69, u - 6, v)], "364a3f", 1, 11)
                foliage(u, v, r * 0.61, "255f52", "95b950", 4 * i + j)
        for x, y, r in [
            (305, 439, 0.72),
            (487, 428, 0.67),
            (933, 447, 0.96),
            (1280, 453, 1.2),
        ]:
            rock(x, y, r, int(x))
        pavilion(657, 430, 0.83)
        walkway()
        rock(851, 452, 0.45, 851)
        rock(1475, 449, 0.57, 1475)
        rock(194, 482, 1.41, 170)
        rock(1550, 473, 1.31, 131)

    def view():
        if not hasattr(yard, "banks"):
            yard.banks = banks.image(static_bank, -510, -175, 2680, 692, 2.07)
        banks.place(yard.banks, -510, -175, 2680, 692)

    rect(-690, 441, 3100, 1180, vert(439, 987, "8ab8a0", "59a995", "175d64"))
    with move(0, 455, 1, -0.67), move(0, -455), fade(0.57):
        view()
    streak(570, 446, t, 38, "ffdb82", 0.9)
    water.water(455, t, 0, light=563, pond=True)
    view()
    rect(-750, 471, 3040, 568, vert(463, 870, ("aad689", 0.12), ("367876", 0.42)))
    shimmer(t, 462, 0.03, 98, 165)
    a = Random(741)
    for i in range(74):
        x = a.uniform(-310, 1910)
        y = a.uniform(500, 897)
        if abs(x - 680) < 130 and y < 590:
            continue
        s = (0.13 + (y - 500) / 643) * a.uniform(0.64, 1.66)
        leafpad(x, y, s, i, t)
        if i % 6 == 1 and abs(x - 1040) > 165:
            line(x, y, x + 23, y - 135 * s, "547332", 3)
            lotus(x + 23, y - 135 * s, s * 0.48, t, i % 2 == 0)
    willow(-210, -24, 1.19, t)
    rock(12, 695, 2, 111)
    for j, (x, y, r) in enumerate(
        [
            (245, 680, 0.96),
            (91, 827, 1.6),
            (1519, 751, 1.47),
            (1436, 853, 1.72),
            (1261, 815, 1.28),
        ]
    ):
        poly([(x - 65, y + 214), (x + 12, y + 74, x, y)], "355e34", 1, 6)
        lotus(x, y, r * 0.65, t, j in [0, 2])
        leafpad(x - 52, y + 96, r, j * 2, t)
    if t > 25:
        water.soften(5.2 * e(25, 31.62, t))
    poly([(1063, 933), (1046, 757, 1089, 639)], "397245", 1, 7)
    leafpad(1050, 772, 1.33, 6, t)
    leafpad(1186, 709, 1.39, 3, t)
    lotus(1089, 639, 1, t)


def insect(t):
    v = e(27.16, 31.75, t)
    x = L(520, 1093, v) + 65 * sin(v * pi * 3)
    y = L(529, 528, v) - 64 * sin(v * pi * 3.1) * (1 - v) - 30 * sin(pi * v)
    landed = e(31.15, 31.88, t)
    lift = (1 - landed) * 3.3 * sin(13 * t)
    s = 0.74 + 0.25 * v
    with move(
        x,
        y + lift - 4.6 * landed,
        s,
        rot=-6 + 13 * sin(v * tau) * (1 - v) + 2 * sin(4 * t) * (1 - landed),
    ):
        # The two pairs beat out of phase, then settle into a translucent fan.
        for i in (-1, 1):
            for j in (0, 1):
                phase = t * tau * 8.6 - 0.78 * j
                k = sin(phase) * (1 - landed)
                opening = 0.92 - 0.31 * k - 0.27 * k * k
                angle = i * (12 + 22 * j + 6 * k) + 4 * (1 - landed)
                with move(0, 0, 1, i * opening, rot=angle):
                    p = [
                        (0, 0),
                        (8, -3, 26, -16, 39, -15),
                        (53, -14, 45, -6, 41, -5),
                        (31, -1, 10, 0.6, 0, 1),
                    ]
                    poly(p, "fffbde", 0.54)
                    poly(p, "974b2a", 0.87, 0.7)
                    poly([(0, 0), (12, -1, 34, -12, 44, -11)], "a45a36", 0.6, 0.58)
                    for n in range(6):
                        u = 9 + 4.8 * n
                        line(
                            u,
                            -0.247 * u + 1.25,
                            u + 5,
                            -0.272 * u - 3,
                            "af7148",
                            0.6,
                            0.45,
                        )
                        line(u + 5, -0.24 * u + 1, u + 7, -1, "955536", 0.56, 0.36)
                    poly([(34, -14), (37, -14.5, 40, -14)], "992f18", 0.91, 1.45)
        poly(
            [(2, -1), (24, 0.2, 41, -1), (46, -2), (44, 1), (13, 3), (1, 3)],
            lin(0, 0, 44, 1, "9e2d17", "f24d22", "ac2917"),
        )
        for j in range(8):
            a = 7 + 4.6 * j
            line(a, -0.58, a + 0.8, 2 - j * 0.12, "932916", 1)
            line(a + 1, 0, a + 3, -0.2, "ffb352", 0.73, 0.72)
        for i in (-1, 0, 1):
            u = -3 + i * 3.3
            h = 10 + 1.6 * i
            poly(
                [(u, 3), (u - 3, 6), (u - 4 + 6 * i, h), (u - 4 + 6 * i - 1, h + 1)],
                "602f22",
                1,
                0.96,
            )
        oval(0, 0.6, 7.8, 5.2, vert(-5, 6, "ff8a27", "d3391b", "84231a"))
        dot(-8.5, 0.2, 4.4, "542423")
        dot(-9, -0.82, 2.85, "87351e")
        dot(-10, -2, 1.16, "ffe5a3", 0.94)
        line(-2, -2.2, 2.3, -2.7, "ffcb79", 1.1, 0.86)


def garden(t):
    x, y = 800, 410
    if t < 22.08:
        _, (x, y, r, rot) = aperture.sightline(t)
        wall = e(16.12, 17.97, t)
        if wall < 1:
            lane(t)
            if wall > 0:
                before = water.plate()
                water.soften(21.8)
                defocus = water.plate()
        if wall > 0:
            aperture.wall(x, y, r, t)
            if wall < 1:
                water.reveal(before, defocus, x, y, r, wall)
        aperture.rim(x, y, r, t)
        # This same circle frames the view while the wrist is still moving.
        visible = e(15.34, 17.42, t)
        edge = L(0.929, 1, e(16.22, 17.96, t))
        radius = r * edge
    else:
        radius = 1940
    z = e(23, 32.5, t)
    camera = 0.555 + 0.415 * e(16.68, 23.5, t) + 1.92 * e(25, 32.55, t)
    water.centre = (x, y)
    with clip(circ(x, y, radius)), lens(L(763, 1089, z), L(387, 590, z), camera, x, y):
        water.aperture = radius
        yard(t)
        if 27.16 < t < 34.7:
            with fade(e(27.16, 27.7, t) * e(34.55, 33.3, t)):
                insect(t)
    if t < 18:
        with clip(circ(x, y, radius)):
            if visible < 1:
                with fade(1 - visible):
                    silk(x, y, r, t, rot, False)
            aperture.sheen(x, y, radius, t)
        # A narrow overlap keeps the original silk trim intact until the inlay closes.
        a = e(16.2, 16.69, t) * (1 - e(17.63, 18, t))
        if a > 0:
            dot(x, y, (radius + r) * 0.5, "7c4932", a, max(1, r - radius + 1.2))
            dot(x, y, radius + 2, "ecc384", a, 1.6)
            dot(x, y, r - 1.6, "f8ca75", a, 1.6)
    caption(t, 21.05, 25.5, "拙政园")


def desk(t):
    rect(
        -600,
        -265,
        3000,
        1876,
        lin(190, 60, 1228, 795, "5a3329", "ac5a32", "7d3826", "422631"),
    )
    a = Random(1734)
    for i in range(146):
        x = a.uniform(-460, 1610)
        y = a.uniform(-200, 1024)
        poly(
            [(x, y), (x + 120, y + 8, x + 469, y - 14, x + 617, y)],
            "ffc27b",
            a.random() * 0.14,
            a.uniform(1, 3.3),
        )
    for x in [10, 67, 253, 740, 862, 1074, 1544, 1633]:
        poly(
            [(x, -40), (x + 83, -40), (x + 517, 1250), (x + 391, 1250)], "ffd987", 0.148
        )
    for k in range(2):
        y = 210 + 324 * k
        x = 295 - 118 * k
        dot(x + 15, y + 16, 130, "351826", 0.52)
        dot(x, y, 133, "efdfb8")
        dot(x, y, 122, "fff8dc")
        dot(x, y, 119, "356176", 1, 3)
        dot(x, y, 108, "356176", 1, 1.7)
        dot(x, y, 94, lin(x, y - 105, x, y + 105, "a89a7f", "fff2cf", "fffcea"))
        c = ["b63229", "30746b"][k]
        for z in range(19):
            dot(
                x + a.uniform(-39, 36),
                y + a.uniform(-38, 40),
                a.uniform(8, 49),
                c,
                0.48,
            )
        oval(x - 21, y - 38, 19, 7, "fff4da", 0.48)
    with move(1320, 412, rot=16):
        rect(-108, -174, 227, 362, "391b1d", 0.65, 76)
        rect(-120, -190, 224, 362, "243338", 1, 76)
        rect(-104, -174, 192, 330, "566059", 1, 60)
        rect(-98, -167, 180, 319, "1d3034", 1, 58)
        oval(-11, -48, 77, 107, "112029")
        oval(-48, -93, 6, 22, "bee0d9", 0.49)
        line(-156, -184, -154, 307, "3a2018", 16)
        line(-151, -184, -151, 307, "d69c5d", 5)


def brush(x, y, rot):
    with move(x, y, rot=rot):
        poly(
            [
                (0, 0),
                (-11, -18, -29, -39, -14, -78),
                (12, -75),
                (19, -42, 11, -24, 0, 0),
            ],
            vert(-80, -2, "ecd4af", "273038", "101f2b"),
        )
        rect(-17, -162, 33, 88, "232128", 1, 4)
        rect(
            -16,
            -1060,
            31,
            912,
            lin(-16, 0, 16, 0, "613629", "d09549", "b9672c", "643d26"),
        )
        for j in [-149, -140, -84]:
            line(-16, j, 16, j, "fdc567", 3)


def fan_landscape(t):
    # Pigment goes down in the same order as the tip meets the paper.
    silk(800, 420, 302, t)
    with clip(circ(800, 420, 280)):
        if t > 36.1:
            with fade(e(36.1, 37.5, t)):
                oval(
                    809,
                    512,
                    291,
                    87,
                    vert(454, 591, ("6fafa1", 0), ("5faca3", 0.43), ("6dbba4", 0)),
                )
                for i in range(19):
                    x = 560 + ((i * 71) % 429)
                    y = 490 + (i * 43 % 89)
                    oval(x, y, 16 + (i * 41) % 47, 1.59, "327773", 0.69)
        p = e(37.03, 39.65, t)
        qx = 538 + 525 * p
        with clip(path([(331, 127), (qx, 127), (qx, 723), (331, 723)])):
            if t > 37.03:
                poly(archpath(), "59857c", 0.4)
                poly([(570, 486), (596, 258, 1004, 258, 1030, 486)], "25525a", 1, 8)
                poly(
                    [(577, 486), (600, 269, 1000, 269, 1024, 486)], "377277", 0.84, 2.1
                )
                for h, w in [(2, 6), (42, 6), (47, 2)]:
                    poly(
                        [(x, top(x) + h) for x in range(495, 1111, 5)],
                        "253d46",
                        0.97,
                        w,
                    )
                for xx in range(540, 1070, 36):
                    line(xx, top(xx) + 1, xx, top(xx) + 41, "3a5e5c", 5)
                    dot(xx, top(xx), 4.8, "254650")
                poly([(524, 479), (582, 479), (578, 492), (525, 492)], "344d56")
                poly([(1023, 478), (1094, 478), (1090, 492), (1029, 489)], "344d56")
                for x in [545, 1050]:
                    foliage(x, 343, 58, "2f6a61", "afbf61", x)
        if t > 39.4:
            with fade(e(39.4, 40.54, t)):
                dot(910, 219, 31, "e96b3c", 0.86)
                motif(931, 558, 19, SEAL, "夏")
        if t > 35.75:
            with fade(e(35.75, 37.15, t)):
                poly([(636, 727), (702, 632, 685, 552)], "38624d", 1, 4)
                leafpad(629, 577, 0.63, 5, 0)
                leafpad(741, 631, 0.97, 6, 0)
        lotus(685, 552, 0.78, min(34.8, t))
    if 34.55 < t < 37.03:
        v = e(35.05, 36.01, t)
        u = e(35.92, 37.03, t)
        brush(
            638 + v * 43 + u * 105,
            514 + 35 * v - 885 * u - 395 * e(35.05, 34.55, t),
            34 - 9 * v,
        )
    if 36.88 <= t < 41.95:
        v = e(37.03, 39.65, t)
        x = 538 + 525 * v
        y = top(x) + 5 - 713 * e(37.03, 36.88, t)
        k = e(39.65, 40.55, t)
        hesitate = e(40.32, 40.94, t)
        brush(
            L(x, 816, k) + 4 * hesitate,
            L(y, 476, k) - 4 * sin(k * pi) - 8 * hesitate - 835 * e(41.04, 41.94, t),
            27 - 11 * v + 17 * k - 3.2 * hesitate,
        )


def painting(t):
    if t < 35:
        garden(t)
    a = e(33.08, 35, t)
    push = e(34.8, 37.65, t)
    if t > 41.75:
        dawn(t, 1)
        water.rack(6.5, 1 - e(43.8, 47.36, t))
    with fade(a):
        rise = e(41.75, 45.28, t)
        if t < 45.28:
            with move(0, rise * 1310):
                desk(t)
                rect(-100, -265, 1900, 22, "4c2c27")
                line(0, -259, 1600, -259, "c08b53", 3)
        scalar = L(2.89 / 0.78, 1.04, push) + 0.09 * e(43.3, 47.71, t)
        floating = rise * (1 - e(45.08, 47.54, t))
        lower = e(47.88, 50.56, t)
        ox = (
            28 * sin(pi * rise)
            + 11 * sin((t - 42.1) * 2.52) * floating
            + 19 * sin(pi * lower)
        )
        oy = (
            61 * sin(pi * rise)
            - 11 * sin((t - 42.1) * 1.9) * floating
            - 14 * e(47.25, 47.99, t)
            + 890 * lower
        )
        with lens(
            L(685, 800, push),
            L(552, 420, push),
            scalar,
            L(800, 800, push) + ox,
            L(551.61, 420, push) + oy,
        ):
            dot(820 + 27 * rise, 435 + 56 * rise, 311, "2c1923", 0.34 * (1 - rise) ** 2)
            tilt = sin(pi * rise)
            with (
                move(
                    800,
                    420,
                    1,
                    1 - 0.095 * tilt,
                    rot=-2.4 * tilt + 1.67 * sin(pi * lower),
                ),
                move(-800, -420),
            ):
                fan_landscape(t)
                if t > 42:
                    with clip(circ(800, 420, 296)):
                        glow(613 + 418 * rise, 170, 252, "ffbd6b", 0.31 * tilt, 1.8)


def evening(t):
    dawn(t, 1)
    a = e(57.72, 59.47, t)
    if a > 0:
        with fade(a):
            for j, ch in enumerate("听见苏州"):
                x = 611 + j * 126
                y = (
                    178
                    + 4 * sin(j * 1.63)
                    - 9 * (1 - e(57.72 + j * 0.14, 59.06 + j * 0.14, t))
                )
                text(ch, x + 3, y + 4, 129, "532e38", True, 0.57, True)
                text(ch, x, y, 129, "fff6cb", True, 1, True)
            motif(1080, 158, 21, SEAL, "夏")
    if t > 64.05:
        rect(0, 0, 1600, 900, "0b202e", e(64.05, 66, t))
