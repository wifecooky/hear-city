"""The traveller's sketch and a two-leaf red papercut."""

from hills import *
from math import radians

cinnabar = "bc2026"


def paperbird(x, y, s, color, fold=False):
    with move(x, y, s, rot=-8):
        poly(
            [
                (-89, 37),
                (-18, -1),
                (-6, -26, 34, -48, 58, -24),
                (83, -19),
                (61, -15),
                (34, 14, 3, 24, -14, 17),
                (-102, 92),
                (-62, 27),
                (-153, 17),
                (-82, 5),
                (-27, 5),
            ],
            color,
        )
        poly(
            [
                (-36, 6),
                (-62, -22, -49, -81, -119, -105),
                (-49, -117, 13, -69, 19, -19),
                (4, 2),
            ],
            color,
        )
        poly([(-7, 4), (60, 24, 89, 48, 129, 9), (110, 76, 24, 73, -17, 14)], color)
        if fold:
            dot(42, -21, 4.1, "ffde97")
            curve([(-87, -92), (-59, -86, -37, -64, -23, -26)], "fadb98", 4)
            curve([(-59, -91), (-38, -77, -29, -62, -14, -48)], "fadb98", 4)
            curve([(6, 15), (33, 39, 64, 46, 95, 40)], "fadb98", 4)
            curve([(18, -1), (35, 0, 49, -13)], "fadb98", 4)


def towerpaper(x, y, s, c):
    with move(x, y, s):
        line(0, -245, 0, 0, c, 6)
        for k in range(7):
            with move(0, -k * 28, 1 - k * 0.057, 1):
                rect(-28, -31, 56, 33, c)
                poly(
                    [
                        (-51, -40),
                        (-21, -32, -13, -50),
                        (-2, -59),
                        (15, -48),
                        (23, -31, 51, -41),
                        (43, -19),
                        (-40, -19),
                    ],
                    c,
                )
                for j in (-1, 0, 1):
                    rect(j * 14 - 4, -19, 8, 14, "ffdeb0", 1, 3)


def twig(x, y, s, flip, c):
    with move(x, y, flip * s, s):
        curve([(0, 0), (-18, -54, -19, -102, 10, -143)], c, 7)
        for j in range(7):
            with move(
                -7 - sin(0.8 * j) * 4,
                -9 - 18 * j,
                1 if j % 2 else -1,
                1,
                rot=11 * j - 30,
            ):
                poly([(0, 0), (1, -22, 34, -20, 38, -37), (42, -12, 29, 1, 0, 0)], c)


def redleaf(x, y, r, c):
    with move(x, y, r, rot=-22):
        poly(
            [
                (0, -51),
                (11, -15),
                (21, -21),
                (17, -3),
                (54, -28),
                (42, -6),
                (53, 3),
                (23, 8),
                (48, 25),
                (11, 23),
                (0, 18),
                (-31, 30),
                (-28, 17),
                (-43, 8),
                (-19, 6),
                (-51, -24),
                (-12, -8),
                (-17, -22),
                (-7, -16),
            ],
            c,
        )
        line(0, 5, 0, 59, c, 6)


def sceneink(x, y, scale, col, full):
    with move(x, y, scale):
        if full:
            ring(0, 0, 263, col, 13)
            ring(0, 0, 244, col, 4)
            for j in range(76):
                with move(rot=j * 360 / 76):
                    poly([(-9, -260), (0, -246), (8, -260), (0, -271)], col)
        towerpaper(-116, 107, 0.983, col)
        if full:
            paperbird(57, -59, 1.19, col, True)
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                twig(183, 96, 0.95, 1, col)
                curve([(188, 48), (213, -34, 186, -147, 78, -228)], col, 8)
                curve([(151, -113), (70, -98, 75, -179, 12, -199)], col, 5)
                for px, py, k in [
                    (105, -172, 0.72),
                    (157, -112, 0.57),
                    (46, -195, 0.53),
                    (70, -193, 0.33),
                ]:
                    redleaf(px, py, k, col)
                for px, py in [
                    (38, -236),
                    (114, -213),
                    (193, -145),
                    (214, -70),
                    (218, 15),
                    (196, 111),
                    (118, 201),
                ]:
                    with move(px, py):
                        for i in range(5):
                            with move(rot=i * 72):
                                oval(0, -12, 7, 12, col)
                        dot(0, 0, 5, "ffdeb5")
        truss(-199, 94, 398, 36, col, 4.8)
        for i in [-2, -1, 0, 1, 2]:
            rect(i * 70 - 6, 125, 12, 31 + 10 * (2 - abs(i)), col)
        for i in range(3):
            w = 174 - i * 27
            y0 = 152 + i * 21
            curve(
                [
                    (-w, y0),
                    (-0.48 * w, y0 - 12, -0.32 * w, y0 + 12, 0, y0),
                    (0.29 * w, y0 - 10, 0.5 * w, y0 + 9, w, y0),
                ],
                col,
                6,
            )
        fort(118, 96, 0.32, col, col, True)
        for j in (-1, 0, 1):
            curve(
                [
                    (-90 + 68 * j, 85),
                    (-66 + 68 * j, 30 + 15 * j, -28 + 68 * j, 66),
                    (11 + 68 * j, 36, 30 + 68 * j, 77, 69 + 68 * j, 94),
                ],
                col,
                4,
            )
        if full:
            curve([(-90, 229), (-47, 185, 41, 187, 93, 228)], col, 8)
            for i in [-1, 0, 1]:
                redleaf(48 * i, 197 + 8 * i**2, 0.53, col)
            line(-204, 77, -129, 94, col, 8)
            line(-26, 86, -25, 6, col, 3)


def sketch():
    sceneink(0, 69, 0.713, "395461", False)
    text("乌衣巷", -18, -143, 71, "243346", True, brush=True)
    rect(128, -192, 37, 59, "bb3a24", 1, 4)
    for j, c in enumerate("金陵"):
        text(c, 146, -164 + 24 * j, 24, "ffe4b1", True, brush=True)


def journal_pose(t):
    # Ease the lift into a brief, still reading pose, then roll the wrists forward.
    lift = e(t, -0.26, 0.71)
    lower = 0.5 - 0.5 * cos(pi * clamp((t - 1.78) / 0.795))
    y = 1197 - 763 * lift + 12 * e(t, 0.68, 1.05) + 824 * lower + 2.3 * sin(4 * t)
    scale = 0.887 + 0.132 * lift + 0.071 * e(t, 0.49, 1.94) - 0.09 * lower
    x = 794 - 42 * (1 - lift) + 5 * sin(t * 2.9) + 42 * lower
    return (
        x,
        y,
        scale,
        scale * (0.71 + 0.29 * lift - 0.21 * lower),
        -4.2 + 3.35 * lift + 0.81 * sin(t * 2.27) + 4.1 * lower,
    )


def notes(t):
    # Share the city projection before and after 38.5s. Bring the sunset into
    # focus beyond the edges of the book as the foreground lowers out of frame.
    clock = (6 + t) * 7 / 6
    rack = e(t, -0.05, 0.71)
    dusk = e(t, 1.62, 2.23)
    if dusk < 1:
        with focus(3.7 * rack):
            panorama(clock)
        if rack:
            rect(0, 0, 1600, 900, vert(0, 875, "edaa63", "2c273b"), 0.12 * rack)
    if dusk > 0:
        with focus(4 * (1 - e(t, 1.92, 2.50)), dusk):
            passbridge(1.2 * (t - 2.5))
    if t > -0.26:
        x, y, k, sy, theta = journal_pose(t)
        with move(x, y, k, sy, rot=theta):
            page(t, 0, 0, 0, True, sketch)
    if dusk < 1:
        if dusk == 0:
            motes(clock)
        else:
            with fog(1 - dusk):
                motes(clock)


@lru_cache(1)
def medallion():
    def gen():
        sceneink(290, 290, 1, cinnabar, True)

    return plate(580, 580, gen)


def seal(x, y, s, turn=0, op=1):
    with move(x, y, s, rot=turn):
        for sg in [-1, 1]:
            # A folded flap has one illuminated face. Its unlit half stays behind the fold.
            k = op if sg == 1 else 1
            if abs(k) < 0.01:
                continue
            with move(0, 0, k, 1):
                if sg < 0 and op < 0:
                    boundary = [(-291, -288), (-291, 288)] + [
                        (min(0.45, op * sqrt(max(0.0, 272**2 - v**2)) + 0.35), v)
                        for v in range(288, -289, -3)
                    ]
                    with clip(path(boundary)):
                        blit(medallion(), -290, -290)
                    continue
                with crop(0 if sg == 1 else -290, -288, 291, 576):
                    blit(medallion(), -290, -290)
                    if k < 1 and sg > 0:
                        oval(
                            63,
                            0,
                            114,
                            257,
                            lin(0, 0, 179, 0, ("722029", 0.5), ("da9534", 0)),
                            (1 - abs(k)) * 0.42,
                        )


def marketpane():
    rect(-491, 0, 986, 653, "5d2b2e")
    rect(-409, -14, 821, 623, "e5a65f")
    for j in range(-6, 7):
        x = 63 * j - 26
        rect(x, 5, 56, 596, vert(20, 614, "ab3e23", "ffde7e", "d4763b"))
        for k in range(8):
            rect(x, 55 + k * 78, 56, 7, "904225")
    rect(-327, 102, 625, 472, "6a2922")
    rect(-314, 112, 598, 452, rad(-56, 332, 438, "fff7c4", "fff0b3", "da985c"))
    seal(-18, 362, 0.733, 1)
    rect(-192, 14, 367, 92, "f8bb60", 1, 4)
    rect(-185, 21, 354, 77, "3d2a32", 1, 3)
    text("南京剪纸", -12, 83, 65, "ffe1a2", True, brush=True)
    rect(-460, 577, 914, 81, "53242b")
    for j in range(-5, 6):
        rect(85 * j, 623, 4, 119, "ab6243")
    rect(-472, 590, 925, 19, "cc7a39")
    rect(-477, 586, 929, 5, "f5bd5b")


@lru_cache(1)
def fairbase():
    def gen():
        rect(0, 0, 2590, 900, vert(0, 811, "522638", "ab583e", "39243a"))
        with move(-77, 28, 0.975):
            blit(shopfront(), 0, 0)
        rect(0, 696, 2590, 204, vert(696, 904, "773e37", "b36547", "502635"))
        for i in range(5):
            y = 699 + 39 * i
            line(0, y, 2611, y, "492634", 3)
            for k in range(21):
                rect(k * 159 - 43 * (i % 2), y, 3, 41, "542939")
        with move(1915, 88):
            marketpane()
        for x in (80, 485, 1374, 1460, 2364):
            rect(
                x - 17,
                23,
                36,
                673,
                lin(x - 17, 0, x + 21, 0, "521c2b", "c05431", "351d30"),
            )
        lintel(0, 30, 2660)

    return plate(2590, 900, gen)


def fairwalk(t):
    h = clamp(t - 1.92, 0, 1.08)
    return (5 * 224 * 0.656 / 2.46) * (min(t, 1.92) + h - 0.5 * h * h / 1.08)


def bazaar(t):
    dx = 351 + 599 * e(t, -0.41, 3.51)
    z = 1 + 0.5 * e(t, 2.54, 4.15)
    with move(920, 411 + 65 * e(t, 2.54, 4.15), z):
        with move(-867, -407):
            blit(fairbase(), -dx, 0)
            if dx < 895:
                soupsteam(513 - dx, 579, 0.55, t)
            for x in [562, 1340, 1514, 2285]:
                lantern(x - dx, 184, 1.31, t, 1, 1)
            for j in range(5):
                extra(
                    j + 2, 644 + 192 * j - dx - t * 53, 731, 0.94, t, -1, True, speed=53
                )
            d = fairwalk(t)
            x = 773 + d - dx
            oval(x + 49 * e(t, 3, 3.55), 814, 98, 12, "290f24", 0.5)
            walker(
                1,
                x,
                811,
                0.656,
                d / (2 * STEP["bazaar"] * 0.656),
                t,
                False,
                -4 - 12 * e(t, 2.2, 3.29),
                settle=e(t, 3, 3.55),
                stride=STEP["bazaar"],
            )
            if t > 0.9:
                glow(1882 - dx, 418, 323, "ffb84f", 0.17 * e(t, 0.9, 2.6))
    motes(t, 1)


def windowlight(t):
    wood(0)
    rect(0, 0, 1600, 900, rad(814, 430, 970, "fff8c9", "ffdb96", "ad4227"))
    for x in [108, 1511]:
        rect(
            x - 34, 0, 68, 900, lin(x - 34, 0, x + 34, 0, "8e3120", "c38246", "a73b2b")
        )
        lantern(x, 167, 1.75, t, 1, 1)
        glow(x, 206, 220, "ffaa33", 0.37)


def unfold(t):
    windowlight(t)
    sc = 1.31 + 0.068 * e(t, 0.61, 2.8)
    turn = e(t, 0.01, 1.51)
    x = 715 + 85 * turn
    with move(x + 9, 469, sc):
        with fog(0.17):
            seal(0, 0, 1, 0, -cos(turn * pi))
    with move(0, -6 * (1 - turn)):
        seal(x, 454, sc, -4 + 4 * turn, -cos(turn * pi))
        glow(x + 42, 431, 68, "ffb053", sin(pi * turn) * 0.34, 4.4)
    glow(
        x + 44 + 351 * e(t, 1.4, 2.9),
        228,
        94,
        "ffe7a6",
        0.25 * sin(pi * e(t, 1.2, 2.9)),
    )
    tag("南京剪纸", t, 3)
    motes(t, 1, 20)


from homeflight import return_to_word, write_in


def carry(t):
    z = e(t, 0, 1.17)
    wood(t)
    glow(1484, 74, 431, "ffc446", 0.51)
    with move(808, 484, 0.961, rot=-2 + 0.32 * t):
        page(t, 0, write_in(t), 0, False, lambda: None)
    if t < 0.8:
        with fog(1 - e(t, 0, 0.78)):
            windowlight(t + 3)
            motes(t + 3, 1, 20)
    with move(808 - 294 * z, 469 + 43 * z, 1.378 - 0.555 * z, rot=-3 * z):
        with fog(0.17 - 0.06 * z):
            seal(0, 0, 1)
    seal(800 - 294 * z, 454 + 43 * z, 1.378 - 0.555 * z, -3 * z)
    with move(808, 484, 0.961, rot=-2 + 0.32 * t):
        return_to_word(t)
    if t > 2.93:
        with fog(e(t, 2.93, 3.5)):
            nightview(t - 3.5)


from shears import cutpose as cutpose, snip_scene


def snips(t):
    snip_scene(t, paperbird, wood)
