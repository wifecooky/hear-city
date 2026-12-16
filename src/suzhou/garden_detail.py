"""Garden shore. A covered gallery, fretwork, lake stones and a folding footbridge."""

from functools import lru_cache
from random import Random
from math import sin
from ink import move, line, rect, oval, poly, clip, path, lin, vert, lerp as L
import banks


def stone(seed):
    rng = Random(seed)
    for x, z in (
        (-55, 0.76),
        (-9, 1),
        (42, 0.72),
        (-33, 0.54),
        (17, 0.48),
        (65, 0.29),
        (-78, 0.35),
    ):
        with move(
            x,
            rng.uniform(-9, 3),
            rng.uniform(0.73, 1.17),
            z * rng.uniform(0.79, 1.24),
            rot=rng.uniform(-9, 10),
        ):
            a = rng.uniform(-25, 12)
            p = [
                (-51, 3),
                (-46, -21, -27, -8, -32, -34),
                (-40, -55, -14, -45, -17, -66),
                (-23, -78, a - 40, -82, a - 25, -107),
                (a - 24, -121, a - 5, -105, a + 4, -116),
                (a + 19, -123, a + 27, -99, a + 22, -94),
                (a + 14, -85, a + 37, -83, a + 19, -74),
                (2, -59, 34, -63, 30, -45),
                (22, -23, 48, -31, 45, -21),
                (46, -11, 65, -17, 62, 1),
                (19, 8, -12, 7, -51, 3),
            ]
            poly(p, lin(-34, -29, 37, -51, "d4c799", "839885", "628579", "214c4f"))
            with clip(path(p)):
                for k in range(9):
                    u = a - 36 + 10 * k + rng.uniform(-7, 7)
                    v = -114 + rng.uniform(-21, 45)
                    q = [
                        (u, v),
                        (u + 17, v + 12, u + 13, v + 30, u + 22, v + 40),
                        (u + 6, v + 58, u + 21, v + 78, u + 23, v + 92),
                    ]
                    poly(
                        q
                        + [
                            (u + 31, v + 87),
                            (u + 14, v + 61, u + 25, v + 40),
                            (u + 8, v + 17, u + 8, v + 4),
                        ],
                        rng.choice(["163b3c", "c5ceae", "f3e4ad"]),
                        rng.uniform(0.18, 0.55),
                    )
                    poly(q, "1f5050", 0.5, 1.25)
                for u, v, s in [
                    (a - 8, -96, 6),
                    (a + 8, -84, 4),
                    (-2, -55, 10),
                    (12, -37, 5),
                    (-18, -17, 11),
                ]:
                    with move(
                        u + rng.uniform(-3, 3), v, s * 0.105, rot=rng.uniform(-15, 30)
                    ):
                        q = [
                            (-9, 2),
                            (-13, -14, 2, -8, 4, -15),
                            (16, -19, 6, -5, 10, 0),
                            (5, 6, -2, 11, -9, 2),
                        ]
                        poly(q, vert(-13, 10, "1a3e41", "285453", "6b8b78"))
                        poly([(10, -3), (10, 5, -5, 15, -10, 2)], "e4e1b4", 0.63, 1.9)
                for k in range(46):
                    x0 = rng.uniform(-53, 51)
                    y0 = rng.uniform(-112, -4)
                    oval(
                        x0,
                        y0,
                        rng.uniform(0.5, 2.3),
                        rng.uniform(0.5, 3.2),
                        "283d3e",
                        rng.uniform(0.19, 0.54),
                    )
                rect(-85, -20, 170, 29, vert(-20, 8, ("244447", 0), ("16383c", 0.86)))
            poly(p[:5], "fff2c1", 0.55, 1.45)
            for k in range(19):
                u = a + rng.uniform(-18, 13)
                v = -113 + 5 * sin(0.2 * u) + rng.uniform(-6, 5)
                oval(
                    u,
                    v,
                    rng.uniform(1, 5),
                    rng.uniform(1, 4),
                    rng.choice(["738441", "3c6b47", "90a845"]),
                    0.84,
                )
    for k in range(5):
        with move(rng.uniform(-96, 92), 2):
            for u in range(-4, 6):
                b = u * 3.9
                v = -rng.uniform(12, 39)
                poly(
                    [(0, 0), (b * 0.4, v, b, v + 3), (b * 0.5, v + 2, 3, 0)],
                    rng.choice(["88a655", "506f43", "41683a"]),
                )


@lru_cache(24)
def cache(seed):
    return banks.image(stone, -178, -185, 366, 218, 2.45, seed)


def rock(x, y, r, seed):
    with move(x, y, r):
        banks.place(cache(seed), -178, -185, 366, 218)


def walkway():
    # Share every corner, so tread and rails remain joined in projection.
    corners = [
        (865, 442),
        (1005, 446),
        (1059, 478),
        (1228, 472),
        (1286, 449),
        (1495, 439),
    ]
    for (x, y), (xx, yy) in zip(corners, corners[1:]):
        poly([(x - 16, y - 7), (xx - 16, yy - 7), (xx + 1, yy), (x - 1, y)], "e2c390")
        line(x - 16, y - 7, xx - 16, yy - 7, "fcf1cb", 2.3)
        poly(
            [(x, y), (xx, yy), (xx, yy + 10), (x, y + 10)],
            vert(min(y, yy), max(y, yy) + 10, "af9272", "634e46"),
        )
        n = round(max(2, (xx - x) / 33))
        for j in range(n):
            a = j / n
            u = L(x, xx, a)
            v = L(y, yy, a)
            if j == 0 or j == n // 2:
                b = max(8, 488 - v)
                rect(u - 8, v + 8, 13, b, "4d5853")
                line(u - 6, v + 10, u - 6, v + b + 8, "c3ae89", 2)
            line(u, v - 30, u, v + 6, "8c7353", 7.4)
            line(u - 2, v - 30, u - 2, v + 3, "e4cb93", 2.1)
            rect(u - 5, v - 32, 10, 4, "d6bb82")
            line(u - 16, v - 7, u - 2, v, "aa8662", 1.5)
        for delta in [-25, -11, 0]:
            line(x, y + delta, xx, yy + delta, "845735", 4.7)
            line(x, y + delta - 1.9, xx, yy + delta - 1.9, "ffdf98", 2.3)


def gallery():
    rect(-610, 346, 2810, 117, "f7ecc9")
    for k in range(9):
        banks.tile(-658 + 323 * k, 347, 325, 62, "5a7770", "adc2a3")
    for k in range(24):
        x = -415 + k * 100
        rect(x - 11, 347, 16, 91, "564940")
        rect(x - 5, 354, 7, 80, "916649")
        rect(x + 14, 362, 71, 48, "685741")
        rect(x + 17, 365, 65, 42, vert(366, 407, "4a6d58", "899561", "b5b576"))
        p = [(x + 17, 365), (x + 82, 365), (x + 82, 407), (x + 17, 407)]
        with clip(path(p)):
            for n in range(-3, 7):
                u = x + 17 + n * 17
                line(u, 365, u + 32, 407, "704f34", 2.2)
                line(u, 365, u - 32, 407, "594434", 2.2)
        line(x + 12, 411, x + 86, 411, "776546", 4)
    rect(-640, 417, 2834, 32, "334940")
    for i in range(2):
        v = 422 + i * 14
        line(-640, v, 2050, v, "787f67", 2)
        for j in range(43):
            u = -500 + j * 59 + 23 * i
            line(u, v, u, v + 13, "627564", 2.2)
    rect(-650, 446, 2891, 18, vert(446, 464, "394d39", "627753"))
    a = Random(631)
    for i in range(330):
        u = a.uniform(-200, 1800)
        oval(
            u,
            a.uniform(441, 457),
            a.uniform(1.2, 11),
            a.uniform(1.3, 6.1),
            a.choice(["50733d", "82974b", "69753a"]),
            0.75,
        )
