from design import *


def streetfig(x, y, z, t, j, d=1, sk=False):
    if not (-180 < x < 1780):
        return
    col = ["82364a", "95626a", "214476", "c7583b", "307165", "da9834", "60659e", "762849"][
        (j * 3 + 9) % 8
    ]
    scarf = ["efba53", "f79769", "eecebb", "99d8e4", "ffa635"][j % 5]
    scale = z * (0.838 if j % 5 == 0 else 0.96 + 0.065 * sin(j * 2.4))
    with move(x, y, d * scale, scale):
        oval(0, 0, 32, 4, ink, 0.21)
        phase = (t * (0.91 + 0.056 * cos(6.56 * j)) + 0.081 * j) % 1
        bob = 1.09 * cos(phase * 2 * tau)

        def limbs(s):
            u = (phase + (0.5 if s < 0 else 0)) % 1
            p = clamp((u - 0.57) / 0.43)
            v = 12.3 * (1 - 2 * u / 0.57) if u < 0.57 else -12.3 * cos(pi * p)
            fy = -3 - 7.8 * sin(pi * p)
            q = "233253" if s > 0 else "152141"
            curve(
                [
                    (s * 3, -43 + bob),
                    ((v + 7) * 0.5 + 4 * sin(pi * p), -22 + bob + 0.64 * fy),
                    (v, fy),
                ],
                q,
                8.5,
            )
            line(v - 2, fy, v + 7, fy, q, 5.8)
            if z > 1:
                line(v - 3, fy + 1, v + 9, fy + 1, "704342", 1.5)

        for s in (-1, 1):
            limbs(s)
        with move(0, bob):
            poly([(-14, -70), (-8, -77, 12, -75, 15, -67), (18, -30), (0, -26, -18, -31)], col)
            if scale > 0.68:
                for a in [-36, -44, -52]:
                    curve([(-13, a), (0, a + 4, 15, a)], ink, 1.3, 0.28)
                line(8, -65, 9, -35, scarf, 1.4, 0.69)
            oval(4, -81, 11, 13, "edb38a")
            dot(14, -79, 2.14, "e8a371")
            dot(11, -81, 1.15, ink)
            oval(-6, -83, 6, 11, ink)
            oval(0, -91, 14, 10, mix(ink, col, 0.42))
            rect(-15, -92, 30, 6, ink, 1, 2)
            if j % 3:
                dot(-4, -101, 4.13, scarf)
            if j % 4 == 1:
                rect(-10, -87, 8, 13, scarf, 1, 3)
            rect(-15, -73, 32, 7, scarf, 1, 3)
            if j % 2:
                curve([(-5, -68), (-21, -61, -24 - 3 * sin(t * 4), -67)], scarf, 5)
            swing = cos(tau * phase)
            curve(
                [(-2, -62), (-5 - swing * 6, -51), (-swing * 12 + 6, -39 - 6 * abs(swing))],
                mix(col, "192438", 0.31),
                9,
            )
            dot(-swing * 12 + 6, -39 - 6 * abs(swing), 4.7, ink)


def masonry(x, y, w, h, g=1):
    for j in range(int(h // (10 * g))):
        v = y + j * 10 * g
        line(x, v, x + w, v, "ffceb4", 1, 0.29)
        for m in range(int(w // (25 * g)) + 2):
            u = x + m * 25 * g - (j % 2) * 12 * g
            if x <= u <= x + w:
                line(u, v, u, v + 10 * g, "431f23", 0.95, 0.29)
                if (11 * m + 32 * j) % 9 == 3:
                    rect(u, v, min(x + w - u, 23 * g), 9 * g, "501935", 0.15)


def glazing(x, y, w, h):
    with move(x, y, w / 40, h / 90):
        for s in [-1, 1]:
            curve([(22 * s, 66), (22 * s, 0), (17 * s, -21, 0, -21)], "ffc27a", 1.65, 0.65)
        poly([(-18, 11), (7, -12), (13, -9), (-18, 23)], "fff2c3", 0.35)
        line(-16, 5, -16, 64, "fffacb", 2, 0.63)
        rect(-20, 66, 40, 4, "321e31", 0.72)


def masonrywalk(w):
    r = R(20)
    y = 649
    for j in range(16):
        h = 7 + j * 1.82
        dx = 48 + j * 5.4
        for k in range(int(w / dx) + 1):
            x = k * dx - (j % 2) * dx * 0.5
            rect(
                x + 2,
                y + 1,
                dx - 3,
                h - 1,
                r.choice(["14234f", "e0a061", "fff7dd", "253854"]),
                r.uniform(0.042, 0.197),
                h * 0.33,
            )
            line(x + 6, y + 2, x + dx - 7, y + 2, "fff8d8", 1.31, 0.27)
        y += h
