"""Photographic depth, seasonal accents and the small location signatures."""

import ctypes as ct
from math import cos, pi, sin

import film as f
from film import (
    RNG,
    clip,
    dot,
    glow,
    line,
    move,
    oval,
    poly,
    rect,
    smooth,
    vert,
)
from finish import label, seal

from .edit import BASE

optics = ct.CDLL(str(BASE / "print.so"))


def focus(radius):
    f.C.flush()
    optics.blur(f.ptr(f.A), f.A.shape[1], f.A.shape[0], f.fl(radius * f.S))


def fade(t, d, lead=0.53, tail=0.55):
    return smooth((t - lead) / 0.48) * smooth((d - tail - t) / 0.49)


def caption(t, d, s, side=0, shade="091f26", high=0):
    a = fade(t, d)
    if a < 0.001:
        return
    width = 40 * len(s) + 52
    xx = 108 if not side else 1492 - width
    y = 787 if not high else 140
    glow(xx + width * 0.48, y - 14, 328, shade, 0.61 * a, 0.59)
    with move(xx, y + 11 * (1 - a)):
        seal(10, -12, 0.78, a)
        label(s, 40, 0, 1, 35, "fff1cc", a, 6, False, 0.56)
        line(41, 19, 40 + width * 0.43 * a, 19, "ffdf99", 1.5, a * 0.86)
        dot(47 + width * 0.43 * a, 19, 2, "ffedb4", a)


def script(text, x, y, size, a, col="fff1c7", shadow=False, track=3):
    if a < 0.001:
        return
    for j, c in enumerate(text):
        k = smooth((a - 0.047 * j) / (1 - 0.047 * (len(text) - 1)))
        with move(
            x + j * (size + track),
            y + (1 - k) * 17 + sin(j * 2.4) * 3,
            1,
            rot=-2 + 1.5 * sin(j * 4.1),
        ):
            label(
                c,
                0,
                0,
                0,
                size * (1 + 0.044 * sin(j * 3.8)),
                col,
                k,
                0,
                False,
                0.53 if shadow else 0,
                0.63,
            )


def poem(t, d, s, x, y, col="fff1c7", size=61, ink=False):
    a = fade(t, d, 0.68, 0.63)
    if a < 0.001:
        return
    if not ink:
        glow(x + 190, y - 28, 456, "081527", 0.38 * a, 0.52)
    script(s, x, y, size, a, col, not ink, 5)
    seal(x + len(s) * (size + 5) + 12, y - 23, 0.65, a, "乐天")


def sky(t, colors, x, y, r, night=False):
    rect(0, 0, 1600, 900, vert(0, 622, *colors))
    glow(x, y, 700, "ffc56e" if not night else "fdbd76", 0.23)
    q = RNG(46)
    for j in range(34):
        u = q.uniform(-130, 1850) - t * (7 if j % 3 else 17)
        v = q.uniform(9, 449)
        f.cloud(
            u,
            v,
            q.uniform(110, 790),
            q.uniform(10, 47),
            "ffedc4",
            q.uniform(0.12, 0.38) if not night else 0.079,
            q,
        )
    if night:
        for j in range(265):
            x0 = q.uniform(0, 1600)
            y0 = q.uniform(0, 358)
            k = q.uniform(0.4, 1.53)
            dot(x0, y0, k, "fffbd2", (0.51 + 0.41 * sin(j + t * 1.2)) * (1 - y0 / 430))
        glow(x, y, 4 * r, "ffe8ac", 0.27)
    else:
        glow(x, y, 3 * r, "fff4c8", 0.72)
    dot(
        x,
        y,
        r,
        vert(
            y - r, y + r, "ffffed", "ffedb6" if night else "fffde6", "ffcf82" if night else "ffdfa0"
        ),
    )
    if night:
        q = RNG(982)
        with clip(f.sk.Path().addCircle(x, y, r)):
            for j in range(230):
                xx = x + q.uniform(-r, r)
                yy = y + q.uniform(-r, r)
                k = q.uniform(0.012, 0.24) * r
                glow(
                    xx,
                    yy,
                    k,
                    "c59667" if j % 3 else "fff6df",
                    q.uniform(0.03, 0.21),
                    q.uniform(0.5, 1.4),
                )
        dot(x, y, r + 2, "ffdd93", 0.46, 1.4, 1)
    glow(x - 39, y + 71, 543, "ffcc89", 0.14, 0.127)


def ridges(t, spec):
    for j, (base, height, a, b) in enumerate(spec):
        f.rangeart(
            [81, 188, 284, 372, 170][j],
            base,
            height,
            a,
            b,
            0 if j == 0 else 0.4 + j * 0.245,
            x=-177 - t * (2.5 + j * 3),
            w=2100,
            h=730,
        )
        if j > 0:
            glow(1180 - 167 * j + 24 * t, base + 23, 841, b, 0.42, 0.118)


def lights(t, y, seed=15):
    q = RNG(seed)
    for j in range(159):
        x = q.uniform(-46, 1670) - t * 4
        Y = y + q.uniform(-26, 4)
        k = q.uniform(0.8, 3.4)
        c = "ffb962" if j % 5 else "f36c38"
        dot(x, Y, k, c, 0.88)
        line(x, Y, x + q.uniform(0, 10), Y, c, k, 0.67)
        glow(x, Y, 8 * k, "ff802f", 0.66 + 0.24 * sin(t * 2 + j))
        dot(x, Y, 0.6 * k, "fff0ad")


def shimmer(t, y, x=810, r=270, n=180, amt=1, color="fff4be"):
    q = RNG(272)
    for j in range(n):
        z = q.random()
        yy = y + (907 - y) * z
        xx = x + q.gauss(0, 0.31) * r * (0.52 + z)
        s = 0.5 + 0.5 * cos(t * (1.6 + q.random() * 3) + j)
        a = amt * s**4
        m = q.uniform(0.6, 3.1) * (0.62 + 0.69 * z)
        if a > 0.024:
            glow(xx, yy, 12 * m, color, 0.29 * a, 0.67)
            oval(xx, yy, m * (1.5 + s * 1.65), m * 0.68, color, a)
            if j % 7 == 1:
                dot(xx, yy, 2 * m, "fffedd", a * 0.44)


def specks(t, seed=51, num=46, night=False):
    q = RNG(seed)
    for j in range(num):
        k = q.uniform(0.6, 2.9)
        x = q.uniform(-180, 1710) + k * (9 * t + 8 * sin(t * 1.4 + j))
        y = q.uniform(132, 935) + k * (7 * sin(t * 0.72 + j * 1.7) - t * 6.3)
        a = (0.49 + 0.48 * sin(t * 1.72 + j)) ** 2
        if night:
            glow(x, y, k * 8, "ffcf43", a * 0.83)
        dot(x, y, k, "fff9a4" if night else "ffffc8", a)


def rain(t, n=440, a=1, wind=-0.164):
    q = RNG(1195)
    for j in range(n):
        z = q.uniform(0.42, 1.75)
        y = (q.uniform(0, 1141) + t * 805 * z) % 1141 - 146
        x = q.uniform(-21, 1829) + y * wind
        length = 24 * z
        line(
            x,
            y,
            x + wind * length,
            y + length,
            "dffdf7",
            0.79 * z,
            a * (0.161 if z < 1.35 else 0.109),
        )


def blossom(x, y, k, rot, c="ffdaa0", a=1):
    with move(x, y, k, rot=rot):
        for i in range(4):
            with move(0, 0, 1, rot=90 * i):
                poly([(0, 1), (-5, -2, -4, -8, 0, -7), (3, -7, 4, -3, 0, 1)], c, a)
        dot(0, 0, 1.73, "de7b23", a)
        dot(0.64, -1.13, 0.86, "fff8bc", a)


def falling(t, num=46, light=False):
    q = RNG(7665)
    for j in range(num):
        z = q.uniform(0.24, 1.36)
        xx = q.uniform(-481, 1581) + 53 * z * t + 57 * z * cos(t * 1.71 + j)
        yy = (q.uniform(-40, 940) + 106 * z * t + 17 * sin(3 * t + j)) % 986 - 36
        with move(xx, yy, z, z * (0.19 + 0.81 * abs(sin(3 * t + j))), 35 * sin(t * 2 + j)):
            blossom(0, 0, 1, j * 31 + t * 80, "fff5a8" if light else "ffd062", 0.87)


def spray(t, h, scale=1, seed=54):
    q = RNG(seed)
    for j in range(120):
        x = q.uniform(-100, 1665)
        y = q.uniform(h, 908)
        age = (q.random() + t * 0.732) % 1
        r = (5 + q.random() * 32) * (0.26 + 0.73 * (y - h) / (910 - h)) * scale
        oval(x, y, r * age, r * age * 0.22, "ecfbeb", 0.37 * (1 - age) ** 2, 1.6)
        if age < 0.16:
            line(x, y - 1, x + 2, y - 3 - r * 0.37 * sin(age / 0.16 * pi), "ffffff", 1.7, 0.48)
