"""Layered autumn panorama from the north wall of Nanjing."""

from swift import *
from river import roof, clouds, rail, hall, riverside, pathy
from cast import *


def hill(x, y, w, h, color, k=0):
    pts = []
    for i in range(119):
        v = i / 118
        z = sin(v * pi) ** 1.65 * (
            0.83
            + 0.081 * cos(11 * v + k)
            + 0.109 * sin(v * 22 - k)
            + 0.037 * sin(v * 44 + k)
            + 0.016 * cos(v * 130)
        )
        pts.append((x + v * w, y - z * h))
    poly(pts, color)


def leafball(x, y, r, i, pal=("304646", "6d6b3b", "b48c38", "ffa635")):
    g = random.Random(i)
    with move(x, y, r / 65):
        oval(0, 3, 60, 51, vert(-33, 46, pal[2], pal[0]))
        for j in range(31):
            a = g.random() * 6.28
            di = 48 * sqrt(g.random())
            v = sin(a) * di * 0.74
            x1 = di * cos(a)
            r1 = g.uniform(10, 25)
            dot(
                x1,
                v,
                r1,
                pal[min(3, max(0, round(1.3 - v / 24 + 0.5 * g.uniform(-1, 1))))],
            )
            if j % 2:
                for z in range(3):
                    oval(
                        x1 + r1 * cos(z * 3),
                        v - r1 * 0.84 + r1 * sin(z) * 0.46,
                        4.2,
                        2.3,
                        "f4dc82",
                        0.5,
                    )


def scape():
    g = random.Random(73)
    for j in range(42):
        x = g.uniform(-90, 1650)
        w = g.uniform(22, 73)
        y = g.uniform(320, 410)
        if 945 < x < 1410:
            continue
        rect(x, y, w, 438 - y, "86acac")
        rect(x, y, 0.44 * w, 438 - y, "55939c", 0.75)
        for y0 in range(int(y) + 5, 425, 8):
            line(x, y0, x + w, y0, "eaf5d5", 1, 0.55)
    # stepped tower and the long aerial of Zifeng
    with move(692, 409, 1.2):
        line(11, -304, 11, -180, "365972", 3)
        poly(
            [
                (-23, 0),
                (-22, -211),
                (12, -235),
                (19, -232),
                (21, -181),
                (34, -168),
                (34, 0),
            ],
            lin(-34, 0, 34, 0, "284f6e", "4d8a99", "325777"),
        )
        poly([(-22, -211), (12, -234), (12, -26), (-22, -73)], "c4d9c5", 0.81)
        poly(
            [(-36, -144), (-12, -123), (-11, -64), (-27, -55), (-28, -13), (-36, -10)],
            "38688a",
        )
        poly([(-23, -77), (34, -143), (34, -112), (-20, -45)], "6994a4")
        for j in range(32):
            z = -20 - j * 6
            line(-21, z, 18, z - 7, "2b6380", 1.4, 0.68)
        for j in range(3):
            line(2 + 6 * j, -224, 2 + 6 * j, -19, "f7e8be", 1.2, 0.72)
        for x, y in [(-51, -99), (58, -121)]:
            rect(x - 21, y, 35, -y, "6998a4")
            rect(x, y, 15, -y, "518091")
            for j in range(-y // 7):
                rect(x - 20, y + j * 7, 33, 1, "b4cabe")


def temple(x, y, s):
    with move(x, y, s):
        rect(-65, -420, 130, 430, "a04d30")
        for i in range(7):
            yy = -i * 57
            ww = 164 - 9 * i
            with move(0, yy, ww / 143, 0.84):
                rect(-71, -80, 142, 87, "eda946")
                rect(-35, -70, 70, 69, "ffd878")
                for v in [-52, -18, 17, 51]:
                    rect(v - 9, -48, 18, 42, "452e2d", 1, 8)
                    rect(v - 5, -42, 10, 37, "b85b30")
                for h in range(-3, 4):
                    rect(h * 21 - 3, -68, 6, 68, "8e3024")
                for q in [-4, -15]:
                    rect(-84, q, 168, 6, "6f3127")
                    rect(-85, q, 170, 2, "ffde82")
                for u in range(-7, 8):
                    rect(u * 11, -20, 3, 19, "8f2924")
                roof(0, -59, 240, 53 if i < 6 else 82, 0)
                curve([(-121, -87), (-96, -32, 101, -38, 121, -87)], "e2b24c", 2)
        line(0, -464, 0, -541, "7e4434", 4)
        for i in range(8):
            y = -458 - i * 8
            oval(0, y, 14 - i * 1.2, 5.5, "b2622d")
            oval(0, y - 2, 13 - i * 1.2, 3, "ffce61")
        dot(0, -537, 6, "ffe585")


def minihall(x, y, s):
    with move(x, y, s):
        rect(-153, -112, 306, 118, "ffb933")
        for i in range(-3, 4):
            rect(i * 41 - 14, -93, 29, 89, "973721")
        for i in [-2, 2]:
            rect(i * 40 - 13, -93, 31, 84, "512936")
        rect(-158, -12, 316, 18, "cc642e")
        roof(0, -105, 412, 79, 0)
        roof(0, -55, 397, 59, 0)


@lru_cache(2)
def lake(back=False):
    def gen():
        rect(0, 0, 1600, 900, vert(0, 445, "4899b1", "8ad5cd", "ffebba", "ffcf84"))
        glow(1111, 160, 305, "fff7be", 0.82)
        dot(1111, 160, 67, "fff8d1")
        clouds(2, False)
        for k in range(4):
            hill(
                -540 + k * 355,
                454,
                1412,
                240 + 40 * sin(k * 43),
                ["9ec9c3", "aacac3", "89bdba", "8abcb1"][k],
                k + 1,
            )
        if not back:
            scape()
        else:
            hill(486, 445, 1484, 337, vert(150, 435, "52869a", "8ec0aa"), 3)
        hill(472, 454, 1223, 113, "549a91", 0.82)
        rect(-30, 418, 1660, 490, vert(412, 844, "a9d8ca", "52afae", "146974"))
        for i in range(3):
            xx = 1134 + i * 179
            yy = 494 + i * 26
            oval(xx, yy, 136, 11, "447769")
            for j in range(25):
                dot(xx + j * 9 - 104, yy - 4, 10 + 7 * cos(j * 18), "5f9369")
            if i == 1:
                minihall(xx, yy, 0.2)
        g = random.Random(3112)
        for i in range(320):
            x = g.random() * 1600
            y = g.uniform(454, 904)
            line(
                x,
                y,
                x + g.uniform(3, 54),
                y,
                "ffe6ad" if i % 4 == 0 else "267f8b",
                g.uniform(1, 3),
                0.42,
            )
        if back:
            return
        for z in range(30):
            leafball(z * 32, 476 + 45 * sin(z * 0.25), 76 + 19 * sin(z), z + 3)
        temple(365, 503, 0.73)
        for j in range(8):
            minihall(j * 105 - 62, 510 + j % 3 * 52, 0.58 + 0.15 * (j % 3))
        for j in range(25):
            leafball(j * 43 - 120, 612 + 58 * sin(j * 0.58), 65 + 25 * cos(j), j + 12)
        for j in range(10):
            leafball(j * 95 - 45, 740, 155, j + 131)
        for j in range(13):
            leafball(j * 94 - 45, 880, 135, j + 19)
        for j in range(4):
            leafball(1470 + j * 96, 865 + 45 * cos(j), 140, j + 101)
        for j in range(8):
            xx = 974 + j * 52
            leafball(xx, 464 + 29 * sin(j * 0.6), 44, 38 + j)

    return plate(1600, 900, gen)


def ripple(t):
    for j in range(86):
        f = (j * 11.21) % 1
        x = 1136 + f * 453 + 22 * cos(t * 1.83 + j * 0.3)
        y = 511 + 247 * (0.5 + 0.5 * cos(44.4 * j)) + (x - 1400) * 0.08
        a = 0.39 + 0.36 * sin(4 * t + j)
        oval(x, y, 5 + 6 * f, 2, "fff5c8", a)
    for x, y, k in [(1355, 599, 0.83), (1495, 650, 1.12), (1137, 533, 0.64)]:
        with move(x + t * 7, y + 2 * sin(2 * t + x), k):
            oval(0, 7, 33, 4, "296777", 0.55)
            poly([(-32, -4), (30, -4), (17, 6), (-18, 6)], "fff0c8")
            rect(-20, -13, 34, 11, "c56332", 1, 7)
            line(-27, -5, -57, 2, "f3f0c5", 2)
            line(-29, -3, -46, -7, "fff4cb", 2)


# Perspective on a widening parapet, far edge to foreground
def wallpoint(f, j, r=0):
    return 991 - 162 * f - 543 * f * j + 57 * sin(
        f * 4.1
    ) * f, 444 + 516 * f - 91 * f * j - r * f


def wallroad(t):
    def patch(a, b, c, d, col):
        poly([a, b, c, d], col)

    steps = [0.031] + [
        1 / (1 + (k + 0.57 - 4.3 * t) * 0.157)
        for k in range(173, -29, -1)
        if 1 + (k + 0.57 - 4.3 * t) * 0.157 > 0.26
    ]
    p = wallpoint
    for m, j in [(-1, 1)]:
        patch(p(0, m), p(0, j), p(3, j), p(3, m), "ac967c")
    for u, v in zip(steps, steps[1:]):
        if v < 0.03:
            continue
        # Surface tone belongs to each stone, and warms gradually as it enters the sun.
        row = round((1 / u - 1) / 0.157 + 4.3 * t - 0.57)
        light = e(u, 0.05, 0.84)
        block = mix("9a8a78", "d2b795", light)
        patch(p(u, 1), p(u, -1), p(v, -1), p(v, 1), block)
        if v > 0.115:
            for k in range(8):
                start = k - 0.5 * (row % 2)
                a = 1 - max(0, start) / 3.5
                b = 1 - min(7, start + 1) / 3.5
                if a <= b:
                    continue
                tone = sin(7 * row + 35.32 * k) * 0.052 + 0.05
                col = mix(block, "332d35", tone)
                patch(p(u, a), p(u, b), p(v, b), p(v, a), col)
                seg(p(u, a), p(v, a), "806d60", 1.18 * v, 0.63)
                if v > 0.31:
                    seg(p(u, a), p(u, b), "ffe1a2", 2.67 * v, 0.56)
                    for j in range(4):
                        seed = k * 23 + j * 2.4 + row * 0.57
                        stone = lerp(u, v, 0.53 + 0.37 * sin(62 * seed))
                        along = lerp(a, b, 0.55 + 0.29 * cos(22 * seed))
                        seg(
                            p(stone, along),
                            p(stone, along - 0.019),
                            "543938",
                            1.36 * v,
                            0.18,
                        )
        seg(p(u, 1), p(u, -1), "6b605a", 0.36 + 1.25 * v, 0.69)
        # Cast shadows of the inward merlons.
        if row % 2 == 0:
            poly([p(u, -0.91), p(u, -0.65), p(v, -0.64), p(v, -0.91)], "352d42", 0.15)
        poly([p(u, -0.91), p(u, -0.77), p(v, -0.77), p(v, -0.91)], "2f2f42", 0.14)
    for u, v in zip(steps, steps[1:]):
        # outer face to the right
        patch(
            p(u, -1),
            p(u, -1, -426),
            p(v, -1, -426),
            p(v, -1),
            vert(448, 877, "6a7c6b", "484848"),
        )
        for sg in (1, -1):
            z = sg * 0.91
            patch(p(u, z), p(u, z, 73), p(v, z, 73), p(v, z), "626864")
            patch(p(u, z, 73), p(u, sg, 73), p(v, sg, 73), p(v, z, 73), "cfbb91")
            for h in range(2):
                seg(p(u, z, 23 + h * 23), p(v, z, 23 + h * 23), "434a46", 2 * v)
            if int(round((1 / u - 1) / 0.157 + 4.3 * t - 0.57)) % 2 == 0:
                patch(p(u, z, 72), p(u, z, 128), p(v, z, 128), p(v, z, 72), "707367")
                patch(
                    p(u, sg, 128), p(u, z, 128), p(v, z, 128), p(v, sg, 128), "d1c59c"
                )
                patch(p(v, z, 72), p(v, z, 128), p(v, sg, 128), p(v, sg, 72), "514d46")
                for h in (89, 104, 119):
                    seg(p(u, z, h), p(v, z, h), "4b4c45", 1.4 * v)
        if v > 0.081:
            for k in range(13):
                seg(p(u, -1, -k * 28), p(v, -1, -k * 28), "363837", 1.8 * v, 0.67)
                if k % 2:
                    seg(p(u, -1, -k * 28), p(u, -1, -k * 28 - 28), "3a4542", v * 2)


def swoop(t):
    x = -222 + 167 * t + 508 * (1 - exp(-1.05 * t)) + 447 * e(t, 5.18, 7.02)
    y = seq(t, (0, 232), (1.5, 462), (2.43, 492), (4.23, 293), (5.6, 317), (7, 48))
    return x, y


def panorama(t):
    # Carry the same camera, paving stones, and water through the journal insert.
    forward = t
    decel = 5.51
    span = 1.89
    if t > decel:
        k = clamp((t - decel) / span)
        t = decel + span * (k - 0.5 * k * k)
    u = e(t, 0, 7.3)
    rect(0, 0, 1600, 900, vert(0, 870, "4899b1", "b0d8b5", "7e8f6e"))
    with move(800, 450, 1.18 - 0.094 * u, rot=-1.55 * sin(0.9 * t)):
        with move(-866 + 63 * u, -431 - 17 * u):
            blit(lake(), 0, 0)
            ripple(forward)
            wallroad(t)
    t = forward
    x, y = swoop(t)
    wingbeat = 0.68 * (
        1 - e(t, 1, 1.8) + e(t, 3.0, 3.55) - e(t, 4.1, 4.65) + e(t, 5.6, 6)
    )
    swallow(
        x,
        y,
        0.41 + 0.21 * sin(pi * t / 7),
        t * 6 / 7,
        15 * cos(1.02 * t) - 7,
        0.65 + 0.29 * cos(t * 1.5),
        wingbeat,
        glide=0.17,
    )
    label("明城墙", "台城段", t, 6.2)


def extra(k, x, y, s, t, d=1, night=False, speed=61, grade=0):
    if x < -100 or x > 1800:
        return
    with move(x, y, s * d, s):
        tone = ["766286", "af3f3c", "253850", "884235", "206776", "92576b", "d37c37"][
            k % 7
        ]
        shade = mix(tone, "251c39", 0.49)
        stride = clamp(0.41 * speed / s, 30, 45)
        u = t * speed / (2 * stride * s) + k * 0.381
        swing = cos(u * TAU)
        oval(0, 1, 39, 5, "240d28", 0.34)
        for j in range(2):
            dx, l, r = feet(u + j * 0.5, stride)
            yy = -7 + dx * grade * d + l * 0.34
            knee = (dx * 0.5 + 3 - 0.33 * l, -31 + 0.19 * l)
            p = "322139" if j else "1f2132"
            seg((0, -57), knee, p, 15)
            seg(knee, (dx, yy - 3), p, 13)
            with move(dx, yy, rot=r + degrees(atan2(grade * d, 1))):
                rect(-7, -5, 23, 11, p, 1, 5)
                line(-5, 5, 14, 5, "e7b276", 1.7)
        with move(0, 1.83 * cos(u * 2 * TAU)):
            if night and k % 3 == 0:
                line(21, -109, 44, -96, shade, 12)
                line(46, -96, 46, -79, "f9b947", 2)
                lantern(46, -65, 0.25, t, 1)
            else:
                seg((10, -108), (16 - 19 * swing, -77), shade, 12)
            poly(
                [(-29, -48), (-23, -102), (-22, -133, 20, -135, 23, -111), (30, -48)],
                lin(-29, 0, 25, 0, shade, tone, mix(tone, "ffb976", 0.25)),
            )
            line(-25, -54, 27, -54, "fcd684", 1.8, 0.64)
            with move(0, -147, rot=3 * swing):
                dot(3, 1, 22, "efb186")
                dot(24, 3, 3, "edaf83")
                dot(17, 0, 2.1, "301f31")
                poly(
                    [
                        (-15, 19),
                        (-25, 11, -31, -21, -7, -26),
                        (10, -30, 22, -21, 25, -10),
                        (14, -7, 9, -9, 6, -11),
                        (4, -2, 0, 16, -15, 19),
                    ],
                    "292136",
                )
                if k % 2:
                    dot(-21, -19, 11, "2c233b")
                if k % 3 == 0:
                    line(-23, -10, 25, -15, "bb5737", 8)
                    dot(-6, -27, 6, "faaf42")
            rect(-24, -133, 44, 11, "f6b363" if k % 3 else "66b7a1", 1, 6)
            end = (2 + 24 * swing, -72 - 5 * swing * swing)
            elbow = (-3 + 10 * swing, -91)
            dot(*end, 6.6, "efb186")
            seg((-7, -113), elbow, shade, 17)
            seg(elbow, (end[0], end[1] - 4), shade, 14)
            seg((-6, -115), elbow, tone, 12)
            seg(elbow, (end[0], end[1] - 7), tone, 10)
