"""Two water-level views. Morning and evening share a channel between the same islands."""

from math import sin, cos, pi
import film as f
from film import move, poly, oval, rect, dot, vert, line, glow, smooth, lin, RNG
from finish import label, seal
import scenes as q


def strait(t, dusk):
    k = t - 2
    sx = 1000 - 3 * k if dusk else 1104 - 4 * k
    sy = 196 + 3.6 * t if dusk else 187 - 10 * t
    y = 411 if dusk else 438 - 15 * smooth((t - 2.5) / 3)
    if dusk:
        rect(0, 0, 1600, 900, vert(0, 419, "555180", "ba687b", "f59657", "ffdf94"))
        glow(sx, sy, 710, "ffad41", 0.5)
        glow(sx, sy, 274, "ffeda5", 0.9)
        dot(sx, sy, 102, vert(sy - 105, sy + 100, "fffedc", "ffce5b"))
        q.streaks(t, sx, sy, True)
    else:
        f.horizon(t, ("347fa1", "a5d9c9", "ffe399"), sx, sy, 73)
        glow(sx, sy, 398, "ffe5a1", 0.39)
    q.ridges(t, y, 1 if dusk else 0)
    watercolors = (
        ("ffba6d", "c86958", "813959", "39284c")
        if dusk
        else ("a2d8be", "57b9b5", "208998", "084967", "0b3956")
    )
    rect(0, y, 1600, 900, vert(y, 900, *watercolors))
    f.water(y, 0.63 * t + 2, sx, 1.57, 0.32, 0, 0.89)
    q.shine(t + 4, y + 2, sx, 851, dusk, 1.2, 264)
    rr = RNG(379)
    for j in range(11):
        x = j * 165 + rr.uniform(-30, 30)
        if abs(x - sx) < 111:
            continue
        q.isle(
            x - k * 4,
            y + 8 + rr.uniform(0, 13),
            rr.uniform(65, 152),
            12,
            rr.uniform(19, 69),
            225 + j,
            "farred" if dusk else "mist",
        )
    for x, oy, r, d, h, seed in [
        (345, 26, 289, 18, 96, 17),
        (714, 35, 141, 22, 48, 501),
        (1566, 28, 277, 20, 103, 1),
        (1249, 44, 73, 11, 27, 87),
    ]:
        q.isle(
            x + (x - 800) * k * 0.009,
            y + oy,
            r,
            d,
            h,
            seed,
            "plum" if dusk else "far",
            1 + k * 0.009,
        )
    glow(sx, y - 10, 415, "ffb979" if dusk else "ffecba", 0.44, 0.41)
    for j in range(14):
        x = rr.uniform(-150, 1770) + t * (2 + j * 0.55)
        f.cloud(
            x,
            y + rr.uniform(-27, 31),
            rr.uniform(166, 428),
            rr.uniform(4, 15),
            "ffd98d" if dusk else "ffefd2",
            rr.uniform(0.093, 0.24),
            rr,
        )
    for x, oy, r, d, h, seed in [
        (146, 82, 279, 29, 121, 529),
        (547, 100, 106, 21, 40, 65),
        (1568, 114, 260, 44, 148, 145),
        (-121, 183, 316, 56, 178, 133),
    ]:
        q.isle(
            x + (x - 800) * k * 0.033,
            y + oy + k * 0.031 * oy,
            r,
            d,
            h,
            seed,
            "dusk" if dusk else "",
            1 + k * 0.025,
        )
    if dusk:
        q.skiff(358 + 34 * t, 559, 0.287, t + 2, 0)
        q.skiff(1150 + 20 * t, 489, 0.159, t + 1, 1)
    else:
        q.skiff(878 + 31 * t, y + 114, 0.264, t + 1, 0)
        q.skiff(684 + 20 * t, y + 80, 0.114, t + 2, 1)
        f.birds(t, 628, 100, 0.51, 6, "275056", 0.9)
    glow(sx, sy, 356, "ffe396", 0.14)


def sunrise(t):
    strait(t, False)
    q.pinebough(1664 + t * 31, -20 - t * 8, -1.41, t, 222)
    q.pinebough(-31 - 47 * t, -38 - 11 * t, 1.19, t, 337)
    # Backlit reeds slip out of frame as the camera clears the shore.
    rr = RNG(560)
    for j in range(22):
        with move(
            1523 + rr.uniform(-88, 181) + t * 85,
            963,
            rr.uniform(0.72, 1.38),
            rot=rr.uniform(-32, 50) + sin(t * 1.8 + j) * 3,
        ):
            h = rr.uniform(127, 348)
            poly([(1, 0), (-39, -0.48 * h, 0, -h), (-28, -0.42 * h, 10, 0)], "173e3e")
            poly([(1, 0), (-39, -0.48 * h, 0, -h)], "ffc566", 0.78, 1.8)
            if j % 3 == 0:
                for m in range(9):
                    poly(
                        [
                            (0, -h + m * 6),
                            (-17, -h + m * 6 - 8, 1, -h + m * 6 - 24),
                            (5, -h + m * 6 - 6, 0, -h + m * 6),
                        ],
                        "e1b064",
                        0.85,
                    )
    a = smooth((4.26 - t) / 0.8)
    with move(438 - 4 * t, 253 - 3 * t):
        label("听见千岛湖", 0, 0, 0, 122, "fff5d8", a, 4, True, 1, 0.82)
        seal(340, -47, 1.14, a, "淳安")
        label("QIANDAO LAKE", 0, 57, 3, 24, "fff5d5", a, 8, True, 1, 0.42)
        line(-207, 48, -153, 48, "fff4da", 1.4, a)
        line(153, 48, 207, 48, "fff4da", 1.4, a)


def bow(t):
    """A lapstrake deck in perspective, with the painter tied to a small brass cleat."""
    with move(
        771 + 31 * sin(1.61 * t), 633 + 11 * sin(t * 2.68), 1, 1, 1.65 * sin(1.52 * t)
    ):
        rr = RNG(81)
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                for j in range(315):
                    p = (rr.random() + t * 0.56) % 1
                    a = rr.uniform(0, 1)
                    x = 16 + p * (222 + 200 * a) + sin(p * 24 + 4 * t) * 6
                    y = 57 + p * 271 + rr.uniform(-13, 13) * (1 + p)
                    amp = sin(pi * p) ** 0.65 * (1 - 0.8 * a)
                    oval(
                        x,
                        y,
                        2 + rr.random() * 16 * p,
                        rr.uniform(0.5, 2.7),
                        "ffdaa8",
                        amp * 0.72,
                    )
                    if j % 5 == 0:
                        dot(
                            x,
                            y - 38 * sin(4 * p),
                            rr.uniform(0.6, 2.5),
                            "fff2ac",
                            amp * 0.78,
                        )
                poly([(0, 4), (86, 102, 211, 381), (0, 390)], "301e33")
                poly(
                    [(0, 1), (93, 64, 228, 377), (0, 390)],
                    vert(0, 362, "ce703d", "893734", "442235"),
                )
                hull = [(0, 4), (91, 65, 222, 381)]
                poly(hull, "2b1e33", 1, 14)
                poly(hull, "ec9446", 0.97, 6)
                poly(hull, "ffce75", 1, 1.8)
                poly(
                    [(0, 24), (87, 118, 169, 341), (0, 351)],
                    lin(
                        0,
                        0,
                        124,
                        258,
                        "ba5e2e",
                        "e2974d" if side == 1 else "a1492f",
                        "542232",
                    ),
                )
                for j in range(4):
                    a = 0.13 + j * 0.205
                    poly([(0, 14), (90 * a, 105, 201 * a, 383)], "502232", 0.8, 2.1)
                    poly(
                        [(1, 14), (90 * a + 2, 105, 201 * a + 3, 383)],
                        "ffbb55",
                        0.68,
                        1.25,
                    )
                for j in range(98):
                    y = rr.uniform(61, 342)
                    a = rr.random()
                    x = 0.53 * (y - 24) * a
                    r = rr.uniform(4, 33)
                    line(
                        x,
                        y,
                        x + a * r * 0.48,
                        y + r,
                        "451c29" if j % 3 else "ffcc6d",
                        rr.uniform(0.41, 1.6),
                        rr.uniform(0.13, 0.53),
                    )
                for i in range(6):
                    p = 0.195 + 0.133 * i
                    x = 182 * p + 40 * p * p
                    y = 4 + 122 * p + 255 * p * p
                    oval(x - 5, y, 2.4 + i * 0.26, 1.8, "472236")
                    line(x - 6, y - 1, x - 4, y - 2, "ffdf89", 1.64)
        poly(
            [(0, 0), (-14, 16), (-57, 83), (52, 83), (22, 30)],
            vert(5, 86, "924334", "aa4f28", "5a2628"),
        )
        line(-53, 82, 52, 82, "ffbc62", 3)
        oval(0, 127, 38, 8, "5c1e22", 0.7)
        for side in (-1, 1):
            rect(15 * side - 6, 104, 13, 20, "503337")
            line(15 * side - 2, 104, 15 * side - 2, 119, "fabc64", 2.5)
        poly([(-43, 100), (-18, 103, 21, 103, 42, 100)], "462535", 1, 10)
        line(-40, 97, 40, 97, "ffd374", 3)
        rope = [
            (0, 7),
            (0, 32, -5, 93, -11, 111),
            (-47, 130, 48, 130, 20, 109),
            (-21, 92, -37, 119, -7, 127),
            (37, 141, 69, 181, 69, 259),
            (69, 278, 114, 344, 126, 384),
        ]
        for c, w in [("512231", 10.5), ("c17c40", 7.2), ("ffd47d", 2.8)]:
            poly(rope, c, 1, w)
        for m in range(3):
            poly(
                [(-21, 112 + 5 * m), (-6, 118 + 5 * m, 22, 112 + 5 * m)], "ffc66f", 1, 3
            )
        poly(
            [(-3, -8), (-14, 21), (-9, 34), (8, 34), (14, 19), (4, -8)],
            lin(-12, 0, 13, 0, "452432", "a64422", "ff882d", "ffce67"),
        )
        line(2, -6, 3, 28, "ffe784", 2.2)


def sunset(t):
    strait(t, True)
    bow(t)


def birds(t):
    if t < 6.1:
        u = t
        rise = smooth((u - 2.19) / 3.5)
        x = -155 + 325 * u
        z = 1.45 - 0.71 * rise
        y = 591 + 28 * sin(1.68 * u - 0.69) - 398 * rise
        direction = 1
    else:
        u = t - 44
        rise = smooth((u - 1.91) / 2.91)
        x = 1767 - u * 350
        z = 0.81 + 0.23 * sin(u)
        y = 347 - 38 * sin(u * 1.66) - 146 * rise
        direction = -1
    glide = smooth((u - 1.05) / 0.47) * smooth((2.65 - u) / 0.55)
    phase = 7.79 * u + 0.32 * sin(2.65 * u)
    power = 0.81 - 0.715 * glide
    bank = 0.125 * sin(1.93 * u + 0.12) + glide * 0.19
    y += 3.4 * power * sin(phase - 2.4)
    tilt = direction * (
        -2.3 + 2 * cos(1.33 * u) + 1.32 * power * sin(phase - 2) - 6.2 * sin(rise * pi)
    )
    if t < 3.51:
        ry = 724 - 25 * u + (638 - y) * 0.72
        a = smooth((3.51 - t) / 0.92) * 0.28
        f.C.saveLayer(None, f.sk.Paint(Alphaf=a))
        with move(x, ry, z, -z * 0.54, -tilt * 0.6):
            f.egret(phase, power, bank)
        f.C.restore()
        for j in range(14):
            line(
                x + sin(53 * j) * 78,
                ry + j * 5 - 29,
                x + sin(53 * j) * 78 + 28,
                ry + j * 5 - 29,
                "256276",
                1.9,
                a,
            )
    with move(x, y, z * direction, z, tilt):
        f.egret(phase, power, bank)


def pass_boat(t):
    # Continue the original trajectory in a separate plane while we close on the sails.
    u = (t - 38.5) * 6 / 5.5
    k = max(0, t - 42.83)
    z = 1.11 + 2.81 * smooth(k / 2.22)
    q.skiff(241 + u * 101 + 1750 * (k / 2.22) ** 2, 702 + 243 * (z - 1.11), z, u, 0)
