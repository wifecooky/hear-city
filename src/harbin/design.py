from math import sin, cos, pi, tau, sqrt, hypot, exp, floor, atan2, degrees, radians
from functools import lru_cache
from contextlib import contextmanager
import random
import skia as sk
import ink as i
from ink import (
    poly,
    line,
    rect,
    vert,
    lin,
    rad,
    dot,
    oval,
    move,
    paint,
    mix,
    glow,
    text,
    smooth,
    lerp,
    clamp,
    path,
    clip,
)

R = random.Random
snow = "fffae9"
cream = "ffebbb"
gold = "ffbe51"
ink = "16223d"
red = "df3529"


def E(t, a, b):
    return smooth((t - a) / (b - a))


def bell(t, c, w):
    return exp(-(((t - c) / w) ** 2))


def curve(points, c, w, a=1):
    poly(points, c, a, w)


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def polar(a, r):
    return cos(a) * r, sin(a) * r


def tween(p, q, a):
    return lerp(p[0], q[0], a), lerp(p[1], q[1], a)


@contextmanager
def layer(a):
    if a > 0.999:
        yield
        return
    i.C.saveLayer(None, sk.Paint(Alphaf=clamp(a)))
    try:
        yield
    finally:
        i.C.restore()


@contextmanager
def camera(x, y, z=1, tx=800, ty=450):
    with move(tx - x * z, ty - y * z, z):
        yield


@lru_cache(28)
def stamp(fn, w, h, k, args):
    old = i.C
    sur = sk.Surface(round(w * k), round(h * k))
    try:
        i.C = sur.getCanvas()
        i.C.clear(0)
        i.C.scale(k, k)
        fn(*args)
    finally:
        i.C = old
    return sur.makeImageSnapshot()


def plate(fn, *args, x=0, y=0, w=1600, h=900, k=1.6, alpha=1):
    im = stamp(fn, w, h, k, args)
    with move(x, y, 1 / k):
        i.C.drawImage(
            im, 0, 0, sk.SamplingOptions(sk.FilterMode.kLinear), paint=paint("ffffff", alpha)
        )


def flake(x, y, r, c=snow, a=1, rot=0):
    with move(x, y, r / 20, rot=rot):
        for n in range(6):
            with move(0, 0, rot=60 * n):
                line(0, 0, 0, -20, c, 2.3, a)
                curve([(-5, -15), (0, -10), (5, -15)], c, 1.95, a)
        dot(0, 0, 3.7, c, a)


def star(x, y, r, c=snow, a=1):
    poly(
        [
            (x, y - r),
            (x + r * 0.16, y - r * 0.15),
            (x + r * 0.83, y),
            (x + r * 0.15, y + r * 0.15),
            (x, y + r),
            (x - r * 0.15, y + r * 0.15),
            (x - r * 0.83, y),
            (x - r * 0.16, y - r * 0.15),
        ],
        c,
        a,
    )


def title(words, x, y, pt, a=1, brush=True, space=4, c=snow, center=True):
    if a <= 0.001:
        return
    if center:
        x -= (len(words) - 1) * (pt + space) / 2
    for j, ch in enumerate(words):
        xx = x + j * (pt + space)
        text(ch, xx + 1.3, y + 2.5, pt, "102338", True, 0.57 * a, brush)
        text(ch, xx, y, pt, c, True, a, brush)


def tag(t, a, b, first, second="", dark=False, x=107, y=115):
    op = E(t, a, a + 0.44) * E(t, b, b - 0.48)
    if op <= 0.001:
        return
    with move(x, y + 11 * (1 - op)):
        if dark:
            glow(138, -11, 440, "0f2138", 0.61 * op, 0.33)
        rect(-29, -43, 5, 53, "ffc46b" if dark else "c93228", op, 2)
        color = "fff7dc" if dark else "193958"
        text(first, 0, 0, 48, color, False, op, True)
        if second:
            text(second, 3, 45, 28, color, False, op * 0.95)


@lru_cache(8)
def flecks(n, seed):
    g = R(seed)
    return [
        (g.uniform(-50, 1650), g.uniform(-50, 950), g.uniform(0.1, 1), g.uniform(0, 6.28))
        for _ in range(n)
    ]


def snowing(t, n=112, wind=-17, amt=1, seed=22):
    for k, (x, y, s, q) in enumerate(flecks(n, seed)):
        v = 0.45 + s * s * 1.15
        dx = (x + wind * t * v + v * 18 * sin(t * 0.95 + q) + 50) % 1700 - 50
        dy = (y + (43 * v + 10) * t + 9 * cos(t * 0.8 + q) + 50) % 1000 - 50
        size = (1.1 + 2.13 * v) * (2.22 if k % 17 == 1 else 1)
        dot(
            dx,
            dy,
            size,
            "fffdf5",
            amt * (0.56 + 0.27 * sin(q + t * 1.4)) * (0.51 if k % 17 == 1 else 1),
        )
        if k % 17 == 1:
            dot(dx, dy, size * 1.41, "fffdf5", 0.14 * amt)


def clouds(t, x, y, w, c="fffcdd", a=0.29):
    with move(x + t * 1.8, y, w / 420, 1):
        for j in range(5):
            oval(15 * sin(j * 1.95), j * 5, 210 - j * 36, 3 + j * 0.51, c, a)


def lamp(x, y, z=1, warm=True):
    with move(x, y, z):
        col = "17263d"
        rect(-17, -33, 34, 37, col, 1, 6)
        rect(-9, -360, 18, 346, col)
        rect(-4, -356, 3, 310, "53819a", 0.65)
        for yy in [-304, -340, -70, -20]:
            rect(-13, yy, 26, 8, "76533a", 1, 3)
        for d in [-1, 1]:
            with move(0, 0, d, 1):
                curve([(0, -287), (29, -293, 40, -343, 72, -352)], col, 7)
                dot(21, -324, 15, col, 1, 4)
                line(0, -350, 74, -350, col, 9)
                poly([(49, -356), (36, -428), (108, -428), (96, -356)], col)
                poly(
                    [(54, -362), (43, -422), (101, -422), (91, -362)],
                    vert(-425, -361, "fffddb", "ffc958" if warm else "d99455"),
                )
                poly([(26, -425), (72, -464), (118, -425)], col)
                curve([(30, -428), (72, -465), (117, -428)], snow, 5)
                dot(72, -464, 6, col)
                if warm:
                    glow(71, -391, 103, "ffb951", 0.52)
                line(72, -423, 72, -355, col, 3)


def wipe(t, center):
    if abs(t - center) < 0.42:
        x = 800 - 5100 * (t - center)
        with move(x, 0):
            rect(-152, -100, 304, 1110, lin(-148, 0, 152, 0, "172637", "303c55", "101a2e"))
            rect(-130, 0, 17, 910, "a28869", 0.6)
            rect(99, 0, 5, 910, "101b2a")
