from design import *


def pastry_pose(t, s):
    u = t - 16.5
    pull = E(u, 0.566, 1.69)
    z = E(u, 0.573, 1.44)
    push = bell(u, 0.523, 0.15)
    angle = -s * ((11.4 + 1.4 * s) * z - 2.2 * push + 1.8 * E(u, 1.72, 2.72))
    x = -s * (-0.8 + 160 * pull + 9 * z + 3.5 * sin(5.41 * u) * z)
    y = (
        441
        - 67 * E(u, -0.29, 0.61)
        - s * 22 * z
        + 12 * push
        + 8 * sin(3 * u + 0.6 * s) * z
        + 5 * E(u, 1.92, 3)
    )
    return x + 800, y, s * 1.21, 1.21, angle, pull, z, push


def wrist(z, push, s):
    # The wrist lies inside the ribbed cuff. Fingers wrap the far side of the paper.
    skin = lin(-296, 114, -156, 122, "cc6733", "fca363", "ffdb9f", "d57046")
    with move(-271, 227, rot=23):
        rect(-79, 3, 159, 473, lin(-72, 80, 80, 80, "8a1730", "ff4f2f", "ce2023", "8a1024"), 1, 26)
        for j in range(3):
            y = j * 77 + 119
            curve([(-79, y - 8), (-9, y + 17, 78, y - 6)], "a31523", 7, 0.8)
            curve([(-76, y - 3), (-5, y + 21, 73, y - 2)], "ff9a5a", 3, 0.67)
    poly(
        [
            (-341, 259),
            (-300, 189),
            (-307, 142, -314, 103, -294, 34),
            (-283, 4, -267, -17, -233, -24),
            (-139, 5),
            (-151, 144, -184, 177, -220, 206),
            (-226, 284),
        ],
        skin,
    )
    for j in range(4):
        u = j / 3
        a = -32 + j * 41 + 6 * s * u + 6 * push
        b = -285 - 20 * sin(u * pi) + 27 * u
        # Curled fingertips and overlapping middle joints, never four parallel bars.
        with move(b, a, rot=-36 + j * 14):
            rect(
                -21,
                -21,
                108 - 6 * j,
                44 - 3 * j,
                vert(-21, 24, "fff1c5", "ffc68a", "de754f"),
                1,
                18,
            )
            curve([(10, -11), (6, -4, 9, 8)], "cb7449", 1.71)
    with move(-275, 233, rot=24):
        rect(-83, -20, 160, 64, vert(-20, 44, "70172d", "bd2530", "8a1830"), 1, 14)
        for m in range(-7, 8):
            line(m * 9, -16, m * 9 - 3, 33, "ff6351", 2.5, 0.7)
        rect(-82, 22, 161, 5, "ffb14b")
        rect(-84, 35, 164, 21, "e13325", 1, 8)
        line(-75, 40, 71, 40, "fc8950", 4)
        flake(-13, 91, 26, cream, 0.92, 7)


def food(z, push, s):
    rng = R(181 + s)
    x = -10 * z
    outline = [
        (0, -163),
        (x - 66, -170, -156, -156, -206, -116),
        (-265, -74, -276, 26, -219, 83),
        (-163, 136, -17, 125, 0, 111),
    ]
    poly(outline, rad(-111, -114, 229, "fff09a", "ffc545", "d8781d", "8c3416"))
    with clip(path(outline)):
        for j in range(514):
            px, py = rng.uniform(-274, 0), rng.uniform(-164, 91)
            r = rng.uniform(0.78, 6.1)
            col = rng.choice(["fff5b0", "ffdc59", "e69531", "af5319", "f9b230"])
            oval(px, py + 2, 0.91 * r, 0.82 * r, "a53c12", 0.35)
            oval(px, py, r, r * 0.65, col, 0.86)
            if j % 3 == 1:
                oval(px - 1, py - 1, r * 0.57, r * 0.4, "fff8c0", 0.88)
    curve([(-215, -99), (-161, -158, -57, -166, 0, -159)], "fff3b3", 4, 0.77)
    # Torn face turns gradually toward the viewer.
    if z > 0.001:
        with move(-z * 15, -24, z, 1):
            pts = []
            for j in range(79):
                q = j * tau / 79
                pts.append(
                    (
                        75 * cos(q) * (1 + 0.08 * sin(14 * q + 1.5) + 0.027 * cos(23 * q)),
                        133 * sin(q) + 3.41 * sin(22 * q),
                    )
                )
            poly(pts, rad(-38, -22, 169, "fff4c3", "ffd277", "f2a030"))
            with clip(path(pts)):
                for k in range(80):
                    x, y = rng.uniform(-79, 71), rng.uniform(-121, 127)
                    oval(x, y, rng.uniform(2, 6), 6, "f2aa43", 0.56)
                poly([(x0 * 0.795, y0 * 0.815) for x0, y0 in pts], "fff9ca")
                poly(
                    [(x0 * 0.65, y0 * 0.705) for x0, y0 in pts],
                    rad(-27, -75, 154, "97462c", "58192b", "341529"),
                )
                for j in range(82):
                    x, y = rng.uniform(-42, 36), rng.uniform(-88, 83)
                    if (x / 42) ** 2 + (y / 81) ** 2 < 1:
                        with move(x, y, rot=rng.uniform(-79, 79)):
                            oval(
                                0,
                                0,
                                5 + rng.random() * 4,
                                12,
                                rng.choice(["80302b", "551926", "9b4530"]),
                            )
                            curve([(-4, -5), (-5, -8, 1, -8)], "e99169", 1.7, 0.84)
    poly(
        [
            (-264, 15),
            (-178, 50),
            (-115, 65),
            (-36, 63),
            (-14, 53),
            (-43, 189),
            (-177, 205),
            (-226, 171),
        ],
        vert(23, 212, "fffae5", "f6ddab", "d28e51"),
    )
    poly([(-264, 16), (-204, 152), (-123, 197), (-161, 64)], "dfad70")
    poly([(-220, 88), (-67, 176), (-146, 201)], "ba6e42", 0.53)
    curve([(-266, 13), (-180, 47), (-114, 63), (-40, 61), (-14, 53)], snow, 9)
    for j in range(4):
        line(-40 - j * 8, 97, -62 - j * 5, 166, "c68955", 2, 0.54)


def thumb(t, s, push):
    # Flex at the basal joint, with the nail on the upper side of the pad.
    a = push * 2.3
    with move(-5 * s, 5 * s + a, rot=-0.91 * s):
        form = [
            (-299, 151),
            (-304, 99, -285, 52, -256, 28),
            (-241, 14, -212, 5, -185, -7),
            (-150, -21, -127, -8, -133, 11),
            (-136, 30, -162, 40, -185, 53),
            (-215, 74, -205, 108, -214, 146),
            (-220, 178, -231, 190, -238, 202),
            (-265, 199, -289, 188, -299, 151),
        ]
        with move(10, 9):
            poly(form, "752b1c", 0.29, 0, 5)
        poly(form, lin(-265, 28, -212, 145, "ffecbb", "ffc487", "ed915c", "f2a163"))
        curve(
            [(-291, 78), (-273, 30, -242, 23, -208, 7), (-166, -12, -148, -17, -138, -2)],
            "fff0c4",
            4,
            0.88,
        )
        curve([(-215, 36), (-221, 35, -225, 27, -225, 21)], "bf6241", 2.2, 0.71)
        curve([(-207, 33), (-211, 29, -212, 24, -213, 20)], "d99165", 2)
        curve([(-187, 54), (-222, 75, -202, 121, -228, 144)], "bd623e", 2, 0.64)
        curve([(-272, 88), (-258, 65, -248, 56, -233, 54)], "e48a57", 2)
        with move(-162, 6, rot=-22):
            rect(-19, -13, 35, 24, vert(-12, 11, "fff8db", "ffceb1", "fdae8a"), 1, 10)
            curve([(-14, -9), (-4, -16, 11, -10)], "fffdf1", 2.6)


def delicacy(t, steam):
    u = t - 16.5
    for s in [-1, 1]:
        x, y, w, h, angle, k, z, p = pastry_pose(t, s)
        with move(x, y, w, h, rot=angle):
            wrist(z, p, s)
            food(z, p, s)
            thumb(t, s, p)
    if 0.52 < u < 1.38:
        for j in range(5):
            v = E(u, 0.56, 1.2 + 0.03 * j)
            if v < 0.98:
                d = 4 + 114 * k
                yy = 307 + j * 23
                curve(
                    [
                        (800 - d, yy + v * 21),
                        (791, yy + 13 * v, 806, yy + 104 * v, 800 + d, yy - v * 23),
                    ],
                    "ffe7a6",
                    max(0.26, 7 - 6 * v),
                    1 - E(v, 0.6, 0.96),
                )
    rng = R(923)
    for j in range(21):
        q = u - 0.625 - 0.44 * rng.random()
        if q < 0:
            continue
        xx = 800 + (1 if j % 2 else -1) * (rng.uniform(22, 187) * q)
        yy = 343 + rng.uniform(-92, 57) + 1198 * q * q - rng.uniform(0, 188) * q
        if yy < 912:
            oval(xx, yy, rng.uniform(1, 5), 4, "ffcb50")
    if z > 0.005:
        with layer(z * 0.8):
            for s in [-1, 1]:
                steam(800 + 123 * s * k, 339 - 52 * z * s, 1.21, t + s, 2)
