"""A low pass along the bore, then two banks of the Qiantang at sundown."""

from math import cos, exp, sin, tau

import film as f
from film import (
    RNG,
    cached,
    clamp,
    clip,
    dot,
    draw,
    glow,
    lin,
    line,
    move,
    oval,
    path,
    poly,
    rect,
    smooth,
    vert,
)

from .look import caption, poem, ridges, shimmer, sky


def gate(x, y, z):
    with move(x, y, z):
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                p = path(
                    [
                        (26, 0),
                        (64, -53, 50, -148, 49, -227),
                        (46, -308, 39, -381, 29, -402),
                        (120, -421),
                        (117, -122, 117, -56, 141, 0),
                    ]
                )
                draw(p, lin(29, -351, 127, -338, "fac388", "855369", "332945", "7f4c5c", "433449"))
                with clip(p):
                    for j in range(16):
                        X = 30 + 6 * j
                        poly(
                            [(X, -433), (X + 18, -321, X + 12, -93, X + 1, 18)], "ffe0a6", 0.4, 1.2
                        )
                    for j in range(70):
                        rect(11, -6.27 * j, 146, 1.86, "321d30", 0.79)
                    poly(
                        [
                            (31, -414),
                            (64, -262, 63, -119, 32, 0),
                            (65, 0),
                            (81, -162, 80, -309, 65, -423),
                        ],
                        "ffa75d",
                        0.33,
                    )
                    poly(
                        [(81, -433), (97, -325, 81, -88, 127, 0), (145, 0), (133, -423)],
                        "27223c",
                        0.57,
                    )
                poly([(29, -402), (120, -421)], "ffeab3", 1, 4)
                draw(p, "faaf68", 0.86, 1.68)
        poly(
            [(-58, -123), (-26, -24, 26, -24, 58, -123), (53, -16), (42, -47, -42, -47, -53, -16)],
            vert(-107, -18, "ffd681", "ab632b", "301e2a"),
        )
        for j in range(15):
            x = -53 + j * 7.55
            line(x, -33 - 66 * (x / 54) ** 4, x, -32 + 14 * (x / 56) ** 2, "ffce78", 1.16)
        poly([(-58, -123), (-26, -24, 26, -24, 58, -123)], "ffdb82", 0.93, 2.8)
        poly([(-59, -9), (-29, -46, 31, -46, 59, -9)], "ffdb82", 0.93, 2.4)
        glow(-59, -345, 118, "ffbc75", 0.27)


def stadium(x, y, z):
    with move(x, y, z):
        oval(0, -16, 303, 59, "6f5873")
        for j in sorted(range(-12, 13), key=lambda j: -abs(j)):
            a = j / 12
            x = 224 * sin(a * 1.48)
            with move(x, -9, 1 - 0.57 * abs(a) ** 1.41, 1, rot=32 * a):
                h = 107 + 16 * cos(j * 1.55) + 11 * a * a
                L = path(
                    [
                        (0, 10),
                        (-33, -26, -72, -58, -36, -h + 14),
                        (-17, -h - 12, 17, -h - 12, 36, -h + 14),
                        (72, -58, 33, -26, 0, 10),
                    ]
                )
                draw(L, lin(-52, -106, 38, -49, "ffd6a0", "ffecd0", "c6c5d1", "93648b", "522e56"))
                draw(L, "ffc998", 0.95, 2)
                with clip(L):
                    for k in range(-7, 8):
                        poly([(0, 7), (9 * k, -66, k * 4, -h)], "714a6a", 0.67, 0.78)
                        line(-52, -9 * k - 83, 51, -9 * k - 83, "804569", 0.41, 0.7)
        rect(-269, -16, 538, 32, "37293f")
        rect(-261, -12, 522, 6, "ffeab5")
        for j in range(53):
            rect(-261 + 10 * j, -12, 2, 7, "6c2c2b")
        glow(12, 1, 351, "ffca81", 0.47, 0.23)


@cached
def south():
    gate(1623, 502, 1.028)
    stadium(802, 488, 1.09)
    q = RNG(24)
    for j in range(178):
        x = j * 13
        f.foliage(x, 501, q.uniform(11, 26), "28243c", "80504b", q, 14)
        line(x, 515, x + 3, 515, "fff4ad", 2)


def flight(t):
    # The bird at the cut keeps its direction, wing phase and banking.
    for j, (at, x, y, z, speed) in enumerate(
        [(0.09, -321, 228, 1.47, 418), (0.62, -232, 357, 2.23, 391), (2.4, -526, 293, 3.88, 567)]
    ):
        u = t - at
        if u < 0:
            continue
        X = x + speed * u
        if X > 2130:
            continue
        ph = 8.85 * u + 1.91 * j + 0.22 * sin(2 * u)
        coast = smooth((u - 1.1) / 0.31) * (1 - smooth((u - 1.97) / 0.46))
        strength = 0.82 - 0.66 * coast
        bank = 0.192 * sin(u * 2) + 0.18 * coast
        Y = y + 43 * sin(1.6 * u + j) - 16 * u + 8 * sin(ph - 1.5) * strength
        if j == 0:
            Y += 61 * smooth((u - 1.21) / 0.45) * (1 - smooth((u - 2.74) / 0.51))
        if j == 2:
            Y += 187 - 68 * smooth((u - 0.98) / 1.42)
        with move(X, Y, z, z, -9 + 6 * sin(1.51 * u) + 1.5 * cos(ph)):
            f.egret(ph, strength, bank)


def tide(t, stadium_view=None, aligned=False):
    if stadium_view is None:
        stadium_view = t >= 3.75
    # When following the egret, both waterfronts share one moving sun.
    h = smooth((t + 0.45) / 5.39)
    sun_x = (834 + 8*t)*(1-h) + (517-21*(t-3.75))*h
    sun_y = (137-12*t)*(1-h) + (238+24*(t-3.75))*h
    size = 85 + 28*smooth(t / 2.46)
    q = RNG(541)
    if not stadium_view:
        x = sun_x if aligned else 1150 - t * 32
        sky(t, ("395d85", "e28767", "ffbc6b", "ffe99e"), x, sun_y if aligned else 132 + t * 24, size if aligned else 112)
        ridges(t, [(291, 64, "846674", "f6b76e")])
        f.farcity(196, "80535a", x=-210 - t * 61, y=133, w=2100, h=279, z=0.92)
        glow(x, 229, 481, "ffab56", 0.6)
        Y = 379
    else:
        u = t - 3.75
        x = sun_x if aligned else 517 - 21 * u
        sky(t, ("404780", "e2826c", "ffd88a", "ed6b41"), x, sun_y if aligned else 238 + 24 * u, size if aligned else 113)
        f.farcity(42, "835665", x=-249 - 18 * u, y=215, w=2090, h=279, z=1.1)
        south(x=-199 - 107 * u, y=-2 - 5 * u, w=2250, h=520, z=0.951 + 0.01 * u)
        glow(x, 286, 481, "ff9946", 0.48)
        Y = 489
        rect(0, 480, 1600, 11, "25253c")
    rect(0, Y, 1600, 932 - Y, vert(Y, 911, "f5a053", "34888b", "034765"))
    f.water(Y, t, x, 0.92, 0.57, 0, 0.87)
    shimmer(t, Y, x, 271, 135)
    if not stadium_view:
        k = smooth(t / 3.71)
        f.surgewave(t * 0.87, Y + 40 + 189 * k, 0.274 + 0.286 * k, 0)
        f.surgewave(t * 1.24, Y + 109 + 228 * k, 0.491 + 0.56 * k, 1)
        top = 864 - 194 * smooth((t - 0.41) / 1.56) - 162 * smooth((t - 2.08) / 1.68)
        z = 0.89 + 0.5 * t
        f.surgewave(t * 0.86, top, z, 2)
        for i in range(483):
            m = (q.random() + t * 1.12) % 1
            xx = q.uniform(-117, 1642)
            h = q.uniform(21, 208)
            level = top + z * f.bore(xx, t * 0.86, 2)
            yy = level - (4 * m * (1 - m) * h + 0.15 * h) * (0.28 + 0.74 * k)
            xx += m * (32 + h * 0.17)
            r = q.uniform(0.68, 5.81) * (1.18 - m * 0.81)
            dot(xx, yy, r, "fffddc", 0.81 * (1 - m**3))
        f.birds(t, 692, 106, 0.57, 8, "6b433c")
        glow(1100, 301, 644, "ffc678", 0.17)
        poem(t, 3.75, "郡亭枕上看潮头", 151, 120, size=59)
    else:
        f.surgewave(t * 1.32, 745 + 58 * sin(t * 1.83), 0.53, 0)
        f.surgewave(t * 0.93, 921 + 48 * sin(t * 2.53), 0.77, 1)
    flight(t)
    caption(t, 5.36, "钱塘江", 1)


def burst(t, x, y, z, c, seed):
    if t < 0 or t > 2.59:
        return
    q = RNG(seed)
    u = 1 - exp(-t * 1.77)
    a = smooth(t / 0.064) * smooth((2.54 - t) / 1.9)
    glow(x, y, z * 293, c, 1.2 * a * (1 - u * 0.84))
    for j in range(152):
        b = q.random() * tau
        length = z * q.uniform(56, 176)
        vx = cos(b) * length
        vy = sin(b) * length
        p = max(0, t - 0.124 * q.uniform(0.35, 1.4))
        px = x + u * vx
        py = y + u * vy + 41 * t * t
        k = a * smooth((q.uniform(1.04, 2.53) - t) / 0.78)
        if k < 0.012:
            continue
        line(
            px,
            py,
            x + (1 - exp(-p * 1.77)) * vx,
            y + (1 - exp(-p * 1.77)) * vy + 41 * p * p,
            c,
            1.2 * z,
            k,
        )
        dot(px, py, q.uniform(0.69, 2.06) * z, "fff5c8", k * (0.66 + 0.32 * sin(t * 18 + j)))
        if j % 4 == 0:
            glow(px, py, 9 * z, c, k * 0.59)


def skyline(t):
    u = clamp(t / 4.87)
    a = smooth(u * 1.45)
    f.city(30 + 2 / 3 + t * 0.98)
    for x, y, z, at, col in [
        (439, 123, 0.64, 1.31, "ffdea2"),
        (1214, 134, 0.89, 1.985, "ffb955"),
        (955, 132, 0.67, 2.65, "ffc997"),
        (1416, 115, 0.46, 2.87, "ff937c"),
        (562, 141, 1.01, 3.58, "ffe6ac"),
    ]:
        burst(t - at, x, y, z, col, x)
        if t > at:
            glow(x, 738, 111, col, 0.21 * exp(-(t - at) * 2), 1.57)
    q = RNG(345)
    for j in range(31):
        x = (q.uniform(-210, 1801) + t * (67 if j % 2 else -91)) % 1800 - 100
        line(
            x,
            617 + j % 2 * 4,
            x + q.uniform(12, 57),
            617 + j % 2 * 4,
            "ffd592" if j % 2 else "f8763e",
            1.86,
            0.87 * a,
        )
    shimmer(t, 634, 1103, 261, 167, 0.61)
    caption(t, 5, "钱江新城")
