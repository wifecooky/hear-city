from wire import *
from town import *
from route import cabin_turn, path_y


def sunbank():
    rect(0, 0, 2380, 900, vert(0, 550, "173265", "876494", "ff9364", "fff2bc"))
    dot(1391, 342, 107, "fffbd9")
    glow(1390, 343, 619, "ffda68", 0.83, 0.96)
    glow(1392, 343, 303, "fffce2", 0.89)
    for j in range(14):
        clouds(0, 193 * j, 135 + 116 * sin(j * 31), 450 + 92 * sin(j), "ffd4aa", 0.32)
    with move(0, 106, 1, 0.69):
        distant(2330, 460, 59)
    for j in range(18):
        x = 160 + j * 116
        y = 339 + 25 * cos(16 * j)
        rect(x - 18, y, 36, 100, "87567b", 0.51)
        if j % 5 == 1:
            line(x, y, x, y - 59, "6d5370", 4)
            dot(x, y - 39, 11, "a55552")
            dot(x, y - 57, 4, "ffefac")
        for i in range(4):
            line(x - 14, y + 11 * i, x + 11, y + 11 * i, "ffdd6c", 3, 0.74)
    rect(
        0,
        416,
        2378,
        519,
        vert(417, 906, "c9818c", "f5aca0", "ffdec2", "bfb5d2", "6685ac", "344e86"),
    )
    with move(0, 164, 1, 0.65):
        forest(2375, 419, 28, True)
    line(0, 437, 2380, 437, "e89d7d", 6)
    r = R(72)
    for j in range(453):
        x = r.uniform(-20, 2368)
        y = r.uniform(438, 910)
        w = r.uniform(17, 198)
        s = r.uniform(-6, 5)
        line(
            x,
            y,
            x + w,
            y + s,
            "fff7d6" if j % 2 else "735988",
            r.uniform(0.9, 3.1),
            r.uniform(0.08, 0.41),
        )
    glow(1388, 550, 144, "fff5ae", 0.79, 3.21)
    for j in range(144):
        v = r.random()
        x = 1393 + r.uniform(-1, 1) * v * 181
        y = 439 + v * 371
        oval(x, y, r.uniform(12, 68), r.uniform(0.41, 3.11), "fff9be", 0.74 * (1 - v) + 0.17)
    for j in range(13):
        with move(38 + j * 202, 554 - j * 6, 1, 1, rot=-1.8):
            rect(91, -4, 20, 39, "513e66")
            rect(85, 0, 30, 7, "f1b49b")
            rect(0, -6, 204, 9, "2e2e57")
            line(0, -8, 204, -8, "ffdfac", 3)
            x, y = -104, -9
            for k in range(11):
                xx = k * 20.22
                yy = -9 - 45 * sin(pi * k / 10) ** 0.8
                if k:
                    line(x, y, xx, yy, "393359", 4)
                if 0 < k < 10:
                    line(xx, yy, xx, -7, "423854", 3)
                    line(xx, yy, xx + (20 if k < 5 else -20), -7, "463857", 2.5)
                x, y = xx, yy
            if j % 3:
                dot(30, -12, 4, "ffdc93")
    glow(1392, 446, 535, "ffae61", 0.66)
    for j in [0, 1, 2]:
        with move(291 + j * 335, 468 + 172 * j, 1.1):
            poly(
                [(-560, 0), (382, -24, 626, 38, 622, 51), (-581, 46)],
                "ffe4c2" if j < 2 else "bdc3d4",
            )
            with move(-528, 0, 1, 0.52 + j * 0.24):
                forest(1075, 19, 13 + j, True)


def cable(x):
    u = x - 682
    return 194 - 0.132 * u - u * u * 0.000030


def cabin(t, x, z=1, hero=True):
    y = cable(x) + (0 if hero else 139)
    angle = degrees(atan2(-0.132 - 0.00006 * (x - 682), 1))
    with move(x, y, z):
        with move(0, 0, rot=angle):
            line(-37, 0, 37, 0, "101d36", 14)
            for xx in [-34, 34]:
                dot(xx, 2, 12, "0d152e")
                dot(xx, 2, 8, "a1b6bf")
                with move(xx, 2, rot=rollers(t, hero)):
                    line(-7, 0, 7, 0, "263256", 3)
        with move(0, 0, rot=course(t)):
            line(0, 4, -22, 36, "212742", 14)
            line(-22, 36, -22, 79, "23324a", 14)
            line(-22, 77, 19, 101, "132239", 13)
            line(-20, 39, -20, 73, "ad9798", 3)
            with move(0, 224):
                rect(-167, -127, 334, 264, "1b2842", 1, 53)
                rect(
                    -157,
                    -121,
                    314,
                    246,
                    vert(-120, 120, "fff8d2", "ffa130", "dd351d", "9b1d2d")
                    if hero
                    else vert(-120, 120, "66ffed", "1b77aa", "003359"),
                    1,
                    49,
                )
                rect(-152, -101, 304, 167, "212540", 1, 26)
                for s in [-1, 1]:
                    xx = s * 74
                    rect(xx - 66, -91, 132, 143, vert(-92, 49, "263459", "a4747e", "f4b575"), 1, 14)
                    if hero:
                        with move(xx, -1 + 2 * sin(t * 2.45 + s), 0.521):
                            girl = s == -1
                            rect(-91, 41, 172, 97, "e5301e" if girl else "142b57", 1, 51)
                            head(girl, not girl, False, t, cabin_turn(t, s), 1.9 * sin(t) * s, 1)
                            rect(-68, 53, 137, 24, "ffb436", 1, 8)
                            for k in [-1, 1]:
                                mitt(k * 57, 85, -94, girl)
                    poly(
                        [(xx - 46, -89), (xx - 4, -89), (xx - 66, 4), (xx - 65, -46)],
                        "fff5d7",
                        0.26,
                    )
                    poly(
                        [(xx + 29, -88), (xx + 40, -88), (xx - 41, 42), (xx - 56, 42)],
                        "fff2e4",
                        0.21,
                    )
                    frost(t, xx, s)
                for s in [-1, 1]:
                    line(157 * s, 26, 157 * s, -73, "faa547" if hero else "82ebff", 3.5)
                    for ky in [-86, -27, 53, 78]:
                        dot(145 * s, ky, 2.45, "f7e3ba", 0.9)
                    curve([(122 * s, -122), (150 * s, -111, 154 * s, -87)], "fffce0", 2.3)
                    line(119 * s, 59, 119 * s, 102, "70152c" if hero else "124373", 1.32)
                line(-146, 63, 146, 63, "ffc764", 6)
                rect(-124, -126, 249, 9, snow, 1, 4)
                for s in [-1, 1]:
                    dot(132 * s, 81, 8, "fffed4")
                    glow(132 * s, 81, 36, "ffb02b", 0.89)
                if hero:
                    text("松 花 江 索 道", 1, 104, 27, "fff3cd", True, 1, True)
                else:
                    flake(0, 92, 21, "ffffe6")
                line(-111, 126, 111, 126, "0e1e3d", 8)


def cross_data(t):
    u = t - 33
    spread = E(u, 0.43, 5.62)
    x = 677 + u * 72
    return x, 1.001 + 1.33 * (1 - spread), lerp(x, 800, spread), lerp(cable(x) + 208, 450, spread)


def crossing(t):
    x, z, cx, cy = cross_data(t)
    u = t - 33
    with camera(cx, cy, z):
        off = 86 + u * 47
        plate(sunbank, x=-off, w=2360, k=0.94)
        glints(t, off)
        for j in sorted(range(24), key=lambda j: path_y("riverbank", j)):
            xx = (120 * j + 903) % 2235 - off
            little(xx, path_y("riverbank", j), 0.26 + 0.11 * cos(j * 4.3), t * 0.72, j)
            oval(xx, path_y("riverbank", j), 19, 1.7, "252253", 0.29)
        for j in [139, 0]:
            pts = [(m, cable(m) + j) for m in range(-219, 1910, 32)]
            curve(pts, "15223b", 4 if j else 8)
            curve([(v, q + 3) for v, q in pts], "26334b", 1.2, 0.81)
            if not j:
                curve([(u, y - 4) for u, y in pts], "e0d6c2", 1.83, 0.76)
        cabin(t, 1265 - u * 137, 0.58, False)
        late_sun(t, 1391 - off)
        cabin(t, x)
        hardware(x, cable(x), 1, t)
        for k in range(36):
            h = sin(2.5 * t + k * 312)
            if h > 0.51:
                star(1396 - off + 154 * sin(k * 4), 511 + 182 * sin(k * 2.9), h * 7, "fffcdc", h)
        glow(1392 - off, 396, 272, "ffd489", 0.28 + 0.25 * bell(t, 38.45, 0.48))
    snowing(t, 69, wind=-18, amt=0.63)
    tag(t, 33.27, 39.92, "松花江索道", "往太阳岛", True, 108, 112)
