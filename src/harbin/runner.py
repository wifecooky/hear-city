from design import *


def riding(t):
    u = t - 49.5
    tilt = E(u, 0.02, 1.19)
    vibration = E(u, 0.43, 1.72) * (0.72 * sin(29 * t) + 0.74 * sin(17 * t))
    elbow = (-28 - 3 * tilt, -52 + vibration)
    shoulder = (-31 - 44 * tilt, -111 + vibration)
    grip = (44 + 6 * tilt, -69 + 2 * vibration)
    return tilt, vibration, shoulder, elbow, grip


def weighted(t):
    return 0.92 + 2.6 * E(t, 49.91, 51.65)


def sleeve_rider(t, m):
    tilt, j, shoulder, elbow, grip = riding(t)
    curve([shoulder, elbow, grip], "722036", 51)
    curve([shoulder, elbow, grip], "ed3829", 44)
    line(shoulder[0] + 1, shoulder[1] - 17, elbow[0] + 14, elbow[1] - 14, "ff9262", 4, 0.91)
    curve(
        [(elbow[0] - 16, elbow[1]), (elbow[0] - 13, elbow[1] + 14, elbow[0], elbow[1] + 19)],
        "972137",
        3,
    )
    line(grip[0] - 29, grip[1] - 12, grip[0] - 21, grip[1] + 23, "8a1b2e", 14)
    line(grip[0] - 31, grip[1] - 12, grip[0] - 24, grip[1] + 23, "ffb948", 3)
    for y in [3, -4]:
        curve([(240, 13 + y), (178, -44 + y), grip], "282043" if y < 0 else "9c3653", 5)
    m(*grip, -3, True)
    with move(*grip, rot=-7):
        for u in [-9, -3, 3, 9]:
            line(u, 9, u + 2, 14, "880e32", 1.55, 0.9)
        curve([(-8, -11), (8, -17, 19, -8)], "ffc18c", 2.2, 0.75)


def sledspray(t):
    u = t - 49.5
    g = R(941)
    for n in range(55):
        f = (u * 2.49 + g.random()) % 1
        v = g.uniform(131, 251)
        y = -f * (1 - f) * g.uniform(66, 241)
        x = -206 - f * v
        r = g.uniform(0.65, 3.6)
        line(x, y, x + g.uniform(2, 15), y - 1, "eeffff", r, (1 - f) * E(u, 0.18, 1))
    for n in range(15):
        line(-160 + 24 * n, -11, -150 + 24 * n, -13, "fffdcf", 1.85, 0.78)


def helm(t):
    for k in range(3):
        x = -21 + k * 27
        line(x - 3, -97 + 4 * k, x + 5, -90 + 4 * k, "5d1428", 5)
        line(x - 4, -101 + 4 * k, x + 3, -94 + 4 * k, "ffb580", 1.92)
    dot(-57, -19, 21, "461c2e")
    dot(-57, -19, 16, "de2821")
    dot(-57, -19, 10, "9e1c2a")
    curve([(-55, -13), (-38, 41, -8, 54)], "321732", 6)
    poly([(6, -21), (71, -25), (67, -13), (14, -9)], "fb784b", 0.81)
    glow(27, -79, 72, "fff2c0", 0.28 + 0.16 * sin(7 * t))


def passing(t):
    return 139 * (t - 49.5) + 63 * (t - 49.5) ** 2


def gliding(t):
    u = min(7.5, t - 52.5)
    a = u / 7.5
    return 7.5 * (16.75 * a + 11.5 * a * a - 12.25 * a**3) + 3.5 * (
        1 - exp(-max(0, t - 60) * 0.85714286)
    )


def lightpass(t, h, s):
    g = R(930)
    u = t - 52.5
    for k in range(92):
        a = g.uniform(-1.24, 1.24)
        f = (g.random() + s * 0.072) % 1
        if abs(a) < 0.29:
            continue
        x = a * f * 1001
        y = f * (312 + g.random() * 307)
        d = f**1.71
        line(
            800 + x,
            y + h,
            800 + x * (1 + 0.24 * d),
            y * (1 + 0.24 * d) + h,
            "dffbff",
            1.3 + 2 * d,
            0.53 * d,
        )
    for k in range(13):
        when = 6 + 8.4 * k
        a = bell(s, when, 1.92)
        if a < 0.013:
            continue
        for side in [-1, 1]:
            glow(800 + side * 736, h + 356, 394, "ffeac2" if k % 3 else "96faff", 0.29 * a, 1.28)
    glow(800, h + 5, 358, "ffefdb", 0.22, 0.39)
