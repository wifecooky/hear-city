"""Paired look-backs. The printed photographs use the actual exposure frame."""

from friends import *
from keyaki import *


def tea(t):
    u = t - 39.75
    with camera(1 + 0.089 * e(u, 0, 3.0)):
        rect(0, 0, 1600, 900, vert(0, 918, "d2995c", "d5a471", "a35f41"))
        r = random.Random(994)
        for i in range(8):
            x = 213 * i
            line(x, 0, x, 900, "764329", 5, 0.7)
            line(x + 7, 0, x + 7, 900, "ffe5a2", 2, 0.6)
            for j in range(35):
                xx = x + r.uniform(14, 182)
                yy = r.uniform(-30, 923)
                curve(
                    [(xx, yy), (xx - 15, yy + 96, xx + 14, yy + 197, xx - 5, yy + 312)],
                    r.choice(["8b3d23", "ffdc98"]),
                    r.uniform(1, 5),
                    0.19,
                )
        for j in range(73):
            x = r.uniform(0, 1600)
            y = r.uniform(-20, 900)
            if abs(x - 799) > 393 or abs(y - 450) > 264:
                oval(x + 7 * sin(1.6 * t + j), y, 74, 44, "673225", 0.14, 0, 16)
        with move(997, 160, rot=14):
            rect(-73, -113, 191, 334, "67332a", 0.56, 26)
        with move(990, 138, 2.53, rot=14):
            phone()
        with move(315, 701, rot=-14):
            curve(
                [
                    (-146, -14),
                    (-172, 107, -193, 263, 60, 276),
                    (188, 276, 238, 67, 155, -21),
                ],
                "562e2d",
                21,
            )
            rect(-181, -74, 387, 207, "632f1c", 0.45, 28)
            device(2.93)
        for j, (x, y, sg) in enumerate([(484, 268, -1), (1181, 616, 1)]):
            with move(x, y, sg, 1):
                dot(20 * sg, 25, 188, "693125", 0.42)
                dot(0, 0, 188, rad(-87, -116, 326, "fff6da", "edd098", "ffecba"))
                ring(0, 0, 179, "a04133" if j == 0 else "276278", 4)
                oval(142, 2, 45, 29, "c38148", 1, 19)
                oval(142, -7, 45, 29, "fff1d5", 1, 17)
                dot(8 * sg, 10, 136, "b78354")
                dot(0, 0, 137, "fffae4")
                dot(0, 0, 123, "9f532e")
                dot(
                    0,
                    0,
                    117,
                    rad(-51, -24, 171, "cc9158", "c98243", "8f441f", "efb876"),
                )
                curve([(104, 24), (37, 167, -163, 41, -61, -86)], "fed6a5", 4)
                with move(0, -7, 0.94, rot=j * 25 - 10):
                    poly(
                        [
                            (0, 81),
                            (-72, 12, -98, -21, -53, -46),
                            (-30, -61, -11, -48, 0, -24),
                            (22, -73, 92, -45, 74, 1),
                            (67, 23, 39, 40, 0, 81),
                        ],
                        "fff0c6",
                    )
                    for n in range(4):
                        curve(
                            [
                                (-95 + n * 10, -14 + n * 18),
                                (-26 + n * 5, 12 + n * 15, -7, 84),
                            ],
                            "e8a363",
                            2.8,
                        )
                for n in range(9):
                    p = (n / 9 + 0.32 * u) % 1
                    glow(
                        23 * sin(t * 2 + n) - 32 * p,
                        -39 - 222 * p,
                        48,
                        "fff6df",
                        0.27 * sin(pi * p),
                        1.22,
                    )
        for i, (x, y, k) in enumerate(
            [
                (130, 422, 1.84),
                (1486, 252, 1.62),
                (743, 804, 1.43),
                (871, 675, 1.23),
                (182, 239, 1.72),
            ]
        ):
            fanleaf(x, y, k, i * 106 - 61)
        p = e(u, 0.04, 1.72)
        q = e(u, 1.72, 2.039)
        settle = sin(pi * q)
        xx = 873 - 133 * p + 43 * sin(TAU * p) - 8 * q
        yy = -93 + 570 * p - 4 * settle
        angle = 441 * p + 6 * settle
        with move(xx + 47 - 42 * p, yy + 59 - 52 * p, rot=angle):
            oval(0, -60, 78, 46, "522637", 0.3 * p, 0, 3 + 13 * (1 - p))
            curve([(0, -2), (4, 49, 32, 82)], "683a2a", 4, 0.33 * p)
        fanleaf(xx, yy, 2.42, angle, 0.95 - 0.53 * sin(pi * p) ** 2 - 0.13 * settle)
        glow(703, 172, 805, "ffcf6f", 0.31)
        motes(t, 1, 61)


def pair_pose(t, j):
    s = 2 * j - 1
    q = e(t, 61.19 + 0.13 * j, 64.68 + 0.08 * j)
    approach = sin(pi * q)
    phase = TAU * (t - 61.43 - 0.175 * j) / 1.09
    x = 800 + s * (530 - q * (315 - 6 * j)) + s * approach * 3.4 * sin(phase)
    y = 494 + j * 24 + 3.1 * cos(t * 2.48 + s) + 6.2 * cos(2 * phase) * approach
    lean = -s * (1 + 11 * q) + 0.93 * approach * sin(phase)
    return x, y, q, lean


def two(t):
    winter(t, "close")
    bokeh(t, 48)
    for j in (0, 1):
        s = 2 * j - 1
        x, y, q, lean = pair_pose(t, j)
        grin = 0.65 + 0.335 * e(t, 64.12 + 0.25 * j, 65.42 + 0.2 * j)
        with move(x, y, 2.39):
            rig(t, j, "w", grin, lean, -s * (1 - q) * 0.79)
    motes(t, 1, 39)


exposure = {"p": 13.375, "f": 32.875, "g": 46.125, "w": 66.0}
mark = {"p": "春", "f": "夏", "g": "秋", "w": "冬"}
label = {"p": "目黑川", "f": "隅田川", "g": "神宫外苑", "w": "六本木"}


@lru_cache(8)
def frame(s, her=True):
    def snap():
        if s == "w":
            two(exposure[s])
        else:
            portrait(
                s,
                exposure[s] if her else {"p": 6.04, "f": 30.62, "g": 44.72}[s],
                int(her),
                not her,
            )

    return plate(1600, 900, snap)


def print_photo(s, u):
    # The frame at the shutter is the live composition, right to the lower
    # edge. Leave room for the caption as the print comes into view.
    duration = {"p": 1.25, "f": 1.375, "g": 1.375, "w": 1.5}[s]
    settle = e(u, 0, duration)
    pull = e(u, 0, 0.71 if s != "w" else 0.79)
    angle = -1 if s in "fp" else 1
    drift = angle * (1.31 * pull + 0.61 * settle)
    scale = 1 - 0.158 * pull - 0.024 * settle
    rect(0, 0, 1600, 900, vert(0, 844, "2b2844", "5e393f", "1d2441"))
    bokeh(exposure[s] + u, 57)
    with move(800 + angle * 3.5 * settle, 450 + 3 * settle, scale, rot=drift):
        rect(-819, -477, 1668, 991, "151125", 0.31 * pull, 10)
        rect(-835, -494, 1670, 988, "fff3d9", 1, 8)
        height = 900 - 31 * pull
        blit(
            frame(s),
            -800,
            -450 - 8 * pull,
            1600,
            height,
            src=sk.Rect.MakeXYWH(0, 0, 1600, height),
        )
        with move(-0.5 * (73 + 47 * len(label[s])), 39 * (1 - pull)):
            rect(0, 427, 51, 50, "c43526", 1, 5)
            text(mark[s], 25, 465, 40, ivory, True, 1, True)
            text(label[s], 73, 469, 47, "503137", False, 1, True)


def picture(s, t):
    u = t - exposure[s]
    if u < 0:
        if s == "w":
            two(t)
            for j in range(3):
                a = u + 3 - j
                if 0 < a < 0.96:
                    with (
                        move(198, 196 - 18 * e(a, 0.14, 0.94)),
                        fog(e(a, 0, 0.09) * (1 - e(a, 0.6, 0.91))),
                    ):
                        dot(0, 0, 55, "15223a", 0.68)
                        ring(0, 0, 54, ivory, 3)
                        text(str(3 - j), 0, 26, 75, ivory, True)
        else:
            portrait(s, t)
        focus(t, (e(t, 61.55, 62.19) if s == "w" else 1) * (1 - e(u, -0.105, 0)))
    else:
        print_photo(s, u)
    # Brief exposure lift centred on the shutter; save the dark sky and
    # reflections. The afterglow recedes as the white paper appears.
    if -0.09375 < u < 0.272:
        rise = e(u, -0.09375, 0.023)
        decay = 1 - e(u, 0.023, 0.272)
        intensity = rise * decay
        gain = {"p": 0.265, "f": 0.150, "g": 0.25, "w": 0.182}[s]
        rect(0, 0, 1600, 900, "fff3de", gain * intensity)
        glow(760, 382, 938, "fff7db", 0.20 * intensity, 0.78)


def album(t):
    u = t - 56.5
    rect(0, 0, 1600, 900, vert(0, 900, "0d1f41", "455c80", "413555", "172747"))
    bokeh(t, 109)
    glow(751, 431, 920, "be9570", 0.51)
    with camera(1.035 - 0.035 * e(u, 0.34, 4.3)):
        for j in [0, 1]:
            y = 245 + 391 * j
            a = e(u, 0, 0.41) if not j else e(u, 0.94, 1.58)
            with move(144, y), fog(a):
                if not j:
                    device(1.46)
                else:
                    phone()
            for i, s in enumerate("pfg"):
                delay = i * 0.121 if not j else 1.41 + i * 0.76
                b = e(u, delay, delay + 0.61)
                if b < 0.01:
                    continue
                x = 477 + 427 * i
                with (
                    move(
                        x,
                        y + 68 * (1 - b),
                        0.86 + 0.14 * b,
                        rot=3.5 * sin(i * 3.71 + j * 4.18),
                    ),
                    fog(b),
                ):
                    rect(-198, -148, 411, 339, "120d29", 0.47, 6)
                    rect(-206, -166, 412, 338, "fff2d6", 1, 5)
                    blit(
                        frame(s, not j),
                        -193,
                        -153,
                        386,
                        277,
                        src=sk.Rect.MakeXYWH(
                            (47 if s == "f" else 206)
                            if j
                            else (197 if s == "f" else 267),
                            7,
                            1228,
                            881,
                        ),
                    )
                    text(mark[s], -3, 162, 35, "7a4030", True, 1, True)
        for k in range(54):
            line(85 + k * 27, 440, 97 + k * 27, 440, ivory, 1.7, 0.56)
    if u < 0.49:
        with fog(1 - e(u, 0, 0.44)):
            portrait("w", t)
    if u > 4.57:
        with fog(e(u, 4.57, 5.25)):
            two(t)
            focus(t, e(t, 61.55, 62.19))
