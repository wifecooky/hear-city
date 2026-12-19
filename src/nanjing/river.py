"""Qinhuai. Every reflected line is sampled from the bank and boat drawn above it."""

from light import *


def clouds(t, night=True):
    rng = random.Random(53)
    for j in range(13):
        xx = rng.uniform(-90, 1700) - t * (1 + j % 3) * 2
        yy = rng.uniform(36, 373)
        with move(xx, yy, rng.uniform(0.6, 1.6), 0.48):
            poly(
                [
                    (-165, 17),
                    (-113, 14, -107, -9, -55, -6),
                    (-32, -46, 9, -38, 21, -19),
                    (77, -28, 109, 9, 177, 13),
                    (45, 18, -96, 22, -165, 17),
                ],
                "ffc485" if night else "fff3cd",
                0.15 if night else 0.45,
            )


def stars(t, moonx=1150, moony=143):
    glow(moonx, moony, 167, "fdf6c9", 0.31)
    dot(moonx, moony, 46, vert(moony - 45, moony + 45, "ffffe5", "ffdb9a"))
    dot(moonx + 15, moony - 17, 12, "e0bf80", 0.19)
    dot(moonx - 13, moony + 19, 15, "e1a16c", 0.12)
    for i in range(64):
        x = (i * 387.395 + 85) % 1635
        y = 15 + (i * 43.17) % 252
        a = 0.54 + 0.3 * sin(t * 2 + i)
        dot(x, y, 1 + i % 3 * 0.52, "fffbc8", a)
        if i % 10 == 0:
            line(x - 4, y, x + 4, y, "ffebbe", 1.3, a)
            line(x, y - 7, x, y + 7, "ffebbe", 1.2, a)


def roof(x, y, w, h, night=1, shape=0):
    # y is the eave, the side ridges turn up sharply before the tips.
    with move(x, y, w / 400, h / 75):
        gold = "ffd16c" if night else "9e6850"
        shade = "271e37" if night else "342c37"
        slate = vert(-78, 8, "334966" if night else "636166", "102139", "292436")
        contour = [
            (-203, -38),
            (-174, -13, -149, -29, -107, -74),
            (107, -74),
            (149, -29, 174, -13, 203, -38),
            (192, -18, 166, -1, 134, 2),
            (26, 6, -124, 5, -139, 2),
            (-173, -3, -193, -17, -203, -38),
        ]
        rect(-147, -5, 294, 18, shade)
        poly(contour, slate)
        with clip(path(contour)):
            for i in range(-22, 23):
                curve(
                    [(5 * i, -73), (i * 6, -19, i * 9, 4)],
                    "83a5ac" if not night else "83a5b9",
                    2.3,
                    0.29,
                )
        edge = [(-203, -38), (-173, 11, -127, 4, -36, 4), (118, 4, 169, 15, 203, -38)]
        curve(edge, shade, 9.4)
        curve(edge, gold, 3.8 if night else 2, 0.93)
        for i in range(-10, 11):
            rect(i * 14 - 3, 8, 5, 8, "cf7d3c" if night else "573536", 1, 1)
        line(-116, -75, 116, -75, shade, 8)
        line(-115, -77, 115, -77, gold, 2, 0.92)
        for s in (-1, 1):
            with move(0, 0, s, 1):
                curve([(85, -76), (118, -75, 130, -77, 136, -92)], shade, 8)
                curve([(94, -78), (128, -75, 133, -89)], gold, 2.3, 0.9)
                curve([(202, -38), (193, -33, 191, -48, 199, -53)], shade, 7)
                if night:
                    glow(195, -34, 19, "ffb442", 0.74)
                    for xx in range(0, 196, 13):
                        dot(
                            xx,
                            3 - (max(0, xx - 140) / 58) ** 2 * 30,
                            2.2,
                            "fff4a1",
                            0.95,
                        )


def hall(x, y, s, levels=2, w=330, night=1, seed=0):
    with move(x, y, s):
        for j in range(levels):
            cy = -j * 100
            span = w * (1 - 0.105 * j)
            rect(
                -span * 0.42,
                cy - 110,
                span * 0.84,
                118,
                "472032" if night else "e5b78c",
            )
            n = int(span / 43)
            ww = span * 0.79 / n
            for k in range(n):
                xx = ww * (k - n / 2)
                b = 0.6 + 0.36 * cos(k * 2.7 + j * 4.32 + seed * 33.24)
                glass = (
                    vert(
                        cy - 91,
                        cy - 15,
                        mix("8e3534", "ff8f4a", b),
                        mix("d36628", "fff7ac", b),
                        mix("7f333a", "ff9c2a", b),
                    )
                    if (k * 7 + j + seed) % 9
                    else "674447"
                )
                rect(xx + 3, cy - 87, ww - 5, 70, glass)
                for ii in [1, 2, 3]:
                    line(
                        xx + ii * ww / 4,
                        cy - 87,
                        xx + ii * ww / 4,
                        cy - 16,
                        "622f32",
                        2.6,
                    )
                for ii in [23, 59, 68, 79]:
                    line(xx, cy - ii, xx + ww, cy - ii, "622f32", 2.4)
                rect(xx - 4, cy - 100, 8, 101, "7f2731")
            for m in range(-9, 10):
                rect(m * span / 23 - 2, cy - 24, 4.7, 24, "a54930")
            for yoff in [2, 20, 25]:
                line(-span * 0.44, cy - yoff, span * 0.44, cy - yoff, "ffcf6a", 3)
            roof(0, cy - 107, span * 1.18, 65, night)
            for side in [-1, 1]:
                rect(side * span * 0.405 - 6, cy - 102, 12, 104, "892032")
                line(
                    side * span * 0.405 + 2,
                    cy - 98,
                    side * span * 0.405 + 2,
                    cy - 5,
                    "ff9f46",
                    3,
                )
                lantern(side * span * 0.478, cy - 68, 0.35, j, night)
        if w < 280:
            yt = -levels * 100 - 80
            line(0, yt - 48, 0, yt + 22, "fdd585", 5)
            for i in range(3):
                dot(0, yt - i * 13, 9 - i * 2, "efd57f")
            glow(0, yt - 48, 33, "ffca61", 0.57)


def skyband(t=0):
    rect(-40, -40, 1720, 634, vert(-44, 560, "101536", "1e3972", "6b5695", "fea372"))
    stars(t, 1279, 129)
    clouds(t)
    rng = random.Random(331)
    for j in range(2):
        col = ["484f86", "363560"][j]
        for i in range(47):
            x = -40 + i * 37
            y = rng.uniform(220, 340) + j * 40
            rect(x, y, 44, 560 - y, col)
            if i % 3 == 1:
                rect(x + 8, y - 10, 25, 16, col)
            for k in range(2):
                rect(x + 8 + k * 11, y + 13, 5, 7, "ffc66a", 0.45)
    for i in range(55):
        x = i * 33
        y = 328 + 38 * cos(i * 0.8)
        dot(x, y, 57, "252c4c")
        dot(x + 23, y + 17, 54, "243146")


from gilding import decorated_wall


def shrine():
    rect(191, 288, 1218, 198, vert(287, 504, "6e1c37", "dd3822", "bb2426", "561f36"))
    rect(170, 473, 1250, 35, "481f32")
    for x in range(186, 1410, 26):
        rect(x, 491, 14, 9, "f6b14b")
    for x in (206, 1394):
        rect(x - 29, 263, 58, 217, "971e2c")
        rect(x - 28, 269, 7, 202, "ffb444")
        roof(x, 269, 144, 54)
    for j in range(2):
        rect(189, 264 + j * 17, 1223, 14, "141f36")
        line(177, 268 + j * 17, 1424, 268 + j * 17, "ffce5f", 4)
        for x in range(188, 1420, 9):
            line(x, 262 + j * 17, x + 2, 273 + j * 17, "f18c3f", 1.4)
    for x in range(236, 1390, 33):
        glow(x, 466, 74, "ff8c25", 0.29)
        dot(x, 470, 3, "fff7ad")
    decorated_wall()


@lru_cache(4)
def bank(pic):
    def gen():
        if pic == "bridge":
            rect(0, 0, 1600, 532, vert(0, 419, "707a9c", "f49a78", "ffda91", "ea8b58"))
            clouds(1, False)
            for j in range(4):
                x = 740 + j * 126
                oval(x, 422, 530, 126 + 21 * sin(j), "71546a", 0.56)
            glow(858, 174, 268, "ffed91", 0.9)
            dot(858, 174, 55, "fff6c1")
        else:
            skyband(0)
        for i in range(10):
            hall(8 + i * 182, 478, 0.59, 1 + i % 2, 300, 1, i)
        if pic == "wall":
            shrine()
            for i, j in [(0, 1), (1600, -1)]:
                hall(i, 453, 0.94, 2, 322)
                hall(i + j * 104, 507, 0.85, 3, 245)
        else:
            hall(1360, 500, 1.02, 3, 241)
            hall(1033, 484, 0.82, 2, 433)
            hall(233, 472, 0.97, 2, 398)
            hall(535, 474, 0.65, 2, 351)
            hall(1588, 487, 0.73, 2, 238)
        rect(0, 501, 1600, 30, "251d37")
        for y in [501, 513, 525]:
            line(0, y, 1600, y, "f6a33b", 3)
            for i in range(58):
                dot(i * 28, y, 3, "ffdb7c")
        for x in [64, 169, 1394, 1499] if pic == "wall" else [6, 380, 920, 1160]:
            glow(x, 448, 89, "ff8132", 0.35)
            lantern(x, 456, 0.55)

    return plate(1600, 532, gen)


def archbridge():
    stone = vert(320, 590, "f5c385", "976d57", "634351", "382c43")
    # The walking plane, capstones and projecting balusters share one parabola.
    arches = [(434, 553, 191, 152), (846, 550, 121, 78), (112, 550, 110, 89)]
    p = (
        [(-160, 564)]
        + [(x, pathy(x) - 2) for x in range(-160, 1271, 10)]
        + [(1270, 568)]
    )
    for mid, y, r, h in reversed(sorted(arches)):
        p.extend(
            [
                (mid + r, y),
                (
                    mid + r * 0.72,
                    y - h * 4 / 3,
                    mid - r * 0.72,
                    y - h * 4 / 3,
                    mid - r,
                    y,
                ),
            ]
        )
    poly(p, stone)
    with clip(path(p)):
        for j in range(9):
            line(-20, 346 + j * 24, 1290, 346 + j * 24, "633747", 1.6, 0.45)
            for i in range(20):
                xx = i * 68 - 31 * (j % 2)
                line(xx, 346 + j * 24, xx, 370 + j * 24, "6c4754", 1.9, 0.57)
        for mid, y, r, h in arches:
            for offset, w, col in [
                (10, 13, "845644"),
                (8, 9, "eead60"),
                (2, 5, "ffed98"),
            ]:
                curve(
                    [
                        (mid + r + offset, y),
                        (
                            mid + r * 0.72,
                            y - (h + offset) * 4 / 3,
                            mid - r * 0.72,
                            y - (h + offset) * 4 / 3,
                            mid - r - offset,
                            y,
                        ),
                    ],
                    col,
                    w,
                    0.94,
                )
            for j in range(7):
                a = pi * (j + 1) / 8
                x = mid + r * cos(a)
                yy = y - h * sin(a)
                line(x, yy, x + 16 * cos(a), yy - 16 * sin(a), "4a2f3a", 1.5, 0.84)
    line(0, 527, 1600, 527, "fec578", 3, 0.48)
    for off, width, c in [
        (-5, 12, "705045"),
        (-3, 7, "ffcc87"),
        (3, 6, "553446"),
        (10, 9, "a56953"),
    ]:
        curve([(x, pathy(x) + off) for x in range(-120, 1271, 10)], c, width)


def pathy(x):
    return 316 + 0.000268 * (x - 355) ** 2


def bridgewall(t):
    # Foreground rail set slightly downhill from where the feet touch down.
    for y, width, col in [
        (10, 10, "c88c57"),
        (6, 5, "ffdc98"),
        (-13, 4, "ebb981"),
        (-32, 7, "ffe8b6"),
    ]:
        curve([(x, pathy(x) + y) for x in range(-120, 1271, 10)], col, width)
    for j in range(-2, 24):
        x = j * 55
        y = pathy(x)
        rect(x - 5, y - 44, 10, 55, lin(x - 4, 0, x + 5, 0, "fff4cc", "db975c"), 1, 1.5)
        rect(x - 8, y + 1, 16, 8, "ffdc9b", 1, 2)
        dot(x, y - 44, 6.8, "ffebb6")
        if j % 4 == 0:
            glow(x, y, 64, "ffad3d", 0.28)
    curve([(x, pathy(x) + 13) for x in range(-120, 1271, 10)], "ffcf6f", 4.8)


def boat(cx, by, sc, t):
    with move(cx, by + 1.4 * sin(t * 2), sc):
        # bow points right. Shortening roof to leave an open forward deck.
        poly(
            [
                (-293, -47),
                (-273, 5),
                (-188, 6),
                (176, 6),
                (276, -6, 312, -76),
                (291, -48, 217, -46, 106, -46),
            ],
            "341c36",
        )
        curve([(-300, -47), (-68, -45), (260, -30, 306, -70)], "ffd473", 6)
        curve([(-279, -25), (194, -19), (251, -20, 281, -41)], "c34b29", 9)
        line(-264, -6, 216, -6, "e49f64", 3)
        for i in range(-10, 10):
            dot(i * 25, -36, 3.3, "ffd77d")
        rect(-217, -158, 371, 104, "833137")
        for i in range(9):
            x = -216 + 41 * i
            rect(
                x + 2, -144, 33, 81, vert(-138, -58, "f7994c", "fff1a4", "e68b43"), 1, 4
            )
            if i % 3:
                dot(x + 17, -98, 10, "54303b")
                rect(x + 4, -90, 26, 38, "54303b", 1, 10)
            for xx in [x + 8, x + 28]:
                line(xx, -142, xx, -62, "9d512f", 2)
            line(x, -119, x + 38, -119, "8a4028", 3)
            rect(x - 2, -161, 6, 104, "682036")
        roof(-31, -161, 514, 65, 1)
        for x in [-235, -162, -75, 11, 93, 173]:
            lantern(x, -136, 0.33, t)
        for i in range(-10, 11):
            rect(i * 24, -79, 5, 29, "d8883f")
        for i in range(3):
            line(-248, -46 - i * 17, 259, -46 - i * 17, "ffa948", 3.5)
        for x in [-254, 254]:
            line(x, -81, x, -48, "73273c", 8)
            dot(x, -88, 9, "fff28c")
            glow(x, -88, 55, "ff812a", 0.85)


def wake(cx, y, s, t):
    for i in range(28):
        u = (i * 0.17 + 0.43 * t) % 1
        x = cx - (296 + u * 370) * s
        for sd in (-1, 1):
            oval(
                x,
                y + sd * (6 + u * 22) * s,
                32 * u * s,
                2.4 * s,
                "ffcd92",
                0.4 * (1 - u),
            )
        v = (i * 0.072 + t * 0.85) % 1
        oval(
            cx + (223 - 117 * v) * s,
            y + (2 + v * 11) * s,
            (2 + 16 * v) * s,
            2 * s,
            "ffde93",
            0.65 * (1 - v),
        )


from surface import qinhuai, sidelight


def riverside(t, scene="wall", ship=None, people=None):
    late = scene == "wall"

    def lit_street():
        blit(bank(scene), 0, 0)
        sidelight(t, late)
        if not late:
            archbridge()
            if people:
                people()
            bridgewall(t)
        else:
            for j in range(55):
                dot(
                    (j * 345.74) % 1600,
                    14 + (j * 125.31) % 183,
                    0.71 + j % 3 * 0.54,
                    "fff6dc",
                    0.48 + 0.41 * cos(0.92 * t + 71 * j),
                )
            glow(1279, 129, 207, "fff8c9", 0.17 + 0.04 * sin(t))

    ref = plate(1600, 532, lit_street)
    blit(ref, 0, 0)
    cx, y, s = ship or (-1610, 662, 1)

    def floating():
        with move(334, 262):
            boat(0, 0, 1, t)
            for j in range(9):
                fx = -196 + 41 * j
                glow(fx, -103, 39, "ffba44", 0.20 + 0.08 * sin(0.93 * t + j), 1.29)
                dot(fx, -40, 2.1, "ffe9af")
            for j in (-1, 1):
                glow(j * 254, -88, 27, "ffcd62", 0.48 + 0.06 * sin(t * 1.62 + j), 0.89)

    pic = plate(668, 275, floating)
    qinhuai(ref, pic, t, cx, y + 1.4 * s * sin(t * 2), s, late)
    with move(cx, y, s):
        blit(pic, -334, -262)
    wake(cx, y, s, t)


def rail(y=697):
    rect(-10, y, 1620, 40, vert(y, y + 40, "fff4c2", "eab280", "965953"), 1, 7)
    for x in range(-10, 1740, 159):
        rect(
            x, y + 34, 62, 342, lin(x, y, x + 63, y, "85565a", "eabc91", "a77973"), 1, 4
        )
        rect(x - 10, y + 47, 82, 31, "fcd492", 1, 4)
    for x in (90, 1488):
        rect(
            x - 50,
            y - 86,
            100,
            360,
            lin(x - 56, y, x + 54, y, "81535a", "dfb287", "ffebbc"),
            1,
            8,
        )
        rect(x - 62, y - 95, 124, 34, "f8db9a", 1, 7)
        dot(x, y - 136, 44, rad(x + 10, y - 154, 72, "fff3c9", "ffcf88", "99615a"))
