from design import *


def icedetail(w, h, c):
    # Bubbles, light-scattering planar inclusions, and chipped mortar lines.
    seed = int(h * 713 + w * 151)
    g = R(seed)
    with clip(path([(-w * 0.49, -h + 4), (w * 0.49, -h + 4), (w * 0.59, -4), (-w * 0.59, -4)])):
        for n in range(max(4, int(w * 0.147))):
            x = g.uniform(-0.59, 0.59) * w
            y = g.uniform(-0.92, -0.15) * h
            col = "dbfdff" if n % 3 else "153176"
            poly(
                [
                    (x, y),
                    (x - g.uniform(1, 10), y - h * 0.18),
                    (x + 5, y - h * 0.09),
                    (x + g.uniform(0, 5), y + h * 0.21),
                ],
                col,
                0.15,
            )
            for j in range(3):
                dot(
                    x + g.uniform(-4, 5),
                    y + g.uniform(-12, 15),
                    g.uniform(0.6, 1.42),
                    "edffff",
                    0.76,
                )
        x = w * 0.27
        poly([(-x, -h), (x, -h), (-w * 0.42, -h * 0.21)], "fffafd", 0.15)
        curve([(-0.34 * w, -h + 2), (-0.386 * w, -h * 0.66), (-w * 0.4, -24)], "fffce7", 2.4, 0.61)
        glow(-w * 0.32, -0.69 * h, w * 0.28, "d8ffff", 0.63, h / max(1, w))


def sparkle(t, ofs):
    # Reflected pools of light breathe independently from fixed ice masonry.
    wave = 2.13 * t
    for k in range(17):
        x = 923 - ofs + 87 * (k - 8)
        v = 0.5 + 0.5 * sin(k * 0.92 - wave)
        warm = "ffd486" if k % 4 == 2 else "f3fbff"
        cold = ["c258fb", "78fffd", "41adfb", "ffc778", "ffaed8"][k % 5]
        glow(x, 476, 127, cold, 0.095 + 0.28 * v, 1.53)
        glow(x, 553, 66, cold, 0.28 * v, 3.27)
        p = (t * 0.25 + k * 0.151) % 1
        h = 77 + 96 * ((k * 3) % 7) / 7
        glow(x, 527 - p * h, 57, warm, 0.42 * (sin(p * pi) ** 3), 0.47)
        for j in range(4):
            yy = 583 + j * 19.4 + 8 * sin(k * 7 + j)
            a = 0.4 + 0.28 * sin(t * 2.7 + k + j)
            dx = sin(t * 0.9 + k * 67 + j * 17) * 6
            oval(x + dx, yy, 39 - 7 * j, 1.5 + 1.2 * v, cold, a)


def wheelpods(t):
    for j in range(18):
        with move(0, 0, rot=j * 20 + t * 2.44):
            with move(0, -201, rot=-j * 20 - t * 2.44):
                rect(-8, -6, 16, 3, "ffe99a", 1, 1)
                line(0, -4, 0, 4, "143675", 1.2)
                dot(-3, 2, 1.8, "1a2645")
                line(-3, 3, -3, 5, "1a2645", 2)
                dot(3, 3, 2.1, "183059")
    for j in range(96):
        u = j * tau / 96
        amp = 0.5 + 0.5 * sin(6 * u + 1.9 * t)
        x, y = polar(u, 190)
        dot(x, y, 1.92, "ffec85" if j % 4 else "adf9ff", 0.52 + 0.48 * amp)
        if j % 4 == 0:
            glow(x, y, 12, "ffe083", amp * 0.82)


def lighttower(t, c):
    a = E(t, 46.75, 48.41)
    for j in range(14):
        x = j * 117
        u = E(t, 46.14 + j * 0.11, 46.9 + j * 0.11)
        glow(x, 494, 247, c, u * 0.47 * (1 - a * 0.76), 1.64)
