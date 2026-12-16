"""Limewash, small black pan tiles, carved screens and stone steps."""

from functools import lru_cache
from math import pi, sin, cos
from random import Random
import ink
from ink import (
    line,
    rect,
    poly,
    clip,
    path,
    oval,
    dot,
    vert,
    lin,
    glow,
    move,
    mix,
    smooth,
    sk,
)

sample = sk.SamplingOptions(sk.FilterMode.kLinear)


def image(draw, x, y, w, h, scale, *args):
    # Rasterise architectural detail once on an independent transparent surface.
    orig = ink.C
    surf = sk.Surface(round(w * scale), round(h * scale))
    try:
        ink.C = surf.getCanvas()
        ink.C.clear(0)
        ink.C.scale(scale, scale)
        ink.C.translate(-x, -y)
        draw(*args)
        return surf.makeImageSnapshot()
    finally:
        ink.C = orig


def place(im, x, y, w, h):
    ink.C.drawImageRect(im, sk.Rect.MakeXYWH(x, y, w, h), sample, sk.Paint(Alphaf=1))


def tile(x, y, w, h, c, rim):
    h = max(10, h)
    with move(x, y):
        a = mix(c, "081b25", 0.49)
        light = mix(rim, "ffc38a", 0.19)
        p = [
            (-17, -4),
            (7, 2, 28, -h, 38, -h),
            (w - 37, -h),
            (w - 29, -h, w - 9, -1, w + 21, -6),
            (w + 18, 3),
            (w * 0.67, 10, w * 0.28, 11, -14, 5),
        ]
        poly(p, vert(-h, 6, a, c, rim, c))
        with clip(path(p)):
            m = max(5, round((w + 25) / 10))
            for i in range(m + 1):
                u = i / m
                x = 34 + u * (w - 68)
                y = -13 + u * (w + 26)
                poly([(x, -h), (x - 3, -0.32 * h, y, 5)], a, 1, 5.3)
                poly([(x + 2, -h), (x - 2, -0.30 * h, y + 2, 4)], light, 0.88, 1.4)
                for j in range(1, int(h / 10)):
                    f = j * 10 / h
                    xx = x + f * f * (y - x)
                    line(xx - 2, -h + j * 10, xx + 1, -h + j * 10 + 0.3, a, 1)
        for i in range(0, round(w + 26), 10):
            u = i / (w + 26)
            v = 2 + 6 * sin(u * pi)
            oval(i - 12, v, 4.6, 3.6, a)
            poly([(i - 16, v), (i - 13, v - 5, i - 9, v - 1)], rim, 0.95, 1.35)
            dot(i - 12, v, 1.4, rim)
        poly([(-17, 4), (w * 0.22, 13, w * 0.77, 13, w + 17, 1)], a, 1, 3)
        line(31, -h, w - 31, -h, a, 6)
        line(31, -h - 2, w - 31, -h - 2, light, 1.5)
        if h > 20:
            for i in [0, 1]:
                with move(w * i, 0, 1 - 2 * i, 1):
                    poly([(-17, 1), (20, 1, 26, -h, 38, -h)], a, 1, 6)
                    poly([(-17, -2), (18, -2, 24, -h - 2, 38, -h - 2)], rim, 1, 1.6)
                    poly(
                        [(43, -h + 2), (32, -h - 2, 24, -h - 4, 23, -h - 12)], a, 1, 4.5
                    )


def flowerbox(x, y, w, seed, d):
    a = Random(seed)
    dark = mix("4e3d30", "17253a", d)
    rect(x - w * 0.5, y, w, 10, dark)
    line(x - w * 0.5, y, x + w * 0.5, y, "e19953", 1.7)
    for i in range(23):
        k = x + w * a.uniform(-0.44, 0.44)
        u = k + a.uniform(-12, 12)
        v = y - a.uniform(4, 19)
        c = mix(a.choice(["718d47", "507c54", "315b49", "a1ac55"]), "28394b", d * 0.7)
        poly([(k, y), (k + 1, v + 2, u, v), (k + 7, y - 4, k, y)], c)
        if i % 3 == 0:
            col = mix(("f89373", "fff2c1")[i % 2], "cf6538", d)
            for j in range(4):
                dot(u + 2 * sin(1.57 * j), v + 2 * cos(1.57 * j), 2.3, col)
            dot(u, v, 1.4, "e3ad3e")


def opening(x, y, w, h, style, d, light, framed=True):
    a = mix("59392a", "231f2b", d)
    rim = mix("9d6c42", "81503c", d)
    with move(x, y):
        if framed:
            rect(-w * 0.5 - 6, -7, w + 12, h + 15, "39291c", 0.33)
            rect(-w * 0.5 - 4, -4, w + 8, h + 10, a)
            line(-w * 0.5 - 6, h + 6, w * 0.5 + 6, h + 6, rim, 2)
        iris = vert(
            0,
            h,
            mix("42352e", "623b34", light),
            mix("947352" if not d else "263642", "ffc455", light),
            mix("594831", "ea7241", light),
        )
        rect(-w * 0.5, 0, w, h, iris)
        if light:
            glow(0, h * 0.48, w * 0.75, "ffce5b", 0.65 * light)
        n = 4 if w < 60 else 6
        for i in range(n + 1):
            xx = w * (i / n - 0.5)
            line(xx, 0, xx, h, a, 3.5 if i in (0, n, n // 2) else 2)
            line(xx + 1, 0, xx + 1, h, rim, 0.66)
            if i == n:
                continue
            b = w / n
            for yy in [1, h - b] if h >= 2.2 * b else [1]:
                line(xx, yy + b, xx + b, yy + b, a, 1.95)
                if style % 2:
                    poly(
                        [
                            (xx, yy + 0.5 * b),
                            (xx + 0.5 * b, yy),
                            (xx + b, yy + 0.5 * b),
                            (xx + 0.5 * b, yy + b),
                            (xx, yy + 0.5 * b),
                        ],
                        a,
                        0.94,
                        1.45,
                    )
                else:
                    rect(xx + b * 0.26, yy + b * 0.26, b * 0.46, b * 0.46, a)
        for yy in [0, h * 0.81, h]:
            line(-w * 0.5, yy, w * 0.5, yy, a, 2.25)
        if light:
            glow(-4, h * 0.55, w * 1.43, "ffa245", 0.32 * light)


def bays(w, h, k):
    n = 1 if w < 143 else (2 if w < 218 else 3)
    for i in range(n):
        for j in range(2):
            xx = w * (i + 0.5) / n
            yield (
                xx,
                -h * (0.85 if j == 0 else 0.435),
                min(57, w / n * 0.68),
                h * (0.218 if j == 0 else 0.283),
                k * 7 + i * 2 + j,
            )


def building(w, h, d, k):
    rng = Random(k * 755)
    col = mix(rng.choice(["fff8d8", "f9f8e7", "fbefd4"]), "85929b", d)
    ledge = mix("625444", "252437", d)
    roof = mix("3c4b50", "15243b", d)
    rim = mix("809191", "45556a", d)
    brick = mix("858578", "494c58", d)
    gable = k % 3 == 1
    if not gable:
        rect(
            0,
            -h,
            w,
            h,
            vert(-h, -2, mix(col, roof, 0.27), col, col, mix(col, "466f75", 0.26)),
        )
        rect(0, -h, 11, h, roof, 0.17)
        for x, y, a, b, seed in bays(w, h, k):
            opening(x, y, a, b, seed, d, 0)
        rect(0, -h, w, h * 0.2, vert(-h, -h * 0.8, (roof, 0.62), (roof, 0)))
        for y in (-h, -h * 0.527):
            for xx in [13, w - 14]:
                poly(
                    [
                        (xx - 7, y + 8),
                        (xx + 8, y + 8),
                        (xx + 2, y + 29),
                        (xx - 3, y + 29),
                    ],
                    ledge,
                )
                line(xx - 6, y + 10, xx - 6, y + 25, "d89248", 1.2)
        tile(0, -h, w, h * 0.20, roof, rim)
        if h > 200:
            rect(
                0,
                -h * 0.55,
                w,
                h * 0.2,
                vert(-h * 0.55, -h * 0.35, (roof, 0.69), (roof, 0)),
            )
            tile(0, -h * 0.55, w, h * 0.068, roof, rim)
        if k % 2 == 0 and h > 211:
            y = -h * 0.576
            for n in range(2, int(w) - 2, 9):
                line(n, y, n, y - 22, ledge, 2.6)
            line(0, y - 21, w, y - 21, ledge, 5)
            line(0, y - 19, w, y - 19, "ae6840", 1.2)
        if k % 4 == 2:
            flowerbox(w * 0.51, -h * 0.64, w * 0.34, k, d)
    else:
        # Curved shoulders and layered copings echo the local fire walls.
        p = [
            (-4, -h - 13),
            (w * 0.125, -h - 13),
            (w * 0.19, -h - 14, w * 0.18, -h - 49, w * 0.26, -h - 50),
            (w * 0.33, -h - 50),
            (w * 0.415, -h - 50, w * 0.36, -h - 74, w * 0.5, -h - 75),
            (w * 0.625, -h - 74, w * 0.586, -h - 50, w * 0.68, -h - 50),
            (w * 0.77, -h - 50),
            (w * 0.84, -h - 48, w * 0.83, -h - 13, w * 0.91, -h - 13),
            (w + 6, -h - 13),
        ]
        poly(
            [(-4, -5)] + p + [(w + 5, 0)],
            lin(0, -h, w, 0, mix(col, "e6bc8c", 0.3), col, mix(col, "546e71", 0.30)),
        )
        for yy, b, c in [(10, 6, brick), (5, 4, col), (1, 10, roof), (-4, 2, rim)]:
            with move(0, yy):
                poly(p, c, 1, b)
        with move(w * 0.48, -h * 0.79):
            z = min(37, w * 0.185)
            dot(0, 0, z + 5, brick)
            dot(0, 0, z + 3, col)
            dot(0, 0, z, roof)
            dot(0, 0, z - 3, lin(-z, 0, z, 0, ledge, brick, ledge))
            for j in range(8):
                with move(0, 0, 1, rot=j * 45):
                    poly(
                        [
                            (0, -z),
                            (z * 0.48, -z * 0.59, 0, -4),
                            (-z * 0.48, -z * 0.59, 0, -z),
                        ],
                        rim,
                        1,
                        2.5,
                    )
            dot(0, 0, z * 0.23, roof)
            dot(0, 0, z * 0.13, col)
        opening(w * 0.5, -h * 0.42, w * 0.43, h * 0.24, k, d, 0)
        flowerbox(w * 0.51, -h * 0.18, w * 0.6, k, d)
    # Mineral marks on the plaster, with a darker damp strip above the landing.
    for j in range(90):
        x = rng.uniform(0, w)
        y = rng.uniform(-h * 0.96, -14)
        u = rng.uniform(1.5, 8)
        poly(
            [
                (x, y),
                (x + u, y + 1),
                (x + 0.4 * u, y + rng.uniform(3, 13)),
                (x - 2, y + 4),
            ],
            ledge,
            rng.uniform(0.016, 0.088),
        )
    rect(-2, -24, w + 5, 24, vert(-24, 0, brick, roof))
    for j in range(3):
        y = -23 + j * 8
        line(-2, y, w + 4, y, rim, 1.5)
        for i in range(9 + j % 2 * 14, round(w), 31):
            line(i, y, i, y + 7, roof, 1)
    line(0, -25, w, -25, ledge, 4)


@lru_cache(36)
def wall(w, h, d, k):
    return image(building, -25, -h - 103, w + 50, h + 123, 2.0, w, h, d, k)


def house(x, y, w, h, t, d=0, seed=0):
    with move(x, y):
        place(wall(w, h, d, seed), -25, -h - 103, w + 50, h + 123)
        if d:
            if seed % 3 == 1:
                return
            for u, v, z, b, k in bays(w, h, seed):
                if k % 5 == 4:
                    continue
                light = smooth((t - (45.7 + ((k * 17) % 41) * 0.24)) / 1.27)
                if light > 0:
                    opening(u, v, z, b, k, d, light, False)


def port(d, j):
    """Jointed stone landing with moss and a little flight of steps."""
    a = Random(j + 907)
    shadow = mix("314944", "141e36", d)
    light = mix("ccbe98", "6b7185", d)
    top = mix("9a9880", "34455e", d)
    poly([(-375, 478), (501, 478), (472, 520), (-280, 728)], shadow)
    for i in range(5):
        ax = -230
        while ax < 477:
            bx = min(478, ax + a.uniform(51, 121))

            def row(X, N):
                return 480 + (37 + 0.273 * (472 - X)) * N / 5

            p = [
                (ax, row(ax, i)),
                (bx, row(bx, i)),
                (bx, row(bx, i + 1) - 1.7),
                (ax, row(ax, i + 1) - 1.7),
            ]
            poly(p, mix(shadow, top, a.uniform(0.37, 0.87) - i * 0.068))
            line(*p[0], *p[1], light, 1.3, 0.62)
            ax = bx + 1.5
    poly(
        [(-210, 464), (507, 470), (482, 485), (-210, 494)],
        lin(0, 460, 0, 494, light, top),
    )
    for i in range(12):
        x = i * 41
        line(x, 470, x - 14, 490 - i * 0.5, shadow, 1.2, 0.8)
    for i in range(52):
        x = a.uniform(-120, 470)
        y = 512 + 0.274 * (472 - x)
        oval(
            x,
            y + a.uniform(-6, 9),
            a.uniform(1, 14),
            a.uniform(0.7, 3.8),
            mix("43613b", "1d2d37", d),
            0.76,
        )
    if j == 0:
        for i in range(7):
            x = 115 + 22 * i
            y = 485 + 18 * i
            poly(
                [(x - 23, y + 3), (x + 82, y - 6), (x + 86, y + 12), (x - 21, y + 23)],
                shadow,
            )
            poly(
                [(x - 24, y), (x + 54, y - 16), (x + 86, y - 7), (x - 1, y + 9)],
                mix(top, light, 0.35),
            )
            poly(
                [(x - 2, y + 8), (x + 86, y - 7), (x + 86, y + 9), (x, y + 24)],
                mix(shadow, top, 0.56),
            )
            line(x - 2, y + 8, x + 84, y - 7, light, 2)
    for u in (89, 235, 413):
        rect(u, 449, 15, 31, top, 1, 3)
        line(u + 2, 452, u + 2, 478, light, 2)
        oval(u + 7, 449, 8, 3, light)
