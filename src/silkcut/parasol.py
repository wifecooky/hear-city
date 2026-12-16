"""Lake to rain to lane. One continuous canopy, pinned to the walker's bamboo shaft."""

from functools import lru_cache
from math import cos, exp, pi, radians, sin, tau

import numpy as np
import film as f
from afterrain import canal
from afterrain.look import focus, rain
from film import dot, fl, glow, lerp, move, ptr, smooth

STREET = 2.25


def ease(v):
    return 0.5 - 0.5 * cos(pi * f.clamp(v))


def paving(t):
    # Overscan the moving, rotated set on all four sides, including the first overlap.
    turn = ease((t - 0.79) / 1.85)
    with move(800, 428 + 62 * t, 1.24, 1.24 - 0.15 * turn, -13.5 + 13.5 * turn):
        canal.flags(x=-1050, y=-700, w=2100, h=1400)
    for i, (x, y) in enumerate([(174, 467), (1261, 172), (1497, 692), (373, 132)]):
        y += t * 47
        glow(x, y, 202, "ffc16e", 0.4, 0.92)
        for j in range(3):
            f.ripple(
                x + j * 67, y - 64 * j, (t + 0.4 * j + 0.51 * i) % 2.2, 202, 0.89, "d9fff3", 1, 0.38
            )
    # The first ripple bridges the lake's reflection and a pool on the flagstones.
    f.ripple(788, 630, t + 0.35, 314, 0.59, "e7fff7", 1.08, 0.57)
    focus(3.5)


def street(t):
    canal.lane(t, paper=False)


@lru_cache(1)
def painted_paper():
    # Rasterize the original vector lacquer pattern once at twice design resolution.
    size = 1920
    art = np.zeros((size, size, 4), dtype=np.uint8)
    surface = f.sk.Surface(art)
    prev = getattr(f, "C", None)
    try:
        f.C = surface.getCanvas()
        f.C.scale(2, 2)
        canal.lacquer(w=960, h=960, scale=2)
        q = f.RNG(242)
        for _ in range(380):
            a = tau * q.random()
            r = q.uniform(55, 442)
            x, y = 480 + r * cos(a), 480 + r * sin(a)
            s = q.uniform(0.7, 2.7)
            dot(x, y, s * 1.28, "791728", 0.48)
            dot(x - 0.24 * s, y - 0.28 * s, s, "ffc782", 0.5)
            dot(x - 0.34 * s, y - 0.51 * s, s * 0.49, "fff6e4", 0.94)
        f.C.flush()
    finally:
        f.C = prev
    art[:, :, :3] = (art[:, :, :3].astype(np.uint16) * art[:, :, 3:4] + 127) // 255
    return art


def position(t):
    # t = 0 at the beginning of the umbrella shot. At 2.25s we're in the alley.
    arc = ease((t - 0.96) / 2.23)
    lift = ease((t + 0.31) / 0.86)
    open_ = ease((t + 0.015) / 0.696)
    k = max(0, t - 0.68)
    settle = 13 * sin(15 * k) * exp(-5.7 * k)
    r = 68 + 399 * open_ + 79 * ease((t - 0.31) / 1.23) + settle
    s = t - STREET
    actor = 1.15 - 0.052 * s
    shaft_x = 809 - 16 * s + actor * (5.6 * sin(s * tau - 0.98) - 58)
    shaft_y = 828 - 18 * s + actor * (3.1 * sin(2 * s * tau + 0.36) - 395)
    x = lerp(876 - 45 * t, shaft_x, arc)
    y = lerp(lerp(1046, 505 - 35 * t, lift), shaft_y, arc)
    radius = lerp(r, 183 * actor, arc)
    pitch = radians(78 * arc)
    roll = radians((-6 + 2.5 * sin(s * 2.1)) * arc)
    spin = radians(-18 + 44 * ease((t + 0.21) / 3.26) + 1.5 * sin(1.73 * s) * arc)
    return x, y, radius, pitch, roll, spin


def render(img, t, lib):
    scale = f.S
    x, y, r, pitch, roll, spin = position(t)
    if y - r * 1.16 > 900:
        return
    paper = painted_paper()
    f.A = img
    surface = f.sk.Surface(img)
    f.C = surface.getCanvas()
    f.C.scale(scale, scale)
    shadow = 1 - ease((t - 1.03) / 0.96)
    if shadow > 0.001:
        dot(x + 0.046 * r, y + 0.065 * r, r * 1.015, "10202a", 0.57 * shadow, 0, 14)
    f.C.flush()
    lib.parasol(
        ptr(paper),
        len(paper),
        ptr(img),
        img.shape[1],
        img.shape[0],
        fl(scale * x),
        fl(scale * y),
        fl(scale * r),
        fl(pitch),
        fl(roll),
        fl(spin),
        fl(0.415),
    )
    # At the horizon the cap stands proud of the silk and a drop hangs from each edge.
    side = sin(pitch)
    with move(x, y, r / 183, rot=roll * 180 / pi):
        if side > 0.01:
            f.rect(-3.8, -10 * side, 7.6, 12 * side, "702b1a", side, 2.4)
            f.oval(0, -8.16 * side, 4.9, 2.4, "ffcb6d", side)
        thread = smooth((side - 0.77) / 0.18)
        if thread > 0.002:
            for sign in [-1, 1]:
                for j in range(3):
                    a = 0.89 + 0.032 * j
                    xx = sign * 183 * a
                    yy = 183 * (0.415 * side + cos(pitch) * (1 - a * a) ** 0.5)
                    end = yy + (11 + 5.2 * j + 2.2 * sin(5 * t + j)) * thread
                    f.line(xx, yy, xx + 2, end, "ffd67c", 1, thread)
                    f.oval(xx + 2, end, 1.9, 3.8, "b92421", thread)
    rain(t - STREET, 196, 0.56 - 0.22 * side)
    f.C.flush()
