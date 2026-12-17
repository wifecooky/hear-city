"""The monorail's two bogies set the position and pitch of each car."""

from math import atan2, cos, degrees, pi, sin

from ink import dot, glow, line, move, poly, rect
from ink import lerp as L

from scenery import E, navy, ramp, tree


def pan(t):
    return 1780 * (1 - E(6.51, 8.03, t))


def rail_nose(t):
    return 331 + 236 * (t - 7.5) + 112 * ramp(t, 8, 10.6)


def rail_cam(t):
    return 255 * ramp(t, 8.85, 11.32) - pan(t)


def beam(x):
    return 503 + 43 * (1 - cos(0.00183 * max(0, x - 488)))


def bogies(x):
    p = x - 249
    a, b = p - 153, p + 153
    return (a, beam(a)), (b, beam(b))


def carriage_pose(x):
    (a, u), (b, v) = bogies(x)
    return (a + b) * 0.5, (u + v) * 0.5, degrees(atan2(v - u, b - a))


def concrete(cam):
    left = max(-400, round((cam - 64) / 32) * 32)
    right = int(max(1740, cam + 1805))
    edges = range(left, right, 32)
    for x in range(110, 3670, 409):
        if not -140 < x - cam < 1760:
            continue
        with move(x, beam(x)):
            poly(
                [(-78, 50), (78, 50), (33, 118), (26, 527), (-26, 527), (-31, 118)],
                "52565a",
            )
            poly([(78, 50), (33, 118), (26, 527), (7, 527), (11, 115)], "d49e72")
            rect(-79, 50, 157, 21, navy, 0.42)
            rect(-35, 119, 69, 12, "394756")
            rect(-35, 118, 69, 4, "a68a70")
            for j in range(5):
                line(-26, 184 + j * 79, 25, 184 + j * 79, navy, 1.9, 0.49)
    track = [(p, beam(p)) for p in edges]
    for j, w, col in [
        (0, 55, "384350"),
        (8, 26, "c09e80"),
        (14, 13, "887268"),
        (42, 6, "efbc7a"),
    ]:
        poly(
            [(x, y + j) for x, y in track]
            + [(x, y + j + w) for x, y in reversed(track)],
            col,
        )
    for x in range(0, 3642, 67):
        if x - cam < -125 or x - cam > 1790:
            continue
        y = beam(x)
        rect(x, y + 15, 24, 9, "45454a")
        dot(x + 3, y + 18, 1.6, "efce9c")
        line(x + 42, y + 6, x + 42, y + 53, "4d4748", 2)


def connection(nose, side, h):
    x, y, theta = carriage_pose(nose)
    a = theta * pi / 180
    return x + side * cos(a) - h * sin(a), y + side * sin(a) + h * cos(a)


def cars(t, cam, carriage):
    for j in range(5):
        nose = rail_nose(t) - 509 * j
        if nose < 870 or nose - 510 - cam > 1620:
            continue
        a, b = [connection(nose, -223, k) for k in [-134, -24]]
        c, d = [connection(nose - 509, 220, k) for k in [-134, -24]]
        poly([a, b, d, c], "27303b")
        for h in range(5):
            v = 0.38 + 0.055 * h
            line(
                L(a[0], c[0], v),
                L(a[1], c[1], v),
                L(b[0], d[0], v),
                L(b[1], d[1], v),
                "60605c",
                1.8,
            )
    for j in range(6):
        nose = rail_nose(t) - 509 * j
        if nose < 413 or nose - cam < 0 or nose - cam > 2110:
            continue
        x, y, rot = carriage_pose(nose)
        for u, v in bogies(nose):
            rect(u - 40, v - 13, 80, 13, "1a2530", 1, 5)
            rect(u - 20, v, 40, 16, "354451", 1, 3)
            dot(u, v + 4, 8, "172032")
            dot(u, v + 4, 3, "ffb570")
        with move(x, y, rot=rot):
            with move(-249, -10):
                carriage(498, 0, j == 0, t, j)


def reveal(t):
    return 2610 - 3680 * E(14.87, 17.08, t)


def grove(t):
    # The same foreground bank of trees passes before the station and the shop.
    x = reveal(t)
    with move(x, 0):
        for j, (a, b, s) in enumerate(
            [
                (-407, 128, 2.74),
                (166, 272, 2.8),
                (-131, 334, 2.23),
                (380, 528, 2.24),
                (-347, 546, 1.58),
            ]
        ):
            tree(a, b, s, 98 + j, 0.34)
        for a in [-1, 1]:
            with move(0, 0, a, 1):
                poly(
                    [
                        (-39, 883),
                        (-15, 496, 88, 294, 399, 104),
                        (451, 90),
                        (145, 353, 90, 399, 53, 991),
                    ],
                    "293135",
                )
                poly([(23, 676), (124, 271, 291, 255), (78, 432, 59, 707)], "493932")
                poly(
                    [
                        (174, 317),
                        (280, 150, 268, -112),
                        (307, -55),
                        (281, 217, 225, 307),
                    ],
                    "293338",
                )
        poly(
            [
                (-92, 960),
                (-49, 601, -30, 579, -65, 282),
                (-131, -90),
                (41, -99),
                (43, 324, 65, 358, 91, 571),
                (54, 738, 152, 955),
            ],
            "222b2f",
        )
        for j in range(13):
            a = -52 + j * 10
            poly(
                [(a - 51, 0), (a - 18, 279, a + 27, 537, a + 35, 886)],
                "554239",
                0.51,
                4 + j % 5,
            )
        for a, b in [(256, 484), (-381, 511), (-173, 370)]:
            line(0, 543, a, b - 34, "2a3436", 24)
        for j, (a, b, s) in enumerate(
            [
                (-173, 370, 1.12),
                (256, 484, 0.92),
                (-381, 511, 0.93),
                (120, 214, 1.24),
                (-85, 262, 0.71),
            ]
        ):
            tree(a, b, s, 336 + j, 0.12)
        for j in range(12):
            a = j * 9 - 60
            poly([(a, 388), (a - 27, 618, a + 16, 880)], "171e27", 0.6, 3.5)
        for j in range(5):
            tree(86 * j - 192, 1082 + 55 * sin(j), 1.21, j + 81, 0.41)
        glow(266, 214, 355, "ffaa4d", 0.61)
        glow(211, 133, 245, "fff4bb", 0.28)
