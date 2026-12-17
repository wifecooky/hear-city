"""Red jacket, ochre satchel. Stair contact is expressed in the sloping street's coordinates."""

from math import atan2, cos, degrees, floor, hypot, pi, sin, sqrt, tau

from ink import clamp, dot, line, move, oval, poly, rect

from scenery import E, cream

black = "222232"
face = "f7b687"


def hair(t, side, tilt=0):
    with move(0, -80, rot=tilt):
        line(0, 4, 0, -19, "d38362", 16)
        oval(-4, -32, 24, 27, black)
        if side:
            poly(
                [
                    (-18, -42),
                    (23, -59, 20, -30),
                    (26, -23),
                    (21, -21),
                    (20, -9, 15, -8),
                    (4, -9),
                    (-3, 1),
                    (-17, -11),
                ],
                face,
            )
            poly([(18, -30), (21, -29), (20, -28, 17, -29)], "9b644d")
            line(16, -31, 19, -30, "432735", 1.7)
            line(18, -18, 21, -18, "bd5742", 1.3)
            poly(
                [
                    (-13, -19),
                    (-6, -44, 5, -49),
                    (10, -36, 24, -35),
                    (19, -66, -19, -64, -26, -44),
                    (-34, -18, -15, -8),
                ],
                black,
            )
            oval(1, -25, 4, 6, "e79873")
            dot(3, -19, 1.9, "fff7c9")
        else:
            oval(15, -29, 10, 19, face)
            poly(
                [
                    (-26, -32),
                    (-28, -70, 27, -68, 21, -29),
                    (18, -9, 7, -7),
                    (-9, -3, -24, -12),
                ],
                black,
            )
        with move(-18, -25, rot=12 + 7 * sin(5 * t)):
            poly(
                [
                    (-2, -3),
                    (-24, -9, -14, 27, -35, 27),
                    (-25, 37, 3, 28),
                    (8, 17, 6, -5),
                ],
                "1b2131",
            )
            line(-1, 4, -11, 15, "40303b", 2)
        poly([(-27, -35), (-22, -62, 5, -66, 18, -48)], "f4b16a", 0.84, 2.1)
        line(-20, -30, -22, -21, "d95728", 5)
        line(-15, -28, -7, -33, "ffc864", 3)
        dot(-8, -33, 2, "fff3b3")


def jacket(t, side=False, gait=0, tilt=0, steps=False):
    v = sin(5 * t) * 4
    # Far arm on the far side of the coat.
    if side and not steps:
        with move(6, -65, rot=-23 * gait - 9):
            line(6, 0, 11, 37, "812732", 17)
            line(11, 37, 19, 69, "812732", 13)
            oval(19, 73, 5, 9, face)
    if steps:
        with move(0, -9, 0.91):
            hair(t, side, tilt)
    else:
        hair(t, side, tilt)
    poly(
        [
            (-12, -77),
            (-26, -75, -27, -56),
            (-24, -15),
            (-32 - v, 21),
            (0, 29, 32, 14),
            (21, -13),
            (27, -45, 19, -66),
            (15, -75, 7, -78),
        ],
        "8c2731",
    )
    poly(
        [
            (-8, -75),
            (-22, -68, -17, -50),
            (-12, -17),
            (-22, 18),
            (1, 25, 30, 13),
            (20, -18),
            (24, -50, 14, -73),
        ],
        "d63d29",
    )
    poly(
        [(5, -75), (19, -75, 22, -48), (18, -8), (28, 14), (21, 16), (14, -10)],
        "ff7537",
    )
    poly([(-24, -68), (-3, -94, 22, -71), (26, -66), (0, -71, -20, -60)], "fa6133")
    if not side:
        line(19, -60, 27, 1, "9e2b2b", 15)
        line(24, -59, 30, -10, "da4228", 9)
        line(-22, -59, -31, 0, "982233", 15)
        line(-17, -56, -21, -11, "dd3c2a", 10)
    line(14, -70, -13, -12, "4c3432", 6)
    line(13, -70, -14, -13, "e2a040", 3.5)
    with move(-14, -8 + gait, rot=-7 * gait):
        rect(-14, -7, 28, 28, "783b24", 1, 5)
        rect(-15, -9, 28, 24, "d28a28", 1, 5)
        rect(-15, -9, 28, 12, "ffba43", 1, 4)
        line(-2, 1, -2, 6, black, 3)
        dot(11, 7, 3, "ffdd70")
    if side and not steps:
        with move(-7, -62, rot=26 * gait + 6):
            line(0, 0, -2, 34, "b72d2a", 19)
            line(-2, 34, 3, 68, "ba3325", 15)
            line(-5, 33, 0, 64, "dc4329", 9)
            line(3, 68, 7, 77, face, 9)
            line(6, 73, 11, 76, face, 3)
            line(-3, 64, 9, 63, "dd5c2a", 4)
    if steps:
        sleeve(gait, True)
    poly(
        [
            (-7, -79),
            (-42, -68 - v, -41, -49 + v, -64, -49 + v),
            (-42, -33 + v, -32, -63 - v, -7, -68),
        ],
        "ffdf9c",
    )
    poly([(-17, -80), (1, -74, 16, -81), (20, -73), (-2, -66, -21, -71)], "fff0c1")


def back(t, x, y, s, tilt=0, stride=0):
    with move(x, y + 2.2 * sin(2.3 * t) + stride * 4 * cos(t * 12), s):
        for i in [-1, 1]:
            line(12 * i, 12, 17 * i + stride * 7 * sin(t * 6), 123, black, 21)
        jacket(t, False, stride * sin(t * 6), tilt)


# Heel contact, controlled stance and toe-off are defined in stair coordinates.
def step_at(t):
    u = (t - 16.12) / 0.545
    return u + 0.052 * sin(1.04 * u) + 0.041 * sin(0.67 * u)


def strike_time(k):
    a = 16.12 + k * 0.545
    for i in range(5):
        a += (k - step_at(a)) * 0.545
    return a


def step_point(k):
    return 405 + 68 * k, 434 + 31 * k


def foot(q, i):
    k = 2 * floor((q - i) * 0.5) + i
    phase = q - k
    v = clamp((phase - 1.16) / 0.84)
    # The ball of the shoe stays on the tread through the weight transfer.
    # The toe clears each nosing before dropping. Land a little toe first.
    s = E(0, 0.96, v)
    x, y = step_point(k)
    x += 136 * s
    y += 26 * E(0.205, 0.863, v) + 36 * E(0.604, 1, v) - 2 * sin(pi * v) ** 2
    theta = (
        8 * (1 - E(0, 0.19, phase))
        + 14 * E(0.93, 1.38, phase)
        - 6 * E(1.41, 1.82, phase)
    )
    return x + 21, y, k, phase, theta


def ankle(q, i):
    a, b, k, u, rot = foot(q, i)
    th = rot * pi / 180
    return a - 26 * cos(th) + 17 * sin(th), b - 17 * cos(th) - 26 * sin(th)


def pelvis(q):
    # Slow braking on the supporting leg, followed by release into the next step.
    x, y = step_point(q)
    return x - 26 - 1.2 * sin(tau * q), y - 185.75 - 3.9 * sin(tau * (q - 0.20))


def knee(x, y, u, v):
    dx, dy = u - x, v - y
    length = hypot(dx, dy)
    a = (82**2 - 84**2 + length**2) / (2 * length)
    b = sqrt(max(0.0, 82**2 - a * a))
    return x + (dx * a + dy * b) / length, y + (dy * a - dx * b) / length


def joints(q, i):
    x, y = pelvis(q)
    hip = (x + (i - 0.5) * 3 + 2 * cos(pi * (q - i)), y + 0.84 * sin(pi * (q - i)))
    heel = ankle(q, i)
    return hip, knee(*hip, *heel), heel


def sleeve(gait, near):
    # Separate elbow and wrist arcs. Relaxed fingers follow the cuff.
    side = 1 if near else -1
    dark = "af3026" if near else "772835"
    light = "d5412b" if near else "932d25"
    with move(-8 * side, -64, rot=side * 20 * gait + 8):
        poly([(-8, -1), (-6, -12, 8, -11, 10, -1), (8, 37), (-9, 39)], dark)
        poly([(-9, -1), (-7, -9, 3, -12, 5, -2), (3, 33), (-8, 34)], light)
        line(-8, 3, -7, 24, "ff9553", 1.5, 0.86)
        with move(0, 33, rot=-28 + 2.97 * cos(gait * 2)):
            poly(
                [
                    (-5, 32),
                    (-4, 42),
                    (-2, 51, 5, 52),
                    (7, 49, 5, 41),
                    (9, 44, 10, 42),
                    (5, 34),
                ],
                "e89a67",
            )
            poly([(-1, 34), (-2, 46, 5, 49), (5, 41), (7, 41), (4, 33)], "ffc48a")
            for j in (0, 2):
                line(j, 46, 1 + j, 49, "a96042", 0.8)
            poly([(-8, -3), (-4, -8, 8, -5, 8, 6), (7, 33), (-6, 35)], dark)
            poly([(-9, 1), (-5, -8, 3, -4, 3, 3), (2, 31), (-5, 32)], light)
            line(-6, 28, 6, 27, "f68640", 2.3)
            line(-3, 4, 4, 1, "872327", 1.5, 0.58)


def pants(a, b, c, near):
    # Curves taper from the seat to the ankle. A shared round joint fills the knee.
    shade = "1b2a44" if near else "131f33"
    glint = "43516a" if near else "27394c"
    for j, (p0, p1, r0, r1) in enumerate([(a, b, 20, 14), (b, c, 14, 10)]):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        d = hypot(dx, dy)
        h = d if not j else d - 6
        with move(*p0, rot=degrees(atan2(-dx, dy))):
            dot(0, 0, r0, shade)
            poly(
                [
                    (-r0, -1),
                    (-r0 - 2, 0.47 * d, -r1, h),
                    (r1, h),
                    (r0, 0.51 * d, r0, -1),
                ],
                shade,
            )
            poly(
                [
                    (r0 - 6, 1),
                    (r0 - 2, 0.55 * h, r1 - 4, h - 3),
                    (r1, h),
                    (r0, 0.47 * h, r0, -2),
                ],
                glint,
            )
            if j:
                line(-9, h - 3, 9, h - 3, glint, 4)
                line(-8, 7, 3, 13, glint, 2)
            else:
                poly([(-14, 18), (-12, 33, -17, 36)], glint, 0.75, 2)


def shoe(q, i):
    a, b, k, phase, rot = foot(q, i)
    with move(a, b, rot=rot):
        poly([(-33, -26), (-19, -26), (-17, -11), (-32, -9)], "ffdea0")
        line(-32, -20, -20, -20, "c14b30", 1.7)
        poly(
            [
                (-38, -4),
                (-36, -17),
                (-30, -13, -24, -14),
                (-17, -18),
                (-6, -11),
                (5, -11, 6, -4),
                (2, -1),
                (-34, -1),
            ],
            "602c27" if i else "3c2331",
        )
        poly([(-38, -7), (-13, -4, 5, -6), (4, -1.7), (0, 0), (-37, 0)], "f6d5a2")
        line(-34, -12, -29, -8, "bb6741", 2.4)
        for j in range(3):
            line(-19 + 4 * j, -14 + j * 1.3, -20 + 4 * j, -11 + j * 1.3, cream, 1.8)


def walk(t):
    q = step_at(t)
    x, y = pelvis(q)
    gait = -cos(pi * (q - 0.066))
    tilt = 4.2 + 0.97 * cos(tau * (q - 0.11))
    for i in [0, 1]:
        a, b, k, u, d = foot(q, i)
        if u < 1.19:
            oval(a - 14, b + 2, 30, 4, "532f29", 0.51 * (1 - E(1, 1.16, u)))
    with move(x, y, 1.32, rot=tilt):
        sleeve(gait, False)
    for i in [0, 1]:
        shoe(q, i)
        pants(*joints(q, i), i)
    with move(x, y, 1.32, rot=tilt):
        jacket(
            t,
            True,
            gait,
            9 + 1.5 * sin(tau * q) - 8 * E(19.8, 21.2, t) * (1 - E(22.6, 23.73, t)),
            True,
        )
