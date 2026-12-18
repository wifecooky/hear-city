from pyro import display, bloomlight
from ride import *
from promenade import promenade
from framing_park import *


def farbank():
    rect(0, 0, 1600, 900, vert(0, 626, "070e32", "0b235a", "184985", "ad669a", "ffb064"))
    g = R(11)
    for k in range(200):
        dot(
            g.uniform(0, 1600), g.uniform(0, 471), g.uniform(0.5, 2.1), "eaffff", g.uniform(0.24, 1)
        )
    for x, c in [(211, "ff9372"), (749, "6343f4"), (1289, "00cdff")]:
        glow(x, 448, 721, c, 0.42, 0.71)
    with move(0, 285, 1, 0.38):
        distant(1703, 503, 39, True)
    rect(0, 462, 1600, 438, vert(462, 918, "08366e", "435297", "5265bb", "122462", "22678b"))
    for j in range(79):
        x = j * 20
        c = g.choice(["ffbd73", "ff7441", "9cdbfd"])
        dot(x, 463, 3, c)
        glow(x, 463, 20, c, 0.49)
        oval(x, 491, 5, 24, c, 0.44, 0, 3)
    for j in range(16):
        with move(j * 108, 486, 1, 0.64):
            curve([(0, 0), (45, -69, 67, -66, 108, 0)], "ffb472", 4)
            line(0, 0, 108, 0, "ffeb9b", 7)
            for k in range(4):
                line(24 * k + 12, -21 - 16 * sin(0.87 * k), 24 * k + 12, 0, "fc9e5c", 3)
            rect(-6, 2, 12, 26, "362466")
    with move(-29, 366, 1, 0.31):
        forest(1777, 538, 73, True)
    rect(0, 532, 1600, 382, vert(527, 927, "29418e", "6c6db0", "1e4576", "234696"))
    for j in range(6):
        x = j * 303
        c = palette[j]
        glow(x, 584, 165, c, 0.63, 2)


def plaza():
    # Prism lights on a radial promenade. Each block casts a short colored pool.
    g = R(672)
    with clip(path([(0, 675), (2200, 675), (2200, 905), (0, 905)])), move(758, 719, 1, 0.286):
        for r, c, w in [
            (692, "254e9c", 0),
            (658, "5cfdff", 9),
            (601, "f0f4ff", 16),
            (546, "9f8afe", 31),
            (454, "b6f6fa", 19),
            (313, "fff099", 6),
        ]:
            dot(0, 0, r, c, 0.91, w)
        for j in range(14):
            with move(0, 0, rot=j * 360 / 14):
                rect(-22, 0, 44, 891, "8a85da")
                line(-23, 22, -23, 876, cream, 6)
                line(23, 22, 23, 876, cream, 6)
        flake(0, 0, 513, "97e4fd", 0.9, 30)
    poly(
        [
            (997, 684),
            (1112, 623, 1317, 619, 1454, 607),
            (1702, 596, 2081, 623, 2220, 574),
            (2220, 701),
            (997, 701),
        ],
        vert(599, 700, "82c1da", "3e76ae", "235692"),
    )
    curve(
        [(1035, 672), (1198, 612, 1309, 624, 1454, 607), (1702, 596, 2081, 623, 2220, 574)],
        "baf3ff",
        3,
        0.81,
    )
    for k in range(23):
        x = g.uniform(1180, 1920)
        y = g.uniform(630, 665)
        c = g.choice(palette)
        oval(x, y + 3, 38, 6, "13245a", 0.71, 0, 2)
        tower(x, y, g.uniform(21, 51), g.uniform(36, 103), c, g.choice([1, 0]))
        glow(x, y, 38, c, 0.72, 2)


def icetree(x, y, z, t):
    with move(x, y, z):
        glow(0, -245, 311, "77ffff", 0.63)
        for n in range(4):
            oval(0, 9 - n * 12, 212 - n * 23, 51 - n * 5, "3470c9")
            oval(
                0, 6 - n * 12, 211 - n * 23, 50 - n * 5, ["79dffd", "ffdd7f", "ec9bec", "92f7ff"][n]
            )
        glow(0, 20, 221, "ffb555", 0.5, 0.57)
        for j in [5, -5, 4, -4, 3, -3, 2, -2, 1, -1, 0]:
            h = 475 - 32 * abs(j)
            x = j * 13
            col = palette[(abs(j) + 1) % 6]
            y = -17 - abs(j) * 6
            with move(x, y):
                p0 = j * 19
                p1 = j * 27
                sh = [
                    (-14, 0),
                    (p0 * -0.11, -0.42 * h, p0, -h * 0.82),
                    (p1, -h),
                    (p0 + 24, -h * 0.78),
                    (p0 * -0.03, -h * 0.27, 15, 0),
                ]
                poly(sh, vert(-h, 0, "fff7d7", col, "234997", col, "fff2b9"))
                curve(sh, "e2ffff", 3.1, 0.88)
                with clip(path(sh)):
                    for k in range(20):
                        line(-199, -21 * k, 211, -21 * k, "fffdae", 1.8, 0.92)
                glow(p1, -h + 27, 70, col, 0.72)
                d = 0.5 + 0.47 * sin(t * 2.86 + j * 0.52)
                glow(p0 * d, -h * d, 39, "fff8d1", 0.78, 2.7)
                line(0, -17, p1, -h, "deffff", 1.3, 0.26 * d)
                star(p1, -h, 12 + 4 * sin(j + t * 3), cream)
        flake(0, -310, 57, "fff0a8", 1, t * 2)
        glow(0, -311, 97, "fff6c9", 0.62)


def vista(t):
    h0 = 523 + 3 * sin(24)
    plate(farbank)
    if t < 62.77:
        with move(0, 523 + 3 * sin(24) - 62 - 450 * 1.473, 1.473):
            plate(dusk, alpha=1 - E(t, 60, 62.77))
    display(t)
    dx, dy, lens = projector(t)
    with move(dx, dy, lens):
        # The sloping shoreline is distant. All hard edges on the square,
        # including the paths and cast shadows, share a single transform.
        rect(0, 675, 1600, 245, vert(675, 899, "3568af", "122553", "285c9e"))
        plate(plaza, w=2199, h=900, x=-PAN)
        wx, wy, r = WHEEL
        oval(wx, wy + 1.30 * r, 151, 10, "101942", 0.55, 0, 2)
        giantwheel(wx, wy, r, t)
        with move(PALACE_X - 923 * PALACE_Z, PALACE_Y - 551 * PALACE_Z, PALACE_Z):
            with move(0, 1108, 1, -0.59):
                with move(0, -378):
                    plate(palace, w=2200, h=570, alpha=0.12)
            rect(0, 549, 2200, 58, vert(549, 606, ("294d8b", 0.73), ("567ebb", 0)))
            plate(palace, w=2200, h=570, k=1.89)
            for j in range(23):
                v = sin(t * 2.3 + j * 14)
                x = 923 + 88 * (j - 10)
                glow(x, 524, 137, palette[j % 6], 0.19 + 0.11 * v, 1.4)
                star(x, 467 + 23 * sin(j * 15), 7 + 6 * v, cream, 0.89)
            glow(923, 450, 381, "66fff8", 0.22, 0.71)
            sparkle(t, 0)
            for j in range(12):
                glow(91 + 176 * j, 550, 131, palette[j % 6], 0.75 * E(t, 60, 62), 1.31)
        xx, yy, zz = SCULPTURE
        oval(xx, yy + 28, 191, 35, "13255a", 0.58, 0, 4)
        icetree(xx, yy, zz, t)
        promenade(t, 1)
    bloomlight(t)
    if t < 63.09:
        with move(0, 834 * E(t, 60, 63.06)):
            track(t, h0)
    with move(dx, dy, lens):
        for j in range(24):
            x = (176 * j - 138) % 1593
            star(x, 726 + 111 * cos(j * 8.6), 7 + 5.7 * cos(3 * t + j * 7), cream, E(t, 61, 63.5))
    a = E(t, 64.68, 66.01)
    if a > 0.001:
        glow(800, 167, 591, "0a153a", 0.96 * a, 0.49)
        with move(789, 182 + 18 * (1 - a), 1.015 - 0.015 * a):
            title("听见哈尔滨", 0, 0, 139, a, True, 6, "fff2c4")
            rect(381, -104, 46, 86, "c83216", a, 5)
            for n, c in enumerate("冰城"):
                text(c, 404, -70 + n * 35, 33, snow, True, a, True)
            sub = E(t, 65.19, 66.49)
            title("一江冰，一座城", 0, 83, 42, sub, False, 6, "fff6dd")
            for j in [-1, 1]:
                line(j * 189, 68, j * 278, 68, "ffd588", 2, sub)
    snowing(t, 116, amt=0.67 * E(t, 60, 64.5))
    rect(0, 0, 1600, 900, "07142c", E(t, 70.51, 72))
