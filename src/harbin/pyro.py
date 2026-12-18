"""Ballistic firework shells above the park. Stable seeds keep each trail attached."""

from design import *

events = [
    (63.03, 349, 201, 154, "ff9676", 0),
    (64.48, 1291, 172, 167, "ffc66a", 1),
    (66.88, 164, 238, 134, "f6aa65", 2),
    (68.17, 1402, 221, 145, "76fafa", 3),
]


def bloomlight(t):
    for start, x, y, size, c, kind in events:
        a = t - start
        if not (-0.14 < a < 2.54):
            continue
        mag = 0.48 * bell(a, 0.15, 0.13) + 0.36 * bell(a, 0.61, 0.53)
        glow(x, 473, size * 2.6, c, mag * 0.73, 0.61)
        glow(x, 619, size * 0.85, c, mag * 0.72, 1.75)
        for j in range(10):
            dx = sin(j * 1.7 + t * 2.9) * 19
            oval(x + dx, 621 + 21 * j, 75 - j * 5, 2.32, c, mag * (1 - j * 0.063))


def sparks(t, start, x, y, r, c, kind):
    g = R(x)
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
                dot(px + g.uniform(-6, 6), py, 1.85, "ffba4c", 1 - v / 18)
        if life < 0:
            glow(*shell(life), 21, "ffcb48", 0.83)
            return
    a = max(0, life)
    glow(x, y, 223, c, 0.49 * bell(a, 0.24, 0.47))
    glow(x, y, 64 + 34 * exp(-a * 4), "fffcd8", 0.94 * bell(a, 0.002, 0.115))
    for m in range(7):
        dx, dy = polar(m * 2.84, (1 - exp(-a * 1.83)) * r * 0.59)
        glow(x + dx + 9 * a, y + dy - 17 * a, 77 + 41 * a, "f0b8df", 0.087 * bell(a, 0.7, 0.97))
    for j in range(170):
        theta = tau * j / 170 + g.uniform(-0.047, 0.047)
        ring = j % 5
        v = g.uniform(0.95, 1.07)
        reach = r * (0.46 if ring == 2 else (0.72 if ring == 0 else 1)) * v
        fall = g.uniform(31, 53)
        span = g.uniform(1.15, 2.67)
        phase = g.uniform(0, 6.28)
        tint = [c, "ffcd6d", "fff3bb", c, "ff9e46" if kind != 3 else "8bc8ff"][ring]
        if kind in [1, 3]:
            if ring in [0, 1]:
                reach *= 0.73
            if ring == 2:
                span *= 0.88
        if span < a:
            continue

        def pos(s):
            d = reach * (1 - exp(-s * 3.27))
            return (x + cos(theta) * d + 11 * s * s, y + sin(theta) * d + fall * s * s * 0.57)

        alpha = (1 - E(a, span * 0.33, span)) * (0.69 + 0.31 * cos(a * 12 + phase))
        fade = alpha * (1 - 0.65 * E(a, 0, 0.41))
        last = pos(a)
        for m in range(1, 5):
            e = max(0, a - (0.064 + 0.038 * a) * m)
            nxt = pos(e)
            line(
                *last,
                *nxt,
                tint,
                1.05 + (5 - m) * 0.29,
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
        if j % 3 == 1:
            glow(px, py, 15.6, tint, 0.78 * alpha)
        dot(px, py, 2.16 * tanhlook(a), "fffadd", alpha)


def tanhlook(a):
    return 0.69 + 0.48 * bell(a, 0.58, 0.53)


def display(t):
    for args in events:
        sparks(t, *args)
