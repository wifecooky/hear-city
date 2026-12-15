import ctypes as ct
import random
import functools
import math
import numpy as np
import skia as sk
from math import sin, cos, pi, sqrt, exp, atan2, radians
from functools import lru_cache
from contextlib import contextmanager

W, H = 1600, 900
S = 1.2
FPS = 24
fx = ct.CDLL("./fx.so")
fl = ct.c_float


def ptr(a):
    return ct.c_void_p(a.ctypes.data)


def clamp(x, a=0, b=1):
    return min(b, max(a, x))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def mix(a, b, t):
    t = clamp(t)
    return "".join(
        "%02x" % round(lerp(int(a[i : i + 2], 16), int(b[i : i + 2], 16), t)) for i in [0, 2, 4]
    )


@lru_cache(4096)
def basecolor(c):
    return int(c, 16)


def co(c, a=1):
    return (basecolor(c) & 0xFFFFFF) | (int(clamp(a) * 255 + 0.5) << 24)


def cols(c):
    return [co(*z) if isinstance(z, tuple) else co(z) for z in c]


def lin(x, y, X, Y, *c, pos=None):
    return sk.GradientShader.MakeLinear([(x, y), (X, Y)], cols(c), pos)


def vert(y, Y, *c, pos=None):
    return lin(0, y, 0, Y, *c, pos=pos)


def rad(x, y, r, *c, pos=None):
    return sk.GradientShader.MakeRadial((x, y), r, cols(c), pos)


def paint(c, a=1, w=0, blur=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(c, str):
        p.setColor(co(c, a))
    else:
        p.setShader(c)
        p.setAlphaf(clamp(a))
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    if blur > 0:
        p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, blur))
    return p


def rect(x, y, w, h, c, a=1, rounding=0):
    r = sk.Rect.MakeXYWH(x, y, w, h)
    if rounding:
        C.drawRoundRect(r, rounding, rounding, paint(c, a))
    else:
        C.drawRect(r, paint(c, a))


def oval(x, y, r, h, c, a=1, w=0, blur=0):
    if r <= 0 or h <= 0 or a <= 0:
        return
    C.drawOval(sk.Rect.MakeXYWH(x - r, y - h, 2 * r, 2 * h), paint(c, a, w, blur))


def dot(x, y, r, c, a=1, w=0, blur=0):
    oval(x, y, r, r, c, a, w, blur)


def line(x, y, X, Y, c, w=1, a=1):
    C.drawLine(x, y, X, Y, paint(c, a, w))


def path(pts, close=True):
    p = sk.Path()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        if len(pt) == 2:
            p.lineTo(*pt)
        elif len(pt) == 4:
            p.quadTo(*pt)
        else:
            p.cubicTo(*pt)
    if close:
        p.close()
    return p


def draw(p, c, a=1, w=0, blur=0):
    C.drawPath(p, paint(c, a, w, blur))


def poly(pts, c, a=1, w=0, blur=0):
    draw(path(pts, not w), c, a, w, blur)


def glow(x, y, r, col, a=1, s=1):
    with move(x, y, 1, s):
        dot(0, 0, r, rad(0, 0, r, (col, a), (col, a * 0.42), (col, 0), pos=[0, 0.34, 1]))


@contextmanager
def move(x=0, y=0, sc=1, sy=None, rot=0):
    C.save()
    C.translate(x, y)
    if rot:
        C.rotate(rot)
    C.scale(sc, sc if sy is None else sy)
    yield
    C.restore()


@contextmanager
def clip(p):
    C.save()
    C.clipPath(p, True)
    yield
    C.restore()


RNG = random.Random
samp = sk.SamplingOptions(sk.FilterMode.kLinear)


def cached(func):
    @lru_cache(40)
    def art(params, w, h, scale):
        global C
        canvas = C
        surf = sk.Surface(round(w * scale), round(h * scale))
        C = surf.getCanvas()
        C.clear(0)
        C.scale(scale, scale)
        func(*params)
        C = canvas
        return surf.makeImageSnapshot()

    @functools.wraps(func)
    def show(*params, x=0, y=0, w=2000, h=940, z=1, opacity=1, scale=1.25):
        if opacity < 0.002:
            return
        im = art(params, w, h, scale)
        C.drawImageRect(im, sk.Rect.MakeXYWH(x, y, w * z, h * z), samp, sk.Paint(Alphaf=clamp(opacity)))

    return show


def water(y, t, lx, beam=1, intensity=0.66, dark=0, scale=1):
    C.flush()
    fx.liquid(
        ptr(A),
        A.shape[1],
        A.shape[0],
        round(y * S),
        fl(t),
        fl(lx),
        fl(beam),
        fl(intensity),
        dark,
        fl(scale),
    )


def ripple(x, y, age, r, ratio=0.29, col="fff3cf", pace=1, opacity=1):
    for i in range(4):
        u = (age * pace - i * 0.145) / 1.8
        if 0 < u < 1:
            d = r * (1 - (1 - u) ** 1.6)
            a = opacity * (1 - u) ** 1.35 * (1 - 0.11 * i)
            oval(x, y, d, d * ratio, "093d42", 0.35 * a, 3 + 4 * (1 - u))
            oval(x, y - 1, d, d * ratio, col, a, 1.2 + 2 * (1 - u))
            oval(x, y - 3, d + 6, d * ratio + 3, col, 0.39 * a, 1.2)


def frame(fn, t):
    global A, C
    A = np.zeros((round(H * S), round(W * S), 4), dtype=np.uint8)
    surface = sk.Surface(A)
    C = surface.getCanvas()
    C.clear(co("f4eccb"))
    C.scale(S, S)
    fn(t)
    C.flush()
    return A


def jpeg(a, name):
    sk.Image.fromarray(a, colorType=sk.ColorType.kRGBA_8888_ColorType).save(
        name, sk.EncodedImageFormat.kJPEG, 95
    )


def cloud(x, y, w, h, c, a, r):
    with move(x, y, w / 100, h / 100):
        for i in range(19):
            ix = r.uniform(-57, 57)
            oval(
                ix,
                r.uniform(-24, 24) + ix * 0.14,
                r.uniform(9, 43),
                r.uniform(1, 7),
                c,
                a * r.uniform(0.045, 0.25),
            )


def horizon(t, colors, sx, sy, r=85, moon=False):
    rect(0, 0, W, H, vert(0, 640, *colors))
    if moon:
        glow(sx, sy, r * 3.6, "ffebb6", 0.22)
        dot(sx, sy, r, vert(sy - r, sy + r, "fffbdb", "fed496"))
        dot(sx, sy, r + 6, "ffe7a4", 0.35, 1.2)
        rr = RNG(733)
        for i in range(156):
            x, y = rr.random() * 1600, rr.random() * 481
            dot(x, y, rr.uniform(0.45, 1.55), "fffadd", 0.52 + 0.29 * sin(i + t * 1.3))
    else:
        glow(sx, sy, 500, "ffb656", 0.38)
        glow(sx, sy, r * 2, "fff9cf", 0.8)
        dot(sx, sy, r, vert(sy - r, sy + r, "ffffe9", "ffefab"))
    rr = RNG(241)
    for i in range(36):
        cloud(
            (rr.random() * 2150 - 270) + t * (2 + i % 4),
            rr.uniform(40, 485),
            rr.uniform(80, 460),
            rr.uniform(6, 51),
            "ffd8b2" if not moon else "a4cad1",
            rr.uniform(0.09, 0.55) * (0.48 if moon else 1),
            rr,
        )


def foliage(x, y, r, c, c2, rr, n=32):
    oval(x, y, r, r * 0.68, c)
    for k in range(n):
        a = k / n * pi * 2
        u = rr.uniform(0.23, 1.02)
        dx = cos(a) * r * u
        dy = sin(a) * r * 0.81 * u
        col = mix(c, c2, clamp(0.35 - dy / r * 0.63 + rr.uniform(-0.55, 0.32)))
        d = rr.uniform(0.08, 0.37) * r
        oval(x + dx, y + dy, d, d * rr.uniform(0.5, 1.2), col, 0.89)
        if n > 17:
            for l in range(3):
                oval(
                    x + dx + rr.uniform(-d, d),
                    y + dy + rr.uniform(-d, d),
                    rr.uniform(0.015, 0.13) * r,
                    rr.uniform(0.02, 0.09) * r,
                    col,
                    0.92,
                )


def tree(x, y, h, c, c2, rr):
    line(x, y, x + 2, y - h * 0.72, c, h * 0.048)
    for i in range(7):
        dx = rr.uniform(-0.29, 0.29) * h
        dy = rr.uniform(0.42, 0.89) * h
        line(x, y - h * 0.26, x + dx, y - dy, c, h * 0.018)
        foliage(x + dx, y - dy, h * rr.uniform(0.13, 0.255), c, c2, rr, 18)


@cached
def rangeart(seed, base, amp, col, bot, kind=0, peak=0):
    rr = RNG(seed)
    X = np.arange(0, 2102, 2)
    Y = np.zeros_like(X, dtype=float)
    for div, f in [(280, 1), (128, 0.32), (51, 0.109), (19, 0.043), (7, 0.024), (2, 0.013)]:
        knots = np.arange(-div, 2101 + div * 2, div)
        vals = np.array([rr.uniform(-1, 1) for _ in knots])
        z = X / div
        ind = np.floor(z).astype(int) + 1
        z = z - np.floor(z)
        z = z * z * (3 - 2 * z)
        Y += amp * f * (vals[ind] + (vals[ind + 1] - vals[ind]) * z)
    if peak:
        Y = base - amp * np.exp(-(((X - peak) / 235.0) ** 2)) + Y * 0.198
    else:
        Y += base
    if kind:
        for i in range(len(X)):
            if i % 2 == 0:
                x = X[i]
                y = Y[i]
                s = rr.uniform(1, 5) * kind
                k = mix(col, bot, rr.random() * 0.24)
                oval(x, y, s, s * rr.uniform(0.4, 2), k)
                for j in range(3):
                    dot(x + rr.uniform(-s, s), y - rr.random() * s * 1.7, s * 0.43, k)
    y0 = min(Y)
    p = path(list(zip(X, Y)) + [(2100, 990), (0, 990)])
    draw(p, vert(y0, max(Y) + amp * 0.6, col, bot))
    with clip(p):
        for i in range(1250):
            j = rr.randrange(len(X))
            x = X[j]
            y = Y[j] + rr.uniform(0, amp * 0.9)
            b = rr.uniform(5, 44)
            poly(
                [
                    (x, y),
                    (x + b * 0.7, y + b * 0.55),
                    (x + b * 1.1, y + b * 1.7),
                    (x + b * 0.34, y + b * 0.75),
                ],
                rr.choice([col, bot]),
                rr.uniform(0.04, 0.21),
            )
        if kind:
            for i in range(400):
                j = rr.randrange(len(X))
                x = X[j]
                y = Y[j] + rr.uniform(0, amp)
                foliage(
                    x, y, rr.uniform(2, 7.5) * kind, mix(col, bot, rr.uniform(0.12, 0.72)), bot, rr, 9
                )


@cached
def isle(seed, c, c2, c3):
    rr = RNG(seed)
    for x in range(0, 2100, 9):
        h = 21 + 8 * sin(x * 0.04) + rr.uniform(-4, 15)
        foliage(x, 101 - h * 0.34, h * 0.75, rr.choice([c, c2]), c3, rr, 15)
        if rr.random() < 0.18:
            tree(x, 103, h * 1.85, c, c3, rr)
    rect(0, 97, 2100, 12, c)
    for i in range(520):
        oval(rr.random() * 2100, rr.uniform(87, 107), rr.random() * 21 + 2, rr.random() * 2, c2, 0.56)


def mountains(t, night=False):
    if not night:
        cols = [("afc6af", "fff0c9"), ("83aaa0", "f7e6c2"), ("568e89", "d9dfbc"), ("266763", "a9c897")]
    else:
        cols = [("456480", "96a8b0"), ("38546e", "8ca5a2"), ("274461", "608294"), ("112b45", "216071")]
    for j, (a, b) in enumerate(cols):
        rangeart(
            [81, 49, 284, 91][j],
            [338, 395, 447, 522][j],
            [144, 101, 98, 83][j],
            a,
            b,
            [0, 0, 1, 1.4][j],
            x=-176 - t * (1.6 + j * 2),
            w=2100,
        )


def pagoda(x, y, size, red="853e27", ink="153638", gold="ffcc72"):
    with move(x, y, size):
        # the five roofs and the stepped plinth
        for i in range(3):
            w = 99 - i * 12
            rect(-w, -12 - i * 13, w * 2, 14, ink)
            rect(-w, -12 - i * 13, w * 2, 4, gold, 0.8)
            for j in range(-w + 3, w, 9):
                rect(j, -15 - i * 13, 2.4, 9, "e1ae67")
        for level in range(5):
            with move(0, -40 - 51 * level):
                w = 62 - 4.6 * level
                rect(-w, -35, w * 2, 35, red)
                rect(-w, -31, w * 2, 19, ink, 0.74)
                for i in range(-8, 9):
                    xx = w * i / 8
                    rect(xx - 1.3, -32, 2.6, 31, "ec914a")
                    if i % 2:
                        rect(xx + 1, -24, 3, 12, "ffdf8f")
                rect(-w - 9, -8, 2 * w + 18, 6, ink)
                line(-w - 11, -6, w + 11, -6, gold, 1.5)
                for v in range(round(-w - 9), round(w + 9), 6):
                    rect(v, -13, 1.3, 8, gold)
                line(-w - 9, -13, w + 9, -13, gold, 1.2)
                m = w + 30
                top = -55 if level != 4 else -82
                poly(
                    [
                        (-m, -46),
                        (-m * 0.78, -32, -w * 0.72, -44, -w * 0.61, -51),
                        (0, top),
                        (w * 0.61, -51),
                        (m * 0.77, -37, m * 0.94, -39, m, -46),
                        (m - 7, -34),
                        (w, -30),
                        (0, -28),
                        (-w, -30),
                        (-m + 6, -35),
                    ],
                    ink,
                )
                for side in [-1, 1]:
                    poly([(side * m, -47), (side * (m - 11), -29, 0, -32)], gold, 0.86, 2.2)
                    poly([(0, top), (side * w * 0.37, -40, side * (w * 0.84), -32)], "58928a", 0.91, 2.5)
                    dot(side * m, -46, 1.7, gold)
                    line(side * (m - 5), -39, side * (m - 5), -31, ink, 1.2)
                    dot(side * (m - 5), -30, 1.5, red)
                if level == 4:
                    line(0, top, 0, top - 55, ink, 3)
                    for i in range(7):
                        oval(0, top - i * 6, 12 - i * 1.32, 3, ink)
                        line(-(10 - i), top - i * 6, 0, top - i * 6, gold, 1.3)
                    dot(0, top - 48, 3.9, gold)


@cached
def leifeng(night):
    a, b, c = ("112e3d", "225160", "457168") if night else ("164c47", "386f57", "9ea944")
    rr = RNG(197)
    pagoda(
        505, 335, 0.91, *(["632e30", "172436", "ffa958"] if night else ["ae4428", "223a39", "ffda80"])
    )
    for u in range(0, 1020, 8):
        y = 504 - 163 * exp(-(((u - 513) / 239) ** 2)) + 11 * sin(u * 0.031)
        rect(u, y, 10, 560 - y, b)
        if rr.random() < 0.34:
            tree(u, y + 25, rr.uniform(19, 78), a, b, rr)
        foliage(u, y, rr.uniform(11, 25), a, c, rr)
    for i in range(460):
        u = rr.uniform(0, 1020)
        y = 504 - 151 * exp(-(((u - 513) / 239) ** 2)) + 13 * sin(u * 0.031) + rr.uniform(0, 140)
        if y > 550:
            continue
        k = rr.uniform(0.0, 0.65)
        foliage(u, y, rr.uniform(6, 33), mix(a, b, k), mix(b, c, rr.uniform(0.07, 1)), rr, 22)
    for i in range(8):
        u = 180 + i * 82
        yy = 453 + rr.uniform(-18, 32)
        rect(u - 16, yy, 32, 14, "eec881")
        poly([(u - 25, yy), (u - 12, yy - 10), (u + 11, yy - 10), (u + 25, yy)], a)
        for j in range(-13, 15, 5):
            rect(u + j, yy + 2, 3, 9, a)


def between(p, q, k):
    return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))


def plus(p, dx=0, dy=0):
    return p[0] + dx, p[1] + dy


def angleof(p, q):
    return math.degrees(atan2(q[1] - p[1], q[0] - p[0]))


def axis(p, q):
    x = q[0] - p[0]
    y = q[1] - p[1]
    n = math.hypot(x, y) or 1.0
    return (x / n, y / n)


def wing_pose(phase, power, bank, side):
    # Downstroke opens the hand wing. During recovery the wrist folds and the tips lag.
    lift = sin(phase)
    lift2 = sin(phase - 0.68)
    trail = sin(phase - 1.04)
    sweep = (0.5 + 0.5 * cos(phase - 0.27)) * power
    elev = 0.185 + power * (0.135 + 0.913 * lift) + side * bank
    wrist = 0.032 + power * (0.02 + 1.18 * lift2) + side * bank
    tip = -0.05 + power * (0.16 + 1.17 * trail) + side * bank
    return elev, wrist, tip, sweep


def ribbon(p0, p1, p2, p3, u):
    v = 1 - u
    pos = tuple(
        v**3 * p0[k] + 3 * u * v * v * p1[k] + 3 * u * u * v * p2[k] + u**3 * p3[k] for k in [0, 1]
    )
    d = tuple(
        3 * v * v * (p1[k] - p0[k]) + 6 * u * v * (p2[k] - p1[k]) + 3 * u * u * (p3[k] - p2[k])
        for k in [0, 1]
    )
    l = math.hypot(*d) or 1
    return pos, (-d[1] / l, d[0] / l), l


def egretwing(phase, power, bank, side):
    e, wrist, tip, sweep = wing_pose(phase, power, bank, side)
    sign = -side
    near = side > 0
    a = (-3, -2)
    # Project a bent leading edge; the primary feathers follow a delayed wrist.
    h = -sin(e) * 30 - sin(wrist) * 15 - sin(tip) * 20 + side * 6
    dx = sign * (47 - 10 * sweep - 0.238 * abs(h)) - 6.0
    q = plus(a, dx, h)
    b = plus(a, 0.29 * dx + 1.9, -22 * sin(e) + side * 3)
    c = plus(q, -0.25 * dx + 2.9, 23 * sin(tip) - side * 3)
    shade = "f7f3dc" if near else "c9d0ce"
    hi = "fffbe6" if near else "ecece0"
    low = "b4b6ac" if near else "7f95a4"

    def wingpt(u, k):
        p, n, _ = ribbon(a, b, c, q, u)
        # Foreshortening is continuous even when the wing turns edge-on.
        span = 0.28 + 0.72 * (1 - abs(n[1]) ** 2)
        r = (7.35 + 3 * sin(u * pi)) * (1 - 0.22 * u) * span
        if u > 0.79:
            r *= 1 - 0.33 * smooth((u - 0.79) / 0.21)
        return plus(p, n[0] * k * r * sign, n[1] * k * r * sign)

    left = [wingpt(i / 27, -1) for i in range(28)]
    right = [wingpt(i / 27, 1) for i in range(27, -1, -1)]
    under = path(left + right)
    draw(under, lin(*a, *q, shade, mix(low, shade, 0.38), hi))
    for j in range(8):
        k = j / 4 - 1
        p = wingpt(0.59, k)
        end = wingpt(1, k)
        d = axis(wingpt(0.83, k), end)
        l = 2.9 + 5 * sin((j + 0.5) * pi / 8)
        out = plus(end, l * d[0], l * d[1])
        pp = [p, (*wingpt(0.84, k - 0.08), *out), (*wingpt(0.96, k + 0.32), *wingpt(0.61, k + 0.29))]
        poly(pp, lin(*p, *out, shade, hi if j % 2 else mix(hi, shade, 0.25)))
        poly([wingpt(0.77, k), (*wingpt(0.92, k), *out)], low, 0.61, 0.44)
    with clip(under):
        for j in range(10):
            v = 0.11 + j * 0.061
            poly(
                [
                    wingpt(v, -0.51),
                    (*wingpt(v + 0.124, 0.42), *wingpt(v + 0.071, 1.05)),
                    (*wingpt(v + 0.121, 0.79), *wingpt(v + 0.105, -0.55)),
                ],
                hi,
                0.39,
            )
        poly(
            [wingpt(j / 24, -1) for j in range(25)]
            + [wingpt(j / 24, 0.14 + sin(j * 0.55) * 0.12) for j in range(24, -1, -1)],
            lin(*a, *q, shade, hi),
            0.8,
        )
        poly(left, hi, 0.96, 1.55)


def egret(phase, power, bank):
    egretwing(phase, power, bank, -1)
    # paired trailing legs and extended toes
    for k in [-1, 1]:
        h = (-39, 3 + 1.7 * k)
        p = (-56, 4 + 2.65 * k)
        poly([(-13, 1), h, p], "33333a", 1, 1.35)
        for j in [-1, 0, 1]:
            line(*p, -63 + 0.65 * abs(j), p[1] + j * 1.2 + 0.35, "dc9432", 0.78)
    poly(
        [(-6, -3), (-16, -5, -27, -4, -33, -1), (-28, -0.1), (-33, 1.6), (-26, 2), (-30, 4), (-8, 4)],
        "f4e9ca",
    )
    # folded neck in flight, compact shoulder, level head
    poly(
        [
            (-27, 0),
            (-11, -8, 0, -8, 9, -4),
            (16, -1, 18, 1, 22, 0),
            (22, -3, 15, -7, 20, -12),
            (23, -15, 28, -13, 32, -14),
            (35, -16, 41, -15, 43, -11),
            (41, -8, 38, -8, 33, -9),
            (29, -9, 24, -11, 24, -9),
            (25, -7, 33, -2, 28, 3),
            (22, 10, 11, 4, 7, 4),
            (0, 7, -12, 5, -27, 0),
        ],
        vert(-12, 6, "fff9e8", "fffadd", "d8d9cf"),
    )
    poly([(13, 3), (24, 7, 30, 4, 26, 0)], "b5b9ad", 0.77, 0.86)
    poly([(41, -12), (60, -11), (41, -9.4), (38, -10.2)], "e39926")
    line(42, -10.75, 58, -11, "724628", 0.55)
    dot(37.7, -12.04, 1.28, "ffb330")
    dot(37.95, -12, 0.78, "161a22")
    poly([(34, -14), (27, -15, 24, -12)], "fffbea", 1, 0.8)
    egretwing(phase, power, bank, 1)


def egrets(u):
    # Two egrets, staccato strokes giving way to a long asymmetric glide over the bore.
    for i, (x, y, z, phase0) in enumerate(
        [
            (-285 + 356 * u, 218 - 12 * u + 21 * sin(1.47 * u + 0.55), 1.20, 0.72),
            (-145 + 434 * u, 311 - 25 * u + 24 * sin(1.51 * u - 0.7), 1.94, 4.33),
        ]
    ):
        if x + z * 73 < 0 or x - z * 73 > 1600:
            continue
        phase = phase0 + u * (8.4 if not i else 7.9) + 0.22 * sin(3.15 * u)
        glide = smooth((u - (1.27 + 0.29 * i)) / 0.44) * (1 - smooth((u - (2.11 + 0.19 * i)) / 0.61))
        power = 0.84 - 0.734 * glide
        bank = 0.12 * sin(1.78 * u + 0.13 + i) + glide * 0.216
        y += 3.5 * power * sin(phase - 2.4)
        with move(x, y, z, z, -2.7 + 1.9 * cos(1.48 * u) + 1.24 * power * sin(phase - 1.9)):
            egret(phase, power, bank)


def swallow(phase, power, bank, col, op):
    # Fork-tailed birds in the middle distance
    def spread(s):
        e, wrist, tip, sweep = wing_pose(phase, power, bank, s)
        root = (-0.25, -0.74)
        dx = -s * (25 - 5.5 * sweep - 3.3 * abs(sin(e))) - 3.6
        dy = -10 * sin(e) - 12 * sin(tip) + s * 4
        tip0 = plus(root, dx, dy)
        elbow = plus(root, dx * 0.33 + 1.4, -10.5 * sin(e) + s * 2)
        wrist0 = plus(tip0, -dx * 0.26 + 2.2, 9.5 * sin(tip) - s * 2.3)

        def pt(t, k):
            p, n, _ = ribbon(root, elbow, wrist0, tip0, t)
            r = (0.88 + 0.32 * abs(n[0])) * (1.9 + 1.51 * sin(pi * t)) * (1 - t**1.57)
            return plus(p, n[0] * k * r, n[1] * k * r)

        poly(
            [pt(i / 14, -0.92) for i in range(15)] + [pt(i / 14, 0.94) for i in range(13, -1, -1)],
            col,
            op,
        )
        poly([pt(i / 14, -0.45) for i in range(15)], col, op, 0.68)

    spread(-1)
    poly(
        [
            (12, -1),
            (9, -1.56),
            (7, -3.5, 5, -2.4, 3, -1.91),
            (0, -2.62, -3, -1.39, -5, -1),
            (-14, -3.15),
            (-9, 0.24),
            (-14, 3.15),
            (-4, 1.1),
            (1, 2.9, 6, 1.75, 8, -0.04),
        ],
        col,
        op,
    )
    spread(1)


def birds(t, x, y, scale=1, number=6, col="183c43", op=1, flip=1):
    seed = number * 31 + int(x)
    rr = RNG(seed)
    # one lane for each bird. Their spacings are preserved on glides.
    for i in range(number):
        idx = number - 1 - i
        lane = (i - (number - 1) * 0.5) * 69.5
        offs = rr.uniform(-9, 9)
        p = rr.uniform(0, 2 * pi)
        size = rr.uniform(0.62, 0.98) * scale * (1 - 0.037 * (i % 3))
        speed = 94 if number != 8 else 111
        u = x + flip * (scale * (lane + offs) + speed * t + 13 * sin(0.96 * t + p))
        v = (
            y
            + scale * (((-1) ** i) * 17 + rr.uniform(-13, 14) + (idx % 3) * 8)
            + 12 * sin(p + t * 1.35)
            - 8.1 * t
        )
        if number == 6:
            v = 102 + (v - y) * 0.51 - 1.1 * t
        if number == 8:
            v = 92 + (v - y) * 0.72
        phase = p + rr.uniform(12, 16) * t + 0.38 * sin(t * 2.8 + p)
        power = 0.11 + 0.82 * smooth((cos(t * 2.88 + p * 0.83) + 0.56) / 1.27)
        rot = 4.8 * sin(0.98 * t + p) + 2.2 * sin(phase - 0.65) * power - 4
        with move(u, v + 1.6 * sin(phase - 2) * power, size * flip, size, rot):
            swallow(phase, power, 0.26 * sin(p + t * 1.12), col, op)


def willow(x, y, r, tm, seed, count=10, night=0):
    rr = RNG(seed)
    cols = (
        ["124347", "206454", "427f42", "93ab4f", "bfd15d"]
        if not night
        else ["091c2c", "0c2837", "133444", "214a53", "376063"]
    )
    with move(x, y, r, abs(r)):
        poly([(-110, -44), (12, 49, 145, -13, 273, 130), (135, -25, 31, 12, -110, -74)], cols[0])
        for j in range(count):
            X = rr.uniform(-24, 270)
            Y = 0.002 * X * X - 25
            L = rr.uniform(180, 556) * (1 - 0.00105 * X)
            p = rr.random() * pi * 2
            shift = rr.uniform(-48, 48)

            def branch(u):
                return (
                    X + (shift + 35 * sin(tm * 1.2 + p + u * 1.4)) * u + 9 * sin(4 * u + p) * u,
                    Y + u * L - 7 * u * sin(tm * 1.5 + p),
                )

            poly([branch(i / 24) for i in range(25)], cols[1], 0.96, 1.65)
            k = rr.randrange(2)
            for i in range(0, round(L), 14):
                u = i / L
                xx, yy = branch(u)
                side = rr.choice([1, -1])
                a = rr.uniform(14, 47) * side - 21 * sin(tm * 1.65 + p + u * 1.4)
                l = rr.uniform(22, 58)
                with move(xx, yy, 1, l / 45, a):
                    poly(
                        [(0, 0), (-9, 12, -4, 28, 3, 45), (2, 28, 10, 14, 0, 0)],
                        cols[k + rr.randint(0, 2) + int(u > 0.6)],
                        0.94,
                    )


def passengers(t, night):
    # Rail in front of the seated figures, with enough space under the canopy
    for j, (x, c) in enumerate([(-16, "bc3a20"), (53, "216263")]):
        with move(x, -47, 1, 1, 0.92 * sin(t + j)):
            if night:
                c = mix(c, "0e1a27", 0.35)
            poly(
                [(-13, 12), (-12, -3, -11, -17, -3, -19), (6, -22, 10, -15, 10, -8), (17, 4), (17, 12)],
                lin(-10, 0, 13, 0, mix(c, "180f17", 0.45), c),
            )
            poly([(-6, -19), (6, -10, 8, -17)], "fed694", 1, 2.45)
            bridgehead(0, -23.6, 0.78, -5 + sin(t * 0.84 + j) * 3, "mother" if not j else "friend", t)
            if not j:
                a = 0.5 - 0.5 * cos(1.36 * t)
                wrist = (22 + 1.9 * a, -4 - 17 * a)
                e = elbow((-3, -13), wrist, 14.8, 13.2)
                tapered((-3, -13), e, 4.6, 3.6, "eb6832")
                tapered(e, between(e, wrist, 0.83), 3.6, 3.31, "da4d25")
                tapered(between(e, wrist, 0.8), wrist, 2.2, 1.86, "efab77")
                line(*wrist, wrist[0] + 4, wrist[1] - 1 - 2 * a, "ffcb8a", 1.38)
            else:
                poly([(-6, -14), (-6, -1, 12, -2, 15, 2)], "477a6c", 1, 6.2)


def sculler(t, night):
    # The yuloh, both hands and the ripples share a single oarlock reference.
    p = sin(t * 2.38)
    k = cos(t * 2.38)
    pivot = (-156, -35.5)
    vec = (69 + 12 * p, -36 + 6 * k)

    def at(u):
        return plus(pivot, vec[0] * u, vec[1] * u)

    grip = at(0.948)
    second = at(0.624)
    tip = at(-1.2)
    shirt = "196057" if not night else "162837"
    ink = "122735" if not night else "0d1a24"
    mid = "2f7665" if not night else "183242"
    belt = "b74721" if not night else "833529"
    skin = "dd8751"
    hip = (-116 + 4 * p, -58 - 1.3 * k)
    shoulder = (-110 + 10.5 * p, -86 + 2.7 * k)
    for i, foot in enumerate([(-132, -22), (-96, -22)]):
        start = plus(hip, i * 6 - 3, 1)
        knee = elbow(start, foot, 22, 19.6, -1)
        tapered(start, knee, 6.37, 5.31, ink, mid if i else None)
        tapered(knee, foot, 5.3, 4.27, ink)
        oval(foot[0] + 1, -22, 7, 2.73, "2b2625")
    ec = elbow(plus(shoulder, 2), grip, 18, 18)
    tapered(plus(shoulder, 1), ec, 5.53, 4.3, shirt)
    tapered(ec, grip, 4.44, 3.19, mid)
    torso = angleof(hip, shoulder) + 90
    with move(*hip, rot=torso):
        poly(
            [(-13, 7), (-9, -6, -17, -29, -5, -32), (10, -35, 13, -26, 10, -15), (12, 6)],
            lin(-11, -24, 15, -8, ink, shirt, mid),
        )
        poly([(2, -28), (8, -22, 9, -6)], "f5b65d", 1, 1.55)
        poly([(-12, -2), (-1, 0, 12, -4)], belt, 1, 4.9)
        poly([(-12, -3), (-17, 1, -13, 6, -21 + sin(t * 4), 9), (-12, 9, -15, 3, -7, 0)], belt)
        poly([(-7, -31), (-2, -28, 6, -26, 9, -29)], "f2d786", 1, 2.53)
    head = plus(shoulder, 3, -10)
    bridgehead(*head, 0.938, 5 + 4 * sin(2.38 * t), "friend", t)
    with move(*plus(head, -1, -7), 0.36, 0.36, 2.2 + 2.8 * k):
        bamboo_hat()
    # A bronze pin holds the shaft on the gunwale.
    line(-156, -27, *pivot, "723f25", 6)
    dot(*pivot, 4.2, "c99245")
    line(*at(1.045), *tip, "51311f", 4.6)
    line(*plus(at(1.045), 0, -1.3), *plus(tip, 0, -1.3), "dca457", 1.3)
    poly(
        [
            at(-0.75),
            (*plus(at(-0.86), -4, -3), *plus(at(-1.27), -2, -4)),
            (*plus(at(-1.31), -3, 1), *plus(at(-1.26), 3, 4)),
            (*plus(at(-0.91), 3, 3), *at(-0.72)),
        ],
        "82422b",
    )
    line(*at(-0.8), *at(-1.17), "b66738", 2.6)
    dot(*pivot, 2.86, "d29c40")
    dot(*pivot, 1.1, ink)
    a = plus(shoulder, -4, 1)
    e = elbow(a, second, 18.45, 16.2)
    tapered(a, e, 6.07, 4.88, shirt, mid, ink)
    tapered(e, second, 4.83, 3.6, "388372" if not night else mid, shirt, ink)
    for hand, el in [(grip, ec), (second, e)]:
        tapered(between(el, hand, 0.53), between(el, hand, 0.85), 4.18, 3.43, "efc988", "f9e2a2")
        with move(*hand, rot=angleof(pivot, grip)):
            rect(-3.23, -3.8, 7.32, 6.12, skin, 1, 2.3)
            line(-2, -1.38, -2, 1.12, "f3ac6a", 1.42)
            line(0.4, -1.84, 0.4, 1.51, "f3ac6a", 1.42)
            oval(1, -2.88, 3.89, 1.76, "ffbb77")
    # Short, broken highlights at the point of immersion.
    for j in range(3):
        f = (t * 0.78 + j / 3) % 1
        oval(tip[0] - 31 * f, tip[1] + 6 * f, 10 + 47 * f, 1.4 + 6 * f, "ffe6ab", 0.9 * (1 - f), 1.4)
    oval(tip[0] - 8, tip[1] + 0.3, 20, 1.4, "ffdc9f", 0.59)


def rowboat(x, y, z, tm, night=False, lamp=False):
    d = "302526" if not night else "0a1a27"
    b = "894125" if not night else "462837"
    light = "fed07e" if not night else "fa994b"
    with move(x, y, z, z, 1.2 * sin(tm * 2)):
        for i in range(8):
            u = (tm * 0.6 + i * 0.171) % 1
            oval(
                -133 - 210 * u,
                3 + sin(i) * 4,
                38 + 161 * u,
                4 + 14 * u,
                "f4e9b8",
                (0.7 if not night else 0.33) * (1 - u),
                1.65,
            )
        oval(0, 2, 170, 15, d, 0.61)
        for i in range(12):
            oval(8 * cos(i), i * 2 + 2, 149 - 9 * i, 2, b, 0.5 * (1 - i / 12))
        for x0 in (-58, 23, 101):
            rect(x0, -90, 6, 81, d)
            line(x0 + 2, -75, x0 + 2, -27, light, 1.2)
        passengers(tm, night)
        rect(-60, -47, 164, 19, d)
        for i in range(28):
            rect(-60 + i * 5.95, -49, 1.6, 23, light)
        with move(0, -10):
            poly(
                [
                    (-85, -80),
                    (-62, -98, -44, -102),
                    (81, -102),
                    (110, -100, 132, -80),
                    (105, -76),
                    (-66, -76),
                ],
                vert(-102, -76, "ffe6a4", "d77d35", "873e29"),
            )
            for i in range(13):
                line(-45 + 10.5 * i, -101, -65 + 13.4 * i, -78, d, 1.55, 0.66)
            poly([(-83, -80), (27, -72, 134, -80)], d, 1, 4.3)
            line(-70, -76, 115, -76, light, 1.85)
        sculler(tm, night)
        poly(
            [
                (-169, -33),
                (-80, -19, 106, -20, 180, -46),
                (171, -20, 147, -10, 129, 0),
                (-119, 0),
                (-153, -9, -169, -33),
            ],
            d,
        )
        poly([(-164, -28), (-69, -17, 110, -20, 176, -41)], light, 1, 3)
        poly([(-149, -14), (-12, 0, 140, -12, 168, -30)], b, 1, 6)
        if lamp:
            for lx in [101, -57]:
                oval(lx, -72, 8, 11, "ed4b22")
                line(lx, -83, lx, -61, light, 6)
                glow(lx, -72, 37, "ff7d18", 0.58)


def lake(t):
    u = t - 2.666667
    v = u / 5.333
    horizon(t, ("6da7ac", "bdd6c6", "ffe5ab", "fac578"), 423 - 11 * v, 256 - 19 * v, 89)
    mountains(u)
    leifeng(False, x=679 - u * 12, y=61 - 10 * v, w=1040, h=561, z=0.97 + 0.027 * v)
    isle(12, "155657", "377961", "bdba57", x=-86 - u * 16, y=475, w=2100, h=111)
    line(0, 584, 1600, 584, "d8bc74", 4)
    rect(0, 586, W, 400, vert(586, 910, "b5d6ab", "549d8b", "0d585e"))
    water(586, u, 423 - 11 * v, 1.12, 0.72, 0, 0.93)
    birds(u, 430, 209, 0.87, 7)
    rowboat(318 + u * 64, 711 + u * 4 + 2 * sin(2 * u), 1 + 0.034 * u, u + 5)
    for i in range(3):
        ripple(1241 + i * 86, 674 + (i % 2) * 71, (u + i * 0.6) % 3, 79, 0.165, opacity=0.63)
    willow(1700 - 25 * u, -29, -1.08, t, 56, 13)
    willow(95 - 47 * u, -45, 0.8, t, 81, 8)
    glow(425, 315, 392, "ffb656", 0.14)


def preview(fn, t, scale=0.68):
    global S
    S = scale
    a = frame(fn, t)
    fx.printgrain(ptr(a), a.shape[1], a.shape[0], 0)
    jpeg(a, fn.__name__ + ".jpg")


def bead(x, y, r, k=1):
    with move(x, y, 1, k):
        dot(
            0,
            0,
            r,
            rad(
                -r * 0.27,
                -r * 0.51,
                r * 1.6,
                ("e2ffff", 0.42),
                ("67ded7", 0.46),
                ("1e5e67", 0.89),
                ("a3eff2", 0.88),
                ("feffde", 0.98),
                pos=[0, 0.25, 0.52, 0.82, 1],
            ),
        )
        dot(0, 0, r, "c5fbee", 0.8, r * 0.022)
        oval(-r * 0.34, -r * 0.47, 0.245 * r, 0.116 * r, "fffff2", 0.9)
        dot(-r * 0.61, -r * 0.21, 0.061 * r, "fffcea")
        poly(
            [(r * 0.03, 0.82 * r), (0.46 * r, 0.81 * r, 0.79 * r, 0.44 * r, 0.82 * r, 0.03 * r)],
            "fffec9",
            0.9,
            r * 0.061,
        )
        glow(r * 0.56, r * 0.57, r * 0.34, "fff7bf", 0.87)


@cached
def leaf():
    rr = RNG(357)
    p = path([(-40, 20), (370, -10, 610, 188, 840, 355), (500, 316, 288, 430, -40, 359)])
    draw(p, lin(130, 70, 104, 392, "0c514a", "288464", "579755", "9abd51"))
    with clip(p):
        for i in range(67):
            u = i / 66
            xx = 830 * u
            yy = 236 + 80 * u + 37 * u * u
            dx = 80 + 150 * (1 - u)
            for k in [1, -1]:
                poly(
                    [(xx, yy), (xx + dx * 0.6, yy + 53 * k, xx + dx, yy + 230 * k)],
                    "e9e782",
                    rr.uniform(0.12, 0.43),
                    0.76 if i % 4 else 2.3,
                )
        for i in range(360):
            xx = rr.random() * 760
            yy = rr.random() * 410
            d = rr.uniform(0.5, 2.4)
            dot(xx, yy, d, "d0dc7e", 0.18)
    poly([(0, 237), (413, 254, 654, 331, 840, 355)], "d7d976", 0.9, 4)
    poly([(0, 34), (415, 18, 620, 198, 840, 355)], "f6ef8b", 0.95, 4.6)
    for x, y, r in [
        (80, 311, 30),
        (467, 270, 18),
        (528, 303, 9),
        (601, 280, 7),
        (355, 278, 5),
        (334, 246, 9),
    ]:
        oval(x - 8, y + r * 0.65, r * 1.25, r * 0.54, "105341", 0.46)
        bead(x, y, r, 0.94)


def motes(t, seed, n=54, night=False):
    rr = RNG(seed)
    for i in range(n):
        r = rr.uniform(0.7, 4.25)
        x = (rr.random() * 1720 + sin(t * 0.7 + i) * 19 + t * r * 3) % 1720 - 60
        y = (rr.random() * 1020 + cos(t * 0.5 + i) * 14 - t * r * 5) % 1020 - 60
        a = (0.5 + 0.5 * sin(rr.random() * 6 + t * 0.99)) * 0.8
        dot(x, y, r, "ffffb8", a)
        glow(x, y, r * 6.3, "fbe066", a * 0.72)


def opener(t):
    rr = RNG(931)
    rect(0, 0, W, H, lin(350, 0, 1210, 890, "042e36", "09525b", "43877a", "0c484b"))
    glow(1160, 221, 774, "ffdf82", 0.85)
    for i in range(60):
        r = rr.uniform(17, 115)
        x = rr.uniform(0, 1600) + r * 0.12 * t
        y = rr.uniform(0, 594) - t * 8
        dot(
            x,
            y,
            r,
            rad(
                x,
                y,
                r,
                ("ffffb0", 0.03),
                ("ffffb0", 0.064),
                ("ffffdf", 0.13),
                ("ffd684", 0),
                pos=[0, 0.74, 0.91, 1],
            ),
            rr.uniform(0.45, 1),
        )
    rect(0, 556, 1600, 377, vert(556, 934, "538981", "0d535a", "052c38"))
    water(556, t * 0.52, 1132, 0.8, 0.44, 0, 0.92)
    glow(800, 670, 490, "6bdba9", 0.24, 0.34)
    motes(t, 22, 41)
    u = clamp((t - 0.76) / (0.573333))
    if t < 1.334:
        y = 224 + 32 * clamp(t / 0.76) ** 2 + 420 * u * u
        r = 38 + 7 * min(1, t * 1.4)
        if u < 0.4:
            poly(
                [
                    (766, 191),
                    (783, 219, 787, y - 29, 765, y - 18),
                    (844, y - 19),
                    (809, y - 33, 809, 212, 814, 191),
                ],
                "8fe9d0",
                0.79,
            )
        bead(800, y, r, 1.12 + 0.24 * sin(u * pi))
    leaf(
        x=-40 - 80 * smooth((t - 1.34) / 1.5),
        y=-164 - 157 * smooth((t - 1.34) / 1.5) - 12 * (1 - clamp(t / 0.76) ** 2),
        w=881,
        h=460,
    )
    if t >= 4 / 3:
        d = t - 4 / 3
        ripple(800, 676, d, 1030, 0.236, "fffcd2", 1.0)
        glow(800, 676, 326, "e6ffbc", 0.57 * exp(-d * 3), 0.22)
        if d < 0.64:
            h = 125 * sin(pi * d / 0.64) ** 0.78 * (1 - d / 0.83)
            poly(
                [(639, 683), (786, 665, 747, 664, 800, 676 - h), (844, 648, 840, 677, 962, 683)],
                vert(676 - h, 692, ("ecfff0", 0.95), ("a4ffe7", 0.1)),
            )
            for i in range(17):
                rr = RNG(i)
                f = d / rr.uniform(0.24, 0.58)
                if f < 1:
                    x = 800 + rr.uniform(-246, 246) * f
                    yy = 675 - rr.uniform(40, 144) * 4 * f * (1 - f)
                    bead(x, yy, rr.uniform(2, 9) * (1 - f * 0.75), 1.3)
            bead(800, 676 - 178 * 4 * d / 0.64 * (1 - d / 0.64), 13)


# lotus pads and flowers
def pad(x, y, z, angle, seed, light):
    rr = RNG(seed)
    with move(x, y, z, z * 0.33, angle):
        pts = []
        ll = rr.uniform(0, 6)
        for j in range(110):
            a = j * 2 * pi / 110 + ll
            r = 150 + 9 * sin(a * 6) + 5 * cos(a * 13 + ll) + rr.uniform(-1.3, 1.3)
            if j >= 108:
                r = 25
            pts.append((r * cos(a), r * sin(a)))
        p = path(pts)
        with move(1, 12):
            draw(p, "123f3d")
        draw(
            p,
            rad(
                5,
                -5,
                180,
                "b9c966" if light else "71974e",
                "699f53" if light else "327459",
                "2e794d" if light else "10514a",
            ),
        )
        for j in range(0, 108, 5):
            xx, yy = pts[j]
            poly([(4, 0), (xx * 0.48 - 13, yy * 0.57, xx, yy)], "e1ee96", 0.46, 2.4)
        draw(p, "dbdf78", 0.71, 2.05)
        dot(0, 0, 7, "e6ec90")


def petal(x, y, s, k, tilt, cc):
    with move(x, y, s, k, tilt):
        p = path(
            [
                (0, 0),
                (-34, -8, -62, -62, -15, -125),
                (-5, -139, -2, -148, 0, -160),
                (36, -111, 76, -53, 0, -4),
            ]
        )
        draw(p, lin(-30, 0, 10, -149, *cc))
        draw(p, "ffddd2", 0.8, 1.25)
        for i in range(-4, 5):
            poly([(0, -7), (i * 11, -57, i * 7, -85, 0, -151)], "ab1c55", 0.22, 0.94)


def lotus(x, y, z, t, bud=False):
    v = sin(t * 1.7 + x * 0.001)
    with move(x, y, z, z, 3 * v):
        poly([(0, 5), (25, 142, -1, 160, 19, 250)], "245942", 1, 9)
        poly([(-2, 4), (22, 142, -3, 160, 16, 250)], "acbd59", 1, 3)
        if bud:
            for i in [-1, 1, 0]:
                petal(0, 0, 0.74, 0.99 - 0.12 * abs(i), i * 11, ("629455", "ffaca4", "da305c"))
            for side in [-1, 1]:
                petal(0, 0, 0.5, 0.51, side * 22, ("50865a", "9ab24e", "e88168"))
            return
        for i in [-4, 4, -2, 2, -1, 1, 0]:
            petal(
                i * 7,
                0,
                1.04,
                1.12 - 0.055 * abs(i),
                i * 17 + v * 1.7,
                ("ee794c", "fff1d7", "fcaaac", "e53a71"),
            )
        for i in [-2, 2, -1, 1]:
            petal(i * 9, 3, 1, 0.81, 27 * i, ("f7aa67", "fff9d9", "ffd3cf", "e75482"))
        rr = RNG(8)
        for i in range(60):
            xx = rr.uniform(-57, 57)
            yy = rr.uniform(-55, -31)
            line(0, -8, xx, yy, "fbb232", 2)
            dot(xx, yy, rr.uniform(1.5, 4), "ffd241")
        for i in [-2, 2, -1, 1, 0]:
            petal(
                i * 12, 16, 0.82, 0.64 if i else 0.50, i * 35, ("f17064", "ffbbad", "fff4e1", "f97286")
            )


def dragonfly(x, y, z, t):
    with move(x, y, z, z, -11 + 7 * sin(3.1 * t)):
        line(-62, 2, 12, 0, "703219", 6)
        line(-61, 1, 10, -1, "ec5439", 3.2)
        for xx in range(-55, -10, 7):
            line(xx, 0, xx, 3, "953326", 1.4)
        dot(12, 0, 8, "a23925")
        dot(14, -2, 3, "ffd76e")
        for i in range(4):
            p = 1 if i % 2 else -1
            with move(2, 0, 1, p * (0.64 + 0.38 * sin(t * 40 + i * 0.14)), i * 13 - 16):
                poly([(0, 0), (-5, -29, -82, -91, -54, -40), (-45, -24, -14, -4, 0, 0)], "fffcd6", 0.78)
                poly([(0, 0), (-25, -19, -58, -54)], "90442b", 0.62, 1.6)
                for j in range(6):
                    line(-j * 7 - 12, -j * 6 - 10, -j * 9 - 9, -j * 8 - 19, "856433", 0.97, 0.7)


def lilies(t):
    u = t - 8
    horizon(t, ("71beba", "c7e3c4", "ffedb9", "f5ca78"), 1148 + u * 9, 192, 80)
    mountains(u, False)
    isle(31, "266660", "38876a", "dde083", x=-60 + 9 * u, y=386, w=2100, h=112)
    rect(0, 492, W, 420, vert(492, 913, "a0cfa5", "348a78", "104847"))
    water(492, u, 1168 + u * 9, 0.78, 0.54, 0)
    glow(1110, 250, 750, "ffefb6", 0.38)
    rowboat(1040 + u * 28, 536, 0.39, t, False)
    rr = RNG(8)
    for i in range(26):
        x = rr.uniform(-150, 1700)
        y = rr.uniform(563, 729)
        z = (y - 358) * 0.0029
        pad(
            x + u * z * 46,
            y + 4 * sin(t + i),
            z,
            rr.uniform(-7, 7) + sin(t + i) * 1.7,
            i,
            rr.random() < 0.34,
        )
    for i in range(8):
        x, y, z = rr.uniform(0, 1400), rr.uniform(549, 658), rr.uniform(0.28, 0.55)
        lotus(x + u * 40, y, z, t + i, True)
    x = 392 + u * 53 + 13 * sin(u * 2)
    y = 556 - 12 * u + 6 * cos(u * 1.91)
    lotus(x - 282, y + 36, 1.3, t + 4, True)
    lotus(x, y, 1.47 + u * 0.065, t)
    lotus(x + 330, y + 104, 1.03 + u * 0.04, t + 1, True)
    for j, (a, b, z, l) in enumerate(
        [
            (12, 795, 2.42, 0),
            (793, 843, 2.16, 0),
            (1393, 755, 1.47, 1),
            (1798, 876, 2.66, 0),
            (330, 749, 1.9, 1),
        ]
    ):
        pad(
            a + (u - 2) * z * 38,
            b + 5 * sin(t + j),
            z,
            11 * sin(j * 4 + 0.87) + 2 * sin(t * 1.7 + j),
            j * 36,
            l,
        )
    bead(320 + (u - 2) * 72 + 64 * sin(t * 2), 716 + 4 * sin(t * 1.5), 14, 0.82)
    dx = x + 126 + 321 * (u - 1.62) ** 2 * 0.52 + 38 * sin(5 * u)
    dy = y - 297 + 17 * sin(u * 5.4) - 123 * smooth((u - 2.25) / 1.3)
    dragonfly(dx, dy, 1.1, u)
    motes(t, 452)


def home(x, y, z, night=0):
    with move(x, y, z):
        c, d, e = ("f7eabf", "1b4342", "a1ac8f") if not night else ("e5b278", "172e3b", "997354")
        rect(-54, -67, 93, 69, c)
        poly([(39, 2), (39, -67), (64, -103), (89, -68), (89, 2)], e)
        poly([(64, -83), (73, -72), (64, -61), (55, -72)], d)
        dot(64, -72, 4, c)
        for v in [-52, -22]:
            for i in [-44, -12, 14]:
                rect(i, v, 16, 18, d)
                for j in range(3):
                    rect(i + 2 + j * 4.3, v + 2, 3, 14, ("ffcf77" if night else "927042"))
                    if night:
                        glow(i + 8, v + 8, 18, "ffb238", 0.15)
                line(i, v + 7, i + 14, v + 7, d, 1)
        rect(-59, -32, 103, 4, d)
        poly(
            [
                (-59, -71),
                (-45, -81, -32, -101),
                (-30, -107),
                (67, -107),
                (49, -75, 42, -68),
                (38, -63),
                (-67, -63),
            ],
            d,
        )
        for i in range(14):
            poly([(-31 + i * 7, -104), (-40 + i * 7, -83, -58 + i * 7, -67)], "68928b", 0.62, 1.7)
        poly([(-64, -69), (-22, -65, 42, -69), (60, -87, 65, -104), (89, -75, 101, -66)], d, 1, 5)
        line(-34, -109, 68, -109, d, 3.5)
        for xx in [-32, 68]:
            dot(xx, -111, 3, d)
        if night:
            for xx in [-52, 36]:
                line(xx, -60, xx, -52, d, 2)
                oval(xx, -46, 6, 8, "d63420")
                oval(xx, -46, 3.6, 6.5, "ff8d32")
                line(xx, -39, xx, -33, "ef712c", 2)
                glow(xx, -46, 25, "ff7828", 0.48)


@cached
def village():
    rr = RNG(181)
    for layer in range(3):
        for x in range(0, 2220, 26):
            y = 239 + layer * 56 + 36 * sin(x * 0.0068 + layer * 1.32)
            tree(x, y + 34, rr.uniform(45, 162), "165443", "7c9f4a", rr)
        for x in range(-50, 2260, 118):
            y = 235 + layer * 58 + 32 * sin(x * 0.0068 + layer * 1.32)
            if rr.random() < 0.71:
                home(x + rr.uniform(-26, 26), y + rr.uniform(-8, 14), rr.uniform(0.62, 1.1))
        for x in range(0, 2200, 25):
            y = 239 + layer * 56 + 36 * sin(x * 0.0068 + layer * 1.32)
            foliage(x, y + 32, rr.uniform(22, 60), "185142", "589442", rr, 24)


def teaY(x, i):
    return (
        87
        + i * 42
        + i * i * 3.4
        + (38 + 5 * i) * sin(1.76 + x * 0.0041 - i * 0.22)
        + 27 * sin(x * 0.0067 - i * 0.25)
    )


@cached
def rows(index):
    rr = RNG(620 + index)
    for i in range(index, index + (3 if index == 0 else 3 if index == 3 else 4)):
        pts = [(x, teaY(x, i)) for x in range(-15, 2400, 6)]
        col1 = mix("c8d86a", "689e3c", i * 0.059)
        col2 = mix("609937", "165935", i * 0.065)
        p = path(pts + [(2400, 1700), (0, 1700)])
        draw(p, "174e39")
        draw(path(pts, False), "d9c16a", 0.9, 7)
        for x in range(0, 2370, 8 + int(i * 0.46)):
            y = teaY(x, i)
            r = 14 + i * 2.1
            rr.uniform(0.5, 1)  # Preserve the seeded sequence of tea bushes.
            mid = mix(col1, col2, (1 + sin(x * 0.014 + i)) * 0.19)
            oval(x, y + r * 0.9, r * 1.3, r * 0.96, vert(y - 5, y + r * 1.7, mid, col2, "103e31"))
            for j in range(29):
                xx = x + rr.uniform(-r * 0.9, r * 0.9)
                yy = y + rr.uniform(-3.5, r * 1.27)
                w = rr.uniform(0.045, 0.27) * r
                dy = rr.uniform(-0.6, 0.76) * w
                c = mix("f4ed82", col2, (yy - y) / r * 0.58 + rr.random() * 0.6)
                poly(
                    [
                        (xx - w, yy + dy),
                        (xx - 0.28 * w, yy - w * 0.64, xx + w, yy - dy),
                        (xx + w * 0.25, yy + w * 0.75, xx - w, yy + dy),
                    ],
                    c,
                    0.85,
                )


def basket(x, y, z):
    with move(x, y, z):
        p = path([(-43, -48), (46, -48), (37, 47), (20, 56, -31, 53), (-36, 44)])
        draw(p, lin(-46, 0, 46, 0, "774227", "e7ab4e", "9f642e"))
        with clip(p):
            for i in range(14):
                poly([(-46, -48 + i * 7), (-8, -39 + i * 7, 54, -48 + i * 7)], "673718", 0.72, 2.3)
            for i in range(-5, 6):
                line(i * 8, -48, i * 6, 60, "f9ce6a", 2, 0.68)
        oval(0, -47, 46, 9, "74321e")
        oval(0, -47, 46, 9, "e3a851", 1, 4.2)
        rr = RNG(255)
        for j in range(36):
            u = rr.uniform(-34, 34)
            v = rr.uniform(-12, 2)
            poly(
                [(u, -42), (u + rr.uniform(-17, 18), -52 + v), (u + 8, -44)],
                rr.choice(["3d762a", "a1c947", "658c28"]),
            )


def elbow(a, b, upper, fore, side=1):
    ex, ey = axis(a, b)
    d = max(0.05, math.dist(a, b))
    k = clamp((upper**2 - fore**2 + d * d) / (2 * d), -upper, upper)
    h = side * sqrt(max(0, upper**2 - k**2))
    return (a[0] + ex * k - ey * h, a[1] + ey * k + ex * h)


def tapered(a, b, r1, r2, c, shine=None, shade=None):
    l = math.dist(a, b)
    with move(*a, rot=angleof(a, b)):
        poly(
            [
                (0, -r1),
                (0.52 * l, -r1 * 0.94, l, -r2),
                (l + r2 * 1.2, -r2, l + r2 * 1.2, r2, l, r2),
                (0.47 * l, r1 * 0.93, 0, r1),
                (-1.31 * r1, r1, -1.31 * r1, -r1, 0, -r1),
            ],
            c,
        )
        if shine:
            poly(
                [
                    (-0.33 * r1, -r1 * 0.88),
                    (0.51 * l, -r1 * 0.91, l, -r2),
                    (l * 0.48, -r1 * 0.62, 0.15 * l, -r1 * 0.51),
                ],
                shine,
                0.86,
            )
        if shade:
            poly(
                [
                    (0, r1 * 0.94),
                    (0.45 * l, r1 * 0.96, l, r2),
                    (l * 0.26, r1 * 0.36, -0.46 * r1, r1 * 0.41),
                ],
                shade,
                0.61,
            )


def sleeve(a, b, c, color, far=False):
    mid = mix(color, "162c28", 0.15 if far else 0.05)
    lit = mix(color, "ffd57a", 0.37)
    deep = mix(color, "251519", 0.52)
    tapered(a, b, 12.4, 10.9, mid, lit, deep)
    # tailored, tapered cuffs over an ivory undershirt
    p = between(b, c, 0.52)
    tapered(b, c, 9.3, 5.25, "ebc783" if far else "f9dda9", "fff2c8", "b68e63")
    tapered(b, p, 11.3, 9.6, mid, lit, deep)
    with move(*p, rot=angleof(b, c)):
        poly([(-8, -10), (4, -10), (5, 10), (-7, 10)], mid)
        poly([(-0.8, -10), (5.5, 0, -0.8, 10)], "ffc36d", 1, 2.3)
        poly([(-4, -10), (0.6, 0, -4, 10)], "ffe3a4", 1, 0.92)
        poly([(-13, -7), (-10, 0, -18, 7)], deep, 0.93, 1.85)
    with move(*c, rot=angleof(b, c)):
        poly([(-5, -5.4), (-3, 0, -5, 5.4)], "b47744", 1, 1.2)
        poly([(-8, -5.6), (-6, 0, -8, 5.6)], "fff9d1", 1, 1.2)


def small_leaf(x, y, L, w, r, col="8bbb3a", light="eced81"):
    with move(x, y, 1, 1, r):
        poly(
            [
                (0, 0.25),
                (-w * 0.99, -0.46 * L, -0.22 * w, -0.78 * L, 0, -L),
                (0.46 * w, -0.8 * L, 1.09 * w, -0.5 * L, 0, 0.25),
            ],
            lin(0, 0, 0, -L, col, light),
        )
        poly(
            [(0, 0), (-0.085 * w, -0.4 * L, 0, -L), (0.87 * w, -0.59 * L, 0.37 * w, -0.32 * L, 0, 0)],
            "234a1c",
            0.31,
        )
        line(0, -0.1 * L, 0, -0.86 * L, light, 0.69, 0.85)


def newbud(x, y, z, ang):
    with move(x, y, z, z, ang):
        poly([(0, 2), (-0.22, -8, 1, -19)], "d2d760", 1, 1.6)
        small_leaf(0.4, -4, 18, 6.9, -38, "699d2d", "e6ec71")
        small_leaf(0.4, -6, 20, 6, 41, "6b9624", "f5f583")
        small_leaf(0.8, -10, 17, 4.1, 4, "8ab82f", "ebed77")


def openhand(x, y, t, collect):
    # The far hand turns palm up; picked leaves sit inside the palm.
    with move(x, y, 1, 1, -6 + sin(t) * 2):
        poly(
            [
                (-7, 4),
                (-2, 0, 4, -8, 10, -6),
                (15, -6, 19, -12, 20, -9),
                (21, -6, 15, -2, 13, 0),
                (27, -4, 29, -8, 30, -5),
                (29, 1, 23, 6, 13, 8),
                (5, 10, 1, 9, -4, 11),
            ],
            "a85432",
        )
        poly(
            [(-6, 4), (0, -2, 8, -3, 17, -2), (23, -2, 28, -7, 28, -4), (26, 3, 15, 5, 7, 6), (-3, 8)],
            "e69a5c",
        )
        for i in range(3):
            small_leaf(
                11 + i * 2, 1, 16 + 4 * (i % 2), 6, -51 + 48 * i + 2 * sin(t + i), "59802d", "c7d744"
            )
        for n in range(collect):
            newbud(11 + 4 * n, 2, 0.78, (-57 if n == 0 else 22) + cos(t) * 4)
        poly(
            [
                (-7, 3),
                (1, -1, 6, 0, 11, 1),
                (17, 2, 22, -1, 29, -4),
                (31, -6, 33, -4, 30, -1),
                (23, 7, 18, 9, 10, 10),
                (3, 11, -3, 10, -6, 11),
            ],
            lin(1, 1, 7, 11, "ffcc8d", "d57845"),
        )
        poly([(9, 4), (19, 6, 27, -1)], "b35937", 0.84, 0.78)
        poly([(14, 7), (21, 7, 28, 1)], "af5935", 0.81, 0.81)
        poly([(-2, 2), (3, -1, 9, 2, 15, 2)], "fecd88", 1, 1.7)


def plucking_hand(p, angle, close, carry, budtilt):
    with move(*p, 1, 1, angle):
        # The stem slips between thumb and index. The remaining fingers curl below the palm.
        gap = 4.1 * (1 - close)
        poly(
            [
                (-28, -11),
                (-22, -11, -11, -14, -6, -10),
                (-2, -7, -4, 2, -8, 3),
                (-12, 6, -23, 1, -28, -0.5),
            ],
            "be663c",
        )
        for j in range(3):
            x = -14 + 4.4 * j
            y = -0.3 - j * 0.57
            poly([(x - 6, -3), (x - 1, y + 6.8, x + 3, y + 2, x + 1, y - 3)], "934030", 1, 5.18)
            poly([(x - 6, -4), (x - 1, y + 5, x + 2, y + 2, x + 1, y - 3)], "e9945e", 1, 4.49)
        # extended index with distinct knuckles
        k = 1.1 + gap
        poly(
            [
                (-21, -10),
                (-11, -15, -3, -13, k + 2.3, -8.9),
                (k + 4.6, -6.1, k + 3.7, -2, k + 2.1, 0.5),
                (k + 1, 2.1, k - 1.6, 0.4, k - 1.1, -1.4),
                (k - 0.4, -6, -1.6, -7.3, -7, -6.5),
                (-18, -4),
            ],
            "bd623c",
        )
        poly(
            [
                (-28, -10.7),
                (-22, -11, -14, -14.5, -7, -13.3),
                (-2, -13, k + 1, -11.2, k + 3, -8.7),
                (k + 4.7, -6, k + 3.6, -2.4, k + 2, -1.4),
                (k + 0.1, -1.2, k - 0.55, -3.5, k - 1, -5.6),
                (-2.8, -8.1, -5.6, -7.9, -7, -6.7),
                (-11, -3, -14, -1, -20, -1),
                (-24, -1, -28, -0.5),
            ],
            vert(-12.5, 0.3, "ffca87", "e89258"),
        )
        poly([(-22, -11.3), (-15, -13.8, -6, -13.6, k + 1, -9.92)], "ffe1a0", 0.86, 1.2)
        if carry:
            newbud(0, 1, 1.02, budtilt - angle)
        dx = -1.4 - gap * 0.96
        poly(
            [
                (-18, -6),
                (-10, -7, dx - 5, -3, dx - 1, -3),
                (dx + 2.5, -2.2, dx + 2, 1.1, dx - 0.4, 2),
                (-7, 3, -15, 2, -18, -2),
            ],
            "ac5434",
        )
        poly(
            [
                (-19, -6.8),
                (-10, -6.4, dx - 6, -4.5, dx, -3.3),
                (dx + 1.8, -2, dx + 1.1, 0.4, dx - 0.55, 1),
                (-7, 2.3, -15, -0.4, -19, -3),
            ],
            lin(-10, -6, -8, 2, "eea96d", "ffbf80"),
        )
        oval(dx - 1.9, -1, 1.84, 1.2, "ffe0ae", 0.87)


def bamboo_hat():
    # ellipse under the brim; radial dark and pale bamboo strips
    oval(0, 0.6, 59, 8.7, "65391f")
    oval(-2, 2, 48, 5.8, "41251f")
    p = path(
        [
            (-59, 0),
            (-38, -10, -16, -29, -6, -31),
            (0, -32.8, 5, -31),
            (26, -17, 37, -9, 59, 0),
            (11, 7, -30, 6, -59, 0),
        ]
    )
    draw(p, lin(-59, 0, 54, -14, "934b25", "d7923b", "ffdb79", "fff3b9"))
    with clip(p):
        for j in range(-15, 16):
            x = 58 * sin(j / 15 * 1.52)
            line(j * 0.25, -31, x, 5, "925127", 1.09, 0.78)
            line(j * 0.28, -31, x + 1.5, 5, "fff6be", 0.89, 0.65)
        for y in [-6, -14, -22]:
            poly([(-55, y - 3), (2, y + 6, 55, y - 4)], "824c27", 0.49, 0.96)
    poly([(-58, -0.2), (-24, 6.1, 28, 5.1, 59, 0.2)], "ffe3a0", 0.96, 2.4)
    poly(
        [(-56, -0.6), (-29, -15, -16, -28, -6, -31), (0, -32, 5, -31), (25, -18, 38, -9, 56, -0.87)],
        "fed373",
        0.9,
        1.1,
    )
    oval(0, -31, 5, 1.72, "714424")


def picker_head(x, y, t, tilt, sash):
    with move(x, y, 1, 1, tilt):
        # jawline, neck, shaded cheek and a low bun
        poly(
            [(-8, -8), (13, -4), (9, 5, 10, 17, 15, 21), (-8, 23), (-17, 14), (-9, 5, -8, -8)], "c06c40"
        )
        oval(-4, -5, 20.8, 21.6, "112c2b")
        dot(-20, 5, 9.7, "1a2f2a")
        poly([(-26, 4), (-23, -4, -18, -3, -15, 2)], "67482e", 0.8, 1.3)
        poly(
            [
                (-5, -17),
                (2, -23, 21, -19, 22, -12),
                (22, -8, 21.1, -5, 21, -4.6),
                (25.6, 0),
                (26.7, 1.3, 23, 1.6, 22, 1.7),
                (21, 3.1),
                (21.56, 4.4, 21, 4.75, 20.26, 5.4),
                (20.8, 6, 20, 7.1, 19, 7.2),
                (18.6, 11, 17.1, 12.2, 14.7, 12.1),
                (9, 11, -1, 7, -3, -1),
            ],
            vert(-15, 13, "9a4f35", "ee9d63", "ffcb85"),
        )
        poly([(11, -6), (15, -8, 18, -7.3)], "4a3024", 1, 1.04)
        blink = 1 - smooth((0.086 - abs(((t + 0.29) % 2.62) - 1.31)) / 0.065)
        poly(
            [(11.2, -3.9), (14, -2.5 - 2.2 * blink, 16.5, -2.3 - 1.5 * blink, 18.7, -3.1)],
            "482822",
            1,
            1.16,
        )
        oval(15.95, -2.89, 1.17, 1.62 * blink, "44241e")
        dot(16.47, -3.26, 0.32, "fff8dd", blink)
        oval(12, 1.64, 4.3, 2.17, "e37651", 0.53)
        poly([(17.2, 4.3), (18.8, 5.51, 20.97, 4.5)], "943721", 1, 0.94)
        poly(
            [
                (-14, -17),
                (11, -28, 15, -15, 17, -13),
                (8, -14, 9, -4, 1, -0.1),
                (-3, 7, -10, 10, -19, 5),
            ],
            "1a2b28",
        )
        oval(1, -0.1, 3.65, 4.75, "dd8855")
        dot(1.8, 3, 1.25, "ffecb5")
        poly([(1, 1), (8, 13, 19, 18, 18, 10.2)], "60351c", 0.97, 0.94)
        poly([(-19, 8), (-15, 14, -20, 13, -24, 13), (-22, 11, -28, 9, -23, 7)], sash)
        for k in [0, 1]:
            a = 4 * sin(3.4 * t + k)
            poly(
                [
                    (-20, 9),
                    (-29, 25, -40, 11 + a, -56 + 13 * k, 21 + 6 * k + a),
                    (-39, 6 + a, -33, 18, -20, 8),
                ],
                sash if not k else "ffbf4c",
            )
        with move(-2, -16, 1, 1, -3.3):
            bamboo_hat()


def picker(x, y, z, t, c="c64829", flip=1, offset=0):
    # Two different tips on a branch. Both are visible until picked.
    with move(x, y, z * flip, z):
        c0 = mix(c, "1d2635", 0.44)
        lit = mix(c, "ffc374", 0.35)
        q = clamp((t + offset) / 2.5, 0, 1.9999)
        n = int(q)
        q -= n
        reach = smooth(q / 0.325)
        grip = smooth((q - 0.302) / 0.078) * (1 - smooth((q - 0.77) / 0.063))
        lift = smooth((q - 0.39) / 0.206)
        home = smooth((q - 0.55) / 0.208)
        ready = smooth((q - 0.84) / 0.16)
        transfer = smooth((q - 0.717) / 0.06)
        active = reach * (1 - home)
        lean = 7 * active - 2.2 * lift * (1 - home) + 1.6 * sin(3.4 * t)
        down = 4 * active - 3.4 * lift * (1 - home) + 0.8 * sin(t * 5.2)
        shoulder = (lean - 3, -80 + down)
        palm = (49 + 3.5 * active, -34.4 + 2.45 * sin(3.1 * t) - 6 * home * (1 - ready))
        dest = plus(palm, 12, -2)
        tips = [(105, -41), (121, -45)]
        target = tips[n]
        hand = between((76, -63), target, reach)
        hand = plus(hand, -12 * lift, -38 * lift - 6.7 * sin(pi * reach))
        hand = between(hand, plus(dest, 0, -9), home)
        hand = plus(hand, 0, -6.8 * sin(pi * home) + 8 * transfer)
        hand = between(hand, (76, -63), ready)
        tilt = -4 + 16 * active + 15 * home * (1 - ready) - 12 * lift * (1 - home)
        wrist = plus(
            hand,
            -26 * cos(radians(tilt)) + 6 * sin(radians(tilt)),
            -26 * sin(radians(tilt)) - 6 * cos(radians(tilt)),
        )
        carry = 0.425 <= q < 0.778
        stems = []
        for k, (xx, yy) in enumerate(tips):
            pull = smooth((q - 0.38) / 0.042) if n == k else 0
            release = smooth((q - 0.425) / 0.068) if n == k else 0.0
            a = plus(
                (xx, yy),
                -1.3 * pull * (1 - release),
                -3.24 * pull * (1 - release) + sin(2.4 * t + k) * release,
            )
            if n == k and 0.38 <= q < 0.425:
                a = hand
            stems.append(a)
        # hand holding the gathered shoots
        far = (24 + lean, -82 + down)
        e2 = elbow(far, plus(palm, -3, 5), 44, 37)
        sleeve(far, e2, plus(palm, -3, 5), mix(c, "533125", 0.31), True)
        poly([(-44, -19), (-19, -12, 15, 3), (16, 65), (-59, 65)], "18483c")
        with move(-56 + lean * 0.37, -49 + down * 0.44, 1, 1, 8 + lean * 0.38):
            basket(0, 6, 0.9)
            poly([(-31, -29), (-9, -21, 28, -30)], "fae29c", 0.7, 2)
        with move(lean * 0.7, down, 1, 1, 1.5 + lean * 0.3):
            garment = path(
                [
                    (-54, 52),
                    (-43, -26, -35, -84, -6, -94),
                    (15, -101, 31, -83, 38, -72),
                    (44, -50, 30, -43, 28, -38),
                    (21, -27, 23, 8, 32, 42),
                ]
            )
            draw(garment, lin(-41, -45, 32, -73, c0, c, lit))
            with clip(garment):
                poly([(-29, -40), (-18, -5, 8, -12, 30, -11)], c0, 0.5, 6)
                poly([(-11, -78), (5, -33, 13, -29, 39, -29)], c0, 0.47, 8)
                poly([(-22, -10), (-15, -19, -6, -25)], lit, 0.62, 1.92)
                poly([(-41, -54), (-26, -79, -32, -83, -1, -94)], "ffdb85", 0.37, 10)
                poly([(12, -92), (39, -45, 2, -43, -16, -13)], "f8cb72", 1, 2.8)
                for j in range(3):
                    line(24 - j * 3, -64 + 9 * j, 33 - j * 3, -63 + 9 * j, "ffdb9a", 1.94)
                poly([(-44, 4), (-3, 12, 36, 5)], "113533", 1, 17)
                poly([(-44, -2), (-3, 6, 36, -1)], "f8ab4c", 1, 2)
            poly(
                [(-15, -89), (-24, -103, 10, -101, 18, -96), (32, -83), (22, -61), (-13, -83)], "fce9b9"
            )
            poly([(-14, -89), (-3, -86, 11, -69, 19, -68)], "e39159", 1, 3.2)
            poly([(-63, -77), (-20, -99, -1, -96, 5, -79), (17, -47, -14, -20, -28, -8)], "583925", 1, 9)
            poly(
                [(-63, -78), (-20, -99, -1, -95, 5, -79), (16, -46, -16, -20, -29, -8)], "eabe70", 1, 6.8
            )
            poly(
                [(-63, -78), (-20, -99, -1, -95, 5, -79), (16, -46, -16, -20, -29, -8)], "b1753a", 1, 1.2
            )
        picker_head(13 + lean, -108 + down, t, 11 + 5 * active - 3 * lift * (1 - home), lit)
        # spurs with a visible leaf pair and a springy stem under the pinching fingers
        for k, tip in enumerate(stems):
            xx, yy = tip
            poly([(113, 16), (111, -23, xx, yy + 12, xx, yy)], "bdca62", 1, 1.83)
            for j in [0, 1]:
                small_leaf(
                    xx + (-1 if k else 1),
                    yy + 17 + j * 5,
                    17 + 3 * j,
                    8,
                    (1 if j else -1) * (34 + 22 * k) + 1.5 * sin(3 * t + k),
                    "346123",
                    "a7c83b",
                )
            if k > n or (k == n and q < 0.425):
                newbud(xx, yy, 1.02, -14 + 23 * k)
        openhand(*palm, t, n + int(q >= 0.778))
        e = elbow(shoulder, wrist, 52, 46)
        sleeve(shoulder, e, wrist, c)
        plucking_hand(hand, tilt, grip, carry, lerp(-14 + 23 * n, -62 + 87 * n, home))


def sprig(x, y, s, rot, lit=False):
    with move(x, y, s, s, rot):
        poly([(0, 65), (-8, -9, 5, -99)], "8b9639", 1, 4)
        for j, (yy, ang, scale) in enumerate(
            [(30, -69, 1.15), (12, 65, 1.11), (-20, -39, 0.91), (-48, 38, 0.84), (-64, -14, 0.66)]
        ):
            with move(0, yy, scale, scale, ang):
                c = (
                    ["163f31", "2d6b42", "4c9039", "7db23d", "b7d047"]
                    if not lit
                    else ["57892e", "80aa28", "8cb239", "9fba31", "c3d951"]
                )
                p = path([(0, 0), (-38, -29, -5, -82, 12, -111), (14, -66, 38, -50, 0, 0)])
                draw(p, lin(-14, -59, 19, -63, c[max(0, j - 1)], c[j], "d4d95a"))
                poly([(1, 0), (-3, -61, 12, -110)], "e9dc77", 0.79, 1.6)
                for k in range(1, 8):
                    n = -k * 11
                    xx = (k / 7) ** 2 * 7
                    for u in [-1, 1]:
                        line(xx, n, xx + u * (15 if k < 5 else 9), n - 17, "eeee86", 0.48, 0.71)


def tea(t):
    u = t - 12
    horizon(t, ("61aca9", "bfdbbc", "fff4b1", "fff195"), 1293 - u * 4, 164, 74)
    for i, (a, b) in enumerate([("85b59d", "fdf4b7"), ("52927c", "d6e49d"), ("346e58", "a5c764")]):
        rangeart([126, 84, 697][i], 249 + 49 * i, 142, a, b, i * 0.8, x=-75 - u * (5 + 6 * i), w=2100)
    birds(u, 774, 152, 0.76, 5)
    village(x=-144 - 28 * u, y=137 - 11 * u, w=2220, h=540)
    X = -102 - u * 68
    Y = 375 - 19 * u
    rows(0, x=X, y=Y, w=2380, h=1460, scale=1)
    for i, (a, b, c) in enumerate(
        [(1427, 1, "b95432"), (1141, 1, "efd592"), (1904, -1, "a4422b"), (262, -1, "d7914e")]
    ):
        picker(
            X + a,
            Y + teaY(a, 3) + 3,
            0.62 + 0.02 * i,
            u * (0.9 + 0.05 * i),
            c,
            b,
            [0.85, -0.29, 0.47, -0.06][i],
        )
    rows(3, x=X, y=Y, w=2380, h=1460, scale=1)
    for a, b, col, z, o in [(878, 1, "c6442b", 1.59, -0.12), (1564, -1, "227474", 1.43, 0.48)]:
        picker(X + a, Y + teaY(a, 6) + 5, z, u, col, b, o)
    rows(6, x=X, y=Y, w=2380, h=1460, scale=1)
    # Smaller shoots hiding the stem roots but never the contact points
    rr = RNG(523)
    for a, b, z in [(878, 1, 1.59), (1564, -1, 1.43)]:
        for j in range(24):
            xx = a + b * rr.uniform(47, 170) * z
            yy = Y + teaY(xx, 6) + rr.uniform(-1, 13)
            rot = rr.uniform(-62, 62) + 2 * sin(t * 2 + j)
            small_leaf(xx + X, yy, rr.uniform(11, 24), rr.uniform(6, 10), rot, "568d33", "d8df61")
    glow(1299, 166, 652, "ffff97", 0.4)
    glow(600, 294, 472, "fcffd1", 0.27, 0.22)
    for j in range(9):
        sprig(
            120 + j * 336 - u * 185,
            1030 + 37 * cos(j * 5),
            1.45 + 0.28 * sin(j),
            55 * sin(j * 8) + 3 * sin(t * 2 + j),
        )
    motes(t, 68, 65)


@cached
def desk():
    rr = RNG(923)
    rect(0, 0, 2450, 2100, lin(0, 1700, 1700, 0, "734023", "b67137", "eebb6d", "efcc8d"))
    for j in range(800):
        y = rr.uniform(0, 1970)
        x = rr.uniform(-700, 2400)
        poly(
            [(x, y), (x + 214, y + rr.uniform(-14, 13), x + 348, y - 2, x + 671, y + rr.uniform(-5, 6))],
            rr.choice(["fdefa9", "73381e", "7d5322"]),
            rr.uniform(0.05, 0.32),
            rr.uniform(0.44, 3.15),
        )
    for j in range(10):
        y = 219 * j
        line(0, y, 2500, y, "523022", 3.5)
        line(0, y + 4, 2500, y + 4, "ffe5a4", 2)
    rect(690, 0, 927, 2100, "354c37", 0.83)
    rect(690, 0, 927, 2100, lin(720, 1490, 1420, 316, "103c3b", "3e6351", "839666"))
    for x in range(696, 1615, 5):
        line(x, 0, x, 2100, "001d2b", 1.7, 0.42)
    for j in range(530):
        line(690, j * 4, 1619, j * 4, "dac392", 1.1, rr.uniform(0.09, 0.3))
    for k in [714, 735, 1573, 1594]:
        rect(k, 0, 4, 2100, "e9d588", 0.77)


def loose(x, y, h, w, rot, col, light):
    with move(x, y, w / 20, h / 105, rot):
        poly(
            [(0, 54), (-9, 31, -18, 8, 2, -55), (6, -32, 25, -6, 0, 54)],
            lin(-9, 0, 10, 0, col, light, col),
        )
        poly([(0, 51), (-3, -21, 1, -50)], light, 0.9, 1.2)


def teacup(t):
    u = t - 17.3333
    a = t - 18.33333
    z = 0.89 + 0.047 * u + 0.27 * smooth((u - 2.9) / 1.78)
    with move(800, 450, z, z, -14 + u * 3):
        desk(x=-1150, y=-965, w=2450, h=2000, scale=1)
        dot(-81, 61, 362, "11292d", 0.67, blur=24)
        dot(-22, 18, 365, "112732", 0.42, blur=8)
        dot(0, 0, 367, lin(-299, 340, 235, -284, "406e60", "aecfae", "567562", "ecedbe"))
        dot(0, 0, 353, "fef8da", 1, 3)
        dot(0, 0, 345, "547a65", 0.8, 2.5)
        for i in range(64):
            with move(0, 0, 1, 1, 360 * i / 64):
                poly([(0, 340), (-11, 328, -3, 300, 0, 298), (5, 302, 10, 318, 0, 340)], "effad7", 0.47)
                dot(0, 333, 2.1, "335656", 0.71)
        dot(-11, 12, 302, "00212b", 0.47, blur=14)
        dot(0, 0, 302, lin(-200, 246, 257, -237, "699a88", "f3f1cd", "f1e9c3", "dadaae"))
        dot(0, 0, 299, "fbf6d9", 1, 5.5)
        dot(0, 0, 286, lin(245, -256, -145, 225, "5a8f74", "a6c697", "ffffe5"))
        dot(0, 0, 253, rad(-32, 71, 322, "fff5ac", "e5dc73", "bcba4c", "738335", pos=[0, 0.5, 0.83, 1]))
        dot(0, 0, 250, "f7ebb4", 0.77, 3)
        p = sk.Path()
        p.addCircle(0, 0, 248)
        rr = RNG(34)
        with clip(p):
            for j in range(39):
                r = rr.uniform(68, 237)
                w = rr.uniform(8, 22)
                h = rr.uniform(45, 131)
                ph = rr.uniform(0, pi * 2) + u * 0.115 + 0.42 * (1 - exp(-max(0, a) * 2))
                r += 7 * sin(2 * u + j) + 25 * max(0, sin(clamp((a - r / 480) / 1.7) * pi))
                x = r * cos(ph)
                y = r * sin(ph)
                angle = rr.uniform(-75, 50) + ph * 57 + sin(u * 1.6 + j) * 17
                c = mix("476e26", "b8bb42", rr.random() * 0.94)
                loose(x - 10, y + 12, h, w, angle, "c2bd54", "b0a948")
                loose(x, y, h, w, angle, c, "c7d955")
            ripple(0, 0, a, 414, 1, "ffffec", 0.73)
            ripple(0, 0, a - 0.48, 373, 1, "fffcda", 0.72, 0.53)
            for i in range(41):
                r = rr.uniform(8, 234)
                b = rr.random() * 6.28 + u * 0.12
                dot(r * cos(b), r * sin(b), rr.uniform(1, 4.2), "ffffd1", 0.87, 1.4)
            with move(0, 0, 1, 1, 21):
                for i in range(3):
                    rect(72 + 72 * i, -284, 62, 302, "fffee0", 0.174)
                    rect(72 + 72 * i, 24, 62, 163, "fffee0", 0.09)
            glow(100, -120, 269, "ffffec", 0.48)
            if a < 0:
                r = clamp(-a / 0.92)
                dot(-25 * r, 53 * r, 22 + 50 * r, "516e25", 0.46, blur=7)
                bead(0, 0, 15 + 72 * r)
            elif a < 0.45:
                for j in range(7):
                    b = 2 * pi * j / 7
                    bead(116 * a * 2 * cos(b), 127 * a * 2 * sin(b), 10 * (1 - a / 0.45))
            glow(0, 0, 134, "fffcee", 0.84 * exp(-abs(a) * 7))
        for i in range(7):
            xx = rr.uniform(-904, -510)
            yy = rr.uniform(-163, 402)
            loose(xx, yy, rr.uniform(109, 204), 28, rr.uniform(0, 198), "324319", "789632")
        with move(703, -189, 1.76, 1.76, 17):
            oval(-26, 21, 160, 158, "65482e", 0.48, blur=12)
            dot(0, 0, 157, "e1be81")
            dot(0, 0, 150, "874a23")
            dot(0, 0, 138, "513d18")
            p = sk.Path()
            p.addCircle(0, 0, 141)
            with clip(p):
                for i in range(154):
                    xx = rr.uniform(-137, 138)
                    yy = rr.uniform(-136, 135)
                    loose(
                        xx,
                        yy,
                        rr.uniform(36, 122),
                        rr.uniform(6, 15),
                        rr.random() * 360,
                        "384924",
                        rr.choice(["768832", "b8b445", "51682b"]),
                    )
        for xx, yy, ang in [
            (-712, -400, 119),
            (-693, -327, 169),
            (-601, -395, 95),
            (705, 378, -47),
            (789, 312, -76),
        ]:
            sprig(xx, yy, 1.66, ang + sin(t + xx) * 2.5)
    for j in range(7):
        yy = 632 - ((t * 66 + 133 * j) % 590)
        a = 0.056 * sin((yy - 42) / 590 * pi)
        xx = 706 + 95 * sin(t * 0.78 + 4 * j)
        poly(
            [(xx, yy), (xx - 122, yy - 184, xx + 195, yy - 103, xx + 38, yy - 324)], "ffffff", a, 32, 22
        )
    glow(1292, 145, 628, "ffed95", 0.23)
    motes(t, 66, 25)


def crest(x):
    return 80 + max(0, abs(x - 850) - 142) * 0.342 + 11 * max(0, abs(x - 850) / 125) ** 1.1


@cached
def gongchen():
    rr = RNG(938)

    def arch(x, r, b, dx=0, dy=0):
        return [(x + dx + r * cos(-i * pi / 100), 405 + dy - b * sin(i * pi / 100)) for i in range(101)]

    spans = [(343, 175, 153), (850, 251, 244), (1357, 175, 153)]
    for x, r, b in spans:
        pp = arch(x, r, b)
        poly(
            pp + list(reversed(arch(x, r - 16, b - 6, 14, 0))),
            vert(160, 401, "211f30", "56332f", "9c572c"),
        )
        poly(arch(x, r - 16, b - 6, 14, 0), "ffa945", 0.94, 3.6)
    edge = [(x, crest(x)) for x in range(0, 1701, 5)]
    pp = edge + [(1700, 404)]
    for x, r, b in reversed(spans):
        pp += arch(x, r, b)
    p = path(pp + [(0, 404)])
    draw(p, vert(75, 406, "b09068", "83695c", "564b47", "363941"))
    with clip(p):
        for i in range(24):
            for j in range(-1, 33):
                x = 54 * j - 27 * (i % 2)
                y = 70 + i * 14
                rect(
                    x,
                    y,
                    52,
                    13,
                    rr.choice(["543d36", "c2a57d", "b49368", "eab783"]),
                    rr.uniform(0.08, 0.45),
                )
        for x, r, b in spans:
            poly(arch(x, r + 16, b + 16), "58453e", 1, 43)
            for j in range(52):
                a = j * pi / 52
                z = (j + 0.95) * pi / 52

                def pt(aa, h):
                    return (x + (r + h) * cos(aa), 405 - (b + h) * sin(aa))

                poly(
                    [pt(a, 2), pt(a, 35), pt(z, 35), pt(z, 2)],
                    mix("746155", "d6ac72", rr.random() * 0.88),
                )
            poly(arch(x, r + 36, b + 36), "f2c887", 0.8, 3)
            poly(arch(x, r, b), "ffb93e", 0.85, 4.7, 3)
            poly(arch(x, r, b), "ffdb79", 1, 2)
            for a in [0, pi]:
                X = x + r * cos(a)
                glow(X, 399, 193, "ff8337", 0.58)
                line(X - 10, 401, X + 10, 401, "ffd86e", 6)
        for x in [532, 1168]:
            rect(x, 270, 46, 137, "604a41")
            rect(x + 5, 276, 26, 136, "a27656")
            rect(x - 7, 268, 60, 11, "eab06d")
            dot(x + 22, 263, 14, "bc946a")
            glow(x + 20, 394, 123, "ffc24b", 0.56)
    for i in [0, -28]:
        poly([(x, y + i) for x, y in edge], "54403b", 1, 12)
        poly([(x, y + i - 4) for x, y in edge], "e8c496", 1, 5)
    for x in range(0, 1701, 17):
        y = crest(x)
        rect(x - 3, y - 26, 6, 22, "93765c")
        line(x - 3, y - 23, x - 3, y - 4, "edcb86", 2)
        if x % 68 == 0:
            rect(x - 6, y - 38, 12, 40, "624d41")
            rect(x - 5, y - 42, 8, 42, "cba273")
            dot(x, y - 44, 7, "987351")
            dot(x - 2, y - 47, 4, "eed39e")


def oilpaper(grip, theta, col, trim, t):
    x, y = grip
    with move(x, y, 1, 1.13, theta):
        line(0, 7, 0, -68, "522e22", 1.92)
        line(0.47, 6, 0.47, -62, "ffcd72", 0.62)
        line(0, -70, 0, -60, "6a361b", 2.28)
        oval(0, -49.4, 48.5, 4.45, mix(col, "40132a", 0.65))
        for j in range(-5, 6):
            line(0, -42, 9.46 * j, -49, "9b5e3c", 0.76)
        for j in range(-8, 8):

            def rib(n):
                d = sin(n * pi / 16)
                return (49 * d, -46 - 3.8 * d * d)

            a, b = rib(j), rib(j + 1)
            cc = lin(0, -67, 0, -46, mix(col, "f0ac4e", 0.24), col, mix(col, "7a2029", 0.51))
            poly([(0, -66), a, (a[0] * 0.5 + b[0] * 0.5, (a[1] + b[1]) * 0.5 + 1.87, *b)], cc)
            line(0, -65, *a, trim, 0.73, 0.75)
            for l in [0.80, 0.90]:
                line(*between((0, -66), a, l), *between((0, -66), b, l), trim, 0.68, 0.77)
        line(0, -65, *rib(8), trim, 0.74)
        dot(0, -66, 1.95, "502824")
        for i in (-1, 1):
            dx = 1.8 * sin(4 * t + i)
            line(i * 46, -49, i * 46 + dx, -43, "874321", 0.59)
            oval(i * 46 + dx, -42, 1.04, 2.5, col)


def bridgehead(x, y, z, tilt, style, t):
    with move(x, y, z, z, tilt):
        hair = "1d2429"
        skin = "dd8959"
        women = style in ("rose", "mother", "kid", "ivory")
        poly([(-4, 0), (3, 2), (3.5, 12), (-4, 11)], "bd6441")
        poly(
            [
                (-6, -4),
                (-3, -12, 7, -9, 7.8, -3.7),
                (7.65, -1.4),
                (9.15, 0.75),
                (7.55, 1.48),
                (6.7, 5.35, 5.96, 6.7, 4.66, 6.69),
                (1.1, 6.9, -2, 4.56, -6.25, 0.5),
            ],
            lin(7, -4, 0, 5, "ffc788", skin),
        )
        poly([(4, -2.54), (5, -3.43, 6.76, -2.35)], "632c1d", 1, 0.64)
        dot(5.8, -1.47, 0.73, "38211f")
        line(6.16, 3.37, 7.05, 3.1, "9e3924", 0.67)
        pony = style == "mother"
        if women:
            poly(
                [
                    (-5.2, 4.9),
                    (-13, -0.3, -10, -11.5, -2, -11.8),
                    (4, -12, 7, -9.2, 8, -5),
                    (5, -6.84, 4, -6.85, 3, -5.72),
                    (1, -4.62, 0.3, -0.4, -0.6, -0.36),
                    (-0.8, 3.5, -1.9, 5.5, -5.2, 4.9),
                ],
                hair,
            )
            if not pony:
                dot(-5 if style != "kid" else -9, -11, 4.5, "24212a")
                dot(-7 if style != "kid" else -11, -10.2, 3.35, "482832")
                line(-8, -7, -4, -10, "b8341d", 1.65)
                if style == "rose":
                    line(-12, -8, -0.6, -10, "f8cc75", 1.11)
                    for j in range(5):
                        dot(-7.32 + 1.89 * cos(j * 1.257), -7.45 + 1.79 * sin(j * 1.257), 1.42, "ed5029")
                    dot(-7.3, -7.42, 1.11, "ffd786")
                    line(-10, -7, -10 + sin(t * 5), 0.5, "edd181", 0.62)
                    dot(-10 + sin(t * 5), 0.5, 1.09, "fcca62")
            else:
                poly(
                    [(-7, -6), (-21, -1, -9, 8, -17 + 2 * sin(t * 4), 14), (-5, 10, -10, 6, -5, 1)], hair
                )
                dot(-9, -2, 2, "e06a2f")
            if style == "ivory":
                with move(0, -7, 1, 1, 4):
                    oval(1, 0, 14, 2.1, "764e2f")
                    poly([(-12, -0.5), (-8, -2), (-6.5, -7.5), (5, -7.5), (7, -1.5), (15, 0)], "ffde85")
                    line(-8, -2.75, 7, -2.25, "bd5723", 2.3)
                    dot(-8, -3.4, 2.2, "fc7d41")
        else:
            poly(
                [
                    (-6, 4),
                    (-12, -2, -8, -12, 0, -11),
                    (7, -11, 8, -8, 10, -8),
                    (8, -4, 5, -4, 2, -4),
                    (0.2, -3, -0.5, 0.1, -2, 2),
                    (-3, 3, -5, 4, -6, 4),
                ],
                hair,
            )
            poly([(-8, -4), (-3, -10, 2, -6, 7, -8)], "71504a", 0.67, 1.15)
            if style == "camera":
                line(1, -2, 7.85, -2, "392e2a", 0.93)
                dot(6, -1, 2.23, "343135", 1, 0.76)
        oval(-0.54, 0.1, 1.42, 1.88, skin)
        if women:
            dot(-0.74, 1.88, 0.92, "fff5a4")


def stepfoot(s, sg, z, t, speed, offset, small=False):
    # Coordinates are measured along the bridge deck. A planted foot stays fixed while the hip travels.
    stride = 20 if not small else 16.6
    rate = speed / (2 * stride * z)
    phase = (offset + t * rate) % 1
    step = (phase - 0.5) * 2
    swing = sin(pi * max(step, 0)) ** 1.4
    if speed == 0:
        dx = (offset - 0.5) * 15
    else:
        dx = stride * (0.5 - 2 * phase + 2 * smooth(step))
    dy = (crest(s + sg * dx * z) - crest(s)) / z - 4.2 - 7.6 * swing
    return (dx, dy), swing, phase


def walker(s, z, t, flow, pace, offset, style, c, link=None):
    ground = crest(s) - 3.1
    small = style == "kid"
    dress = style in ["rose", "ivory", "mother"]
    foot1, k1, ph = stepfoot(s, flow, z, t, pace, offset, small)
    foot2, k2, _ = stepfoot(s, flow, z, t, pace, offset + 0.5, small)
    bob = 1.63 * (k1 + k2)
    hip = (0, -42 - bob)
    gait = cos(ph * 2 * pi) if pace else 0
    light = mix(c, "ffdc88", 0.42)
    dark = mix(c, "230f25", 0.39)
    pants = "2d2530" if style != "camera" else "3e4245"
    with move(s, ground, z * flow, z):
        for i, (foot, k) in enumerate(((foot1, k1), (foot2, k2))):
            a = plus(hip, 1 - 2 * i)
            knee = elbow(a, foot, 22.25, 21.25, -1)
            ink = mix(pants, "0a191e", 0.45) if not i else pants
            tapered(a, knee, 5, 3.95, ink)
            tapered(knee, plus(foot, 0, -2), 3.79, 2.72, ink)
            with move(*foot, rot=k * 18):
                poly([(-3.6, -3), (2.2, -3.7), (5, -0.9, 8.8, -0.4, 8.2, 2.5), (-3.91, 2.5)], "201c22")
                line(-3.5, 2.3, 8, 2.3, "ffdc9b", 0.91)
        # Belt, wrap skirt and its moving pleats
        face_dx = 2.2 + clamp((crest(s - 10 * flow) - crest(s + 10 * flow)) / 7, -1, 1) * 2.3
        shoulder = (face_dx, -69 - bob)
        head = plus(shoulder, 1, -12.2)

        def arm(i):
            a = plus(shoulder, -1, i)
            hand = None
            if link is not None and ((style == "kid") == bool(i)):
                hand = ((link[0] - s) * flow / z, (link[1] - ground) / z)
            elif style in ("rose", "ivory") and i:
                hand = plus(shoulder, 19 + sin(4 * t), 12 + cos(3 * t))
            elif small and not i:
                r = smooth((t - 0.65) / 0.72) * (1 - smooth((t - 3.5) / 0.88))
                hand = plus(shoulder, 9 + 6 * gait + 18 * r, 27 - 40 * r)
            elif style == "camera":
                r = smooth((t - 0.85) / 1.19) * (1 - smooth((t - 4.05) / 0.95))
                hand = plus(shoulder, 10 + 6 * (1 - i) - 1.9 * r, 10 - 23 * r + i * 1.3)
            elif style == "friend" and not i:
                hand = plus(a, 4, 19)
            else:
                hand = plus(shoulder, 3 + (10 * gait if i else -10 * gait), 31.25 - 1.6 * abs(gait))
            e = elbow(a, hand, 17.5, 16.1, 1)
            if small and not i:
                e = between(e, plus(between(a, hand, 0.5), -2, 3), smooth((a[1] - hand[1] + 13) / 15))
            ac = c if i else dark
            if style in ("rose", "ivory") and i:
                oilpaper(
                    hand,
                    -6.5 + sin(2.1 * t) * 2.5,
                    "be241b" if style == "rose" else "eb9443",
                    "ffbb62" if style == "rose" else "fff0ad",
                    t,
                )
            fore = between(e, hand, 0.76)
            tapered(a, e, 5.31, 4.42, ac, light, dark)
            tapered(e, fore, 4.58, 5.9 if style in ("rose", "ivory") else 3.26, ac, light, dark)
            with move(*fore, rot=angleof(e, fore)):
                if dress:
                    line(-1.8, -4, -1.8, 4, "e7bc7e", 1)
                    line(0.5, -4, 0.5, 4, "fff0b9", 1.64)
            tapered(plus(fore, 0.1, 0.2), hand, 2.28, 2.34, "db8756", "ffcc88")
            dot(*hand, 2.58, "ef9f66")
            if style in ("rose", "ivory") and i:
                line(hand[0] - 0.65, hand[1] - 1.27, hand[0] + 2, hand[1] - 0.76, "ffcf95", 1)
            if style == "camera" and i:
                with move(hand[0] + 3, hand[1] - 1):
                    rect(-4, -3.5, 8, 6.9, "182530", 1, 0.78)
                    rect(3, -2, 4.9, 4.8, "25222e")
                    rect(7, -2.2, 1.58, 5.2, "556772")
                    rect(-2.4, -4.7, 3, 1.5, "24222e")
            if small and not i:
                line(hand[0] + 1, hand[1], hand[0] + 5, hand[1] - 3, "fbba7b", 1.86)

        arm(0)
        with move(0, -bob):
            if dress:
                flow_s = sin(5.8 * t + offset) * 2.6
                light_skirt = style == "rose"
                skirt = "fbe5ab" if light_skirt else "316a72" if style == "ivory" else "a83c2d"
                bottom = -9.5 if style != "mother" else -18
                p = path(
                    [
                        (-9, -51),
                        (9, -51),
                        (13, -32, 15 + 2 * gait, bottom - 12, 16 + gait, bottom),
                        (4, bottom + 1, -11, bottom + 4, -23 + flow_s, bottom - 2),
                        (-15, -26, -13, -40, -9, -51),
                    ]
                )
                draw(p, lin(-18, 0, 11, 0, mix(skirt, "5b2720", 0.4), skirt))
                with clip(p):
                    for j in range(6):
                        poly(
                            [(-8 + 3 * j, -51), (-13 + 3.6 * j, -31, -20 + 6 * j + flow_s, bottom + 2)],
                            "773932",
                            0.36,
                            1.16,
                        )
                    poly([(-25, bottom - 5), (-9, bottom + 3, 16, bottom - 5)], "ffe49d", 0.75, 1.8)
            cut = -47 if dress else -33.5
            poly(
                [
                    (-10, cut),
                    (-8, -54, -14, -71, face_dx - 1, -72),
                    (12, -71, 10, -61, 11, -51),
                    (12, cut),
                    (-1, cut + 2, -10, cut),
                ],
                lin(-11, -58, 11, -56, dark, c, light),
            )
            if dress:
                poly([(-3, -73), (4, -68, 9, -59), (10, -67), (6, -73)], "fff2bf")
                poly([(-6, -73), (2, -63, 11, -59)], "ffe0a2", 1, 1.8)
                poly([(-10, -49), (1, -46, 11, -49)], "f6ae4d", 1, 3.14)
                for j in range(2):
                    wind = 4 * sin(t * 3.4 + j)
                    poly(
                        [
                            (-7, -49),
                            (-13, -45, -12, -30, -29 + wind, -33 + j * 5),
                            (-17, -36, -17, -46, -7, -51),
                        ],
                        c,
                    )
            if style in ("friend", "camera", "mother"):
                poly([(8, -71), (2, -56, -11, -46)], "6b3a22", 1, 2.72)
                rect(-15, -49, 11, 12, "783a22", 1, 2.46)
                rect(-15, -48, 11, 5, "c1743b", 1, 1.21)
                dot(-9.5, -43, 1.16, "ffe09e")
            if style == "friend":
                poly([(-4, -73), (4, -65, 10, -70)], "ffefb8", 1, 2.73)
            if style == "kid":
                line(0, -69, 9, -68, "c9482d", 3)
                dot(8, -62, 1.54, "934433")
        tilt = sin(2.2 * t + offset) * 2.4 + (9 if style == "rose" else -9 if small else 2)
        bridgehead(*head, 1.02 if not small else 1.21, tilt, style, t)
        arm(1)


def walkers(bx, by, z, u):
    with move(bx, by, z):
        pa = 368 + 36 * u
        kid = pa + 37.5
        # slope-dependent height of the joined hands
        grip = (pa + 21, crest(pa) - 49.5 - 1.2 * cos(u * 5.2))
        walker(pa, 0.985, u, 1, 36, 0.05, "mother", "1d6662", grip)
        walker(kid, 0.704, u, 1, 36, 0.28, "kid", "f7b12c", grip)
        walker(963 - 36 * u, 1.08, u, -1, 36, 0.14, "rose", "cf3422")
        walker(1075 - 38 * u, 1.035, u, -1, 38, 0.38, "friend", "28616b")
        walker(1215, 0.97, u, -1, 0, 0.19, "camera", "f0c27c")
        walker(1500 - 33 * u, 1.02, u, -1, 33, 0.53, "ivory", "9a3730")


@cached
def blocks(seed, z):
    rr = RNG(seed)
    for i in range(14):
        xx = i * 159 - 70
        tree(xx + 65, 299, rr.uniform(138, 254), "263e39", "887336", rr)
        home(xx, 292, rr.uniform(0.9, 1.28) * z, 1)
    rect(0, 291, 2200, 24, "643e2c")
    for i in range(64):
        line(i * 34, 293, i * 34 + 19, 293, "ffba49", 4)
        glow(i * 34, 293, 49, "ff8023", 0.52)


def barge(x, y, z, t):
    with move(x, y, z):
        for i in range(12):
            u = (i / 12 + t * 0.2) % 1
            oval(57 - u * 41, -15 + u * 35, 118 + u * 321, 18 + 18 * u, "ffedbe", (1 - u) * 0.67, 2.5)
        oval(0, 6, 145, 10, "160f1b", 0.63)
        for j in range(5):
            oval(40 * sin(j * 5), 11 + j * 8, 108 - j * 12, 4, "bf6933", 0.63)
        poly([(-113, -111), (154, -88), (148, -34), (-112, -33)], "693421")
        rect(-104, -106, 147, 76, "e49d47")
        for i in range(5):
            x = -99 + i * 28
            rect(x, -99, 25, 48, "572422")
            rect(x + 3, -97, 19, 40, vert(-96, -60, "fff09e", "d76421"))
            line(x + 13, -99, x + 13, -56, "873725", 2)
            line(x, -86, x + 24, -86, "873725", 2)
        for i in range(6):
            x = 46 + i * 18
            rect(x, -100 + i * 2, 11, 44 - i * 1.2, "f4a32d")
            line(x + 4, -88 + i * 2, x + 5, -64, "55301d", 1)
        for i in [0, 1]:
            with move(-32, -104 - 34 * i, 1 - 0.19 * i, 0.95 - 0.12 * i):
                poly(
                    [
                        (-103, -10),
                        (-60, -12, -51, -33),
                        (58, -31),
                        (82, -26, 214, 1),
                        (189, 8),
                        (-83, 0),
                    ],
                    "202933",
                )
                poly([(-103, -11), (-81, 11, 94, 1), (174, 9, 215, 1)], "f5a638", 1, 5)
                for j in range(16):
                    line(-55 + j * 8, -29, -79 + j * 10, -3, "cc8850", 1.35)
                if not i:
                    rect(-67, -42, 148, 12, "83361d")
                    for j in range(16):
                        rect(-61 + j * 9, -42, 5, 11, "ffb035")
        poly([(-142, -51), (-11, -27, 163, -41), (142, -16), (69, 1), (-96, 1)], "2f1e25")
        poly([(-137, -45), (-2, -24, 161, -37)], "fda934", 1, 4)
        for i in [-114, 40, 146]:
            oval(i, -82, 9, 16, "bb2415")
            oval(i, -83, 6, 13, "ff8c2a")
            glow(i, -83, 52, "ff872a", 0.72)
        for i in range(24):
            line(
                -128 + i * 12,
                -41 + 6 * sin(i / 24 * pi),
                -128 + i * 12,
                -56 + 6 * sin(i / 24 * pi),
                "f1b96f",
                2.5,
            )
        poly([(-130, -56), (-23, -42, 160, -55)], "dca961", 1, 3)


def canal(t):
    u = t - 21.33333
    horizon(t, ("62728c", "f5a674", "ffcc75", "d6814d"), 982 - 10 * u, 407 + 14 * u, 86)
    rangeart(43, 488, 80, "835d5e", "fdb552", 1, x=-142 - 7 * u, w=2100)
    blocks(42, 0.83, x=-112 - u * 7, y=323, w=2100, h=330)
    glow(948, 473, 480, "ffb64f", 0.43)
    z = 0.981 + 0.023 * u
    bx = 790 - u * 11 - 850 * z
    by = 635 - 404 * z
    walkers(bx, by, z, u)
    gongchen(x=bx, y=by, w=1701, h=405, z=z)
    rect(0, 635, 1600, 271, vert(635, 910, "b78358", "45434a", "172e40"))
    water(635, t, 900, 0.92, 0.9, 1, 1.06)
    for i in (241, 499, 1091, 1357):
        glow(bx + i * z, 638, 83, "ff8d19", 0.58, 0.34)
    barge(902 - u * 82, 679 + u * 16, 0.73 + 0.12 * u, t)
    birds(u, 413, 116, 0.73, 6, "563c3c")
    willow(-22 - u * 26, -39, 1.25, t, 223, 14, 1)
    willow(1640 + u * 20, -11, -0.95, t, 71, 8, 1)
    glow(1409, 423, 400, "ffa145", 0.14)
    motes(t, 391, 24)


@cached
def farcity(seed, col):
    rr = RNG(seed)
    for i in range(2):
        x = -10
        while x < 2080:
            w = rr.uniform(16, 61)
            h = rr.uniform(36, 176) / (i * 0.56 + 1)
            if rr.random() < 0.1:
                h *= 1.42
            c = mix(col, "172e45", i * 0.36 + rr.uniform(0, 0.2))
            rect(x, 260 - h, w, h + 8, c)
            rect(x, 260 - h, w * 0.31, h, "ffa377", 0.14)
            if rr.random() < 0.69:
                rect(x + w * 0.29, 254 - h, w * 0.56, 6, c)
                line(x + w * 0.36, 255 - h, x + w * 0.36, 241 - h, c, 1.6)
            for j in range(round(h * 0.33)):
                rect(
                    rr.uniform(0, w * 0.8) + x,
                    rr.uniform(0, h) + 260 - h,
                    rr.uniform(1, 6),
                    2,
                    "ffce71",
                    rr.random() * 0.62,
                )
            x += w + rr.uniform(-3, 8)


def bore(x, t, k):
    return (
        62 * sin(x * 0.0032 + t * 0.95 + k)
        + 14 * cos(x * 0.012 - t * 1.35)
        + 7 * sin(x * 0.03 + t * 4)
        + 4 * sin(x * 0.098 + t * 5)
    )


def surgewave(t, y0, s, k):
    rr = RNG(k)
    col = ["317f88", "146578", "0c4562"][k]
    cap = ["ffedc2", "ffffe1", "fff9e1"][k]
    with move(0, y0, 1, s):
        p = [(x, bore(x, t, k)) for x in range(-12, 1630, 5)]
        for j in range(95):
            xx = rr.random() * 1640
            yy = bore(xx, t, k)
            r = rr.uniform(15, 85) * (1 + 0.26 * sin(t * 5 + j))
            glow(xx, yy - 6, r * 1.55, cap, 0.31)
        poly(p + [(1630, 1200), (-12, 1200)], vert(-12, 344, "b3d9bb", col, "0b495f", "07374e"))
        for j in range(5):
            v = 47 + j * 47 - (t * 42) % 47
            poly([(x, y + v + 9 * sin(x * 0.016 + j + t)) for x, y in p], cap, 0.15, 1.7)
        for i in range(275):
            x = rr.uniform(-220, 1760) + 49 * sin(t * 0.89 + i)
            yy = bore(x, t, k)
            u = (rr.random() + t * 0.44) % 1
            y = yy + 32 + 255 * u**2
            L = rr.uniform(24, 244)
            a = (1 - u) ** 0.78
            poly(
                [
                    (x, y),
                    (
                        x + L * 0.45,
                        y + 21 * sin(t * 3 + i),
                        x + L * 0.81,
                        y + 7 + 15 * cos(t + i),
                        x + L,
                        y + 24,
                    ),
                ],
                rr.choice(["9ed6c3", "fff5ce", "66b4b3"]),
                0.67 * a,
                rr.uniform(1.1, 6),
            )
            for j in range(2):
                oval(x + 13 * j, y + 6 * j, rr.uniform(1.7, 6), rr.uniform(1, 3), cap, 0.57 * a)
        for i in range(118):
            x = i * 15 - 61 + 25 * sin(t + i)
            z = bore(x, t, k)
            u = (t * 0.94 + rr.random()) % 1
            h = 0.68 + 0.37 * sin(i * 2 + t * 3.55)
            w = rr.uniform(21, 56)
            oval(x, z + 11, w, w * h, "97cec8", 0.95)
            oval(x, z, w * 0.86, w * 0.86 * h, cap, 0.93)
            for m in range(7):
                dx = rr.uniform(-1.15, 1.15) * w
                dy = rr.uniform(-0.88, 0.74) * w * h
                r = rr.uniform(2, 18)
                dot(x + dx, z + dy, r, cap, 0.92)
                if m < 3:
                    dot(x + dx + 6, z + dy + 6, r * 0.67, "8bbeb7", 0.61)
            for m in range(5):
                f = (u + m * 0.19) % 1
                rrr = rr.uniform(4, 11) * (1 - f)
                xx = x + rr.uniform(-81, 83) * f
                zz = z - 4 * rr.uniform(17, 95) * f * (1 - f)
                dot(xx, zz, rrr, cap, 0.88)


def tide(t):
    u = t - 26.6666667
    horizon(t, ("436789", "da8980", "ffbd70", "ffce76"), 1093 - 20 * u, 221 + u * 19, 116)
    rangeart(38, 295, 68, "83616b", "f69a66", 0.65, x=-13 - u * 40, w=2100)
    farcity(367, "785363", x=-20 - 37 * u, y=112, w=2090, h=274, z=1.05)
    rect(0, 384, W, 530, vert(384, 900, "cb9376", "22717c", "034257"))
    water(384, t, 1065, 1.32, 0.42, 0, 0.66)
    glow(1066, 241, 401, "ff994e", 0.55)
    # white-line tide advances across the river
    b = smooth((u - 0.24) / 3.85)
    for j in range(3):
        if j:
            y = 458 + j * 37 + b * (126 + j * 73)
            surge = 0.095 + 0.26 * b + j * 0.098
        else:
            y, surge = 410 + b * 99, 0.24 + 0.2 * b
        surgewave(t + j * 0.15, y, surge, j)
    a = smooth((u - 0.7) / 2.63)
    surgewave(t * 1.4, 945 - 521 * a, 0.86 + 0.99 * a, 2)
    birds(u, 586, 156, 1.04, 8, "522d36")
    egrets(u)
    if u > 2.1:
        rr = RNG(2)
        for i in range(178):
            f = (u * 0.69 + rr.random()) % 1
            xx = rr.random() * 1700 - 50
            yy = 538 - 4 * rr.uniform(44, 406) * f * (1 - f) + 39 * sin(xx * 0.003 + u)
            dot(xx, yy, rr.uniform(0.6, 6.5) * (1 - f), "fffbda", smooth(u - 2.1) * 0.86)
    glow(1110, 308, 449, "ffa454", 0.22)


@cached
def skyline(lit):
    rr = RNG(3561)
    for i in range(2):
        x = 0
        while x < 2280:
            w = rr.randrange(41, 113)
            h = rr.randrange(198, 420) if i == 0 else rr.randrange(53, 272)
            if 827 < x < 1493:
                h *= 0.58
            c = mix("131f38", "615377", rr.random() * 0.64)
            light = rr.choice(["ffb548", "ffbd67", "f5794a", "88dbf7", "e8937f"])
            yy = 616 - h
            if not lit:
                rect(x, yy, w, h, c)
                rect(x, yy, w * 0.24, h, "191936", 0.4)
                rect(x + 5, yy + 6, w * 0.14, h - 6, "f79c80", 0.15)
                if rr.random() < 0.76:
                    rect(x + w * 0.2, yy - 9, w * 0.5, 10, c)
                if rr.random() < 0.63:
                    line(x + w * 0.36, yy - 30, x + w * 0.36, yy, c, 2.7)
            else:
                rr.random()
                rr.random()
            for j in range(round(h / 9) - 2):
                y = yy + j * 9 + 9
                if j % 5 == 1:
                    line(x + 5, y, x + w - 6, y, light if lit else "060c1c", 1.2, 0.35)
                for k in range(round(w / 9) - 1):
                    if rr.random() < 0.52:
                        rect(
                            x + 5 + k * 8.8,
                            y,
                            6,
                            3.35,
                            light if lit else "dda071",
                            rr.uniform(0.33, 0.95) * (1 if lit else 0.24),
                        )
            if lit:
                rect(x + 2, yy, w - 4, 3.1, light)
                line(x + w - 4, yy, x + w - 4, yy + h, light, 2.3, 0.79)
                if w > 80:
                    glow(x + w * 0.7, yy, 68, light, 0.54, 0.16)
            x += w + rr.uniform(-2, 31)


def twisting(x, y, w, h, s, l):
    with move(x, y, w / 100 * s, h / 400):
        p = path(
            [
                (-50, 0),
                (-63, -168, -26, -224, -30, -381),
                (-1, -392, 50, -400),
                (28, -221, 28, -210, 44, -97),
                (63, -34, 52, -20, 49, 0),
            ]
        )
        draw(p, lin(-53, 0, 57, 0, "414b7b", "1f2952", "494b78", "253250"))
        with clip(p):
            for i in range(-64, 64, 7):
                poly(
                    [(i, 3), (i - 10, -157, i + 40, -290, i + 12, -416)], "fdc956", l * 0.54 + 0.12, 1.6
                )
            for i in range(0, 412, 8):
                poly(
                    [(-60, -i - 16), (0, -i + 2, 60, -i - 25)],
                    "f09b58",
                    (0.7 if (i % 56 == 0) else 0.22) * l,
                    2,
                )
        draw(p, "ffa656", l * 0.9, 2.7)
        poly([(-32, -383), (-3, -394, 50, -400)], "ffca65", l, 5.3)
        glow(51, -397, 46, "ff9250", 0.71 * l, 0.21)


def sphere(x, y, r, l):
    with move(x, y, r / 120):
        glow(0, 0, 247, "ffae34", 0.49 * l)
        p = sk.Path()
        p.addCircle(0, 0, 120)
        with clip(p):
            dot(0, 0, 120, rad(-50, -42, 176, "ffe89a", "eda742", "bf5c29", "802b20"))
            for j in range(-113, 116, 8):
                b = sqrt(120**2 - j**2)
                poly([(-b, j), (-b * 0.3, j + 6, b * 0.44, j + 7, b, j)], "efbb56", 0.88, 2.5)
                for k in range(-10, 10):
                    xx = b * sin(k * 0.155)
                    w = max(1, b / 13 * cos(k * 0.16))
                    rect(xx, j + 3, w, 2, "fff7b8", (0.33 + 0.31 * sin(j + k)) * (1 + l * 0.55))
            for a in range(-9, 10):
                poly([(0, -121), (19 * a, -69, 17 * a, 75, 0, 121)], "ffcb70", 0.45, 1)
            rect(-132, -130, 266, 266, "20223b", 0.66 * (1 - l))
        dot(0, 0, 120, "ffe899", 0.84 * l, 3)
        glow(-53, -61, 68, "fff07f", 0.58 * l)
        rect(-125, 83, 250, 29, "592f2b")
        for j in range(18):
            rect(-113 + 13 * j, 86, 8, 14, "f8c34e", 0.21 + 0.72 * l)
        rect(-139, 79, 278, 6, "eeb252", 0.32 + 0.64 * l)


def theatre(l):
    with move(524, 590):
        poly([(-282, 0), (-211, -21, -134, -28, -75, -75), (36, -103, 193, -50, 306, 0)], "3b5270")
        # silver crescent
        p = path(
            [
                (-241, -23),
                (-167, -53, -61, -75, 43, -156),
                (65, -128, 55, -90, 19, -44),
                (-2, -9, -69, 0, -181, -6),
            ]
        )
        draw(p, lin(-66, -141, 18, 7, "ffde92", "edebd2", "78acc5", "30547a"))
        with clip(p):
            for i in range(-230, 71, 8):
                poly([(i, 0), (i + 66, -102, i + 40, -168)], "42718f", 0.76, 1)
        draw(p, "fff2c2", l, 4)
        poly([(-106, -1), (-26, -45, 81, -43, 246, -7), (234, 0)], "182943")
        for i in range(39):
            rect(-44 + 6.66 * i, -16, 4, 18, "fee076", l * 0.97)
        poly([(-108, -2), (-30, -46, 93, -41, 249, -6)], "ffab3e", l, 3)
        glow(42, -153, 70, "edfcff", 0.47 * l, 0.12)


def city(t):
    u = t - 30.66667
    v = smooth((u - 0.45) / 3.62)
    h1 = mix("405982", "0c203e", v)
    h2 = mix("b57982", "28456a", v)
    h3 = mix("f49a52", "a15566", v)
    rect(0, 0, W, H, vert(0, 534, h1, h2, h3))
    rr = RNG(119)
    for i in range(29):
        cloud(
            rr.uniform(0, 1610) - t * 3,
            rr.uniform(29, 368),
            rr.uniform(85, 481),
            rr.uniform(8, 53),
            "ffb67d",
            0.31 - 0.19 * v,
            rr,
        )
    for i in range(180):
        dot(
            rr.random() * 1618,
            rr.random() * 335,
            rr.uniform(0.5, 1.46),
            "fff4c9",
            (0.6 + 0.39 * cos(u + i)) * v,
        )
    farcity(347, "574762", x=-160 + u * 6, y=182, z=1.23, w=2090, h=276)
    skyline(False, x=-291 + u * 10, y=0, w=2300, h=626)
    for i in range(36):
        l = smooth((u - 0.47 - i * 0.057) * 1.05)
        if l:
            C.save()
            C.clipRect(sk.Rect.MakeXYWH(i * 48 - 1, 0, 49, 642))
            skyline(True, x=-291 + 10 * u, y=0, w=2300, h=626, opacity=l)
            C.restore()
    l = smooth((u - 0.58) / 2.25)
    with move(800 + (u - 5.33) * 19, 623, 1.13 - 0.025 * u):
        twisting(-564, -11, 119, 511, 1, l)
        twisting(-409, -11, 122, 476, -1, l)
        for j in range(3):
            xx = -120 + j * 96
            rect(xx, -368, 76, 356, lin(xx, 0, xx + 76, 0, "253059", "606582", "252649"))
            for k in range(9):
                line(xx + 6 + k * 8, -365, xx + 6 + k * 8, -21, "ffb058", 2.5, 0.15 + l * 0.73)
            for k in range(0, 36):
                rect(xx + 1, -360 + k * 9, 68, 3, "191e44", 0.64)
        rect(-128, -375, 286, 33, "212540")
        for k in range(5):
            rect(-128, -374 + 6 * k, 286, 3, "ffc754", 0.19 + l * 0.79)
        with move(-800, -622):
            theatre(smooth((u - 1.1) / 1.52))
            sphere(1104, 485, 122, smooth((u - 1.68) / 1.66))
    for j in range(118):
        x = j * 14 - 10
        rect(x, 604 + 3 * sin(j), 15, 22, "161e2e")
        ll = smooth((u - j * 0.016 - 0.64) * 2)
        dot(x, 612 + 4 * sin(j), 2.8, "ffef95", ll)
        glow(x, 612, 33, "ff7727", ll * 0.67, 0.39)
    rect(0, 622, W, 8, "1a2032")
    rect(0, 625, W, 2.3, "ffbb41", 0.24 + 0.73 * v)
    for j in range(17):
        x = (j * 231 + t * (82 if j % 2 else -104)) % 1700
        line(x, 619 + j % 2 * 3, x + 25, 619 + j % 2 * 3, "fff7b2" if j % 2 else "ff5123", 2.3, 0.8)
    rect(0, 630, 1600, 297, vert(630, 910, "4d5062", "112443", "0b1630"))
    water(630, t, 1064, 0.43, 0.94, 1, 1.62)
    for j in range(11):
        gl = smooth((u - 0.47 - j * 0.157) * 1.05)
        glow(50 + j * 155, 664, 76, "fa7c28", 0.28 * gl, 2)
    for j in range(3):
        x = 97 + j * 543 + u * 53
        line(x, 715 + j * 28, x + 122, 719 + j * 28, "f4cc79", 1.1, 0.73)


@cached
def smalltower():
    with move(124, 288):
        d = "0a2034"
        l = "e3c985"
        stone = lin(
            -57,
            0,
            58,
            0,
            "182e43",
            "34495c",
            "567588",
            "253e50",
            "3b5b63",
            "ada779",
            pos=[0, 0.23, 0.58, 0.74, 0.88, 1],
        )
        oval(0, -4, 88, 14, d)
        rect(-78, -18, 156, 16, stone)
        for j in range(15):
            line(j * 10 - 71, -20, j * 10 - 71, -3, d, 1.5, 0.67)
        oval(0, -17, 78, 10, "63777c")
        rect(-54, -45, 108, 28, stone)
        for i in range(20):
            x = sin(i * 0.31) * 52
            line(x, -44, x, -17, d, 1.4, 0.78)
        oval(0, -44, 59, 9, "bcaf87")
        oval(0, -50, 57, 7, d)
        oval(0, -96, 63, 52, stone)
        for i in range(18):
            x = sin(i * 0.34)
            poly([(x * 37, -136), (x * 87, -103, x * 62, -68, x * 27, -48)], d, 0.55, 1.5)
        for x in [-53, 0, 53]:
            w = 14 if x == 0 else 7
            oval(x, -94, w + 4, 19, "0e1825")
            oval(x, -94, w, 14, "ffb032")
            oval(x, -94, w * 0.84, 12, "fffac8")
            glow(x, -94, 48, "ff8c19", 0.67)
        rect(-33, -157, 66, 19, stone)
        for i in range(3):
            oval(0, -146 - i * 9, 44 + i * 14, 9, stone)
            oval(0, -151 - i * 9, 44 + i * 14, 6, "10283a")
            poly(
                [(-43 - i * 14, -148 - i * 9), (-3, -141 - i * 9, 43 + i * 14, -148 - i * 9)],
                "b6b687",
                0.72,
                1.4,
            )
        poly(
            [
                (-75, -171),
                (-35, -177, -36, -192, -9, -193),
                (10, -193),
                (24, -192, 37, -174, 75, -171),
                (29, -164, -52, -166, -75, -171),
            ],
            stone,
        )
        for j in range(-5, 6):
            poly([(j * 3, -190), (j * 6, -177, j * 13, -170)], d, 0.8, 1.5)
        line(-69, -171, 69, -171, l, 2)
        for y, r in [(-195, 26), (-200, 21), (-205, 16)]:
            oval(0, y, r, 5, stone)
        poly(
            [
                (-7, -209),
                (-33, -223, -19, -238, -9, -241),
                (-4, -247, -20, -252, -4, -264),
                (0, -270),
                (5, -264),
                (20, -249, 5, -248, 10, -241),
                (21, -235, 30, -218, 7, -209),
            ],
            lin(-19, 0, 23, 0, "24364a", "526a77", "344354", "ebd293"),
        )
        oval(0, -243, 12, 2, l)
        poly(
            [(2, -269), (16, -252, 7, -247, 11, -241), (25, -225, 18, -217, 10, -212)],
            "ffd389",
            0.81,
            1.8,
        )


def stone(x, y, z, t):
    with move(x, y, z):
        oval(0, 2, 127, 12, "051c2e", 0.85)
        for i in range(55):
            a = i / 55
            C.save()
            C.clipRect(sk.Rect.MakeXYWH(-136, 4 + i * 4, 272, 4.3))
            with move(8 * sin(i * 1.66 + t * 2) + 5 * sin(i + t), 232, 1, -0.806):
                smalltower(x=-124, y=0, w=248, h=311, scale=1.44, opacity=(1 - a) * 0.66)
            C.restore()
        for i in range(48):
            dx = i % 3 * 53 - 53
            yy = (i // 3) * 6
            oval(
                dx + 9 * sin(i * 92 + t * 3),
                87 + sin(i * 22 + t) * 7 + yy,
                9 + 6 * cos(i * 43 + t * 2),
                1.6,
                "ffae44",
                0.89 * (1 - yy / 108),
            )
        glow(0, 107, 109, "ff9f3e", 0.19)
        smalltower(x=-124, y=-288, w=248, h=311, scale=1.44)
        ripple(0, 2, (t * 1.2) % 2.08, 157, 0.112, "fff1b9", 0.78, 0.81)
        glow(0, -76, 131, "ffad52", 0.14)


def night(t):
    u = t - 36
    v = clamp(u / 8)
    sy = 479 - 311 * smooth((u + 0.35) / 2.06)
    sx = 1102 + 57 * v
    horizon(t, ("041528", "103557", "30617a", "f3a46c"), sx, sy, 120 - v * 26, True)
    mountains(u * 0.64, True)
    isle(132, "071a2c", "0f3240", "295657", x=-16 - u * 9, y=446, w=2100, h=111)
    rr = RNG(825)
    for j in range(87):
        x = rr.uniform(0, 1800) - u * 9
        y = rr.uniform(520, 550)
        k = 0.52 + 0.27 * sin(j + t * 0.7)
        line(x, y, x + rr.uniform(2, 12), y, "ffbb66", 2.6, k)
        glow(x, y, 19, "ff933d", k * 0.43)
    rect(0, 554, W, 379, vert(554, 908, "386887", "0b3653", "042036"))
    water(554, t * 0.74, sx, 1.22, 0.91, 1, 1.24)
    rowboat(502 + u * 32, 582 + 1.2 * sin(t), 0.34, t, True, True)
    stone(797 - 5 * u, 647, 0.57, t * 1.1)
    stone(1372 - u * 6, 698, 0.82, t + 0.42)
    stone(346 - u * 11, 757, 1.16, t)
    willow(1637 - u * 8, -59, -1.04, t * 0.6, 15, 12, 1)
    willow(4 - u * 15, -88, 0.69, t * 0.8, 31, 6, 1)
    motes(t * 0.74, 831, 43, True)
    ripple(sx, 791, t - 42.0, 298, 0.155, "fff39c", 0.92, 0.89)
