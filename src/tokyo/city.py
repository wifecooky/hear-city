from summer import *


# Building plates are cached. Only lights and moving subjects share a clock.
def clouds(t, x0=0):
    r = random.Random(99)
    for j, (x, y, k) in enumerate(
        [(-19, 300, 1.19), (1283, 220, 0.84), (630, 391, 0.52), (1680, 374, 0.77)]
    ):
        with move(x + 7 * t + x0, y, k):
            for i in range(35):
                cx = r.uniform(-233, 369)
                cy = 109 * abs(cx / 365) ** 2 + r.uniform(-20, 60)
                b = r.uniform(34, 125)
                oval(
                    cx,
                    cy,
                    b * 1.22,
                    b,
                    vert(cy - b, cy + b, "fffbdc", "e1f5ef", "9dd5df"),
                    0.82,
                )
            for i in range(12):
                k = r.randrange(170, 612)
                v = r.randrange(34, 127)
                oval(k, v, 110, 3, "f8fff3", 0.74)


def daysky(t):
    rect(0, 0, 1600, 900, vert(0, 660, "216ba7", "5db9d7", "fdefc8"))
    clouds(t)
    glow(96, 97, 596, "ffedaa", 0.56)


def tree(x, y, h):
    with move(x, y, h / 600):
        for s in [-1, 1]:
            curve([(s * 64, 0), (s * 26, -161, s * 15, -369)], "305979", 9)
            curve([(s * 64, 0), (s * 26, -161, s * 15, -369)], "fff9d9", 5)
        rect(-9, -410, 18, 401, lin(-10, 0, 8, 0, "fff9e1", "3a6a8a"))
        for j in range(27):
            k = 12 + j * 0.17
            v = -(j * 12)
            w = 15 + 48 * (1 - j / 33) ** 2
            for d in [-1, 1]:
                line(d * w, v, 0, v - k * 1.55, "467295", 3)
                line(d * w, v, 0, v - k * 1.55, "f4f6e2", 1.6)
                line(d * w, v, 0, v, "f4f6e2", 1)
        for Y, a, b in [(-328, 39, 20), (-413, 23, 15)]:
            rect(-b, Y - 35, b * 2, 52, "6789a0")
            poly(
                [(-a, Y - 25), (a, Y - 25), (b, Y + 3), (-b, Y + 3)],
                lin(-a, Y, a, Y, "fffbdf", "7dabc2", "29507c"),
            )
            for i in range(3):
                line(-a + i * 2, Y - 25 + i * 6, a - i * 2, Y - 25 + i * 6, "254e78", 4)
                line(
                    -a + i * 2, Y - 27 + i * 6, a - i * 2, Y - 27 + i * 6, "fffedc", 1.8
                )
            rect(-a + 3, Y - 36, 2 * a - 6, 8, "d1e1e1")
        for i, (w, h) in enumerate([(12, 40), (8, 43), (4, 48), (2, 24)]):
            rect(-w, -453 - i * 40 - h, w * 2, h + 3, "3b5b7a")
            line(-w + 1, -453 - i * 40 - h, -w + 1, -453 - i * 40, "fffdeb", 2.7)
        for y in [-603, -490, -440, -345]:
            dot(0, y, 2.5, "fb5834")


def skyline(base, night=0, seed=61, tall=1, clear=False):
    r = random.Random(seed)
    for j in range(2):
        x = -250
        while x < 1870:
            w = r.randrange(44, 118)
            h = r.randrange(54, 217) * tall * (1 - j * 0.19)
            if clear and 493 < x < 1031:
                h *= 0.49
            y = base - h
            c = (
                r.choice(["a3b5b3", "8bacb7", "bba988", "f3d9b0", "6ba8b7"])
                if not j
                else r.choice(["6b8298", "417486", "798f99", "a9a5a2"])
            )
            c = mix(c, ("3c4d71", "16284c")[j], night)
            shadow = mix(c, "0e2148", 0.29)
            hi = mix(c, "fff2c4", 0.48 - 0.4 * night)
            rect(x, y, w, h, c)
            rect(x, y, w * 0.23, h, shadow)
            rect(x, y, w, 4, hi)
            rect(x + 0.18 * w, y - 12, 0.43 * w, 12, c)
            if r.random() < 0.26:
                line(x + w * 0.4, y - 12, x + w * 0.4, y - 38, c, 2)
            for o in range(int((h - 12) / 13)):
                for n in range(int((w * 0.7) / 12)):
                    b = r.random()
                    color = (
                        mix(
                            shadow,
                            "ffc87b" if b < 0.22 else "ffe69a" if b < 0.4 else "537492",
                            night,
                        )
                        if b < 0.66
                        else hi
                    )
                    rect(x + w * 0.26 + n * 12, y + 9 + o * 13, 8, 6, color, 0.82)
            x += w + r.randint(-9, 7)


@lru_cache(12)
def cityplate(key):
    def drawcity():
        if key == "train":
            tree(985, 698, 659)
            skyline(681, 0, 5, 0.82)
        elif key == "river":
            tree(1073, 612, 582)
            skyline(584, 0, 11, 0.73)
            rect(
                704,
                314,
                126,
                283,
                lin(704, 330, 831, 557, "b68245", "ffcf79", "cd882e"),
            )
            for j in range(18):
                line(705, 328 + 14 * j, 827, 328 + 14 * j, "fff9d7", 3, 0.7)
            rect(701, 304, 133, 12, "f1ede0")
            rect(716, 289, 97, 16, "fff3dc")
            rect(839, 464, 118, 114, "22263d")
            poly(
                [
                    (863, 445),
                    (907, 483, 988, 399, 875, 393),
                    (830, 394, 791, 407, 755, 380),
                    (799, 431, 857, 404, 863, 445),
                ],
                vert(379, 458, "fff085", "ffbe14", "b46118"),
            )
        else:
            skyline(610, 0, 189, 1.15, True)

    return plate(1600, 900, drawcity)


def riverwater(t, base, warm=0, night=0, sunx=630, seed=31):
    cols = ("62bbd2", "26759d", "10375d")
    if warm:
        cols = ("ffcc87", "df806d", "313667")
    c = [mix(x, y, night) for x, y in zip(cols, ("35417a", "122448", "061933"))]
    rect(0, base, 1600, 900 - base, vert(base, 900, *c))
    r = random.Random(seed)
    for i in range(800):
        d = r.random()
        k = 0.18 + d
        x = r.uniform(-70, 1660) + k * 27 * sin(1.98 * t + 2 * i)
        y = lerp(base, 900, d) + k * 3 * cos(2 * t + i)
        a = 0.1 + 0.37 * r.random()
        cc = "f7fcd4" if i % 3 else "141f49"
        if warm:
            a *= 0.68 - 0.42 * night
            if abs(x - sunx) < r.uniform(15, 202) * k and i % 3:
                cc = "ffef9a"
                a = 0.85 - 0.7 * night
        oval(x, y, k * r.uniform(4, 55), 0.6 + k * 2, cc, a)
    for i in range(40):
        a = max(0, sin(3.24 * t + 22 * i)) ** 5
        glint(
            795 + (0.44 if warm else 1) * (r.randrange(-740, 745)) + 15 * sin(t + i),
            r.randrange(int(base), 900),
            a * (0.6 + r.random()),
            a * (1 - night * 0.55),
        )


def traincar(x, y, k, t):
    with move(x, y, k):
        for i in range(6):
            with move(i * 437, 0):
                for n in (-2, -1, 0, 1, 2):
                    dot(215 + 82 * n, -10, 10, "24273b")
                rect(-8, -59, 16, 39, "314357")
                rect(
                    0,
                    -111,
                    429,
                    102,
                    lin(0, -110, 0, -7, "d5dede", "fff9df", "b6cad1"),
                    1,
                    9,
                )
                rect(0, -100, 429, 8, "4392b8")
                rect(0, -45, 429, 6, "1f83ad")
                rect(0, -37, 429, 3, "47c8c9")
                if i == 0:
                    rect(0, -99, 35, 52, "173e59", 1, 5)
                    dot(6, -33, 5, "ffd869")
                    glow(0, -33, 34, "ffea95", 0.67)
                for a in range(3):
                    dx = 42 + 129 * a
                    rect(dx, -97, 43, 79, "9eb1bc", 1, 3)
                    for j in range(2):
                        rect(dx + 3 + j * 21, -90, 16, 34, "284461", 1, 2)
                    rect(dx + 51, -90, 67, 39, "244763", 1, 4)
                    poly(
                        [
                            (dx + 55, -87),
                            (dx + 86, -87),
                            (dx + 63, -54),
                            (dx + 55, -54),
                        ],
                        "8cc4db",
                        0.34,
                    )
                    for n in range(3):
                        dot(dx + 62 + n * 21, -64 + n % 2 * 3, 6, "152435")
                        oval(dx + 62 + n * 21, -53, 10, 5, "172133")
                    rect(dx + 2, -45, 39, 8, "2d8eb1")
                for dx in (42, 164, 293):
                    rect(dx, -119, 95, 8, "adc4ca", 1, 3)


def train(t):
    u = t - 8
    daysky(t)
    with move(-5 * u, 0, 1.02):
        blit(cityplate("train"), 0, 0)
    riverwater(t, 684)
    for x in range(0, 1850, 430):
        rect(x, 580, 62, 119, lin(x, 0, x + 66, 0, "394659", "73788b", "1a364e"))
        oval(x + 30, 699, 64, 5, "b8e1dc", 0.74)
        line(x + 37, 388, x + 37, 586, "334b5c", 5)
        curve([(x + 37, 407), (x + 230, 461, x + 467, 407)], "2a4254", 2.1)
    rect(0, 566, 1600, 42, "536b6e")
    rect(0, 577, 1600, 14, "b8bda1")
    traincar(1503 - 672 * u, 571, 0.88, t)
    for x in range(0, 1680, 48):
        line(x, 552, x + 42, 597, "1e4451", 5)
        line(x, 597, x + 42, 552, "1e4451", 5)
    for y in [551, 598]:
        line(0, y, 1600, y, "245362", 9)
        line(0, y - 4, 1600, y - 4, "b6d0c8", 2)
    for x in range(-12, 1600, 74):
        line(x, 609, x, 643, "dedbcf", 4)
    rect(0, 639, 1600, 8, "70897f")
    leaves(1773 - 103 * u, 919, 1.25, t, 5)
    leaves(123 - 103 * u, 936, 1.42, t, 1)
    motes(t)
    tag(t, 8.13, "晴空塔与隅田川", length=3.6)


def leaves(x, y, sc, t, j=0):
    r = random.Random(131 + j)
    with move(x, y, sc):
        for i in range(54):
            cx = r.gauss(0, 104)
            cy = r.gauss(0, 43)
            with move(
                cx, cy + 4 * sin(t + i), rot=r.uniform(-80, 75) + 4 * cos(t * 2 + i)
            ):
                a = r.choice(["25494c", "19615c", "508354", "a0b955", "a9bc52"])
                oval(0, 0, r.randrange(19, 60), r.randrange(10, 25), a)
                line(-16, 0, 24, 0, ivory, 1.3, 0.28)


def shop(t):
    u = t - 12
    rect(0, 0, 1600, 900, vert(0, 900, "623c2a", "974830", "ffe5a9"))
    with move(-10 * u, 0):
        for i in range(3):
            x = i * 544
            rect(x, 0, 536, 761, vert(0, 760, "1b1c34", "976044", "433239"))
            for j in range(11):
                rect(
                    x + 21 + j * 46,
                    82,
                    40,
                    559,
                    vert(75, 623, "0b3140", "277077", "ffcf74"),
                    0.89,
                )
            for y in (222, 246, 556, 621):
                rect(x, y, 544, 14, "562f25")
            rect(x + 8, 652, 520, 92, "613528")
            rect(x + 8, 658, 520, 7, "c39157")
            rect(x, 0, 17, 762, "4c2a22")
        for i in range(8):
            x = i * 240 + 67
            if i in (5, 6):
                continue
            with move(x, 359 + 38 * sin(i * 2.22), 0.7):
                bell(
                    t,
                    11 * sin(t * 3 + 0.7 * i),
                    6 * cos(t * 2 + i),
                    1 + i % 2,
                    0.8,
                    530,
                    False,
                )
        rect(0, 728, 1750, 44, "745045")
        rect(0, 768, 1750, 132, "ddba94")
        for i in range(2):
            rect(0, 805 + i * 57, 1750, 3, "b49677")
        for i in range(11):
            line(i * 190, 765, i * 203 - 58, 900, "a57f6e", 2)
        for i in range(11):
            with move(160 * i, 0, rot=0.9 * cos(t * 2 + i)):
                rect(1, -8, 157, 213, vert(7, 190, "092746", "1a5771"), 1, 2)
                line(1, 188, 157, 188, ivory, 3, 0.76)
                if 5 <= i <= 8:
                    text("江戸風鈴"[i - 5], 78, 144, 102, ivory, True, 1, True)
                else:
                    for d in [23, 35, 47]:
                        ring(79, 101, d, ivory, 2, 0.63)
        rect(0, 0, 1750, 47, "432536")
        for j in range(3):
            rect(0, 8 + 12 * j, 1750, 3, "ad6652")
        leaves(128, 223, 1.2, t)
        leaves(1576, 34, 0.65, t)
        dx = 177 * u - 38 * max(0, u - 2) ** 2
        walk(183 + dx, 833, 0.97, dx, t, False)
        for i in (0, 1):
            leaves(1360 + 198 * i, 779 + 0.1 * i, 1.2, t, i)
    with move(1496 - 46 * u, 373, 1.34, rot=1.8 * sin(2 * t)):
        bell(t, 10 * sin(2.87 * u), 4 * cos(2.4 * u), 0, 1, 400, False)
    motes(t, 1, 57)
    tag(t, 12.11, "新御徒町", length=3.58)
