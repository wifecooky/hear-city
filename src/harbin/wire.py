from design import *


def late_sun(t, x):
    k = bell(t, 38.65, 0.49)
    glow(x, 343, 334, "ffd568", 0.48 + 0.26 * k)
    for n in range(11):
        a = n * 36 + 9
        with move(x, 343, rot=a):
            poly([(-4, 12), (0, -278 - n * 6), (8, 29)], "fffdd3", 0.34 * k)
    glow(x, 353, 799, "fffdb1", 0.47 * k, 0.055)
    for n, z in enumerate([0.37, 0.61, 0.88, 1.35, 1.7]):
        sx = lerp(x, 800, z)
        sy = lerp(342, 505, z)
        dot(sx, sy, [17, 23, 7, 41, 59][n], "ffe0a4", 0.14 * k)


def glints(t, off):
    r = R(825)
    for j in range(105):
        x = r.uniform(70, 2118) - off
        y = r.uniform(297, 414)
        c = r.choice(["ffe3ac", "ffa057", "ffbb92"])
        f = 0.5 + 0.46 * sin(t * 1.73 + j * 24)
        dot(x, y, 2.23, c, f)
        glow(x, y, 16, c, f * 0.65)
    for j in range(36):
        xx, yy = r.uniform(216, 2178) - off, r.uniform(504, 764)
        d = r.uniform(48, 182)
        curve([(xx, yy), (xx + d * 0.36, yy - 3, xx + d, yy - 16)], "ffefd4", 1.4, 0.51)


def frost(t, xx, s):
    with clip(path([(xx - 66, -91), (xx + 66, -91), (xx + 66, 52), (xx - 66, 52)])):
        a = (t - 33) * 1.428
        for k in range(2):
            q = -109 + 112 * sin(a * 0.55) + k * 93
            poly(
                [(xx + q, -93), (xx + q + 23, -93), (xx + q - 21, 52), (xx + q - 47, 52)],
                "fff5e0",
                0.085,
            )
        for k in range(12):
            x = xx - 64 + 12 * k
            y = 45 + 2 * sin(k * 4.4)
            dot(x, y, 3.2 + 1.7 * cos(3 * k), "fff6e9", 0.41)
            if k % 3 == 1:
                flake(x, y - 2, 8, "ffe8c8", 0.69, k)
        for k in range(4):
            a = 0.85 + 0.22 * sin(t * 0.91 + k)
            glow(xx + 48 * s, 57 - 27 * k, 45, "fff3d1", 0.22 * a)


def hardware(x, y, z, t):
    with move(x, y, z, rot=0.91 * sin(t * 1.56)):
        line(-22, 43, -3, 24, "9e969b", 3)
        line(-22, 72, 39, 102, "0c1636", 8)
        line(-17, 71, 44, 101, "a2a5ae", 2)
        dot(-22, 65, 8, "23223a")
        dot(-22, 65, 3, "d0c7af")
        for s in [-1, 1]:
            rect(68 * s - 20, 95, 40, 9, "142744", 1, 6)
            rect(62 * s - 17, 94, 35, 3, "b09e89", 1, 4)


def course(t):
    a = t - 33
    return 0.52 * sin(a * 2.02) + 0.96 * exp(-a * 0.87) * cos(a * 3.8) - 0.56 * bell(a, 5.29, 0.72)


def rollers(t, hero):
    return (t - 33) * degrees((72 if hero else -137) / ((1 if hero else 0.58) * 12))
