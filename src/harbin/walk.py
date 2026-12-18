"""Foot contact on a translating plane. Lengths are in actor coordinates."""

from design import *


def gait(clock, side, span):
    q = (clock + (0.5 if side < 0 else 0)) % 1.0
    c = 0.593
    length = span * c / 2
    if q < c:
        # Roll from heel to forefoot; the world-space support remains fixed.
        a = -9 * (1 - E(q, 0, 0.093)) + 16 * E(q, 0.435, c)
        k = -23 if q < 0.18 else 49
        return (length - span * q + k * (1 - cos(radians(a))), -k * sin(radians(a)), a, k, 1)
    v = (q - c) / (1 - c)
    a = 16 + 7 * sin(pi * v) - 25 * E(v, 0.19, 0.93)
    # Cubic Hermite; same ankle velocity at both ends of the swing.
    d = span * (1 - c)
    x = lerp(-length, length, smooth(v)) - v * (1 - v) * (1 - 2 * v) * d
    k = 49 - 72 * E(v, 0.32, 0.78)
    y = -k * sin(radians(a)) - 28 * sin(pi * v) ** 1.72
    return (x + k * (1 - cos(radians(a))), y, a, k, 0)


def stroll(t):
    # screen centre, ground, scale, scroll speed + centre velocity, epoch, glance
    if t < 19:
        u = t - 13
        return 598 + 56 * u, 819, 0.87, 140, 13, 14.6
    if t < 25.5:
        u = t - 19.5
        return 658 + 110 * u, 794, 0.704, 110, 19.5, 21.82
    if t < 33:
        u = t - 25.5
        return 783 + 31 * u, 821, 1.01, 157, 25.5, 27.25
    u = t - 40.5
    return 610 + 73 * u, 819, 0.86, 157, 40.5, 42.65


def walker(t, girl):
    x, y, z, v, t0, glance = stroll(t)
    f = 1 if girl else 1.041
    period = (1.082 if girl else 1.143) * (0.922 if t >= 40 else 1.0)
    clock = (t - t0) / period + (0.195 if girl else 0.491)
    return (
        x + (-106 if girl else 115) * z,
        y + (8 if girl else 0),
        z * f,
        clock,
        v * period / (z * f),
        glance,
    )


def fitted_arm(cx, cy, clock, near, girl):
    # The right arm goes back as the right foot lands.
    side = 1 if near else -1
    swing = -side * cos(tau * (clock - 0.021))
    shoulder = (cx + side * 6 + 14 * swing, cy + 30 + 2.1 * swing)
    upper = radians(18 * swing - 9)
    lower = radians(21 * swing + 16 + 6 * max(0, swing))
    elbow = plus(shoulder, (sin(upper) * 79, cos(upper) * 79))
    wrist = plus(elbow, (sin(lower) * 71, cos(lower) * 71))
    cuff = plus(elbow, (sin(lower) * 61, cos(lower) * 61))
    col = "ec4129" if girl else "237397"
    if not near:
        col = mix(col, "10213a", 0.49)
    shade = mix(col, "371633", 0.38)
    hi = mix(col, "ffecb4", 0.37)
    for p, q in [(shoulder, elbow), (elbow, cuff)]:
        line(*p, *q, shade, 51)
        line(*p, *q, col, 46)
        line(p[0] + 12, p[1] - 2, q[0] + 12, q[1] - 3, hi, 6, 0.56)
    with move(*elbow, rot=-degrees(lower)):
        dot(0, 0, 22, col)
        curve([(-24, -8), (-6, 1, 10, -2)], shade, 2.5, 0.58)
        curve([(-19, -1), (-11, 6, 19, 4)], shade, 2, 0.83)
        curve([(-18, 22), (4, 28, 19, 21)], shade, 2, 0.6)
        rect(-23, 48, 46, 27, shade, 1, 6)
        rect(-24, 49, 48, 16, col, 1, 5)
        rect(-23, 54, 46, 3, "fcd17b")
    return wrist, 90 - degrees(lower)
