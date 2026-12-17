"""燕子碗. A limited-palette story animatic, timed to the nine beats of film.json."""

from math import sin, cos, pi, radians
import ink
from ink import (
    move,
    poly,
    line,
    rect,
    dot,
    oval,
    text,
    lin,
    vert,
    clip,
    path,
    smooth,
    mix,
    glow,
)
import costume
from handrig import Handle, solve, hinge

paper = "fff4d6"
navy = "132f41"
blue = "174e83"
clay = "bd6440"
jade = "21716f"
red = "b84128"
skin = "fac18c"
gold = "ffc14f"


def E(t, a, b):
    return smooth((t - a) / (b - a))


def stroke(points, c, w, a=1):
    poly(points, c, a, w)


def swallow(x, y, s, c, flap=0):
    with move(x, y, s):
        poly(
            [
                (-48, 19),
                (-10, -7),
                (-37, -14),
                (-3, -11),
                (22, -6),
                (33, -10),
                (39, -6),
                (53, -4),
                (38, -2),
                (27, 7, 4, 9, -11, 3),
            ],
            c,
        )
        with move(-3, -3, rot=flap * 32):
            poly(
                [(-7, 3), (-11, -9, -22, -28, -51, -41), (-11, -37, 13, -22, 19, 4)], c
            )
        with move(3, 0, rot=-flap * 25):
            poly([(-6, 2), (-10, 19, -20, 28, -39, 34), (-12, 35, 14, 23, 16, 2)], c)
        dot(32, -6, 1.25, paper)


def vessel(x, y, s, inked=1, soup=0):
    with move(x, y, s):
        oval(0, 88, 103, 13, navy, 0.19)
        rect(-54, 68, 108, 17, "bbd2cc", 1, 4)
        rect(-51, 76, 102, 4, blue)
        body = [
            (-143, -35),
            (-125, 37, -80, 72, -37, 73),
            (37, 73),
            (85, 71, 132, 26, 143, -35),
        ]
        poly(body, lin(-147, -43, 130, 59, "b2d1cf", "f1f5df", "fffbdf", "c5d7cc"))
        with clip(path(body)):
            for h, width in ((-34, 4), (-26, 1.7), (41, 2.4), (47, 1.3)):
                stroke([(-151, h), (0, h + 60, 151, h)], blue, width)
            with move():
                ink.C.clipRect(ink.sk.Rect.MakeXYWH(-129, -40, 258 * inked, 115))
                if inked > 1:
                    for j in (-1, 0, 1):
                        with move(j * 58, 24 - 6 * abs(j), rot=j * 13):
                            for m in range(5):
                                with move(rot=m * 72):
                                    oval(0, -11, 5, 8, blue)
                            dot(0, 0, 4, clay)
                else:
                    swallow(0, 24, 0.88, blue)
                for side in (-1, 1):
                    with move(0, 0, side, 1):
                        stroke([(42, 35), (67, 39, 86, 22, 113, 20)], blue, 2.2)
                        for j in range(3):
                            with move(62 + 15 * j, 33 - 5 * j, rot=-38 + 10 * j):
                                oval(3, -6, 3.5, 10, blue)
                                dot(10, 5, 2.5, blue)
                                dot(8, 11, 1.5, blue)
        oval(0, -35, 143, 28, paper)
        oval(0, -35, 142, 27, blue, 1, 3.4)
        oval(0, -35, 136, 23, vert(-57, -13, "91bbbd", "f5f2d5"))
        if soup > 0:
            with move(0, 0):
                ring = ink.sk.Path()
                ring.addOval(ink.sk.Rect.MakeXYWH(-133, -55, 266, 41))
                with clip(ring):
                    oval(0, -31, 131 * soup**0.5, 21 * soup**0.5, "de7926")
                    for j in range(10):
                        stroke(
                            [(-91 + j * 12, -24), (4 + j * 10, -55, 54, -41 + j * 2)],
                            "ffe6a8",
                            3,
                            soup,
                        )
                    for j in range(30):
                        dot(
                            93 * sin(j * 4),
                            -35 + 10 * sin(j * 7),
                            2.3 + j % 3,
                            "37744b" if j % 3 else "bf3a24",
                            soup,
                        )
        oval(0, -36, 135, 23, paper, 0.94, 2.3)


def lantern(x, y, s, t):
    with move(x, y, s, rot=3 * sin(t * 1.6 + x)):
        line(0, 0, 0, 33, navy, 3)
        oval(0, 69, 32, 45, red)
        oval(-4, 64, 23, 39, "ee6930")
        oval(-7, 65, 12, 38, "ffa43c")
        for a in (26, 105):
            rect(-14, a, 28, 8, navy)
        line(0, 110, 0, 137, red, 6)
        dot(0, 119, 5, gold)


def town(t, dusk=0, shift=0):
    rect(
        -1200,
        -500,
        4200,
        2100,
        vert(
            -90,
            736,
            mix("639ca3", "19354c", dusk),
            mix("fde3a1", "e39565", dusk),
            paper,
        ),
    )
    dot(465, 195 + 140 * dusk, 115, "ffe4a3", 0.38)
    dot(465, 195 + 140 * dusk, 84, "fff1be")
    for j in range(3):
        h = 325 + 75 * j
        pts = [
            (
                x,
                h
                + 45 * sin(0.007 * x + 2 * j + t * 0.027)
                + 21 * cos(0.016 * x + j)
                + 14 * sin(0.033 * x + j),
            )
            for x in range(-1000, 2860, 30)
        ]
        poly(
            pts + [(2860, 1300), (-1000, 1300)],
            mix(("acbda2", "76a59a", "417b7a")[j], navy, dusk * 0.53),
        )
    for i in range(-2, 10):
        with move(225 * i - 58 - shift * 0.54, 457 + 43 * cos(i * 7), 0.95):
            if i in (1, 4, 6):
                poly(
                    [(35, 0), (53, -298), (89, -298), (106, 20)],
                    lin(40, 0, 88, 0, "dd8852", "a45739", "734133"),
                )
                for j in range(8):
                    line(51, -295 + 31 * j, 90, -295 + 31 * j, "633932", 4, 0.7)
                for j in range(5):
                    oval(
                        62 + j * 24 + 12 * sin(t + j),
                        -301 - j * 18,
                        16 + j * 8,
                        16 + j * 5,
                        paper,
                        0.19,
                    )
            wall = mix(paper, "bd8c66", 0.15 * (i % 3) + dusk * 0.37)
            rect(-4, -52, 241, 270, wall)
            poly(
                [
                    (-33, -71),
                    (65, -90, 92, -118, 116, -152),
                    (160, -91, 221, -77, 274, -89),
                    (229, -51),
                    (-4, -47),
                ],
                "224555",
            )
            stroke([(-33, -71), (62, -48, 203, -53, 274, -89)], navy, 9)
            for j in range(6):
                rect(7 + j * 37, -12, 29, 82, navy)
                rect(11 + j * 37, -5, 21, 67, mix("84a29a", "ffb244", dusk))
                line(21 + j * 37, -5, 21 + j * 37, 65, navy, 3)
            rect(2, 90, 240, 10, clay)
            if i % 2 == 0:
                poly([(-18, 73), (121, 95, 262, 69), (236, 100), (-1, 104)], navy)
                lantern(37, 91, 0.54, t)
    rect(-950, 632, 3900, 708, vert(632, 926, "dbab70", "9f6b4c"))
    for i in range(16):
        line(-600 + i * 166, 950, 100 + i * 80, 621, "91533e", 3, 0.45)


def head(x, y, s, t, worker=False, look=0):
    # A bun, a cord and a single earring distinguish the two people across cuts.
    with move(x, y, s, abs(s), rot=look * (1 if s > 0 else -1)):
        hair = "142b38"
        if worker:
            poly([(-59, -45), (-100, 45), (-76, 106), (-50, 31)], jade)
        else:
            dot(-51, -68, 38, hair)
            dot(-62, -76, 21, "254050")
            line(-96, -77, -23, -62, gold, 4)
            for j in range(5):
                dot(-81 + 9 * cos(j * 1.257), -72 + 9 * sin(j * 1.257), 6, "e4572d")
            dot(-81, -72, 6, gold)
        poly(
            [
                (-46, -34),
                (-6, -89, 64, -64, 63, -22),
                (62, -2, 66, 4, 79, 11),
                (80, 17, 70, 17, 68, 18),
                (62, 38, 66, 58, 43, 58),
                (22, 57),
                (15, 97),
                (-33, 83),
                (-39, 48),
                (-67, 24, -46, -34),
            ],
            lin(-41, 42, 59, -38, "ce7a53", "ffcd94", "ffe0a9"),
        )
        poly([(-29, 41), (0, 73, 21, 74), (22, 57), (-17, 39)], "bc6246", 0.56)
        poly(
            [
                (-37, 56),
                (-94, 9, -84, -82, -26, -92),
                (21, -109, 68, -76, 66, -31),
                (52, -34, 28, -47, 21, -58),
                (15, -24, -2, -14, -13, -1),
                (-8, 13, -28, 43, -37, 56),
            ],
            hair,
        )
        stroke([(-61, -9), (-87, -73, -9, -111, 40, -69)], "40616c", 4, 0.45)
        if worker:
            poly(
                [
                    (-71, 16),
                    (-105, -25, -71, -108, -12, -106),
                    (27, -109, 52, -87, 66, -59),
                    (5, -78, -31, -63, -71, 16),
                ],
                jade,
            )
            stroke([(-68, 12), (-33, -51, 9, -73, 64, -56)], paper, 5)
            for j in range(8):
                dot(-66 + j * 14, -45 - 38 * sin(j * 0.35), 3.1, "97d3bc")
        oval(-16, 11, 13, 16, skin)
        stroke([(-22, 12), (-15, -2, -10, 7)], "bf634a", 2)
        if not worker:
            line(-16, 23, -16, 37, gold, 2)
            dot(-16, 39, 5, red)
            dot(-16, 23, 3, paper)
        oval(29, 24, 16, 7, "f7875b", 0.38, blur=3)
        stroke([(23, -16), (38, -23, 52, -18)], hair, 3.5)
        eye = 1 - 0.97 * E(t % 3.92, 1.33, 1.418) * (1 - E(t % 3.92, 1.418, 1.56))
        with move(39, 1, 1, eye):
            oval(0, 0, 10, 6, "ffefd5")
            oval(4, 1, 5.4, 6, hair)
            dot(6, -1, 1.5, paper)
        stroke([(26, -3), (34, 0, 42, -7, 52, 0)], hair, 3.2)
        stroke([(49, 29), (56, 34, 65, 29)], "ab452b", 2.6)


def person(x, y, s, t, worker=False, look=10):
    c = jade if worker else red
    with move(x, y, s, abs(s)):
        poly(
            [
                (-97, 356),
                (-92, 162, -103, 112, -32, 55),
                (24, 62),
                (88, 98, 101, 212, 98, 357),
            ],
            lin(
                -72,
                0,
                95,
                0,
                "143747" if worker else "7d2b29",
                c,
                "66a283" if worker else "ea7842",
            ),
        )
        head(0, 0, 1, t, worker, look + 1.5 * sin(t * 2))
        poly([(-42, 53), (12, 87, 49, 100), (67, 138), (-60, 73)], paper)
        stroke([(-54, 83), (11, 115, 32, 130, 76, 167)], "f0ba69", 5)
        for j in range(4):
            dot(32, 159 + 32 * j, 4, gold)
            line(31, 159 + 32 * j, 48, 159 + 32 * j, navy, 2)


def banner(top, t, start, end):
    a = E(t, start, start + 0.43) * (1 - E(t, end - 0.6, end))
    if a <= 0:
        return
    with move(70, 64 + 10 * (1 - a)):
        rect(0, 0, 42 + len(top) * 37, 66, navy, 0.86 * a, 5)
        rect(0, 0, 7, 66, "e8a13c", a)
        text(top, 25, 46, 36, paper, False, a)


def hand(x, y, s, rot, c, reach=135):
    with move(x, y, s, abs(s), rot=rot):
        poly(
            [
                (-reach, -29),
                (-58, -19),
                (-48, -15, -19, -22, -6, -14),
                (7, -12, 10, -6, 1, -4),
                (8, 2, 5, 7, 0, 9),
                (-4, 19, -14, 20, -25, 17),
                (-42, 11),
                (-reach, 24),
            ],
            vert(-22, 22, "ffe0ae", "f7bb83", "ce7652"),
        )
        for i in range(3):
            stroke(
                [
                    (-32, -9 + i * 8),
                    (-22, -13 + i * 8, -8, -11 + i * 8, 1 - i * 2, -7 + i * 8),
                ],
                "be674a",
                1.2,
                0.8,
            )
        poly(
            [
                (-reach - 20, -45),
                (-72, -44, -79, -34, -52, -37),
                (-57, 34),
                (-136, 47, -reach - 41, 40, -reach - 30, -12),
            ],
            lin(-96, -35, -124, 36, c, mix(c, navy, 0.5)),
        )
        line(-62, -33, -66, 32, "ecc787", 8)
        line(-73, -30, -77, 34, paper, 2)


def bench(y):
    rect(-500, y, 2900, 1100, vert(y, y + 286, "e09b56", "a05a3c", "6a3532"))
    for j in range(7):
        line(-320, y + 42 * j, 2110, y + 42 * j, "6a3130", 3, 0.46)
    for j in range(22):
        x = j * 91
        line(x, y + 8 + (j * 78) % 237, x + 151, y + 8 + (j * 78) % 237, paper, 2, 0.23)


def cafe(t):
    end = E(t, 56.8, 60.8)
    spoon_hit = (
        E(t, 0.02, 0.48) * (1 - E(t, 0.61, 1.2))
        if t < 4
        else E(t, 53.4, 54.33) * (1 - E(t, 54.5, 55.74))
    )
    zoom = (1 + 0.98 * E(t, 1.04, 4)) if t < 4 else 1.73 - 0.73 * E(t, 51.6, 57)
    with (
        move(800, 450, zoom),
        move(
            -815,
            -452 - 169 * E(t, 1.04, 4) if t < 4 else -452 - 71 * (1 - E(t, 51.6, 57)),
        ),
    ):
        town(t, shift=12 * sin(0.42 * t))
        for x in (30, 1490):
            rect(x, -143, 70, 900, navy)
            rect(x + 4, -53, 8, 900, clay)
        rect(-100, -95, 1880, 184, navy)
        for j in range(23):
            rect(j * 76, -33, 67, 103, "6b422e")
            line(j * 76, 89, j * 76 + 28, 132, navy, 9)
        lantern(184, 72, 1.44, t)
        lantern(1421, 62, 1.18, t)
        if t > 57:
            for i in (0, 1):
                q = E(t, 57.32 + 0.58 * i, 61.29 + i * 0.2)
                if q > 0:
                    swallow(
                        -120 + 1970 * q,
                        355 - 99 * sin(q * pi * 1.44) + i * 68,
                        0.68 - 0.22 * q,
                        navy,
                        sin(14 * t + i),
                    )
        person(1206, 306, -1.64, t, look=10 + 4 * sin(t * 2) - 12 * end)
        bench(663)
        for j in range(2):
            vessel(282 + 223 * j, 748 - 65 * j, 0.58 - 0.12 * j, 2)
        rect(357, 527, 79, 146, blue, 1, 14)
        for j in range(8):
            line(378 + 5 * j, 541, 328 + j * 18, 368 + 9 * sin(j * 6), navy, 6)
        vessel(815, 658, 1.57, 1, 1 if t < 4 else E(t, 49.28, 51.8))
        if 49 <= t < 52.85:
            lift = E(t, 51.65, 52.84)
            x = 639 + 57 * E(t, 49, 50) - lift * 509
            y = 381 + 36 * E(t, 49, 50) - lift * 280
            pour = E(t, 49.1, 49.64) * (1 - E(t, 51.28, 51.8))
            if pour > 0:
                stroke(
                    [(x + 61, y + 13), (x + 139, y + 21, 812, 550, 820, 603)],
                    "f4a93e",
                    29 * pour,
                )
                stroke(
                    [(x + 62, y + 13), (x + 135, y + 21, 811, 550, 820, 603)],
                    "ffe394",
                    8 * pour,
                )
            with move(x, y, rot=10 + 19 * pour):
                line(-13, -10, -450, -48, navy, 23)
                line(-13, -14, -450, -52, "cc8246", 9)
                poly(
                    [(-91, -17), (-54, 79, 42, 75, 85, -19)],
                    vert(-28, 73, "e6934d", "793829"),
                )
                oval(-2, -19, 90, 17, navy)
                oval(0, -18, 84, 13, "f4ac4f")
                hand(-287, -35, 1.15, 1, "477470", 275)
        show = 1 if t < 4 else E(t, 52.1, 53.2)
        if show:
            dx = (1 - show) * 421
            xx = 964 + dx - 55 * spoon_hit
            yy = 517 + 71 * spoon_hit - 24 * end
            line(1234, 436, 1248, 598, red, 101)
            with move(xx, yy, rot=12 - 6 * spoon_hit):
                line(0, 0, 217, 0, blue, 24)
                line(0, -3, 217, -3, paper, 16)
                oval(0, 1, 57, 17, blue)
                oval(-2, -3, 54, 15, paper)
                oval(0, -5, 43, 8, "b2cebe")
                hand(135, 0, -1.26, 0, red, 127)
        for j in range(5):
            h = 1 if t < 4 else E(t, 50, 52)
            q = (t * 0.42 + j * 0.39) % 1
            x = 683 + 57 * j
            stroke(
                [
                    (x, 592 - q * 139),
                    (
                        x - 32,
                        510 - 155 * q,
                        x + 62,
                        477 - 161 * q,
                        x + 16,
                        413 - 184 * q,
                    ),
                ],
                paper,
                7 + q * 12,
                h * 0.56 * sin(pi * q),
            )
    if t < 4:
        banner("景德镇  ·  街边早餐", t, -0.3, 3.9)
    if t >= 57:
        a = E(t, 58.85, 60.16)
        rect(0, 0, 1600, 900, lin(530, 0, 1160, 0, (navy, 0.8), (navy, 0)), a)
        text("听见景德镇", 145, 387, 135, paper, False, a, True)
        line(160, 441, 742, 441, gold, 2, a)
        text("拉一回坯，逛一趟瓷市，吃一碗热粉。", 162, 514, 34, paper, False, a)
        rect(0, 0, 1600, 900, navy, E(t, 63.26, 65))


def shop(t):
    town(t)
    rect(-250, -50, 2200, 1160, navy, 0.15)
    for x in (0, 375, 882, 1456):
        rect(x, -120, 48, 1100, "432e26")
        rect(x + 8, 0, 7, 900, clay)
    for y in (50, 456):
        rect(-30, y, 1700, 26, navy)
    rect(907, 0, 700, 690, "382d29", 0.96)
    for j in range(3):
        y = 168 + j * 199
        rect(889, y - 14, 751, 21, "b57042")
        for i in range(4):
            vessel(986 + 166 * i, y - 58, 0.51, 2 * ((i + j) % 2))
    for x in (880, 1540):
        rect(x, 0, 39, 800, navy)
    for i in range(4):
        rect(435 + 110 * i, -64, 15, 660, navy, 0.64)
    lantern(219, -60, 1.55, t)
    bench(611)


def wheel(t):
    growth = E(t, 4.3, 10.99)
    widen = E(t, 11.1, 17.58)
    k = 1 + 1.06 * E(t, 8, 13.7)
    with move(800, 450, k), move(-800, -450 - 92 * E(t, 7.8, 12.9)):
        shop(t)
        person(525, 250, 1.68, t, True, 15 + 2 * sin(1.48 * t))
        oval(801, 713, 326, 72, navy, 0.42)
        rect(704, 675, 193, 178, navy)
        for yy, c in [(687, "51342f"), (668, "854835"), (649, "d39055")]:
            oval(800, yy, 333, 78, c)
        for i in range(23):
            ang = t * 3.7 + i * 2 * pi / 23
            if sin(ang) > 0:
                line(
                    800 + 327 * cos(ang),
                    650 + 77 * sin(ang),
                    800 + 327 * cos(ang),
                    666 + 77 * sin(ang),
                    paper,
                    2,
                    0.58,
                )
        for r in (311, 271, 194):
            oval(800, 649, r, r * 0.22, "824433", 0.65, 3)
        h = 583 - 117 * growth - 20 * widen
        w = 104 - 18 * growth + 109 * widen
        base = 91 - 16 * widen
        lift = 6 * sin(2 * t)
        left = 800 - w + 18
        right = 800 + w - 2
        # Rear hand reaches inside the opening, front hand supports the outside.
        line(568, 432, left - 68, h - 65, "185351", 82)
        hand(left + 15, h - 23, 1.13, 26, jade, 184)
        poly(
            [
                (800 - base, 650),
                (800 - base - 36, 630, 800 - w + 11, h + 69, 800 - w, h),
                (800 + w, h),
                (800 + w - 11, h + 69, 800 + base + 30, 640, 800 + base, 650),
                (800 + 40, 663, 800 - 32, 663, 800 - base, 650),
            ],
            lin(800 - w, h, 800 + w, h, "904c36", "f1af72", "ba6240", "7a3b32"),
        )
        for j in range(8):
            u = (j + 1) / 9
            q = (1 - u) * w + u * base
            yy = h + u * (646 - h)
            stroke(
                [
                    (800 - q, yy),
                    (771, yy + 23 + 4 * sin(t * 7 + j), 875, yy + 14, 800 + q, yy),
                ],
                "7a382e",
                2,
                0.35,
            )
        oval(800, h, w, w * 0.22, "ffc081")
        oval(800, h, w - 9, (w - 9) * 0.205, vert(h - 20, h + 22, "6d362f", "be6944"))
        stroke(
            [
                (left - 11, h - 37),
                (left + 23, h - 51, left + 47, h - 22, left + 40, h + 1),
            ],
            skin,
            20,
        )
        line(left + 39, h - 8, left + 39, h + 2, "ffe3b5", 11)
        y = h + 24 + lift
        line(584, 414, 573, 576, jade, 89)
        line(573, 576, right - 121, y + 17, jade, 79)
        hand(right - 12, y, 1.22, -7, jade, 165)
    banner("几天前  ·  制瓷作坊", t, 4.04, 8.65)


def painting(t):
    with move(800, 450, 1 + 0.14 * E(t, 18, 24)), move(-800, -450):
        shop(t)
        bench(271)
        vessel(162, 259, 0.9, 0)
        vessel(75, 421, 0.82, 0)
        for j in range(6):
            line(1293 + j * 15, 324, 1246 + j * 28, 22, navy, 9)
        rect(1260, 267, 176, 148, blue, 1, 10)
        oval(1346, 265, 89, 19, paper)
        oval(1346, 265, 79, 13, navy)
        u = E(t, 18.53, 23.89)
        x = 800 + 3.25 * (-129 + 258 * u)
        y = 520 + 3.25 * (27 - 9 * cos(2 * pi * u) - 25 * sin(5 * pi * u) * sin(pi * u))
        y -= 151 * (1 - E(t, 18, 18.6) + E(t, 23.62, 24.96))
        vessel(800, 520, 3.25, u)
        # Hold a bamboo brush by the upper third. The tip and grip share one axis.
        a = 21 + 6 * sin(u * 6)
        with move(x, y, 4.4):
            angle = radians(a)
            pos = (64 * sin(angle), -64 * cos(angle))
            stick = Handle.upright(pos, a, 2.03, 64, 45)
            arm = solve((87, 93), stick, kind="pinch", side=-1, bend=1)
            line(87, 93, 123, 205, "266060", 45)

            def brush():
                with move(rot=a):
                    line(0, -128, 0, -16, "653021", 4.06)
                    line(-0.3, -127, -0.3, -16, gold, 1.75)
                    line(0, -27, 0, -15, navy, 5)
                    poly([(-2.5, -15), (-6, -9, 0, 0), (4, -7, 3, -15)], blue)

            costume.dressed(arm, brush, costume.JADE)
    banner("一笔青花", t, 18.19, 21.4)


def arch(x, y, r, c):
    oval(x, y, r, r, c)
    rect(x - r, y, 2 * r, 1500, c)


def kiln(t):
    night = E(t, 26, 32)
    town(t, night)
    zoom = 2.12 - 1.23 * E(t, 25, 31.99)
    with move(800, 450, zoom), move(-800, -547):
        rect(493, 379, 614, 544, "693831")
        oval(800, 416, 306, 268, "874531")
        for j in range(24):
            y = 176 + 34 * j
            half = 307 if y > 412 else 291 * (max(0, 1 - ((y - 407) / 252) ** 2) ** 0.5)
            for i in range(-5, 6):
                x = 800 + 79 * i + j % 2 * 38
                if abs(x - 800) > half - 34:
                    continue
                rect(
                    x - 38,
                    y,
                    76,
                    32,
                    ("994532", "a85436", "a45e3b", "813a2a")[(i * 5 + j) % 4],
                    1,
                    2,
                )
        arch(800, 481, 232, "432b2b")
        arch(800, 481, 211, "ed722b")
        arch(800, 481, 202, "6e2921")
        for j in range(18):
            with move(800, 481, rot=180 + 10 * j):
                poly(
                    [(224, 1), (280, 1), (274, 46), (221, 36)],
                    "a85d3d" if j % 2 else "7e3829",
                )
        glow(800, 545, 340, "ff6d1c", 0.8)
        rect(602, 492, 396, 308, vert(493, 775, ("ef6924", 0.1), "f8a123", "8e352e"))
        for j in (0, 1):
            y = 505 + j * 132
            rect(599, y + 61, 401, 17, "742922")
            for i in range(3):
                vessel(672 + i * 128, y + 19, 0.44, 1 if (j, i) == (0, 1) else 2)
        for j in range(25):
            a = (0.713 * j + t * 0.96) % 1
            x = 620 + (j * 131) % 361
            h = 687 - 410 * a
            oval(x + 22 * sin(t * 4 + j), h, 2.7, 7, gold, sin(pi * a))
            height = 54 + 22 * cos(j * 17 + t * 6)
            v = sin(5 * t + j)
            poly(
                [
                    (x - 21, 744),
                    (x - 43, 703, x + 23 * v, 680, x + 9 * v, 695 - height),
                    (x + 35, 671, x - 4, 690, x + 24, 722),
                    (x + 15, 748),
                ],
                vert(600, 753, ("fb6a1d", 0.21), "ffae2a", "ffe370"),
                0.88,
            )
        glow(800, 705, 483, "ff6e21", 0.65 + 0.08 * sin(7 * t))
        for side in (-1, 1):
            with move(800, 733, side, 1):
                for j in range(7):
                    x = 214 + j * 49
                    y = 32 + 36 * cos(3 * j)
                    for m in range(j % 4 + 1):
                        with move(x, y - m * 23, 1, rot=j):
                            rect(-67, -7, 149, 28, "5e3528", 1, 9)
                            oval(73, 7, 17, 14, "a96334")
                            oval(73, 7, 10, 8, "703f26", 1, 2)
        rect(550, 747, 492, 91, vert(747, 836, "9f4930", "693836"))
    rect(0, 0, 1600, 900, navy, 0.24 * night)
    glow(800, 546, 573, "ff9225", 0.53 * night)
    banner("入窑  ·  天色渐晚", t, 25.41, 30.86)


def stalls(t, drift=0):
    for i in range(-1, 6):
        with move(i * 483 - 130 - drift, 389, 0.95):
            for x in (-10, 450):
                rect(x, 0, 15, 396, "512e2b")
            rect(-6, 3, 456, 287, navy, 0.95)
            for j in range(2):
                rect(0, 129 + 144 * j, 451, 13, "b87242")
                for k in range(5):
                    vessel(45 + 90 * k, 102 + 142 * j, 0.29, 2 * ((k + j) % 2))
            c = red if i % 2 else jade
            for j in range(8):
                u = 58 * j - 14
                tint = c if j % 2 else mix(c, paper, 0.24)
                poly([(u + 22, -86), (u + 71, -86), (u + 58, 32), (u, 32)], tint)
                oval(u + 29, 32, 29, 14, tint)
            rect(-7, 282, 476, 78, "704133")
            lantern(428, 33, 0.76, t)


def lane(t):
    q = E(t, 32.75, 41)
    town(t, shift=q * 124)
    stalls(t, 184 * q)
    x = -469 + 1987 * (t - 33) / 8
    phase = (t - 33) / 1.18
    y = 598
    with move(x, y, 1.04):
        bob = 3.4 * cos(phase * 4 * pi)
        oval(-183, 224, 161, 13, navy, 0.23)
        for j in range(2):
            f = (phase + 0.5 * j) % 1
            u = max(0, 2 * f - 1)
            step = 1987 * 1.18 / 8 / 1.04
            a = (-223, 1 + bob)
            b = (-223 + step * (0.25 - f + smooth(u)), 201 - 34 * sin(pi * u))
            knee = hinge(a, b, (113, 111), -1)
            tint = "183244" if not j else "255465"
            line(*a, *knee, tint, 49)
            line(*knee, *b, tint, 34)
            with move(*b, rot=14 * sin(2 * pi * u)):
                rect(-17, 0, 32, 11, skin)
                poly([(-17, 5), (18, 5), (44, 2, 48, 18), (41, 22), (-21, 21)], navy)
                line(-18, 20, 42, 20, paper, 2)
        person(-234, -287 + bob, 1.02, t, True, 7)
        stroke([(-324, 59 + bob), (-240, 67 + bob, -146, 59 + bob)], "a9d3b1", 4)
        line(-178, -179, -160, -62, jade, 60)
        line(-161, -63, -59, -68, jade, 51)
        rect(-125, -68, 612, 21, "643728", 1, 6)
        hand(-48, -68, 0.84, 3, jade, 126)
        for i in range(3):
            for j in range(3):
                vessel(74 + i * 146, -82 - j * 37, 0.5, 1 if (i, j) == (1, 2) else 2)
        rect(-20, -102, 492, 117, "8a4d2e")
        for i in range(6):
            rect(-16 + i * 81, -96, 76, 102, "c98349")
            dot(21 + i * 81, -77, 5, "724025")
        for v in (-88, -18):
            line(-30, v, 474, v, "77412b", 12)
        for u in (57, 392):
            with move(u, 118, rot=360 * x / (2 * pi * 101 * 1.04)):
                dot(0, 0, 101, navy)
                dot(0, 0, 94, "804328")
                dot(0, 0, 81, "d5a86b")
                for i in range(6):
                    with move(rot=30 * i):
                        line(-86, 0, 86, 0, "7b432b", 9)
                dot(0, 0, 17, navy)
                dot(0, 0, 8, gold)
            line(u, 115, u, 5, "694331", 16)
        text("瓷", 223, -23, 62, navy, True, brush=True)
    with move(800, 0, 1 + 1.7 * E(t, 32.4, 37), 1):
        for side in (1, -1):
            with move(0, 0, side, 1):
                poly(
                    [
                        (0, -10),
                        (0, 69),
                        (268, 69, 435, 242, 435, 424),
                        (435, 995),
                        (1100, 995),
                        (1100, -10),
                    ],
                    navy,
                )
    banner("出窑后  ·  去赶瓷市", t, 33.18, 37.52)
    if t > 40:
        with move(1794 - 2226 * E(t, 40.05, 41), 0):
            rect(-48, -40, 115, 980, "593635")
            lantern(-104, -192, 5, t)


def market(t):
    q = E(t, 41.44, 46.78)
    lift = E(t, 45, 47.96)
    z = 0.91 + 0.84 * E(t, 45.1, 49)
    bx = 706 + 207 * lift
    by = 581 - 129 * lift
    with move(800, 450, z), move(-800 - 56 * q, -453):
        town(t)
        stalls(t)
        person(458, 289, 1.46, t, True, 8)
        person(1146, 291, -1.49, t, False, 10 + 7 * q)
        bench(644)
        for x in (71, 1338):
            rect(x, 40, 27, 660, "60392a")
            lantern(x + 74, -15, 1.44, t)
        poly([(-300, -115), (2060, -115), (2020, 115), (-290, 118)], navy)
        for j in range(-2, 19):
            x = -30 + 105 * j
            poly(
                [(x, 49), (x + 106, 49), (x + 84, 138), (x - 21, 138)],
                clay if j % 2 else red,
            )
        rect(633, 44, 268, 113, navy, 1, 6)
        text("瓷  市", 771, 130, 83, gold, True, brush=True)
        for j in range(4):
            vessel(93 + 91 * j, 707 + 24 * (j % 2), 0.57, 0)
        for j in range(3):
            vessel(1270 + j * 131, 735, 0.75, 2)
        for j in range(8):
            vessel(80 + 229 * j, 889, 0.87, 2 * (j % 2))
        # A hand-off. The customer reaches before the potter releases the bowl.
        let_go = E(t, 45.61, 46.69)
        left = bx - 109 - 235 * let_go
        right = 1191 + (bx + 107 - 1191) * E(t, 42.29, 44.77)
        ry = by + 29 + 42 * (1 - E(t, 42.29, 44.77))
        ly = by + 29 + 118 * let_go
        line(476, 450, 418, 570, jade, 96)
        line(418, 570, left - 91, ly, jade, 89)
        line(1174, 444, 1236, 595, red, 100)
        line(1236, 595, right + 88, ry, red, 91)
        vessel(bx, by, 1.17)
        hand(left, ly, 1.09, -6, jade, 111)
        hand(right, ry, -1.09, 7, red, 114)
        for xx in [41, 1553]:
            for j in range(7):
                vessel(xx, 825 - j * 45, 1.13, 2 if j % 3 else 0)
    banner("瓷市  ·  挑一只燕子碗", t, 41.4, 45.36)


def draw_animatic(plan, row, u, t):
    if plan["aspect"] != "16:9":
        raise ValueError(
            "燕子碗示例按横屏构图，竖屏请使用 draw_animatic_portrait 重排机位"
        )
    if t < 4:
        cafe(t)
    elif t < 18:
        wheel(t)
    elif t < 25:
        painting(t)
    elif t < 33:
        kiln(t)
    elif t < 41:
        lane(t)
    elif t < 49:
        market(t)
    else:
        cafe(t)
        banner("回到清晨  ·  街边粉店", t, 49.03, 52.93)
