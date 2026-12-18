from frostlight import *
from places import *

palette = ["4dfaff", "5b8fff", "bb8fff", "ee67ac", "ffcb71", "82ffe4"]


def tower(x, y, w, h, c, kind=0):
    with move(x, y):
        # Facets, vertical lighting and staggered joints of ice blocks
        a = mix(c, "17295e", 0.44)
        b = mix(c, "edffff", 0.61)
        glow(0, -0.67 * h, w * 1.76, c, 0.35)
        poly(
            [(-w / 2, -h), (w / 2, -h), (w * 0.61, 0), (-w * 0.61, 0)],
            lin(-w * 0.5, 0, 0.5 * w, 0, b, a, c, b, a, c),
        )
        rect(-w * 0.4, -h, 0.19 * w, h, vert(-h, 0, ("fff8ff", 0.44), ("fff8ff", 0)))
        n = max(4, int(h / 18))
        for j in range(n):
            yy = -j * h / n
            k = w * (0.595 - 0.096 * j / n)
            line(-k, yy, k, yy, "e0fbff", 1.55, 0.53)
            for m in range(3):
                xx = -k + (m + 0.4 + 0.5 * (j % 2)) * 0.56 * k
                line(xx, yy, xx, yy - h / n, ink, 1, 0.28)
        for j in [-1, 1]:
            line(j * w * 0.515, -h, j * w * 0.616, -5, "fffaf0", 3, 0.86)
            line(j * w * 0.39, -h, j * w * 0.45, -5, c, 5)
        if w > 73:
            for j in [-1, 0, 1]:
                xx = j * w * 0.274
                rect(
                    xx - w * 0.067,
                    -h * 0.79,
                    w * 0.134,
                    h * 0.57,
                    vert(-0.8 * h, 0, "131747", mix(c, "343c98", 0.57)),
                    0.8,
                    6,
                )
                line(xx, -h * 0.75, xx, -h * 0.36, b, 3, 0.83)
        icedetail(w, h, c)
        for yy in (-h, -h + 11, -h * 0.17):
            rect(-w * 0.599, yy, w * 1.198, 8, a)
            rect(-w * 0.603, yy, w * 1.206, 3, "fffed5")
        if kind == 0:
            for n in range(-2, 3):
                rect(w * (n * 0.243 - 0.068), -h - 15, w * 0.136, 15, b)
                rect(w * (n * 0.243 - 0.043), -h - 13, w * 0.042, 11, c)
        else:
            height = w * (1.07 if kind == 1 else 1.53)
            top = -h - height
            for n in range(-3, 3):
                m = (n + 1) * w * 0.2
                poly([(0, top), (n * w * 0.2, -h), (m, -h)], (b, c, a, b, c, a)[n + 3])
                line(0, top, m, -h, "dfffff", 1.5, 0.9)
            line(0, top - 17, 0, top, cream, 2)
            star(0, top - 18, w * 0.096, "fffdc6")
            glow(0, top - 18, 25, "ffdb68", 0.65)


def palace():
    forest(2200, 548, 39, True)
    for n in range(32):
        x = 32 + n * 69
        tower(x, 553, 58 + (n % 3) * 11, 60 + 39 * (n % 4), palette[(n + 2) % 6], n % 2)
    with move(923, 551):
        tower(0, 0, 146, 308, "51ddff", 1)
        for s in (-1, 1):
            tower(s * 107, 0, 76, 279, "9097ff", 2)
            tower(s * 183, 0, 89, 230, "74ffed", 1)
            tower(s * 299, 0, 112, 196, "8587ee", 1)
            tower(s * 399, 0, 87, 110, "53f7ff")
            tower(s * 511, 0, 102, 153, "ffb74c", 1)
            tower(s * 611, 0, 100, 124, "d983d7", 1)
            tower(s * 753, 0, 109, 171, "91a8ff", 2)
            tower(s * 840, 0, 132, 116, "44c1f8")
        rect(-526, -81, 1052, 87, vert(-81, 0, "8bfbff", "2662b5", "c09ef4"))
        for j in range(-18, 19):
            xx = j * 28
            rect(xx - 10, -96, 19, 16, "a2fffc")
            line(xx, -78, xx, 0, "fbeff9", 1, 0.53)
            rect(xx - 6, -62, 12, 47, vert(-68, -13, "ffedf7", "ff9b68"), 0.9, 4)
        for s in [-1, 1]:
            for j in range(4):
                tower(
                    s * (112 + 114 * j),
                    0,
                    58,
                    161 - 18 * j,
                    ("fff099", "ff9fae", "86f8ff", "ab8aff")[j],
                    1,
                )
        tower(0, 0, 164, 139, "55eaff", 0)
        flake(0, -180, 39, "fff4c4")
        glow(0, -181, 86, "fff5db", 0.52)
        for j, col in enumerate(["e4ffff", "5e6ee3", "6edfff", "0a3869"]):
            w = 69 - j * 6
            dot(0, -48, w, col)
            rect(-w, -48, 2 * w, 55, col)
        glow(0, -42, 77, "ffae52", 0.7)
    rect(0, 548, 2200, 14, "99ceef")
    rect(0, 551, 2200, 6, "ffe7bf")


def giantwheel(x, y, r, t):
    with move(x, y, r / 200):
        glow(0, 0, 290, "378dff", 0.32)
        for s in [-1, 1]:
            line(0, 0, 105 * s, 260, "183360", 24)
            line(0, 0, 105 * s, 260, "91dbff", 6)
        for rr, col in [(200, "54cfff"), (187, "fe9bd8"), (168, "6c8df3")]:
            dot(0, 0, rr, col, 0.97, 2.6)
        with move(0, 0, rot=t * 2.44):
            flake(0, 0, 151, "92f6ff", 0.77)
            flake(0, 0, 96, "fffcbd", 0.84, 30)
            for j in range(36):
                with move(0, 0, rot=j * 10):
                    line(0, -22, 0, -199, "ffcde5", 1.4, 0.59)
                    line(-17, -193, 17, -161, "ddfbff", 1.2, 0.83)
                    line(17, -193, -17, -161, "ddfbff", 1.2, 0.83)
                    c = palette[j % 6]
                    dot(0, -198, 4, c)
                    if j % 2 == 0:
                        with move(0, -201, rot=-j * 10 - t * 2.44):
                            rect(-8, -5, 16, 15, "234478", 1, 5)
                            rect(-7, -4, 14, 10, c, 1, 3)
                            glow(0, 1, 24, c, 0.57)
            dot(0, 0, 23, "b4fff6")
            dot(0, 0, 18, "de71b5")
            star(0, 0, 21)
        wheelpods(t)


def dusk():
    sky(1600, 568, True)
    r = R(57)
    for j in range(217):
        x = r.uniform(0, 1600)
        y = r.uniform(0, 500)
        dot(x, y, r.uniform(0.7, 2.3), "f1fcff", r.random() * 0.6 + 0.32)
        if j % 13 == 0:
            star(x, y, r.uniform(4, 10), "fffad2", 0.78)
    glow(790, 388, 1024, "9257f4", 0.53, 0.6)
    glow(1265, 388, 453, "ffb455", 0.71, 0.47)


def park(t, offset):
    plate(dusk)
    giantwheel(1928 - offset, 288, 207, t)
    plate(palace, x=-offset, w=2200, h=570, k=1.89)
    for j in range(23):
        a = sin(t * 2.3 + j * 14)
        x = 923 - offset + 88 * (j - 10)
        glow(x, 524, 137, palette[j % 6], 0.19 + 0.11 * a, 1.4)
        star(x, 467 + 23 * sin(j * 15), 7 + 6 * a, cream, 0.89)
    glow(923 - offset, 450, 381, "66fff8", 0.22, 0.71)
    plate(ice, True, False)
    with move(-offset, 1113, 1, -1):
        plate(palace, w=2200, h=570, k=1.89, alpha=0.245)
    sparkle(t, offset)
    for j in range(19):
        x = (j * 95 - offset * 0.6) % 1630
        c = palette[j % 6]
        glow(x, 560, 74, c, 0.54, 3.87)
        for k in range(8):
            oval(
                x + 14 * sin(k * 3.71 + j), 570 + 1.7 * k * k, 39 - 2 * k, 1.4, c, 0.58 - k * 0.064
            )
