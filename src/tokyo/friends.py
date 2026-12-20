"""Two friends. The prop and each grip are driven by one local transform."""

from blossom import *
from sumida import fireworks
from keyaki import winter
from ochre import gold, fanleaf, fall


def colors(j, season):
    return (
        (("126c89", "163956"), ("c95845", "953346"))[j]
        if season != "g"
        else (("397d82", "27465a"), ("bd5736", "783442"))[j]
    )


def clothes(t, j, season):
    a, b = colors(j, season)
    poly(
        [
            (-23, 35),
            (23, 35),
            (20, 72, 30, 76, 32, 81),
            (1, 107, -31, 87, -30, 76),
            (-21, 70, -23, 35),
        ],
        vert(52, 87, "d17c5b", "e89267", "fec397"),
    )
    p = path(
        [
            (-28, 65),
            (-108, 82, -105, 119, -121, 277),
            (131, 281),
            (100, 131, 111, 84, 32, 66),
            (15, 92, -15, 92, -28, 65),
        ]
    )
    draw(p, lin(-112, 117, 93, 87, b, a, b))
    with clip(p):
        if season == "f":
            for n in range(16):
                x = -97 + 45 * (n % 5)
                y = 115 + 47 * (n // 5) + 11 * sin(2 * n)
                bloom(x, y, 13, "ffd5a4" if j else "a2d4d4", "ffbf62", 32 * n)
                dot(x + 13, y + 8, 3, ivory)
            curve([(-35, 67), (-14, 107, 67, 136)], "ffbb87" if j else "92cada", 18)
            curve([(43, 72), (30, 112, -56, 158)], ivory, 16)
            curve([(56, 78), (34, 120, -49, 167)], a, 5)
            rect(
                -86,
                177,
                175,
                60,
                lin(-67, 190, 79, 198, "cf6b27", "ffdb62", "e28a33"),
                1,
                4,
            )
            rect(-86, 203, 176, 4, "ffebba")
        elif season == "p":
            poly([(-38, 63), (-13, 83, 0, 88), (-17, 112), (-54, 79)], ivory)
            poly([(38, 63), (13, 83, 0, 88), (17, 112), (54, 79)], ivory)
            for y in range(112, 261, 31):
                dot(0, y, 3.6, "ffde99")
                dot(-1, y - 1, 1.6, "fff7e0")
            for q in range(45):
                dot(
                    -94 + q % 9 * 25,
                    95 + 34 * (q // 9) + 9 * (q % 2),
                    1.45,
                    "fff3e3",
                    0.58,
                )
        else:
            line(3, 103, 8, 252, b, 4)
            for y in range(126, 259, 39):
                for x in (-12, 23):
                    dot(x, y, 4.5, "e1ae5d")
            for side in [-1, 1]:
                with move(0, 0, side, 1):
                    poly([(17, 158), (77, 102), (44, 95), (54, 72), (33, 72)], a)
                    curve([(17, 158), (77, 102), (44, 95)], "ffd586", 1, 0.45)


def scarf(j, t, season):
    c, d = (
        (("efd6b4", "df9d77") if j else ("abdace", "60a8b4"))
        if season == "w"
        else (("f4b953", "ce722e") if j else ("ebe3bd", "bfa477"))
    )
    k = 1 if season == "w" else 0.75
    with move(0, 80, 1, k):
        with move(31 if j else -39, 11, rot=(-1 if j else 1) * (8 + 3 * sin(t * 2.12))):
            rect(-17, 0, 35, 136, lin(-16, 44, 16, 35, d, c), 1, 8)
            for yy in [84, 96, 114]:
                rect(-17, yy, 35, 4, "fff4dc", 0.8)
            for n in range(8):
                line(-14 + 4 * n, 133, -14 + 4 * n, 143, c, 2.1)
        poly(
            [
                (-64, -27),
                (-75, -16, -72, 15, -50, 18),
                (1, 33, 46, 21, 66, 11),
                (81, -18, 61, -32, 58, -27),
                (12, 2, -33, 1, -64, -27),
            ],
            vert(-16, 26, c, c, d),
        )
        curve([(-64, -18), (-68, 8, 11, 19, 59, -11)], d, 4, 0.58)
        curve([(-62, -11), (-63, 4, -2, 15, 38, 2)], ivory, 2, 0.68)


def rig(t, j, season, grin, tilt, look=0, fluff=False, yaw=0, pitch=0):
    clothes(t, j, season)
    with move(rot=tilt):
        if j:
            face(
                1,
                t,
                0,
                look,
                grin,
                True,
                False,
                0.09 if season != "f" else 0.38,
                yaw,
                pitch,
            )
        else:
            head(t, 0, False, look, grin)
        if fluff:
            oval(-42, -67, 10, 5, "23152b", 0.37, 0, 1)
            petal(-43, -69, 0.85, -31, "fff9e3")
    if season in ("g", "w"):
        scarf(j, t, season)


def lens(x, y, k):
    with move(x, y, k):
        dot(0, 0, 33, "502f2b")
        dot(0, -2, 32, lin(-29, -12, 24, 18, "fcedce", "978479", "f7dec4"))
        dot(0, -2, 29, lin(-17, -12, 27, 12, "4c4851", "152038"))
        ring(0, -2, 25, "998676", 1.6)
        dot(0, -2, 21, rad(3, 5, 20, "3d6f82", "203760", "11162a"))
        dot(0, -2, 11, "141323")
        oval(-6, -10, 7.8, 4.6, "efeed2", 0.79)
        dot(6, 3, 3, "89d8d5")


def device(k=0.94):
    with move(sc=k):
        for x in (-42, 41):
            rect(x - 10, -37, 21, 13, "625449", 1, 3)
            for q in range(6):
                rect(x - 8 + 3 * q, -36, 1, 9, "fbdcaf")
        rect(-65, -32, 130, 73, "623836", 1, 11)
        rect(-64, -34, 128, 72, vert(-30, 39, "fff5da", "cda673"), 1, 10)
        rect(-61, -31, 122, 24, "ffefc9", 1, 7)
        rect(-63, -11, 126, 42, "95523a", 1, 3)
        rect(21, -31, 25, 16, "4e3e38", 1, 4)
        rect(26, -28, 15, 9, "21404c", 1, 2)
        line(30, -22, 39, -27, "79aca7", 2)
        dot(-44, -20, 4, "e17440")
        dot(-44, -21, 2, "ffc070")
        for i in range(38):
            line(-52 + 2.8 * i, 28, -51 + 2.8 * i, 28, "ffdfa2", 0.85, 0.86)
        lens(-3, 4, 1)


def phone():
    rect(-35, -64, 70, 133, "6e2633", 1, 12)
    rect(-34, -66, 68, 131, lin(-38, -42, 39, 55, "ff9d68", "d73d3e", "a02339"), 1, 12)
    rect(-30, -62, 33, 32, "bc3736", 1, 8)
    for q in (-22, -8):
        dot(q, -51, 7.2, "442339")
        dot(q - 1, -52, 4.9, "182239")
        dot(q - 2, -53, 1.7, "f0e8c9")
    dot(-22, -38, 4.5, "ffe2ad")
    bloom(1, 3, 13, "ffe4a2", "ffac36")


def wrist(shoulder, elbow, tip, cols):
    c, d = cols
    x, y = tip
    X, Y = elbow
    seg(shoulder, elbow, lin(*shoulder, X, Y, c, d), 56)
    curve(
        [
            (shoulder[0] * 1.15, shoulder[1] - 6),
            (X * 1.18, (shoulder[1] + Y) * 0.5, X * 1.12, Y + 6),
        ],
        c,
        3,
        0.53,
    )
    ang = degrees(atan2(y - Y, x - X))
    L = hypot(x - X, y - Y)
    with move(X, Y, rot=ang + 90):
        # The sleeve overlaps the lower forearm. Local negative y points to the device.
        f = -L + 24
        poly(
            [(-14, f + 7), (-10, -L - 7), (10, -L - 7), (14, f + 7)],
            lin(-14, -L, 15, f, "cb7757", "ffd5a7", "e48f67"),
        )
        dot(0, 0, 27, d)
        poly(
            [
                (-27, 4),
                (-29, f * 0.59, -23, f),
                (22, f),
                (23, f * 0.5, 27, 1),
                (21, 20, -18, 25, -27, 4),
            ],
            lin(-28, 0, 24, 5, d, c, d),
        )
        curve([(-20, 5), (-19, f * 0.54, -12, f)], "ffefcb", 1.3, 0.2)
        rect(-23.5, f - 4, 47, 18, vert(f - 4, f + 14, c, d), 1, 5)
        line(-20, f - 3, 20, f - 3, "eec792", 2.15, 0.89)
        line(-20, f + 1, 20, f + 1, "ffe1b6", 0.9, 0.66)
        for n in (-1, 1):
            dot(17 * n, f + 7, 1.8, "e4aa62")


def pad(x, y, length, r, angle):
    # One bent, foreshortened phalanx. Offset cuticle, half-tone at joint.
    with move(x, y, rot=angle):
        L = length
        p = [
            (-3, 2),
            (-3, -0.76 * r, 2, -r, L * 0.32, -0.88 * r),
            (L * 0.74, -0.83 * r, L, -r, L + 0.4, -0.09 * r),
            (L + 0.8, r * 0.78, L - 3, r, L * 0.57, 0.92 * r),
            (L * 0.12, 1.25 * r, -2, r, -3, 2),
        ]
        poly(p, "b5624a", 0.77, 1.35)
        poly(p, vert(-r, r, "fff0ca", "ffd3a6", "ed9e78"))
        oval(L - 5, -0.19 * r, min(3.5, L * 0.28), r * 0.48, "ffead0", 0.91)
        curve(
            [(L * 0.38, -0.63 * r), (L * 0.27, -r * 0.17, L * 0.34, 0.25 * r)],
            "d58a69",
            0.7,
            0.81,
        )


def grip(sign, h, reach):
    isphone = h < 45
    dy = (15 if sign == 1 else -5) if isphone else (5 if sign == 1 else 0)
    with move(sign * h, dy, -sign, 1):
        # Near palm covers the metal edge only where the fingers hook around it.
        poly(
            [
                (-14, 16),
                (-16, 1, -10, -7, -4, -7),
                (4, -4, 4, 11, 6, 19),
                (9, 30, 3, 40, -6, 38),
                (-15, 36, -15, 24, -14, 16),
            ],
            lin(-15, 3, 6, 31, "efa372", "ffd4a5", "ea8e64"),
        )
        if isphone:
            if sign < 0:
                fingers = [
                    (-8, -1, 22, 5.4, -14),
                    (-9, 9, 24, 5.3, -8),
                    (-8, 18, 21, 5.1, -6),
                    (-7, 26, 16, 4.4, -3),
                ]
            else:
                fingers = [
                    (-8, 1, 23, 5.3, -17),
                    (-9, 10, 26, 5.5, -9),
                    (-8, 19, 23, 5.0, -3),
                    (-7, 27, 17.2, 4.2, 5),
                ]
        elif sign < 0:
            fingers = [
                (-10, -1, 24, 6.5, -6),
                (-10, 10, 24, 6, -2),
                (-8, 20, 19, 5.1, 8),
            ]
        else:
            fingers = [
                (-7, -2, 23, 5.6, -11),
                (-10, 8, 26, 5.7, -8),
                (-9, 18, 24, 5.3, -4),
                (-6, 27, 19, 4.7, 1),
            ]
        for f in reversed(fingers):
            pad(*f)


def placement(t, season, j, snap):
    if j:
        d = e(t, 53.715, 55.41)
        x = 7 * sin(2 * t) - 9 * (1 - d)
        y = 254 - 148 * d + 2 * sin(t * 2.5)
        h = 34
        angle = -10 * (1 - d) + 2.3 * sin(t * 2.6) * d
    else:
        d = e(t, 5.78, 8.37) if not snap else {"p": 0.21, "f": 0.02, "g": 0.65}[season]
        x = -3 * d + 3 * cos(t * 1.72)
        y = 133 - 111 * d + 1.1 * sin(t * 3.1)
        h = 59
        angle = 3.2 * (1 - d) * cos(t * 1.65)
    return x, y, h, angle, d


def held(t, season, phone_mode=False, snap=False):
    j = int(phone_mode)
    a, b = colors(j, season)
    x, y, h, angle, d = placement(t, season, j, snap)
    sn = sin(angle * pi / 180)
    cs = cos(angle * pi / 180)
    for side in (-1, 1):
        v = 27 + ((15 if side == 1 else -5) if j else (5 if side == 1 else 0))
        u = (h + 6) * side
        tip = (x + u * cs - v * sn, y + u * sn + v * cs)
        elbow = (
            side * ((81 if j else 97) + 17 * d) + x * 0.29,
            max(y + 79, 179 - 47 * d) + (9 if side == 1 else 0),
        )
        wrist((side * 82, 113), elbow, tip, (a, b))
    with move(x, y, rot=angle):
        for side in (-1, 1):
            with move(side * h, 0, -side, 1):
                oval(-5, 14 + (j * side * 12), 10, 23, "e59469")
                line(-9, 7, 10, -15, "ffc086", 11)
        if j:
            phone()
        else:
            curve([(-58, 11), (-107, 76, -67, 154, -74, 245)], "532c2e", 5)
            curve([(-58, 11), (-107, 76, -67, 154, -74, 245)], "b9744c", 2)
            device(0.965)
            for xx in (-55, 55):
                ring(xx, 1, 3, "eab575", 1.7)
        for side in (-1, 1):
            grip(side, h, 21 if j else 25)
        if not j:
            # Rest the index on the release while raising the camera.
            f = e(t, 7.64, 8.34) if not snap else 0.15
            rect(-46, -40 + 1.4 * f, 12, 5, "574740", 1, 2)
            p = [
                (-72, 1),
                (-78, -15, -68, -31, -58, -36),
                (-53, -41, -44, -46 + 2 * f, -39, -44 + 2 * f),
                (-32, -43 + 2 * f, -33, -36 + 2 * f, -39, -35 + 2 * f),
                (-53, -32, -61, -24, -61, -12),
                (-61, -4, -62, 0, -65, 0),
                (-69, 0, -71, 0, -72, 1),
            ]
            poly(p, "b3684c", 0.75, 1.4)
            poly(p, lin(-70, -23, -57, -14, "ffdfb8", "ffcf99", "e79567"))
            oval(-40, -40.9 + 2 * f, 4.4, 2.6, "fff2d8")
            curve([(-60, -35), (-54, -36, -53, -30)], "cf875e", 0.93)
            curve([(-68, -25), (-62, -26, -60, -22)], "d99570", 0.98)


def uchiwa(t):
    with move(107, 147, rot=20 + 9 * sin(3.7 * t)):
        line(0, 23, 0, -70, "e2a255", 8)
        p = path(
            [
                (0, -43),
                (-41, -41, -66, -65, -64, -100),
                (-56, -165, 52, -165, 64, -104),
                (66, -68, 38, -43, 0, -43),
            ]
        )
        draw(p, vert(-155, -39, "fff4c6", "f7c987", "f3a260"))
        draw(p, "b45037", 1, 3)
        with clip(p):
            for j in range(-9, 10):
                line(0, -33, j * 12, -145, "c37944", 1, 0.62)
            with move(0, -95, 0.49):
                goldfish(0, 0)
            for n in range(3):
                ring(29 + 6 * n, -110 - 8 * n, 3.4, ivory, 1.2)
        line(-12, 3, -13, 28, "ffbd8d", 19)
        oval(-7, -5, 12, 18, "e18e69")
        for i in (3, 2, 1, 0):
            pad(-8, -17 + 7.3 * i, 17 - abs(i - 1) * 1.8, 4.1, -12 + 3 * i)
        line(-15, 2, -13, -8, "ffbf8e", 9)
        with move(-13, -8, rot=-24):
            pad(-1, 0, 13, 4.9, -4)
        line(-15, 30, -28, 77, "922e45", 44)
        line(-15, 30, -28, 77, "bb4350", 38)
        line(-31, 22, 5, 29, "ffbc7d", 3)
        bloom(-22, 51, 11, "ffcb7a", "fff1cb")


def focus(t, a=1):
    for dx in (-1, 1):
        for dy in (-1, 1):
            with move(800 + 697 * dx, 450 + 356 * dy, -dx, -dy):
                curve([(78, 0), (0, 0), (0, 61)], "16233a", 7, 0.35 * a)
                curve([(78, 0), (0, 0), (0, 61)], "fff6dc", 4, 0.98 * a)


def enter_tower(t):
    # Feet are below the frame. Drive the body and shoulder arc from the same two steps.
    step = e(t, 52.71, 54.56)
    settle = e(t, 54.1, 54.83)
    travel = 1 - step
    phase = TAU * (t - 52.92) / 0.91
    weight = (1 - settle) * e(t, 52.76, 53.13)
    k = 2.33 + 0.13 * step
    x = 1081 + 862 * travel + 14 * settle + 5 * cos(t * 1.76) + 3 * weight * sin(phase)
    y = (
        445
        + 16 * travel
        + weight * (7 * cos(2 * phase) + 2 * sin(phase))
        + 2.8 * cos(t * 2.66)
    )
    tilt = weight * (1.11 * sin(phase - 0.44) - 2)
    return x, y, k, tilt


def portrait(s, t, j=1, snap=False):
    if s == "p":
        river(t, True)
    elif s == "f":
        fireworks(t, True)
    elif s == "g":
        gold(t, True)
    else:
        winter(t, "close")
    if s == "w":
        with fog(e(t, 52.75, 53.98)):
            bokeh(t, 61)
    else:
        bokeh(t, 39)
    if j:
        v = {
            "p": e(t, 10.34, 12.89),
            "f": e(t, 30, 32.13),
            "g": e(t, 43.8, 46),
            "w": e(t, 53.61, 55.25),
        }[s]
        x = {"p": 948, "f": 754, "g": 944, "w": 1052}[s] + 9 * sin(t * 2)
        y = 444 + 4 * cos(t * 3.66)
        k = 2.95 if s != "w" else 2.46
        tilt_yaw = dict(
            p=(-4, -0.31, 0.64), f=(-8, -0.93, 1), g=(12, 0.26, 0.18), w=(-9, -0.15, 0)
        )[s]
        turn, yaw, pitch = tilt_yaw
        turn = 3 + (turn - 3) * v
        if s == "p":
            turn = -4 * v + 4 * sin(t * 1.31)
        grin = 0.56 + dict(p=0.30, f=0.22, g=0.43, w=0.31)[s] * v
        glance = dict(p=-0.7, f=-0.87, g=0.23, w=0.02)[s] * v
        if s == "f":
            x += 130 * v
            k = 2.54
        if s == "g":
            x -= 94 * v
            k = 2.69
        if s == "w":
            x, y, k, lean = enter_tower(t)
            turn += lean
            yaw = -0.15
            glance = -0.5 * (1 - v) + 0.02 * v
        with move(x, y, k):
            rig(t, j, s, grin, turn, glance, s == "p" and t > 11.82, yaw * v, pitch * v)
            if s == "f":
                uchiwa(t)
            if s == "w":
                held(t, s, True)
        if s == "p" and t <= 11.82:
            h = e(t, 9.62, 11.82)
            a = turn * pi / 180
            xx = x + k * (-43 * cos(a) + 69 * sin(a))
            yy = y + k * (-43 * sin(a) - 69 * cos(a))
            petal(
                xx + 262 * (1 - h) + 66 * sin(2 * pi * h),
                yy - 383 * (1 - h),
                k * 0.85,
                -31 + turn + (1 - h) * (-241 + 79 * sin(pi * h)),
                "fff9e3",
            )
    else:
        if snap:
            x, y, k, tilt, sm, glance = {
                "p": (823, 398, 2.68, 12, 0.96, 0.07),
                "f": (503, 429, 2.18, -6, 0.8, 0.92),
                "g": (788, 425, 2.93, -9, 0.87, -0.21),
            }[s]
            with move(x, y, k):
                rig(t, 0, s, sm, tilt, glance)
                held(t, s, False, True)
        else:
            x = 643 + 36 * cos(1.1 * t)
            with move(x, 396 + 6 * cos(t * 3.4), 2.59):
                rig(t, 0, s, 0.69, 4 - 4 * e(t, 5, 8), 0.07)
                held(t, s, False, False)
    if s == "p":
        petals(t, 15, True)
    if s == "g":
        fall(t, 22, 1.2)
        if j:
            v = e(t, 42.58, 46.18)
            fanleaf(
                1366 - 637 * v**2 + 77 * sin(6 * v),
                -40 + 1092 * v,
                1.56,
                202 * v - 63,
                0.69 + 0.32 * cos(v * 10),
            )
    if s == "w":
        with fog(e(t, 52.75, 53.87)):
            motes(t, 1, 39)
    else:
        motes(t, 1, 39)
