"""Paint and light for the two moments in the same photograph."""

from math import sin, cos, pi, sqrt, atan2, degrees, exp, floor, hypot, ceil
from functools import lru_cache
from contextlib import contextmanager
import random
import skia as sk
import ink
from ink import (
    lin,
    vert,
    rad,
    move,
    clip,
    paint,
    draw,
    path,
    rect,
    line,
    oval,
    dot,
    poly,
    glow,
    text,
    clamp,
    mix,
    lerp,
    smooth,
)

TAU = pi * 2


def e(t, a, b):
    return smooth((t - a) / (b - a))


def seq(t, *keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, u), (b, v) in zip(keys, keys[1:]):
        if t <= b:
            return lerp(u, v, e(t, a, b))
    return keys[-1][1]


def crop(x, y, w, h):
    return clip(path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)]))


def curve(p, c, w=2, a=1):
    poly(p, c, a, w)


def seg(a, b, c, w=1, alpha=1):
    line(*a, *b, c, w, alpha)


def ring(x, y, r, c, w, a=1):
    dot(x, y, r, c, a, w)


@contextmanager
def fog(a=1):
    ink.C.saveLayer(None, sk.Paint(Alphaf=clamp(a)))
    try:
        yield
    finally:
        ink.C.restore()


SAMPLER = sk.SamplingOptions(sk.FilterMode.kLinear)


def blit(pic, x, y, w=None, h=None, alpha=1, src=None):
    scale = 1.2 if (pic.width(), pic.height()) == (1920, 1080) else 1.0
    box = sk.Rect.MakeXYWH(x, y, w or pic.width() / scale, h or pic.height() / scale)
    p = sk.Paint(AntiAlias=True, Alphaf=clamp(alpha))
    if src is None:
        ink.C.drawImageRect(pic, box, SAMPLER, p)
    else:
        if isinstance(src, sk.Rect):
            src = (src.left(), src.top(), src.width(), src.height())
        ink.C.drawImageRect(
            pic, sk.Rect.MakeXYWH(*(v * scale for v in src)), box, SAMPLER, p
        )


def plate(w, h, fun):
    c = ink.C
    fac = 1.2 if (w, h) == (1600, 900) else 1
    s = sk.Surface(round(w * fac), round(h * fac))
    ink.C = s.getCanvas()
    ink.C.clear(0)
    ink.C.scale(fac, fac)
    try:
        fun()
    finally:
        ink.C = c
    return s.makeImageSnapshot()


def mirror_water(pic, t, y0, depth, alpha, compression=1, spread=1):
    # Perspective bands get wider and more displaced toward the camera.
    y = 0.0
    with move(0, y0, 1, -1):
        while y < depth:
            u = y / depth
            h = 1.6 + u * 3.1
            ph = y * 0.164 - t * 2.78
            s = (
                sin(0.92 * ph)
                + 0.57 * sin(2.14 * ph + 0.24 * y + 1.43 * t)
                + 0.33 * cos(1.07 * y + t * 2)
            )
            dx = (2 + u * 15) * s * spread
            above = max(
                1, y0 - y / compression + (1.6 + u * 5) * cos(ph * 0.46 + 0.33 * y)
            )
            sy = min(y0 - 0.5, above)
            sy2 = max(0.2, sy - h * 1.3 / compression)
            if sy > sy2:
                blit(
                    pic,
                    -32 + dx,
                    -y - h,
                    1664,
                    h + 0.63,
                    alpha * (1 - u * 0.71) * (0.83 + 0.15 * cos(ph)),
                    (0, sy2, 1600, sy - sy2),
                )
            y += h


@lru_cache(1)
def fibre():
    def gen():
        q = random.Random(3456)
        for i in range(67000):
            x = q.random() * 800
            y = q.random() * 450
            line(
                x,
                y,
                x + q.random() * 1.4,
                y + q.random() * 0.5,
                "ffeaa8" if i % 2 else "3b1724",
                q.uniform(0.42, 1.35),
                q.uniform(0.035, 0.095),
            )

    return plate(800, 450, gen)


def finish(t):
    rect(
        0,
        0,
        1600,
        900,
        rad(
            795,
            415,
            995,
            ("322738", 0),
            ("321c35", 0.0),
            ("181329", 0.32),
            pos=[0, 0.55, 1],
        ),
    )
    blit(fibre(), 0, 0, 1600, 900, 0.82)


def motes(t, night=0, count=38):
    rng = random.Random(34)
    for k in range(count):
        x = (rng.random() * 1700 + t * rng.uniform(2, 17)) % 1710 - 50
        y = (
            rng.random() * 1000 - t * rng.uniform(3, 16) + 19 * cos(0.6 * t + k)
        ) % 990 - 50
        r = rng.uniform(0.9, 3.3)
        a = (0.33 + 0.18 * sin(1.7 * t + k)) * (0.7 + 0.45 * night)
        dot(x, y, r, "fff4bf", a)
        if k % 6 == 0:
            glow(x, y, 11, "ffe79d", a * 0.7)


def bokeh(t, n=42):
    r = random.Random(9983)
    for i in range(n):
        x = r.uniform(-30, 1640) + 7 * cos(t * 0.53 + i)
        y = r.uniform(12, 860) + 6 * sin(t * 0.8 + i)
        rr = r.uniform(9, 64)
        a = 0.13 + 0.06 * sin(t * 1.7 + i)
        c = r.choice(("ffcb54", "fff4d5", "ff7c45", "ffd990", "8fe4dc"))
        glow(x, y, rr * 1.85, c, a * 0.8)
        dot(x, y, rr, c, a)


def bloom(x, y, r, cc="ffab73", core="ffdc65", turn=0):
    with move(x, y, r / 20, rot=turn):
        for i in range(5):
            with move(rot=i * 72):
                oval(0, -10, 8.5, 11, cc)
                line(0, -2, 1, -11, "fffac4", 1.1, 0.8)
        dot(0, 0, 4.9, core)
        dot(-1, -1, 1.6, "fffac4")


def plum(x, y, s, t=0):
    with move(x, y, s, abs(s), rot=1.3 * sin(t)):
        curve(
            [(-40, 24), (66, 109, 180, 24, 265, 113), (340, 166, 378, 96, 511, 165)],
            "382134",
            13,
        )
        curve([(123, 68), (269, -32, 311, 46, 358, 37)], "39273b", 6)
        curve([(205, 81), (309, 105, 310, 202, 404, 219)], "51303a", 5)
        curve([(356, 132), (401, 87, 478, 125, 511, 86)], "51303a", 4)
        for i, (a, b) in enumerate(
            [
                (24, 64),
                (81, 69),
                (143, 82),
                (169, 41),
                (196, 64),
                (238, 25),
                (259, 95),
                (278, 10),
                (299, 125),
                (346, 42),
                (354, 131),
                (385, 225),
                (449, 111),
                (460, 142),
                (515, 165),
                (300, 150),
                (329, 180),
                (294, 47),
            ]
        ):
            bloom(
                a,
                b,
                10 + 9 * (0.5 + 0.5 * sin(i * 4)),
                "ee7675" if i % 2 else "ffcf9f",
                "fcbf52",
                i * 28,
            )
            dot(a + 18, b + 13, 5, "d64453")


def tassel(x, y, h, t, cc="c12831"):
    with move(x, y, h / 49, rot=3.3 * sin(t * 1.9 + x)):
        line(0, 0, 0, 12, "ffbb41", 2)
        dot(0, 11, 4.4, "f5ba46")
        poly([(-4, 15), (-7, 48), (0, 51), (6, 47), (4, 15)], cc)
        for j in [-3, 0, 2]:
            line(j, 16, j * 1.7, 47, "ff9f43", 1, 0.7)
        rect(-5, 14, 10, 4, "ffd770")


def lantern(x, y, s, t=0, lit=1, kind=0, word=""):
    with move(x, y, s, rot=(2.6 + kind) * sin(x * 0.02 + 1.38 * t)):
        if lit:
            glow(0, 4, 128, "ff9838", 0.48 * lit)
        h = 41 if kind == 0 else 57
        for j in (-1, 1):
            rect(-21, h * j - 5, 42, 10, "53232c", 1, 3)
            rect(-17, h * j - 2, 34, 5, "fac364", 1, 2)
        col = rad(
            -7,
            0,
            59,
            mix("fa7143", "ffe386", lit),
            mix("d63a2a", "ff5824", lit),
            "aa1632",
        )
        oval(0, 0, 50, h, col)
        for a in (-0.88, -0.48, 0, 0.48, 0.88):
            curve(
                [
                    (a * 16, -h * 0.94),
                    (a * 62, -h * 0.57, a * 62, h * 0.56, a * 16, h * 0.94),
                ],
                "952039",
                1.55,
                0.52,
            )
        for i in (-1, 1):
            curve(
                [(-34, i * h * 0.74), (0, i * h * 0.90, 34, i * h * 0.74)],
                "ffe393",
                1.7,
                0.92,
            )
        if kind:
            dot(0, 0, 27, "ffe694", 0.6, 1.7)
        if word:
            text(word, 0, 13, 37, "6c2336", True, brush=True)
        tassel(0, h + 5, 48, t)


def bell(x, y, s, tilt=0):
    with move(x, y, s, rot=tilt):
        ring(0, 0, 3.2, "865027", 2)
        dot(0, 12, 11.6, "763120")
        dot(0, 11.5, 10.7, rad(-4, 6, 18, "ffffae", "ffce42", "dd7222", "873222"))
        curve([(-10, 13), (0, 18, 10, 13)], "ffec96", 2)
        curve([(-5, 19), (-4, 16, 2, 17), (3, 23)], "782c27", 1.7)
        dot(-4, 6, 2.3, "ffffe8")


def hanger(x, y, sc, t, angle=0, lit=1, turn=1):
    """Pivot is at the centre of the bamboo grip, body is suspended on two cords."""
    with move(x, y, sc):
        rect(-67, -6, 134, 13, vert(-6, 7, "fddd89", "c4792b", "8f4221"), 1, 6)
        for i in (-1, 1):
            rect(i * 56 - 5, -7, 10, 15, "b63828", 1, 3)
            line(i * 56, -7, i * 56, 7, "ffde78", 3)
        with move(rot=angle):
            a = angle * pi / 180
            for i in (-1, 1):
                line(i * 55 * cos(a), -i * 55 * sin(a), i * 66, 118, "f9b349", 3.8)
            with move(0, 169, turn, 1):
                fish(t, lit, 1, angle)


def fish(t, lit=1, inked=1, sw=0):
    # Curved bamboo ribs, vermilion paper, fins and hammered brass.
    if lit:
        glow(-7, 0, 235, "ff8831", 0.5 * lit, 0.8)
    ruby = vert(-70, 66, "ff9754", "ff4d25", "bb1834")
    gold = "ffd566"
    with move(104, -3, 1, 1, rot=sin(3.5 * t) * 5 + sw * 0.45):
        for side in (-1, 1):
            with move(0, 0, 1, side):
                p = [
                    (-8, 5),
                    (22, -19, 46, -67, 108, -78),
                    (88, -54, 121, 1, 42, 12),
                    (2, 11),
                ]
                poly(p, ruby)
                curve(p, gold, 3)
                for j in range(3):
                    curve(
                        [(0, 2), (67 - j * 14, -22 + j * 14, 98 - j * 8, -71 + j * 16)],
                        "ffda68",
                        2.1,
                    )
        dot(16, 1, 7, gold)
    crest = [
        (-73, -52),
        (-43, -101, 26, -126, 85, -101),
        (38, -92, 97, -78, 84, -52),
        (10, -24),
    ]
    poly(crest, ruby)
    curve(crest, gold, 3)
    for i in range(6):
        line(-51 + i * 20, -60, -18 + i * 15, -93 - 11 * sin(0.61 * i), "ffcf75", 2)
    body = path(
        [
            (-149, 7),
            (-159, -46, -103, -87, -39, -85),
            (66, -83, 102, -31, 130, 1),
            (89, 61, 43, 85, -46, 82),
            (-109, 80, -144, 53, -149, 7),
        ]
    )
    fill = rad(
        -17,
        -7,
        158,
        mix("ffbc73", "fff6bb", lit),
        mix("fc6a3e", "ffae3a", lit),
        "eb3228",
        "9f1631",
    )
    draw(body, fill)
    with clip(body):
        oval(-21, 68, 101, 32, "ffe69a", 0.6)
        for i in range(7):
            x = -47 + i * 26
            curve([(x, -90), (x + 42, -54, x + 42, 51, x, 90)], "9d2320", 2, 0.56)
        for i in range(5):
            for j in range(5):
                x, y = -17 + i * 30, j * 29 - 58 - (i % 2) * 14
                curve(
                    [(x, y - 14), (x + 26, y - 13, x + 26, y + 12, x, y + 14)],
                    "e64326",
                    3,
                    0.77,
                )
                curve(
                    [(x + 1, y - 10), (x + 18, y - 9, x + 17, y + 9, x + 1, y + 10)],
                    "fff0a2",
                    2,
                    0.95,
                )
        oval(-118, 0, 91, 111, rad(-90, 0, 99, "ffa744", "fa4725", "bf1730"))
        curve([(-45, -82), (12, -31, -4, 49, -51, 82)], "ffe287", 4)
        curve([(-127, 36), (-109, 62, -78, 62, -55, 41)], "ffb75e", 3)
        for i in range(3):
            dot(-112 + 12 * i, 33 + 6 * sin(i * 1.5), 4, "ffe689")
        for i in [0, 1, 2, 3, 4]:
            dot(14 + i * 15, -36 + sin(i) * 5, 2.8, "fffabb", 0.7)
    draw(body, "e9a643", 1, 3)
    with move(-17, 23, 1, 1, rot=-5 * sin(3 * t)):
        p = [(-5, 0), (25, 0, 39, 16, 54, 67), (34, 52, -11, 62, -5, 0)]
        poly(p, ruby)
        curve(p, "ffe182", 3)
        curve([(0, 10), (17, 37, 44, 57)], "ffbc53", 2)
    dot(-93, -14, 36, "aa2330")
    dot(-93, -14, 33, "ffcd4d")
    dot(-93, -14, 29, "fff6bc")
    dot(-93, -14, 24 * inked, "472539")
    dot(-93 - 2 * inked, -14 - 2 * inked, 19 * inked, "211932")
    dot(-93 - 10 * inked, -14 - 9 * inked, 7.8 * inked, "fffdf1")
    dot(-93 + 10 * inked, -14 + 7 * inked, 3 * inked, "ffde93")
    for j in (3, 14):
        oval(-149, j, 9, 6, "ff8463")
        oval(-150, j, 5, 4, "ec473a")
    with move(-35, 82, 1, 1, rot=sw * 1.3 + 8 * sin(4.4 * t)):
        line(0, 0, 0, 22, "dc3823", 3)
        dot(0, 11, 5, "7dcec3")
        bell(0, 22, 1.25)
        tassel(0, 51, 31, t)


def label(place, sub, t, scene=4, mark="宁"):
    a = e(t, 0.14, 0.69) * (1 - e(t, scene - 0.85, scene - 0.05))
    if a < 0.01:
        return
    with move(66, 65 + 10 * (1 - a)):
        rect(-12, -14, 240, 66, "182537", 0.34 * a, 8)
        rect(1, -2, 44, 44, "b82f26", 0.97 * a, 4)
        text(mark, 23, 32, 36, "fff3c6", True, a, True)
        text(place, 60, 33, 43, "fff8d9", False, a, True, limit=155)
        if sub:
            text(sub, 0, 77, 23, "fff3d9", False, a)
