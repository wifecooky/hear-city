from asakusa import *
import sparks
from blossom import name, camera
from kaede import eaves


def tower_colour(t):
    # An original light sequence. Colour reaches the crown after the foot.
    cues = (
        (21.12, "8ab3c7"),
        (22.24, "60bdee"),
        (23.42, "32e6f1"),
        (24.37, "9785ff"),
        (25.16, "f683c1"),
        (26.48, "4acaf8"),
        (27.55, "9169f2"),
        (28.57, "ffb06e"),
        (29.42, "fa8ea6"),
        (30.62, "4ce5ef"),
        (31.56, "938dff"),
        (32.62, "f69ccc"),
    )
    for (a, c), (b, d) in zip(cues, cues[1:]):
        if t <= b:
            return mix(c, d, e(t, a, b))
    return cues[-1][1]


def sweep(t, h):
    # A brushed band crosses the steelwork, followed by a soft afterglow.
    return max(
        exp(-(((t - at - h * 0.00338) / 0.31) ** 2))
        for at in (21.96, 23.93, 26.11, 28.26, 30.34)
    )


def skytree(t):
    on = e(t, 21.19, 22.94)
    with move(1139, 604, 0.933333):

        def light(h, amount=0):
            return mix(tower_colour(t - 0.00289 * h), "fff7ca", amount)

        def edge(h):
            return 13.6 + 56 * (max(0, 1 - h / 366)) ** 2.05

        glow(0, -300, 136, light(329), 0.255 * on, 2.58)
        glow(0, -176, 97, light(145), 0.41 * on, 1.63)
        # Tapered shaft. The alternating diagonals meet on common nodes.
        for j in range(27):
            h = j * 12
            h1 = h + 12
            w = edge(h)
            v = edge(h1)
            wave = sweep(t, h)
            c = light(h)
            lite = mix("486088", c, 0.43 + 0.47 * on)
            core = mix("24486c", c, 0.23 + 0.16 * wave)
            poly([(-w, -h), (w, -h), (v, -h1), (-v, -h1)], core)
            for s in (-1, 1):
                a = s * w
                b = s * v
                line(a, -h, b, -h1, lite, 5.5)
                line(a * 0.5, -h, b * 0.5, -h1, light(h, 0.3), 1.79)
                line(a, -h, 0, -h1, light(h, 0.46), 1.2 + 0.86 * wave, 0.94)
                line(a, -h1, 0, -h, lite, 1.23, 0.94)
                line(a, -h, 0, -h, "d9efff", 0.78, 0.72)
                if j % 2 == 0:
                    dot(b, -h1, 1.43 + wave, "ffe8b9", 0.91)
            line(0, -h, 0, -h1, light(h, 0.17 + wave * 0.61), 5.1, 1)
            if j % 3 == 0:
                glow(0, -h, 2.39 * w + 20, c, (0.18 + 0.51 * wave) * on, 0.63)
        for s in (-1, 1):
            edgepts = [(s * edge(i), -i) for i in range(0, 325, 4)]
            curve(edgepts, light(251, 0.22), 2.3, 0.89)
            curve(
                [(s * (edge(i) + 3.4), -i) for i in range(0, 325, 4)],
                "b0d5fc",
                1.16,
                0.69,
            )
        # The slimmer cylindrical shaft above the lower observation deck.
        rect(
            -10.5,
            -464,
            21,
            126,
            lin(-10, -376, 10, -376, "2d4779", light(403, 0.34), "345599"),
        )
        for i in range(14):
            y0 = -353 - 7.3 * i
            line(-10, y0, 10, y0 - 5, light(-y0, 0.48), 1.56)
        for s in (-1, 1):
            line(s * 11, -355, s * 9, -459, light(389, 0.46), 2.4)
        # Two flared decks. The light travels around the balcony, not across the sky.
        for h, w, d in [(327, 37, 31), (427, 24, 24)]:
            c = light(h)
            v = sweep(t, h)
            with move(0, -h):
                glow(0, -d * 0.63, w * 2.85, c, (0.53 + 0.31 * v) * on, 0.71)
                poly(
                    [
                        (-w * 0.52, 2),
                        (w * 0.52, 2),
                        (w, -d * 0.65),
                        (w, -d + 2),
                        (w * 0.8, -d - 4),
                        (-w * 0.8, -d - 4),
                        (-w, -d + 2),
                        (-w, -d * 0.65),
                    ],
                    lin(-w, 0, w, 0, "35547c", light(h, 0.58), "43518b"),
                )
                for n in range(-6, 7):
                    x = n * (w - 4) / 6
                    pulse = (0.5 + 0.5 * cos(n * 0.44 - (t - 23) * 2.74)) ** 4
                    rect(
                        x - w * 0.058, -d * 0.93, w * 0.113, d * 0.26, "1c345a", 0.84, 1
                    )
                    rect(
                        x - w * 0.044,
                        -d * 0.89,
                        w * 0.087,
                        d * 0.18,
                        "fff7b5" if n % 3 else "daf6ff",
                        0.39 + 0.61 * pulse,
                    )
                    if pulse > 0.15:
                        glow(x, -d * 0.78, 7, "fff59f", 0.83 * pulse)
                for scl, dy, colour, th in [
                    (1, -d, "fff9cd", 2.4),
                    (1, -d * 0.61, c, 3.9),
                    (0.9, -d * 0.44, "fff4bd", 2.1),
                    (0.73, -d * 0.21, c, 2.9),
                    (0.59, 1, "e4eeff", 1.55),
                ]:
                    r = w * scl
                    curve([(-r, dy), (0, dy + 2.5, r, dy)], colour, th)
                if v > 0.02:
                    glint((0.65 * w) * cos(3.4 * t), -d, 0.84, v * 0.89)
        # Segmented mast, narrow crown and a single beacon.
        for bottom, top, w in (
            (449, 475, 9.2),
            (475, 511, 6.6),
            (511, 532, 4.5),
            (532, 578, 3.1),
            (578, 598, 1.8),
        ):
            c = light(bottom, 0.3)
            rect(-w, -top, w * 2, top - bottom, lin(-w, 0, w, 0, "395292", "fff6de", c))
            line(0, -bottom, 0, -top, c, 2.15)
            for h in range(bottom + 1, top, 9):
                line(-w, -h, w, -h, "fcf6c9", 1.4, 0.84)
        power = 0.6 + 0.35 * sweep(t, 580)
        glow(0, -594, 43, light(576), 0.91 * on)
        glint(0, -598, 1.3, power)
        dot(0, -601, 2.41, "fffce3")
        for i in (-1, 1):
            for h in (280, 360, 451):
                x = i * (31 if h == 360 else 18)
                dot(x, -h, 1.63, "ff8461", 0.64 + 0.35 * cos(3.5 * t))


def bob_from_behind(t, rim):
    air = 2.7 * sin(2.4 * t)
    p = path(
        [
            (-76, -1),
            (-77, -50, -48, -86, 0, -84),
            (51, -84, 76, -45, 76, -2),
            (76, 37, 87 + air, 77, 58 + air, 90),
            (66 + air, 81, 66, 78, 66, 73),
            (51, 95, -37, 98, -61, 77),
            (-60, 82, -60, 84, -54, 89),
            (-83 + air, 79, -76, 29, -76, -1),
        ]
    )
    draw(p, rad(-26, -36, 132, "654052", "2f2137", "41263b"))
    with clip(p):
        for i in range(-4, 5):
            x = i * 16
            curve(
                [
                    (x, -28),
                    (
                        x * 1.22,
                        9,
                        x * 1.21 + air,
                        71,
                        x * 0.83 + air,
                        88 - abs(i) * 1.19,
                    ),
                ],
                "925b5e",
                1.78,
                0.24,
            )
        curve([(-69, -18), (-45, -74, 32, -83, 61, -32)], "b36e67", 4.2, 0.28)
        curve(
            [(-70, 50), (-69, 86, -12, 99, 27, 88)], "ffaf87", 1.48, 0.24 + 0.41 * rim
        )


@lru_cache(2)
def citylights(n):
    def skyline1():
        # The illuminated structure is behind the buildings and bridge.
        r = random.Random(283)
        skyline(614, 0.84 if not n else 1, 6, 0.74, True)
        rect(0, 604, 1600, 17, "121830")
        for x in range(0, 1600, 20):
            dot(x, 603, 2.8, "ffed9f")
            if x % 80 == 0:
                glow(x, 603, 24, "ff9639", 0.63)
        for x in range(-97, 1740, 411):
            curve([(x, 654), (x + 204, 464, x + 411, 654)], "302138", 17)
            curve([(x, 651), (x + 204, 476, x + 411, 651)], "ff604d", 8)
            curve([(x, 654), (x + 204, 477, x + 411, 654)], "ffdc9f", 2)
            for j in range(1, 18):
                a = j / 18
                h = 353 * a * (1 - a)
                line(x + 411 * a, 570, x + 411 * a, 650 - h, "aa4143", 4)
            rect(x - 21, 579, 42, 89, "31223f")
        rect(0, 553, 1600, 24, "9f3044")
        line(0, 555, 1600, 555, "ff9c71", 5)
        line(0, 569, 1600, 569, "ff5334", 4)
        for j in range(29):
            x = j * 58
            line(x, 552, x, 532, "1b214d", 4)
            glow(x, 531, 29, "ffd979", 0.74)
            dot(x, 532, 4, "fff8db")

    return plate(1600, 900, skyline1)


def chime(t):
    u = t - 20.75
    dusk = e(t, 21.51, 23.03)
    with camera(1.17, 1100, 427):
        # Screen-space match into the blue hour at the festival.
        shades = [
            mix(c, d, dusk)
            for c, d in zip(
                ("533d76", "bf6880", "ffa572", "ffdf8c"),
                ("0c183f", "243068", "774881", "fb9664"),
            )
        ]
        rect(0, 0, 1600, 900, vert(0, 654, *shades))
        if dusk > 0.001:
            with crop(0, 0, 1600, 597):
                blit(nightsky(), 0, 0, alpha=0.53 * dusk)
        # Set the distant tower back around its foot to clear the eaves.
        with camera(0.789, 1139, 604):
            skytree(t)
        blit(citylights(0), 0, 0)
        riverwater(t, 622, 1, 0.42 + 0.53 * dusk, 691)
        for j in range(50):
            k = j / 50
            y = 627 + j * 4.14
            x = 1139 + sin(1.91 * t + j * 1.44) * (9 + 18 * k)
            oval(
                x,
                y,
                5 + 15 * (0.5 + 0.5 * cos(j * 2.33 + t * 2)),
                1.37,
                mix(tower_colour(t - 0.45 * k), "fff6d3", 0.34),
                dusk * 0.7 * (1 - k),
            )
        for j in range(13):
            x = 116 * j + 58
            glow(x, 532, 22, "ffdc85", 0.29 * dusk)
    glow(522, 292, 490, "ffc261", 0.72 - 0.46 * dusk)
    with fog(1 - 0.65 * dusk):
        bokeh(t, 66)
    rect(0, 0, 1600, 41, "3e2132")
    for j in range(14):
        rect(j * 116, -12, 38, 86, "5f2f31")
    rect(0, 48, 1600, 27, vert(48, 75, "c4502d", "752d2b"))
    eaves(t)
    rect(0, 0, 1600, 900, "19204f", dusk * 0.12)
    # Swing around a fixed bronze hook. The string, glass and clapper
    # share the same suspension point, with a lag on the paper vane.
    rect(525, 48, 20, 17, "633326", 1, 5)
    ring(535, 65, 7, "64332b", 4)
    curve([(530, 62), (534, 55, 541, 62)], "ffca73", 2.1)
    with move(535, 71, rot=3.58 * cos(3 * u - 0.41)), move(0, 255, 1.96):
        bell(t, 9 * sin(4.56 * u), 9 * cos(2.55 * u), thread=255 / 1.96)
    glow(758, 279, 155, "ffeba0", 0.35)
    motes(t, 1)


def nightwater(t):
    r = random.Random(233)
    rect(0, 620, 1600, 300, vert(620, 900, "462b58", "142551", "06142e"))
    for i in range(560):
        x = r.uniform(-15, 1630)
        d = r.random()
        y = 620 + 289 * d + 2 * d * sin(3 * t + i)
        col = r.choice(("ea7697", "f7c678", "c15a6c", "996fbe", "eca35e", "493778"))
        if abs(x - 1139) < r.uniform(14, 66):
            col = tower_colour(t - 0.12 - d)
        oval(
            x + sin(t * 2 + i) * 23,
            y,
            r.uniform(2, 36) * (0.4 + d),
            0.6 + 1.6 * d,
            col,
            r.uniform(0.06, 0.65) * (1 - 0.5 * d),
        )
    for j in range(49):
        oval(
            1136 + 28 * cos(t * 1.91 + j),
            626 + j * 6,
            4 + 24 * (sin(t * 1.45 + j) * 0.5 + 0.5),
            2,
            mix(tower_colour(t - 0.017 * j), "fff2df", 0.46),
            0.29 + 0.25 * cos(j * 17 + t),
        )


@lru_cache(1)
def nightsky():
    def paint():
        n = 1
        r = random.Random(283)
        rect(
            0,
            0,
            1600,
            900,
            vert(
                0,
                654,
                *(
                    ["0b153a", "1a2c60", "584174", "f08874"]
                    if n
                    else ["533d76", "bf6880", "ffa572", "ffdf8c"]
                ),
            ),
        )
        for i in range(143):
            x = r.uniform(0, 1600)
            y = r.uniform(0, 420)
            dot(x, y, r.uniform(0.55, 1.9), "fff4cd", r.uniform(0.12, 0.72))

    return plate(1600, 900, paint)


def fireworks(t, close=False):
    z = 1.24 if close else 1.09 - 0.086 * e(t, 23.75, 29.5)
    # The portrait uses a different source in-point. Keep the riverside clock running.
    tm = t - (0.625 if close else 0)

    def paint():
        with crop(0, 0, 1600, 620):
            blit(nightsky(), 0, 0)
        sparks.display(tm)
        skytree(tm)
        blit(citylights(1), 0, 0)
        for j in range(28):
            x = 58 * j
            glow(x, 532, 22, "ffdd7e", 0.29 + 0.11 * cos(0.57 * j + 1.9 * tm))
            oval(x, 548, 9, 1.9, "fffdb1", 0.25)
        for j in range(11):
            s = 1 if j % 3 else -1
            x = (j * 337 + s * tm * (70 + 9 * (j % 4))) % 1750 - 83
            rect(x - 8, 547, 15, 5, "241632", 0.99, 2)
            rect(x - 5, 543, 10, 5, "16335b", 0.98, 2)
            dot(x + 8 * s, 549, 1.8, "fff2b8")
            dot(x - 7 * s, 549, 1.7, "ff4946")
        for st, x, y, r, c, j in sparks.shows:
            age = tm - st
            if 0 <= age < 2.5:
                glow(x, 501, 1.12 * r, c, 0.29 * sparks.bell(age, 0.38, 0.62), 0.44)
                glow(
                    x,
                    526,
                    1.78 * r,
                    "ffca8c",
                    0.17 * sparks.bell(age, 0.15, 0.34),
                    0.56,
                )

    photo = plate(1600, 900, paint)
    rim = sum(sparks.bell(tm - st, 0.24, 0.52) for st, *_ in sparks.shows)
    with camera(z, 753, 143 if close else 248):
        nightwater(tm)
        with crop(0, 0, 1600, 655):
            blit(photo, 0, 0)
        mirror_water(photo, tm, 655, 247, 0.83, 0.41, 1.41)
        for i, (st, x, y, r, c, j) in enumerate(sparks.shows):
            age = tm - st
            if not 0 < age < 2.45:
                continue
            lum = e(age, 0, 0.07) * (1 - e(age, 0.49, 2.41))
            glow(x, 728, 0.83 * r, c, 0.29 * lum, 1.04)
            for m in range(49):
                xx = x + (0.73 + 0.41 * cos(3 * m)) * r * 0.32 * sin(tm * 1.69 + m * 53)
                oval(
                    xx,
                    657 + 4.77 * m,
                    5 + 17 * (1 + cos(1.66 * tm + 3 * m)),
                    1.1,
                    c,
                    0.68 * lum * (1 - m * 0.010),
                )
        for j in range(56):
            h = 4.28 * j
            col = tower_colour(tm - 0.0066 * h)
            dx = (5 + 21 * j / 55) * sin(j * 4.8 + 1.98 * tm) + 8 * cos(0.75 * j + tm)
            a = 0.68 * (0.73 + 0.27 * cos(j * 0.48 + tm)) * (1 - j / 81)
            oval(1147 + dx, 656 + h, 13 + 8 * cos(j + 2.4 * tm), 1.6, col, a)
            if j % 4 == 0:
                glow(1141 + dx, 657 + h, 50, col, 0.22, 0.33)
        for j in range(20):
            y = 659 + 11.7 * j
            oval(
                1139 + 25 * sin(j * 99 + tm * 2),
                y,
                8 + 8 * sin(tm + j),
                0.85,
                "b6ebff",
                0.68,
            )
    if not close:
        for j in range(27):
            x = -28 + 71 * j
            y = 867 - 48 * cos(j * 1.71) + 3 * sin(t * 3 + j)
            c = ["282039", "14203d", "1e2345"][j % 3]
            rect(x - 62, y + 34, 118, 138, c, 1, 38)
            oval(x, y, 43, 49, c)
            curve(
                [(x - 34, y - 31), (x - 10, y - 57, x + 21, y - 43)], "ea8c65", 4, 0.59
            )
        # The two distinctive hair silhouettes and obi, from behind.
        for i in range(2):
            x = 767 + 165 * i
            y = 732 + 18 * i + 3 * sin(3 * t + i)
            with move(x, y, 1.03, rot=-6 + i * 10):
                rect(
                    -97,
                    62,
                    194,
                    207,
                    lin(
                        -97,
                        59,
                        82,
                        126,
                        "172843",
                        "b73941" if i else "1f6790",
                        "352943",
                    ),
                    1,
                    54,
                )
                for j in range(8):
                    bloom(
                        -63 + j * 17,
                        120 + 36 * sin(j * 2),
                        13,
                        "e9aa71" if i else "91b8c2",
                        "ffdd8d",
                    )
                curve([(-56, 70), (0, 134, 56, 70)], "fedda6", 11)
                rect(-28, 13, 56, 82, "e6a374", 1, 17)
                if i:
                    bob_from_behind(tm, rim)
                else:
                    dot(0, -63, 45, "261d34")
                    oval(0, 0, 77, 83, lin(-53, -44, 29, 34, "5f3348", "271d37"))
                curve(
                    [(-67, -37), (-33, -96, 47, -89, 68, -32)],
                    "ffbd7c",
                    4,
                    0.46 + 0.27 * rim,
                )
                glow(-19, -65, 109, "ef9a72", 0.19 * rim, 0.64)
                curve([(-52, -64), (-3, -101, 42, -68)], "ffeeb4", 2.3, 0.59 * rim)
                bloom(62 if i else -62, -41, 20, "ff7752" if i else "fff8d0", "ffc23f")
        name(t, 23.75, "隅田川花火大会", "夏", 4.6)
