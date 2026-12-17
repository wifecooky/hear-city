"""Nine independent convection cells under a warm pool of lantern light."""

import ctypes as ct
from functools import lru_cache
from math import cos, degrees, hypot, pi, sin, tau
from random import Random

import ink
import numpy as np
import skia as sk
from ink import clip, dot, lin, line, move, oval, poly, rect, vert

from locations import BUILD
from scenery import E, cream

_liquid = ct.CDLL(str(BUILD / "liquid.so"))


def chilli():
    shape = [
        (-39, 6),
        (-25, -7, -8, -13, 12, -10),
        (25, -7, 35, -15, 48, -19),
        (35, 1, 25, 13, 4, 12),
        (-14, 12, -31, 22, -39, 6),
    ]
    poly(shape, lin(0, -10, 4, 16, "80131a", "ce1c11", "f64c13", "8a1718"))
    poly([(-34, 5), (-6, -11, 12, 6, 33, -7)], "ff9746", 0.78, 3.2)
    line(-22, 2, -11, -2, "ffe89a", 2.3, 0.78)
    poly([(-34, 0), (-24, 0), (-34, 6), (-28, 14), (-39, 10)], "7a5428")
    poly([(-37, 7), (-49, 3, -52, -4)], "643827", 1, 5.4)


def herb(j):
    if j % 6 == 0:
        chilli()
    elif j % 6 == 1:
        for k in range(8):
            with move(rot=45 * k):
                poly([(-2, 2), (-14, 13, 1, 26), (11, 16, 3, 0)], "772516")
                oval(0, 12, 3, 8, "dc6927")
                oval(0.4, 11, 2.5, 5, "57221d")
                dot(1, 9, 1.7, "ffce5c")
        dot(0, 0, 5, "6f251c")
    elif j % 6 == 2:
        rect(-17, -9, 38, 22, "a76319", 1, 8)
        rect(-17, -12, 35, 21, "ffd576", 1, 8)
        for k in range(4):
            line(-11 + k * 6, -7, -12 + 6 * k, 5, "eb9948", 1.6)
    elif j % 6 == 3:
        oval(-1, 2, 15, 14, "4e621e", 1, 7)
        oval(0, 0, 14, 12, "9db338", 1, 6)
        oval(0, 0, 11, 9, "ffdc79", 1, 3)
    elif j % 6 == 4:
        for k in range(5):
            dot(12 * cos(4 * k), 12 * sin(4 * k), 5.8, "9c3819")
            dot(11 * cos(4 * k), 12 * sin(4 * k), 3.2, "481521")
    else:
        poly([(-28, -3), (0, -27, 21, -9, 36, 0), (25, 17, -5, 26, -28, -3)], "7b7f22")
        line(-24, -2, 28, 2, "bdb53c", 2)
        for k in (-2, -1, 0, 1):
            line(k * 9, 0, k * 10 + 8, -9, "cbb54b", 1.4)


@lru_cache
def anchors():
    rr = Random(382)
    out = []
    for i in range(-1, 2):
        for j in range(-1, 2):
            count = 12 if i * j == 0 else 6
            spots = []
            for k in range(count):
                size = rr.uniform(0.62, 1)
                typ = 0 if k < 2 else 1 + (k + 2 * i + j) % 5
                margin = (50 if typ == 0 else 29) * size + 7
                for n in range(64):
                    x = 252 * i + rr.uniform(-113 + margin, 113 - margin)
                    y = 252 * j + rr.uniform(-113 + margin, 113 - margin)
                    if hypot(x, y) < 367 - margin and all(
                        hypot(x - a, y - b) > 0.66 * (c + margin) for a, b, c in spots
                    ):
                        spots.append((x, y, margin))
                        out.append(
                            (x, y, rr.random() * tau, size, typ, rr.uniform(0.74, 1.24))
                        )
                        break
    return out


def rolling(t):
    n = 822
    field = np.empty((n, n, 4), dtype=np.uint8)
    _liquid.soup(ct.c_void_p(field.ctypes.data), n, ct.c_float(t))
    with clip(sk.Path().addCircle(0, 0, 369)):
        with move(-370, -370, 740 / n):
            ink.C.drawImage(
                sk.Image.fromarray(field, colorType=sk.ColorType.kRGBA_8888_ColorType),
                0,
                0,
            )
        for x, y, a, s, kind, speed in anchors():
            f = t * speed + a
            w = sin(f * 3.41)
            with move(
                x + 7.3 * sin(f * 1.71),
                y + 6.48 * cos(f * 2.17),
                s * (0.99 + 0.041 * w),
                s * (0.92 + 0.09 * w),
                rot=degrees(a) + 14 * sin(f * 1.86),
            ):
                oval(-1, 4, 44 if not kind else 25, 18, "670d08", 0.35)
                herb(kind)
        rr = Random(577)
        for k in range(485):
            x = rr.uniform(-359, 359)
            y = rr.uniform(-359, 359)
            if x * x + y * y > 358**2:
                continue
            a = rr.random()
            x += 5 * sin(a * 64 + t * 2.3)
            y += 5 * cos(t * 3.25 + k)
            h = (a + t * rr.uniform(1.04, 2.21)) % 1
            # A rim rises into a dome. At the burst the glint vanishes before the expanding capillary ring.
            z = rr.uniform(4.3, 18.1) * (0.31 if k > 224 else 1)
            r = z * (0.13 + 0.79 * E(0, 0.56, h) + 0.46 * E(0.59, 1, h))
            shine = E(0.02, 0.3, h) * (1 - E(0.585, 0.68, h))
            v = E(0, 0.3, h) * (1 - E(0.75, 1, h))
            oval(x, y, r, r * 0.91, "ffc140", 0.69 * v, max(1, r * 0.115))
            if k > 224:
                continue
            oval(x, y + 1, r * 0.85, r * 0.74, "852619", 0.51 * shine)
            oval(x - r * 0.19, y - r * 0.41, r * 0.46, r * 0.22, "fff4ac", 0.93 * shine)
            dot(x + r * 0.38, y + r * 0.46, r * 0.14, "ffc355", shine)
            if h > 0.608:
                for j in (0, 1, 2):
                    u = 2.41 * j + k
                    dot(
                        x + r * 1.27 * cos(u),
                        y + r * 1.27 * sin(u),
                        r * 0.105,
                        "ffdc77",
                        v,
                    )
    for j in [-1, 1]:
        with move(0, 0, 1, 1):
            x = 126 * j
            rect(x - 14, -354, 31, 708, "791e12", 0.78)
            rect(
                x - 9,
                -354,
                18,
                708,
                lin(x - 9, 0, x + 9, 0, "fff0b1", "ffac4f", "902413"),
            )
            for d in [-1, 1]:
                a = 126 * d
                for y, h in [(-353, 213), (-114, 228), (138, 215)]:
                    rect(y, a - 12, h, 25, "7b2115", 0.72)
                    rect(
                        y,
                        a - 8,
                        h,
                        16,
                        vert(a - 8, a + 8, "ffdb77", "ce5b1b", "661616"),
                    )
                dot(x, a, 10, "b35118")
                dot(x - 1, a - 2, 6, "ffa832")
    for j in range(109):
        a = j * 2.41
        r = 357 + 3 * cos(t * 3.75 + j)
        dot(r * cos(a), r * sin(a), 2.8 + 2.3 * cos(j * 0.7 + t * 6), "ffe692", 0.83)


def steam_threads(t):
    for i in range(8):
        u = (0.17 * t + 0.384 * i) % 1
        x = 566 + 88 * i + 44 * sin(i * 0.8 + t)
        y = 660 - 568 * u + 51 * cos(3 * i)
        c = sin(pi * u) * 0.105
        poly(
            [(x, y), (x + 143, y - 50, x - 80, y - 221, x + 36, y - 297)],
            cream,
            c,
            24 + 12 * sin(t + i),
            16,
        )
