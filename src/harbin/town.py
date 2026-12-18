from harvest import *
from route import path_y, travel_turn


def visitors(t, x, y, z, tlook=None):
    for g in [False, True]:
        xx, yy, sz, clock, span, glance = walker(t, g)
        a = bell(t, glance, 0.81)
        oval(xx, yy + 3, 110 * sz, 13 * sz, "101839", 0.27, 0, 5)
        for side in (-1, 1):
            dx, dy, *_ = gait(clock, side, span)
            oval(xx + dx * sz, yy + 2, 40 * sz, 4 * sz, ink, 0.38 * clamp((dy + 49) / 42))
        up = E(t, 42.96 + (0.09 if not g else 0), 43.51) * E(t, 44.6, 43.55)
        actor(
            t,
            xx,
            yy,
            sz,
            1,
            g,
            phase=clock,
            span=span,
            look=travel_turn(t, glance, g),
            tilt=-3 - 9 * a - 13 * up,
        )
        breath = sin(t * 2.7 + (0.1 if g else 1.3))
        if breath > 0.21:
            for j in range(4):
                glow(
                    xx + sz * (54 + 12 * j),
                    yy - sz * (357 + 7 * j),
                    sz * (21 + j * 8),
                    "fffdf0",
                    0.19 * (breath - 0.21),
                    0.52,
                )


def lantern(x, y, z, t):
    with move(x, y, z, rot=5 * sin(t * 2 + x)):
        line(0, -116, 0, 122, "642725", 4)
        glow(0, 4, 144, "ff9b38", 0.48)
        for j in range(-3, 4):
            line(j * 2.8, 57, j * 3.42 - 4, 103 - abs(j) * 3, "ffc743", 3)
        rect(-18, -65, 36, 125, "f9ae2b", 1, 5)
        oval(0, 0, 65, 55, rad(-14, 5, 79, "ffbd20", "fe3915", "b80b2f"))
        for j in [-2, -1, 0, 1, 2]:
            curve([(j * 7, -54), (j * 41, 0, j * 7, 54)], "ffc982", 1.6, 0.81)
        rect(-21, 52, 42, 9, "ffbb40")


def vendor_cap(yaw):
    """The frozen-pear seller on the original market backdrop."""
    shade, knit, turn = "122d52", "266088", -0.28
    poly(
        [
            (-64, -23),
            (-67, -64, -46, -95, -11, -93),
            (34, -94, 57, -75, 61, -28),
            (38, -17, -21, -13, -64, -23),
        ],
        lin(-49, -20, 37, -80, shade, knit, mix(knit, "ffefb4", 0.39)),
    )
    for n in range(-4, 5):
        xx = n * 12
        curve([(xx, -39), (xx * 0.95, -71, xx * 0.54 - 8, -88)], shade, 2, 0.47)
    with move(0, -28, rot=-5 * turn):
        rect(-66, -14, 131, 31, vert(-16, 17, knit, shade), 1, 11)
        line(-59, -6, 60, -6, cream, 2.4, 0.86)
        line(-59, 11, 60, 11, cream, 2.2, 0.64)
        for j in range(9):
            x = -55 + j * 14
            poly([(x - 5, 3), (x, -2), (x + 5, 3), (x, 8)], cream, 0.88)
    for j in range(-8, 9):
        line(j * 7, -36, j * 7 - 1, -18, "fff1c3", 0.75, 0.35)
    rect(-46, -43, 15, 25, "a05d37", 1, 3)


def awning(w, seed, words, cap=None):
    hue = ["004c54", "9f332e", "1b4151", "a62b27", "336456"][seed]
    rect(0, 0, w, 392, vert(0, 342, "4b162b", "f08738", "411d2f"))
    for j in range(9):
        rect(j * w / 9 + 2, 4, w / 9 - 5, 268, "fff19b", 0.16)
        rect(j * w / 9, 197, w / 9, 4, "643136")
        if j % 2:
            dot(j * w / 9, 105, 15, "fff5c7")
            glow(j * w / 9, 109, 51, "ffc443", 0.83)
    for j in [24, w - 25]:
        rect(j, 0, 16, 417, "612133")
    rect(9, 268, w - 18, 135, hue)
    rect(4, 248, w - 8, 29, "883032")
    rect(4, 245, w - 8, 8, "f39a46")
    rect(18, 332, w - 40, 3, "fabc4d")
    with move(102 if seed % 2 else 337, 146, 0.76):
        rect(-59, 27, 124, 115, "53425a", 1, 31)
        head(seed % 2 == 0, False, False, 0, -0.28, 5, 0.9, 2, cap=cap)
        rect(-59, 51, 125, 23, "ffac2c", 1, 9)
        line(-38, 90, -98, 100, "64354a", 27)
        line(-87, 88, -122, 61, "362136", 5)
    for j in range(13):
        x = (j + 1) * w / 14
        z = 1 + (j % 3) * 0.12
        if seed == 3:
            for k in range(1 + j % 2):
                y = 221 - 43 * k
                dot(x - 15 * k, y, 26, "342536")
                oval(x - 15 * k - 9, y - 8, 8, 10, "a97e61")
                line(x - 15 * k, y - 23, x - 15 * k + 4, y - 32, "4b1d21", 4)
        elif seed % 2 == 0:
            for k in range(j % 3 + 1):
                oval(x - 11 * k, 228 - 19 * k, 26 * z, 17 * z, "ee7d1f" if k == 0 else "ffbd44")
            oval(x, 221, 21, 8, "ffe481")
        else:
            line(x, 256, x + 13, 121, "f5b756", 4)
            for k in range(5):
                dot(x + 11 - 2 * k, 130 + 21 * k, 12, "dc211e")
                dot(x + 7 - 2 * k, 125 + 21 * k, 3, "ffde95")
    poly(
        [(-17, 0), (38, -89), (w - 38, -89), (w + 20, 0)],
        lin(0, 0, w, 0, hue, mix(hue, "ffb651", 0.28), hue),
    )
    curve([(-22, 3), (35, -91), (w - 30, -91), (w + 22, 3)], snow, 12)
    for j in range(12):
        x = (w + 30) / 12 * j - 15
        rect(x, -3, (w + 30) / 12 + 1, 55, mix(hue, "fff29e", 0.16) if j % 2 else hue, 1, 9)
        rect(x, 33, (w + 30) / 12, 4, "feb849")
    rect(46, -74, w - 92, 88, ink, 1, 15)
    rect(53, -68, w - 106, 74, hue, 1, 7)
    title(words, w * 0.5, -11, 51, 1, True, 10, "fff0a7")


def fair(behind_card):
    sky(2570, 565)
    glow(984, 176, 846, "ffda87", 0.82)
    dot(987, 158, 92, "fff1bc")
    for j in range(6):
        with move(530 * j - 212, 546):
            block(485, int(336 + 58 * sin(j * 2.1)), "b67048" if j % 2 else "b88e5b", 3)
    rect(0, 592, 2610, 318, vert(590, 896, "f4ba90", "ffefd3", "b3c7cc", "7699b5"))
    for j, s in enumerate(["黏豆包", "糖葫芦", "油炸糕", "冻梨", "蛋堡"]):
        with move(12 + j * 501, 258):
            awning(480, j, s, vendor_cap if behind_card and j == 3 else None)
    for x in range(0, 2600, 50):
        f = lambda xx: 45 + 92 * abs(sin(xx * 0.0035))
        line(x, f(x), x + 50, f(x + 50), "7d3128", 4)
        if x % 100 == 0:
            poly(
                [(x, f(x)), (x + 50, f(x + 50)), (x + 20, f(x) + 57)],
                "d94b29" if x % 200 else "eab033",
            )
        dot(x, f(x), 8, "fff098")
        glow(x, f(x), 38, "ffa442", 0.8)
    glow(946, 224, 422, "ffc05b", 0.6)


def steam(x, y, z, t, k=4):
    with move(x, y, z):
        for j in range(k):
            for m in range(7):
                u = (t * 0.46 + m / 7 + 0.21 * j) % 1
                a = sin(u * pi) ** 1.4
                xx = (j - (k - 1) * 0.5) * 63 + sin(t * 3.6 + u * 6 + j) * 34 * u + 12 * u * u
                glow(xx, -u * 287, 44 + u * 84, "fffcee", 0.45 * a, 1.27)


def market(t):
    elapsed = t - 13
    shift = max(1, 318 + elapsed * 84)
    # The close-up and the wide view used separate market plates.
    plate(fair, t < 9, x=-shift, w=2550, h=900)
    for x0 in [219, 702, 1210, 1718, 2220]:
        lantern(x0 - shift, 94, 0.73, t + 0.07 * x0)
    for j in range(6):
        steam(201 + 485 * j - shift, 504, 0.77, t + j * 0.4)
    for j in sorted(range(9), key=lambda j: path_y("market", j)):
        x = (1627 + 306 * j - 32 * t) % 2480 - shift + 222
        little(x, path_y("market", j), 1.93 + 0.43 * (j % 3), t + j * 0.25, j, -1)
    visitors(t, 598 + (t - 13) * 56, 819, 0.87, 14.6)
    # A tray arranged next to the walking route crosses the near field.
    with move(1674 - elapsed * 129, 879):
        rect(-313, -23, 660, 142, "6c2d1e", 1, 8)
        for j in range(3):
            rect(
                -281 + 64 * j,
                -121 - 42 * j,
                608 - 130 * j,
                147,
                vert(-150, 19, "ffc85c", "924326"),
                1,
                35,
            )
            for k in [1, 19]:
                rect(-284 + 64 * j, -119 - 42 * j + k, 612 - 130 * j, 6, "ffea94")
        oval(0, -205, 187, 48, "f5a236")
        for j in range(9):
            x = -151 + j * 37
            y = -211 + 10 * sin(j * 13)
            oval(x, y, 44, 30, "d9781e")
            oval(x, y - 9, 43, 24, "ffcf58")
        steam(-26, -217, 1.45, t + 0.78)
    snowing(t, 124)
    tag(t, 12.99, 16.37, "红专街早市", "", True, 86, 110)


def bun(t):
    rect(0, 0, 1600, 900, vert(0, 877, "422638", "b65e27", "612e2c", "371932"))
    rng = R(39)
    for j in range(56):
        x = rng.uniform(0, 1600)
        y = rng.uniform(0, 900)
        glow(x, y, 119, "ff9d34", 0.28)
        dot(x, y, rng.uniform(23, 102), "ffda73", 0.22)

    from pastry import delicacy

    delicacy(t, steam)
    glow(766, 409, 1787 * max(0.01, E(t, 18.75, 19.73)), "fffbdf", 0.86 * E(t, 18.75, 19.79))
    tag(t, 16.45, 19.3, "油炸糕", "", True)


from pigeons import flock


def pigeons(t):
    a = t - 19.5
    off = 163
    plate(square, x=-off, w=2100, h=900)
    for j in sorted(range(14), key=lambda j: path_y("square", j)):
        x = 140 + 108 * j - off + (-1 if j % 3 else 1) * 31 * a
        little(x, path_y("square", j), 0.79 + 0.26 * (j % 3), t + 0.41 * j, j, -1 if j % 3 else 1)
    flock(t)
    visitors(t, 658 + 110 * a, 794, 0.704, 21.82)
    lamp(1576, 878, 1.29)
    snowing(t, 112)
    tag(t, 19.82, 24.99, "索菲亚广场", "", True, 101, 135)
    rect(0, 0, 1600, 900, "fff7d7", 0.78 * E(t, 20.06, 19.25))


def fiddle(t, x):
    # Player stands on the balcony directly over the shop sign.
    with move(x, 348, 1.01):
        u = sin(t * pi * 2 - 0.43)
        rect(-148, -149, 298, 203, "572839")
        for j in [-1, 0, 1]:
            rect(j * 85 - 37, -140, 74, 159, vert(-139, 5, "ffde89", "fd8e39"), 1, 19)
            line(j * 85, -137, j * 85, 2, "6a2835", 4)
        glow(0, -49, 162, "ffe781", 0.97)
        for j in [-1, 1]:
            with move(0, 0, j, 1):
                curve([(142, -133), (101, -110, 143, -53), (138, 14)], "9e1f24", 38)
        with move(0, 0, 1, 1, rot=2.3 * u):
            rect(-49, -53, 98, 110, "1e3347", 1, 27)
            with move(-8, -82, 0.5):
                head(False, False, False, t, 0.45, 12, 0.8)
            line(-26, -48, 17, -35, "c62c24", 14)
            curve([(39, -24), (61, 14), (111, -59)], "102a42", 25)
            with move(-6, -34, rot=-13):
                for bx, rx, ry in [(9, 32, 24), (45, 22, 17)]:
                    oval(bx, 3, rx, ry, "4c2331")
                    oval(bx, -2, rx, ry, "bd4c19")
                    curve([(bx - 19, -11), (bx - 6, -28, bx + 14, -15)], "ffc256", 4)
                rect(28, -7, 107, 11, "412336")
                dot(138, -4, 9, "742f29")
                for j in [-9, -1, 6]:
                    line(2, j, 134, j * 0.53, "ffdb93", 1.3)
                rect(20, -14, 5, 26, "ffe6ac")
            rect(91, -83, 20, 34, "ee9859", 1, 9)
            sx = -14 + 26 * u
            sy = -2 - 27 * u
            curve([(-33, -21), (-76, 19 + 12 * u), (sx, sy)], "122943", 23)
            line(sx - 8, sy + 8, sx + 100, sy - 104, "5a211e", 5)
            line(sx - 4, sy + 10, sx + 104, sy - 101, "fff3d2", 2.2)
            dot(sx, sy, 12, "ffbe7d")
        for j in range(-9, 10):
            line(j * 19, 2, j * 19, 84, "53283a", 6)
            dot(j * 19, 41, 6, "e5a43e")
        for j in [0, 81]:
            rect(-183, j, 366, 14, "2a2235", 1, 5)
            rect(-183, j - 2, 366, 5, "ffe8c3")
        for xx in [-173, 173]:
            lantern(xx, -48, 0.46, t + 0.017 * xx)


def avenue(t):
    a = t - 25.5
    off = 40 + a * 126
    plate(boulevard, x=-off, w=2700, h=900)
    fiddle(t, 816 - off)
    for j in sorted(range(12), key=lambda j: path_y("music", j)):
        x = 48 + j * 197 - 32 * a - off
        little(x, path_y("music", j), 1 + 0.32 * (j % 3), t + 0.43 * j, j, -1)
    for x in [214, 762, 1291, 1896]:
        glow(x - off, 536, 214, "ffa643", 0.29)
    visitors(t, 783 + 31 * a, 821, 1.01, 27.25)
    lamp(232 - a * 206, 942, 1.71)
    snowing(t, 162)
    tag(t, 25.45, 29.86, "中央大街", "", True, 102, 131)


def pop_pos(t, side):
    u = t - 30
    lower = E(u, 2.41, 3.16)
    up = E(u, -0.19, 0.81)
    bump = E(u, 0.93, 1.51) * E(u, 2.16, 1.54)
    return (
        800 - side * (298 - 207 * bump + 175 * lower),
        800 - 497 * up + 394 * lower + sin(t * 4) * 14 * side * (1 - bump),
        0.99,
        side,
        8 + 7 * bump,
    )


def sticks(t):
    plate(warming)
    title("马迭尔", 800, 126, 71, 1, True, 19, "ffe9a5")
    for side in [1, -1]:
        pop(*pop_pos(t, side))
    for side in [-1, 1]:
        a = E(t, 31.46, 31.55) * E(t, 31.95, 31.61)
        for j in range(3):
            with move(800, 223, rot=side * (14 + j * 28)):
                line(0, -68, 0, -65 - 42 * a, cream, 5, a)
