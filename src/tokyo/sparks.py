"""Particle trajectories adapted from our Harbin animation, retimed for Sumida."""

from light import *

R = random.Random
tau = TAU
E = e


def bell(t, c, w):
    return exp(-(((t - c) / w) ** 2))


def polar(a, r):
    return cos(a) * r, sin(a) * r


events = [
    (24.12, 540, 278, 227, "ff879c", 0),
    (25.31, 904, 322, 157, "7bd7ff", 3),
    (26.44, 331, 323, 180, "ffb66a", 2),
    (27.49, 715, 259, 241, "ffe977", 1),
    (28.19, 1287, 289, 156, "f1a3ec", 0),
    (29.74, 387, 302, 227, "73e3ed", 3),
    (30.8, 1220, 271, 208, "ff9971", 0),
    (32.24, 398, 246, 271, "ffca69", 1),
]


def sparks(t, start, x, y, r, c, kind):
    g = R(x)
    launch = R(3 * x + 16)
    life = t - start
    if life < -1.17 or life > 3.13:
        return

    def shell(a):
        return x + 65 * a + 11 * sin(a * 4.17), y + r * 2.7 * (0.86 * a * a - 0.14 * a)

    if life < 0.092:
        for v in range(18):
            u = life - v * 0.012
            if u < 0:
                px, py = shell(u)
                line(*shell(u - 0.018), px, py, "fff5bb", 2.74, (1 - v / 18) ** 1.3)
                dot(px + launch.uniform(-6, 6), py, 1.85, "ffba4c", 1 - v / 18)
        if life < 0:
            glow(*shell(life), 21, "ffcb48", 0.83)
            return
    a = max(0, life)
    glow(x, y, 223, c, 0.49 * bell(a, 0.24, 0.47))
    glow(x, y, 64 + 34 * exp(-a * 4), "fffcd8", 0.94 * bell(a, 0.002, 0.115))
    for m in range(7):
        dx, dy = polar(m * 2.84, (1 - exp(-a * 1.83)) * r * 0.59)
        glow(
            x + dx + 9 * a,
            y + dy - 17 * a,
            77 + 41 * a,
            "f0b8df",
            0.087 * bell(a, 0.7, 0.97),
        )
    # A different radius per latitude gives a round shell even from the front.
    # Seeds for burst, fuse, stars and smoke are independent.
    for j in range(185):
        theta = tau * j / 185 + g.uniform(-0.021, 0.021)
        ring = j % 5
        v = g.uniform(0.95, 1.07)
        reach = r * (0.46 if ring == 2 else (0.72 if ring == 0 else 1)) * v
        fall = g.uniform(31, 53)
        span = g.uniform(1.62, 2.91)
        phase = g.uniform(0, 6.28)
        tint = [c, "ffcd6d", "fff3bb", c, "ff9e46" if kind != 3 else "8bc8ff"][ring]
        if kind in [1, 3]:
            if ring in [0, 1]:
                reach *= 0.79
            if ring == 2:
                span *= 0.88
        if kind == 1:
            fall *= 1.48
            if ring == 3:
                span += 0.16
        if kind == 2 and ring == 1:
            tint = "ffa1b9"
        if kind == 0 and ring == 0:
            tint = "fffad6"
        if span < a:
            continue

        def pos(s):
            d = reach * (1 - exp(-s * (2.67 + ring * 0.124)))
            return (
                x + cos(theta) * d + 11 * s * s,
                y + sin(theta) * d + fall * s * s * 0.57,
            )

        alpha = (1 - E(a, span * 0.33, span)) * (0.81 + 0.19 * cos(a * 10 + phase))
        fade = alpha * (1 - 0.65 * E(a, 0, 0.41))
        last = pos(a)
        if kind == 1 and a > 0.48 and ring in (1, 3, 4):
            train = E(a, 0.48, 0.76)
            prev = pos(a)
            for q in range(7):
                h = max(0.12, a - 0.106 * (q + 1))
                v = pos(h)
                seg(
                    prev,
                    v,
                    "f9ad48",
                    1.65 - q * 0.15,
                    0.72 * alpha * train * (1 - q / 7),
                )
                dot(
                    *v,
                    1.8,
                    "ffeda0",
                    train * alpha * (0.48 + 0.41 * sin(phase + q * 2 + a * 13)),
                )
                prev = v
        for m in range(1, 5):
            e = max(0, a - (0.064 + 0.038 * a) * m)
            nxt = pos(e)
            line(
                *last,
                *nxt,
                tint,
                1.22 + (5 - m) * 0.48,
                (1 - 0.19 * m) * (0.81 * alpha + 0.23 * fade),
            )
            if m % 2 == 1 and a > 0.38:
                dot(
                    nxt[0] + sin(phase + m) * 1.88,
                    nxt[1] - 2 * cos(phase + m),
                    1.73,
                    tint,
                    0.69 * alpha,
                )
            last = nxt
        px, py = pos(a)
        if ring in (3, 4) and a > 0.36:
            # Sub-sparks shed from the same ember and then continue downriver.
            for m in range(3):
                q = (phase * 0.17 + 0.91 * a + m / 3) % 1
                sx, sy = pos(max(0.07, a - 0.32 * q))
                dot(
                    sx + q * (9 * sin(phase * 13 + m) + 6),
                    sy + 12 * q * q,
                    2.1 - 1.36 * q,
                    "ffefaa" if m % 2 == 0 else c,
                    alpha * sin(pi * q) * 0.88 * E(a, 0.36, 0.57),
                )
        if j % 3 == 1:
            glow(px, py, 20.3, tint, 0.78 * alpha)
        dot(px, py, 3.19 * tanhlook(a), tint, alpha)
        dot(px, py, 1.83 * tanhlook(a), "fffde4", alpha)


def tanhlook(a):
    return 0.69 + 0.48 * bell(a, 0.58, 0.53)


shows = [(start - (0.625 if start >= 29.5 else 0), *tail) for start, *tail in events]


def display(t):
    for args in shows:
        sparks(t, *args)
