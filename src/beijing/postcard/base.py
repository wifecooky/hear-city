"""Shared art direction for the autumn Beijing edition. Coordinates 1600 × 900."""

from math import cos, sin, tau, pi, radians, sqrt, exp, hypot, atan2, degrees, floor
from functools import lru_cache
from contextlib import contextmanager
import numpy as np
import skia as sk
import film as f
from film import (
    cached,
    RNG,
    poly,
    vert,
    lin,
    rad,
    rect,
    line,
    dot,
    oval,
    clamp,
    smooth,
    glow,
    lerp,
    mix,
    move,
    clip,
    path,
)
from finish import font, label, seal
from beijing import (
    morning as m,
    evening as eve,
    imperial as imp,
    architecture as arch,
    art,
    walk,
    arrival,
)
from beijing.pigeon import group, fly

white = "fff5d7"
ink = "192336"
gold = "fdd080"


def E(t, l, r):
    return smooth((t - l) / (r - l))


def curve(points, c, w=1, a=1):
    poly(points, c, a, w)


def word(s, x, y, size, color=white, a=1, k=0, track=0, center=True, shadow=0):
    if not all(font(k, size).textToGlyphs(s)):
        if k == 0:
            return word(s, x, y, size, color, a, 1, track, center, shadow)
        raise ValueError(s)
    label(s, x, y, k, size, color, a, track, center, shadow)


def shade(amount=0.44):
    rect(
        -2,
        -2,
        1604,
        904,
        rad(799, 416, 1075, ("16102d", 0), ("211327", 0.016), ("15102a", amount)),
    )


@contextmanager
def layer(alpha):
    f.C.saveLayer(None, sk.Paint(Alphaf=clamp(alpha)))
    try:
        yield
    finally:
        f.C.restore()


def name(t, l, r, title, sub="", right=False, upper=False):
    a = E(t, l, l + 0.49) - E(t, r - 0.48, r)
    if a < 0.001:
        return
    y = 161 if upper else 731
    x = 1495 if right else 104
    w = font(0, 83).measureText(title) + 6 * (len(title) - 1)
    L = font(1, 42).measureText(sub) + 4 * max(0, len(sub) - 1)
    z = 17 * (1 - E(t, l, l + 0.64))
    with move(0, z):
        glow(x + (1 - 2 * right) * 134, y - 14, 810, "061224", a * 0.82, 0.422)
        if not upper:
            rect(-2, 492, 1604, 446, vert(505, 922, ("0b1321", 0), ("0a1528", 0.53)), a)
        word(title, x - w * right, y, 83, "fff5d4", a, 0, 6, False, 0.8)
        if sub:
            ll = x - L * right + 9 - 10 * right
            line(ll, y + 39, ll + 62, y + 39, "ffd58a", 3, a)
            word(sub, ll + 80, y + 55, 42, "ffefd2", a, 1, 4, False, 0.85)


def filmsign(x, y, z, a):
    with move(x, y, z):
        word("听见北京", -18, 0, 169, "fff3cd", a, 0, 12, True, 0.64)
        seal(373, -59, 1.3, a, "金秋")
