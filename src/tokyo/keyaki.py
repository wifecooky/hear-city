"""Roppongi, in winter. Tree lights are drawn on the exact branch skeleton."""

from blossom import *


def tower(x, y, k, t, night):
    with move(x, y, k):
        for i in (-1, 1):
            with move(sc=i, sy=1):
                p = [(71, 0), (38, -49, 27, -103, 6, -260)]
                curve(p, "aa3930", 9)
                curve(p, "ffb344", 4, night)
                for j in range(18):
                    h = j * 13
                    w = 6 + 60 * (1 - h / 265) ** 2
                    c = "fe7e32" if j % 4 < 3 else "ffeabd"
                    line(0, -h, w, -h, c, 3)
                    line(w, -h, 0, -h - 15, c, 2)
                curve([(62, -6), (26, -75, -27, -27)], "ffc371", 2.1)
        for j in range(7):
            rect(-4, -262 - j * 12, 8, 13, "e54419" if j % 2 else "fff8da")
        for h, w in ((137, 40), (246, 16)):
            rect(-w, -h, w * 2, 17, "f47e30", 1, 2)
            rect(-w, -h + 4, w * 2, 6, "fff2a2")
            glow(0, -h, 78, "ff6e1d", 0.77 * night)
        glint(0, -344, 1.28, 0.7 + 0.2 * sin(t * 3))


def branch(r, x, y, ang, h, w, depth, on):
    X = x + h * sin(ang)
    Y = y - h * cos(ang)
    line(
        x,
        y,
        X,
        Y,
        "102035" if not on else "8bb1e9",
        w if not on else max(1.8, 0.37 * w),
        1 if not on else 0.84,
    )
    n = int(h / 10) + 1
    for j in range(n):
        f = (j + 0.5) / n
        a = lerp(x, X, f) + r.uniform(-0.38, 0.38) * w
        b = lerp(y, Y, f) + r.uniform(-0.32, 0.32) * w
        c = r.choice(["fffedf", "b8f6ff", "edfffb", "f2faff", "82c4ff", "75aaff"])
        z = r.uniform(2.1, 4.08)
        if on:
            glow(a, b, z * 4.9, c, 0.78)
            dot(a, b, z, c)
            dot(a - 1, b, z * 0.53, "ffffff")
    if depth > 0:
        for side in [-1, 1]:
            branch(
                r,
                X,
                Y,
                ang * 0.8 + side * r.uniform(0.15, 0.73),
                h * r.uniform(0.6, 0.87),
                max(w * 0.59, 1.1),
                depth - 1,
                on,
            )


@lru_cache(12)
def strings(j, on):
    def plant():
        r = random.Random(j * 883)
        for m in range(3):
            x = 598 + 49 * (m - 1)
            branch(r, x, 691 - m * 26, 0.62 * (m - 1), r.uniform(128, 161), 19, 5, on)
        branch(r, 602, 1001, 0.03, 337, 42, 0, on)
        branch(r, 599, 839, -0.36, 191, 26, 3, on)
        branch(r, 607, 861, 0.49, 221, 32, 3, on)
        if on:
            glow(576, 439, 480, "7397f0", 0.36)

    return plate(1200, 1020, plant)


@lru_cache(1)
def avenue0():
    def gen():
        rect(0, 0, 1600, 900, vert(0, 568, "091937", "233775", "7a658b", "ffbb87"))
        r = random.Random(543)
        for j in range(189):
            x = r.uniform(0, 1600)
            y = r.uniform(0, 495)
            dot(x, y, r.uniform(0.41, 1.57), "fffadc", 0.73)
        glow(803, 328, 247, "ff6d2e", 0.32, 1.37)
        tower(800, 556, 1.43, 67.32, 1)
        skyline(587, 1, 432, 0.57, True)
        for j in range(2):
            with move(800, 0, 1 if j else -1, 1):
                for q in range(9):
                    x = 166 + q * 75
                    w = 72 + q * 14
                    z = 368 - q * 39 + r.uniform(-110, 26)
                    rect(x, z, w, 473, "21233c")
                    rect(x + 8, z + 3, w - 32, 472, "21294b")
                    for m in range(14):
                        for n in range(4):
                            rect(
                                x + 7 + n * w * 0.22,
                                z + 14 + 29 * m,
                                w * 0.17,
                                16,
                                r.choice(
                                    ["223260", "314561", "ffc377", "fff6c6", "74a2c8"]
                                ),
                                0.84,
                            )
                for q in range(9):
                    k = 0.24 + 0.15 * q
                    x = 138 + 82 * q
                    y = 568 + 14 * q
                    rect(x, y - 108 * k, 85, 182 * k, "0a1932")
                    for n in range(3):
                        rect(
                            x + 5 + 28 * n,
                            y - 93 * k,
                            21,
                            97 * k,
                            "ef9f59" if n % 2 else "ffdc8e",
                        )
                rect(404, 347, 91, 81, "b84031")
                for j in range(5):
                    rect(414 + j * 17, 352, 10, 61, "ffca92", 0.7)
                glow(536, 520, 132, "ffc35d", 0.55)
        rect(0, 568, 1600, 350, vert(568, 901, "2d3256", "58486a", "13204a"))
        poly(
            [(705, 566), (893, 566), (1448, 900), (154, 900)],
            vert(564, 900, "40364d", "382e46", "0f2047"),
        )
        for sd in (-1, 1):
            line(800 + sd * 97, 568, 800 + sd * 651, 900, "f7b876", 8, 0.77)
            line(800 + sd * 96, 568, 800 + sd * 647, 900, "ffefe4", 3)
            line(800 + sd * 1, 568, 800 + sd * 4, 900, "f6bb7d", 3, 0.83)
            for m in range(6):
                d = 0.125 + 0.029 * m * m
                x = 800 + sd * 285 * d
                line(
                    x,
                    565 + 337 * d,
                    x + sd * (9 + 25 * d),
                    572 + 375 * d,
                    "ffebce",
                    1 + d * 5,
                    0.63,
                )
            for j in range(164):
                h = r.uniform(0, 327)
                x = 800 + sd * (111 + 2 * h + r.uniform(-90, 380))
                rect(
                    x,
                    541 + h,
                    2 + r.uniform(1, 16),
                    r.uniform(20, 120),
                    vert(555 + h, 657 + h, ("7dcdff", 0.15), ("e8f2ff", 0)),
                )
        for side in (-1, 1):
            for j in range(60):
                a = 0.083 + j * 0.015
                x = 800 + side * (95 + a * r.uniform(646, 1262))
                y = 567 + 293 * a
                c = r.choice(["141836", "36315a", "5a3450", "1a2a46"])
                with move(x, y, a):
                    oval(-7, 0, 48, 5, "131327")
                    for h in (-1, 1):
                        line(8 * h, -54, 16 * h, 0, "14142a", 12)
                    rect(-28, -129, 55, 92, c, 1, 16)
                    dot(0, -141, 21, "19142c")
                    line(
                        -19, -116, 19, -116, r.choice(["e5b87c", "a03b3e", "2d3763"]), 9
                    )
        for q in range(23):
            x = r.uniform(40, 1560)
            if abs(x - 800) > 69:
                glow(x, 543, r.uniform(3, 29), "ffd886", r.uniform(0.53, 1))

    return plate(1600, 900, gen)


@lru_cache(2)
def alltrees(on):
    def gen():
        for s in (-1, 1):
            for q in range(10, -1, -1):
                k = 1.09 / (1 + 0.53 * q)
                x = 800 + s * (43 + 611 * k)
                y = 535 + 262 * k
                if not on:
                    oval(x, y, 95 * k, 13 * k, "1c213e", 0.85)
                blit(
                    strings((q + s) % 5, on),
                    x - 600 * k,
                    y - 1002 * k,
                    1200 * k,
                    1020 * k,
                )

    return plate(1600, 900, gen)


def cars(t):
    # Draw both carriageways far to near. Tail lamps are on the receding side.
    traffic = []
    for s in (-1, 1):
        for j in range(7):
            f = (
                j / 7 + s * t * (0.061 + 0.004 * (j % 2)) + 0.19 * s + 0.07 * (j % 2)
            ) % 1
            d = f**1.56
            y = 560 + 402 * d
            x = 800 + s * (38 + 408 * d) * (0.56 if j % 2 else 1.06)
            traffic.append((d, x, y, s, j, e(f, 0, 0.08) * e(f, 1, 0.942)))
    for d, x, y, s, j, a in sorted(traffic):
        if a < 0.0001:
            continue
        with move(x, y, 0.15 + 0.86 * d):
            c = "fffad8" if s > 0 else "ff4735"
            b = ("212947", "2c3555", "4b3949", "2b2344", "314260")[j % 5]
            for xx in [-42, 42]:
                with move(xx, 4, rot=-s * 8):
                    poly(
                        [(-7, 0), (7, 0), (24, 147), (-17, 147)],
                        vert(0, 145, (c, 0.34), (c, 0.0)),
                        a,
                    )
                    for q in range(5):
                        z = 8 + q * 16
                        oval(
                            s * z * 0.05,
                            z,
                            7 + q * 1.28,
                            2 + q * 0.58,
                            c,
                            a * 0.39 * (1 - q * 0.16),
                        )
            oval(0, 3, 77, 11, "0d1830", 0.71 * a)
            for xx in (-50, 50):
                rect(xx - 9, -23, 18, 31, "12152c", a, 4)
                rect(xx * 1.26 - 6, -49, 12, 7, "53637c", a, 3)
            rect(-61, -48, 122, 52, vert(-50, 4, b, "111830"), a, 12)
            poly([(-55, -42), (-35, -74), (35, -74), (55, -42)], b, a)
            poly(
                [(-45, -47), (-30, -68), (30, -68), (42, -47)],
                lin(-19, -67, 32, -46, "172546", "6f8db2", "263555"),
                a,
            )
            line(-30, -71, 31, -71, "daeaff", 2, 0.64 * a)
            line(-52, -42, 54, -42, "87bbf4", 1.6, 0.54 * a)
            if s == 1:
                for n in range(3):
                    line(-19, -33 + 4 * n, 19, -33 + 4 * n, "698097", 1.1, 0.75 * a)
            else:
                rect(-14, -47, 28, 3, c, 0.78 * a, 2)
            rect(-13, -18, 26, 11, "ffd998", 0.83 * a, 2)
            for xx in [-42, 42]:
                rect(xx - 13, -33, 26, 10, c, a, 4)
                line(xx - 8, -30, xx + 9, -30, "ffffc4", 2.1, 0.81 * a)
                glow(xx, -27, 54, c, 0.76 * a)
                glow(xx, 25, 17, c, 0.27 * a, 4)


def roadlight(t, a):
    glow(800, 64, 33, "f8cf98", 0.5 + 0.25 * cos(t * 2.6))
    for lane in (-1, 1):
        for m in range(8):
            x = 800 + lane * (28 + 43 * m)
            y = 572 + m * 39
            with move(x, y, rot=-lane * 26):
                glow(0, 0, 13 + 2 * m, "89baff", 0.17 * a, 4.2)
                for j in range(4):
                    line(
                        7 * j - 13,
                        -19 - 9 * cos(j * m),
                        7 * j - 12,
                        21 + 11 * sin(j + m),
                        "aedbff",
                        1.5,
                        a * 0.086,
                    )
    for h, w in ((137, 40), (246, 16)):
        y = 556 - 1.43 * h
        for j in range(-w + 2, w - 2, 4):
            rect(799 + j * 1.43, y + 6, 2.9, 7.1, "96462a", 0.71)
            dot(800 + j * 1.43, y + 5, 1.35, "fff5d7")
        glow(800, y + 6, w * 2.5, "ff9539", 0.36 + 0.043 * sin(1.22 * t), 0.49)
    for j in range(12):
        h = 103 + j * 16
        ww = 1.43 * (6 + 60 * (1 - h / 378) ** 2)
        for s in (-1, 1):
            dot(800 + s * ww, 556 - h, 1.73, "ffeba1")
    for j in range(4):
        glow(800, 552 - j * 117, 59, "ff8f42", 0.13 + 0.043 * cos(t * 0.9 + j), 0.63)
    glint(800, 64, 0.98, 0.63 + 0.23 * sin(t * 2.4))


@lru_cache(1)
def farewell_title():
    # Move the complete calligraphy, including seal and shadow, as one image.
    def ink_title():
        glow(797, 685, 636, "0b1732", 0.71, 0.39)
        text("再见东京", 787, 766, 181, "0e1229", True, 0.84, True)
        text("再见东京", 785, 760, 181, "ffefc9", True, 1, True)
        rect(1177, 601, 44, 85, "bc3727", 1, 5)
        for j, ch in enumerate("四季"):
            text(ch, 1198, 635 + j * 37, 31, "fff0ce", True, 1, True)

    return plate(1600, 900, ink_title)


def tower_zoom(t):
    # One dolly for both shots. Never restart it on the first portrait exposure.
    return 1 + 0.121 * e(t, 47.5, 53.5) + 0.049 * e(t, 52.04, 55.49)


def winter(t, mode="wide"):
    u = t - 47.5
    a = e(u, 0.63, 2.21)
    z = 1.134 - 0.131 * e(t, 67.5, 72) if mode == "end" else tower_zoom(t)
    with camera(z, 800, 181):
        blit(avenue0(), 0, 0)
        roadlight(t, a)
        cars(t)
        blit(alltrees(False), 0, 0)
        blit(alltrees(True), 0, 0, alpha=a)
        for j in range(29):
            x = 795 + (-1) ** j * (248 + 536 * abs(sin(j * 3.63)))
            y = 24 + (540 * abs(sin(j * 4.27)))
            glint(
                x,
                y,
                0.41 + 0.63 * (0.5 + 0.5 * sin(j * 467)) ** 3,
                a * max(0, sin(t * 2.88 + j * 72)) ** 5,
            )
    if mode == "wide":
        name(t, 47.5, "六本木  榉树坂", "冬", 5.17)
    if mode == "end":
        a = e(t, 67.64, 68.34)
        rect(0, 0, 1600, 900, vert(480, 900, ("0a1631", 0), ("071733", 0.9)), a)
        blit(farewell_title(), 0, 13 * (1 - a), alpha=a)
        rect(0, 0, 1600, 900, "08122a", e(t, 71.06, 71.95))
