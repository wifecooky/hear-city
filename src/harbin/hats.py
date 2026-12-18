"""Head-local clothing. All landmarks use the same yaw and the parent's neck tilt."""

from design import *
from math import asin


def heading(turn):
    return asin(48 / 58 * max(-1.0, min(turn, 1.0)))


def on_band(yaw, azimuth=0):
    a = yaw + azimuth
    return 66 * sin(a), -32 + 5 * cos(a), cos(a)


def crown_tip(yaw):
    # A slightly asymmetric slouch. The pompom is sewn directly to this seam.
    return 20 * sin(yaw) - 8 * cos(yaw), -96 + 2.5 * cos(yaw)


def knitted(yaw, girl):
    knit, shade = ("ee442c", "91152b") if girl else ("266088", "122d52")
    lit = mix(knit, "ffefb4", 0.43)
    px, py = crown_tip(yaw)
    shell = [
        (-64, -24),
        (-65, -61, px - 42, -94, px, py),
        (px + 39, -94, 65, -63, 64, -25),
        (26, -13, -31, -13, -64, -24),
    ]
    poly(shell, lin(-57, -25, 43, -75, shade, knit, lit))
    with clip(path(shell)):
        for j in range(-10, 11):
            az = j * tau / 32
            x, y, c = on_band(yaw, az)
            if c <= 0:
                continue
            w = 1.95 * c + 0.26
            curve(
                [(x, y), (x * 0.95 + px * 0.12, -57, x * 0.64 + px * 0.53, -79, px, py)],
                shade,
                w,
                0.49,
            )
            curve(
                [
                    (x + 2.7 * c, y),
                    (x * 0.95 + px * 0.12 + 2 * c, -56, x * 0.64 + px * 0.53 + c, -78, px, py),
                ],
                lit,
                w * 0.53,
                0.58,
            )
    cuff = [
        (-67, -40),
        (-67, -47, -63, -49, -57, -47),
        (0, -39, 58, -47),
        (67, -49, 67, -40),
        (67, -23),
        (67, -17, 60, -16),
        (0, -6, -60, -16),
        (-67, -17, -67, -24),
    ]
    poly(cuff, vert(-48, -10, shade, knit, shade))
    with clip(path(cuff)):
        for y in [-40, -21]:
            curve([(-66, y), (0, y + 9, 66, y)], cream, 2.08, 0.88)
        for n in range(-20, 21):
            x, y, c = on_band(yaw, n * tau / 56)
            if c > 0.001:
                line(x, y - 16, x, y + 17, "fff9d8", 0.93, 0.24 * c)
            if n % 2 or c < 0.01:
                continue
            poly(
                [(x - 5 * c, y - 0.1), (x, y - 5.1), (x + 5 * c, y - 0.1), (x, y + 5)], cream, 0.94
            )
        if not girl:
            # A small, stitched leather tab rotates around the brow with the ribs.
            bx, by, bw = on_band(yaw, -0.27)
            if bw > 0.01:
                with move(bx, by, bw, 1, rot=-7 * bx / 66):
                    rect(-11, -14, 22, 29, "522d2b", 1, 3)
                    rect(-10, -13, 20, 27, vert(-14, 14, "de9e59", "9e5327"), 1, 3)
                    for a in [-1, 1]:
                        line(-6, a * 10, 6, a * 10, "ffdb94", 1.3)
                    poly([(-7, 4), (-1, -5), (5, 4)], "ffdf98", 0.98)
    if girl:
        # Front embroidery is knit into the crown above the centre diamond.
        x, y, c = on_band(yaw)
        with move(0.86 * x + 0.20 * px, -58, max(0.04, c), 1):
            flake(0, 0, 10.6, "fff0cb", 0.89)
        dot(px, py, 20, "edc796")
        for j in range(11):
            a = j * tau / 11 + yaw * 0.33
            dot(px + cos(a) * 17, py + sin(a) * 17, 6.4, "ffeabf" if sin(a) > 0.25 else "ffefdf")
        dot(px - 1.3, py - 1.4, 18, rad(px - 5, py - 5, 23, "fffdf3", "fff1d3", "f5ce9d"))


def earflaps(yaw):
    x = 12 * sin(yaw)
    poly(
        [(-65, -25), (-69, -71, -52, -87, x, -86), (50, -85, 68, -72, 65, -26)],
        lin(-65, 0, 62, 0, "422335", "9e5733", "522838"),
    )
    for s in [-1, 1]:
        c = clamp(0.62 - s * sin(yaw))
        if c < 0.02:
            continue
        with move(s * (55 - 10 * abs(sin(yaw))), -27, s * c, 1):
            rect(-20, -5, 43, 61, "382536", 1, 14)
            rect(-15, -5, 35, 55, "5d302c", 1, 10)
            curve([(11, 2), (17, 28, 10, 43)], "be8458", 2, 0.74)
    rect(-66, -61, 132, 42, lin(-60, 0, 64, 0, "733929", "b6774c", "653625"), 1, 12)
    for n in range(32):
        u = -60 + 3.85 * n
        dot(u, -56 + 4 * cos(3.14 * n * 0.83), 7.6, "cb8653", 0.64)
        line(u, -52 + 2 * cos(n), u - 2, -42 + 4 * sin(n * 3), "6c3c33", 2, 0.51)
    curve([(-61, -26), (0, -18, 62, -26)], "cb9364", 2.3, 0.67)
