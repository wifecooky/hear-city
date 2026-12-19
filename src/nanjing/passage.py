"""Backlit depth planes of Wuyi Lane, looking through the portal.
The same cubic describes the visible tiled ridge and its foreground matte.
"""

from light import *

ridge = [
    (-11, 449),
    (-3, 461, 10, 444, 31, 423),
    (40, 426),
    (62, 404),
    (67, 405),
    (108, 365),
    (119, 368),
    (188, 314),
]


def vanish_mask():
    # The left edge is a projecting eave, not a bounding box around the bird.
    return path(
        [(-3000, -700), (2600, -700), (2600, 290)]
        + [
            (188, 314),
            (119, 368),
            (108, 365),
            (67, 405),
            (62, 404),
            (40, 426),
            (31, 423),
            (10, 444, -3, 461, -11, 449),
            (-8, 457),
            (-6, 570),
            (-3000, 670),
        ]
    )


def innercourt():
    # All dimensions are relative to the centre of the signboard.
    with crop(-180, 303, 360, 401):
        rect(
            -193, 302, 389, 401, vert(302, 540, "cb775d", "ffb461", "ffe19a", "fff5c9")
        )
        glow(-46, 453, 171, "fff6c1", 0.87)
        dot(-45, 456, 33, vert(412, 493, "fffece", "ffdc82"))
        for x, y, w in [
            (-120, 418, 30),
            (-30, 472, 38),
            (13, 438, 40),
            (-175, 448, 45),
        ]:
            curve(
                [(x, y), (x + w * 0.55, y - 7, x + w * 0.63, y, x + w, y)],
                "fffee2",
                2,
                0.47,
            )
        for i in range(3):
            x = -125 + i * 60
            poly(
                [(x, 509), (x + 37, 454 + 4 * i, x + 61, 500), (x + 89, 574), (x, 567)],
                "b6674f",
                0.14,
            )
        # Stone slabs converge into a small opening. A lit strip falls on the slick pavement.
        rect(-188, 536, 382, 166, vert(536, 703, "ffd986", "de8961", "bd7b59"))
        for i in range(-8, 9):
            line(-27 + 2 * i, 536, 56 * i, 696, "6e4043", 1.65, 0.68)
        for i in range(11):
            k = (i / 11) ** 2
            y = 538 + 167 * k
            line(-180, y, 176, y, "6c3b40", 0.73 + 1.5 * k, 0.77)
            line(-58 - k * 79, y + 2, 8 + 80 * k, y + 2, "ffe998", 1.25, 0.62)
        for j in range(27):
            y = 538 + j * 5.7
            x = -23 + sin(j * 18.9) * (1 + j * 0.85)
            line(x - j * 0.27, y, x + j * 0.45, y, "fff6bd", 1 + 0.053 * j, 0.61)
        for i in range(26):
            x = -30 + i * 3 - 46
            dot(x, 517 + cos(i * 4.3) * 6, 8, "e19454", 0.7)
        # Mottled plaster, beams and recessed windows at distinct depths.
        for sd in [-1, 1]:
            origin = -26
            with move(origin, 0, sd, 1):
                far = 21 if sd == 1 else 25
                h = 467 if sd == 1 else 480
                poly(
                    [(far, h), (230, 311), (230, 712), (far, 547)],
                    vert(423, 673, "925049", "63313a", "452a35"),
                )
                for k in range(9):
                    u = k / 8
                    x = far + 178 * u * u
                    y = h - (x - far) * 0.69
                    w = 6 + 38 * u
                    low = 547 + 0.75 * (x - far)
                    col = mix("da8456", "593441", u * 0.77)
                    poly(
                        [
                            (x, y),
                            (x + w, y - 0.65 * w),
                            (x + w, low + 0.75 * w),
                            (x, low),
                        ],
                        lin(x, y, x + w, y + 10, col, "572c38"),
                        0.89,
                    )
                    rect(x, y, w * 0.22, low - y, "442637", 0.84)
                    line(x + w * 0.17, y, x + w * 0.17, low, "ffae54", 0.45 + u, 0.73)
                    if k >= 3:
                        for j in range(5):
                            xx = x + 0.31 * w + j * 0.123 * w
                            line(
                                xx,
                                y + 30 + 14 * u - j * 2,
                                xx,
                                low - 6 + 2 * j,
                                "351f2c",
                                0.8 + u,
                                0.91,
                            )
                        for j in range(3):
                            yy = y + 31 + 14 * u + j * 14
                            line(x + 4, yy, x + w, yy - 0.4 * w, "f99b54", 1.5, 0.39)
                    line(x, low - 10, x + w, low - 10 + 0.75 * w, "472839", 3)
                if sd < 0:
                    poly(
                        [(far - 7, 470), (205, 312), (213, 357), (far + 1, 497)],
                        vert(351, 498, "452533", "804137"),
                    )
                    curve([(far - 11, 465), (far, 486, 90, 407, 218, 294)], "492735", 6)
                    curve(
                        [(far - 12, 464), (far, 484, 90, 405, 218, 292)], "ffca66", 1.5
                    )
                for j in range(5):
                    k = j / 4
                    x = 33 + 139 * k * k
                    r = 2.7 + k * 10
                    y = 478 - (x - 34) * 0.51
                    line(x, y - 29, x, y, "351c27", 1.4)
                    lantern(x, y, r / 50, 0, 0.82, 1)
        # Front roof of the far right court. The V-tail vanishes behind this ridge.
        p = ridge + [(185, 351), (-5, 478), (-9, 457)]
        poly(p, vert(337, 469, "241e30", "834038", "522737"))
        with clip(path(p)):
            for k in range(35):
                x = k * 6 - 9
                y = 453 - 0.69 * x
                line(x, y - 35, x + 21, y + 12, "ffc464", 1, 0.49)
        curve(ridge, "4b2931", 3.4)
        curve(ridge, "ffbc5e", 1.24)
        curve([(-9, 457), (-2, 473, 32, 442, 42, 434), (169, 341)], "381c29", 4)
        for x in (31, 108):
            y = 423 - (x - 31) * 0.74
            curve([(x - 6, y + 2), (x + 4, y + 3, x + 12, y - 11)], "442332", 3)
        oval(-31, 548, 11, 1.5, "693439", 0.41)
        for x, h in [(-35, 16), (-29, 13)]:
            dot(x, 546 - h, 1.9, "8b4240")
            line(x, 549 - h, x - 1, 544, "8b4240", 3.9)
            for j in (-1, 1):
                line(x - 1, 544, x + j * 1.5, 548, "743e36", 1.4)
        glow(-50, 473, 87, "ffd36d", 0.26)


def swallow_position(t):
    # Fixed path in the moving camera. Apparent size decreases with depth, never to a point.
    scroll = 480 * e(t, -1, 5.4)
    x = -232 + 1297 * e(t, -0.05, 5.29)
    y = 418 + 62 * sin(2 * t) - 96 * e(t, 2.09, 3.89) + 212 * e(t, 3.99, 5.48)
    yaw = e(t, 3.71, 5.10)
    size = 0.86 - 0.682 * e(t, 3.49, 5.43)

    # Align the body with the track in wall coordinates, particularly on the descent.
    def rate(a, b):
        u = clamp((t - a) / (b - a))
        return 6 * u * (1 - u) / (b - a)

    vx = 1297 * rate(-0.05, 5.29) + 480 * rate(-1, 5.4)
    vy = 124 * cos(2 * t) - 96 * rate(2.09, 3.89) + 212 * rate(3.99, 5.48)
    ang = clamp(degrees(atan2(vy, max(25, vx))) + 0.5 + 2 * sin(3 * t), -27, 45)
    return x + scroll - 1530, y, size, ang, yaw


def doorwaybird(t, swallow):
    x, y, k, pitch, turn = swallow_position(t)
    # Strong backlight. No tinted copy on the wall, only the bird in the air.
    with clip(vanish_mask()):
        swallow(
            x,
            y,
            k,
            t / 1.2,
            pitch,
            0.57 + 0.19 * sin(2 * t) - 0.29 * turn,
            (0.54 + 0.22 * sin(4 * t)) * (1 - 0.57 * turn),
            depth=turn,
        )
