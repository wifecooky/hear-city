"""A single view from Tianyu. The camera eases upwards as the lake turns blue."""

from math import exp, sin, atan, degrees
import numpy as np
import film as f
from film import RNG, mix, dot, glow, line, move, oval, poly, rect, vert
from finish import label, seal
import scenes as q
from scenes import gap

# A taller working surface holds the sky above the first composition. All
# water calculations stay in world coordinates, including at subpixel tilt.
HEADROOM = 184
WATER = 354
START = 48.5


def colors(n, warm, cool):
    return [mix(a, b, n) for a, b in zip(warm, cool, strict=True)]


def highlands(k, n):
    # The mountain ridges are registered at both exposures.
    day = ["cf8b72", "ffd293", "ab6973", "f5a678", "74475a", "be725c"]
    blue = ["345d7e", "69979e", "204161", "436982", "112a48", "234761"]
    for j in range(3):
        for palette, alpha in ((day, 1), (blue, n)):
            f.rangeart(
                68 + 37 * j,
                171 + j * 37,
                82 - j * 10,
                *palette[2 * j : 2 * j + 2],
                0 if j < 2 else 0.4,
                x=-170 - k * 1.74 * (j + 1),
                y=111 - j * 5,
                w=2070,
                h=460,
                opacity=alpha,
            )


def sky(u, k, n, sx, mx):
    sun = gap(u, -1.05, 6.12)
    bluehour = gap(u, 1.7, 7.02)
    sy = 192 + 220 * sun
    my = 434 - 400 * gap(u, 3.85, 10.88) - 1.07 * u
    evening = colors(
        bluehour,
        ("3c427a", "8e426e", "f27056", "ffa551", "ffda8a"),
        ("131b42", "403366", "943f69", "ee7861", "fac37b"),
    )
    skycols = colors(n, evening, ("020f29", "0a2347", "164269", "2c637f", "81999a"))
    rect(
        0,
        -HEADROOM,
        1600,
        HEADROOM + 365,
        vert(-HEADROOM, 359, *skycols, pos=[0, 0.32, 0.56, 0.79, 1]),
    )
    # The sun sets behind the range. Only then does the moon rise.
    a = 1 - gap(u, 3.75, 7.13)
    glow(sx, sy, 691, "ff8026", 0.58 * a)
    glow(sx, sy, 263, "ffdf65", 0.78 * a)
    dot(sx, sy, 104, vert(sy - 106, sy + 106, "ffffd7", "ffcd64", "ff8449"), a)
    q.constellations(
        x=-135 + u * 1.12, y=-HEADROOM - 7, w=1880, h=533, opacity=0.92 * n
    )
    rr = RNG(531)
    for j in range(48):
        x = rr.uniform(0, 1591) + u * 1.12
        y = rr.uniform(17, 490) - HEADROOM
        b = (0.63 + 0.37 * sin(u * rr.uniform(0.6, 1.4) + j)) ** 2 * n
        r = rr.uniform(0.68, 1.72)
        glow(x, y, 9 * r, "c1e4ff", 0.37 * b)
        dot(x, y, r, "fff9da", b)
        if j % 5 == 0:
            line(x - 4.8, y, x + 4.8, y, "d2f2ff", 0.74, b * 0.85)
            line(x, y - 4.8, x, y + 4.8, "d2f2ff", 0.74, b * 0.85)
    moon = gap(u, 5.39, 8.98)
    glow(mx, my, 362, "ffe6b4", 0.19 * moon)
    glow(mx, my, 171, "ffebb3", 0.63 * moon)
    dot(mx, my, 84, vert(my - 84, my + 84, "fffff6", "fff8d7", "ffd791"), moon)
    dot(mx, my, 91, "ffeec2", moon * 0.29, 1.15)
    rr = RNG(888)
    for j in range(26):
        x = rr.uniform(-200, 1950) - u * rr.uniform(2, 7)
        y = rr.uniform(-38, 304)
        width = rr.uniform(161, 447)
        h = rr.uniform(4, 15)
        f.cloud(
            x,
            y,
            width,
            h,
            mix("ffd3a5", "bed1d6", n),
            rr.uniform(0.06, 0.29) * (1 - 0.55 * n),
            rr,
        )
    highlands(k, n)
    glow(sx, sy, 339, "ff8536", 0.29 * a)
    glow(sx, 345, 546, "ff8737", 0.23 * bluehour * (1 - n), 0.31)
    # A flock leaves through the last of the daylight.
    f.birds(u * 1.35, 270, 170, 1.04, 8, "301e3b", 1 - gap(u, 4.09, 6.89))


def lake(u, n, sx, mx):
    w = u * 0.52 + 23.2
    day = colors(
        gap(u, 1.65, 7.55),
        ("ffb463", "cd7358", "824356", "3c284b"),
        ("e4986c", "87546a", "4c3b5c", "282543"),
    )
    watercols = colors(n, day, ("4684a0", "124870", "083253", "031732"))
    rect(0, WATER - 1, 1600, 558, vert(WATER, 904, *watercols))
    a = 1 - gap(u, 3.04, 6.89)
    b = gap(u, 5.32, 10.5)
    cx = sx + (mx - 63 - sx) * gap(u, 4.26, 8.82)
    f.water(
        WATER + HEADROOM,
        w,
        cx,
        0.18 + 1.86 * a + 1.21 * b,
        0.21 + 0.49 * n,
        0,
        0.51 + 0.17 * n,
    )
    glow(sx, 345, 288, "ffaf52", 0.28 * a, 1.12)
    glow(mx, 412, 260, "9ccefe", 0.21 * b, 1.64)
    q.shine(w, WATER + 1, sx, 888, True, 1.06 * a, 290)
    q.shine(w * 0.75, WATER + 1, mx - 59, 758, False, 0.91 * b, 192)


def piers(k, u, n):
    # Deck, lamps, moving cars and broken reflections all use the same perspective.
    def axis(p, h=0):
        return 235 + p * 1405, 450 + 119 * p + 242 * p * p + (8.9 + 24 * p) * h

    def pierfoot(p):
        return axis(p, 0.94)[1] + 24 + 55 * p

    def strip(lo, hi, c):
        poly(
            [axis(j / 70, lo) for j in range(71)]
            + [axis(j / 70, hi) for j in reversed(range(71))],
            c,
        )

    for j in range(19):
        p = j / 19
        x, y = axis(p, 0.94)
        r = 5 + 10 * p
        base = pierfoot(p)
        oval(x, base, r * 2.55, 4.1, "101932", 0.69)
        rect(x - r, y - 2, 2 * r, base - y + 2, mix("44314b", "07192b", n))
        rect(x - r, y - 1, 0.73 * r, base - y + 1, mix("d48651", "214359", n))
        rect(x - 1.5 * r, y, 3 * r, 5, "172033")
        for step in range(10):
            a = 1 - step / 10
            yc = base + 1 + 3.6 * step
            xc = x + sin(step * 3 + u * 2.3) * (2.1 + step * 0.63)
            line(xc - r * a, yc, xc + r * a, yc, "0a1633", 3 * a + 0.7, 0.75 * a)
    for lo, hi, c in [
        (0.21, 1.15, "301d37"),
        (0.26, 0.45, "da724b"),
        (-0.42, 0.21, "744663"),
        (-0.38, -0.32, "e8b376"),
        (-0.127, -0.09, "edaa51"),
        (0.18, 0.25, "f9b272"),
    ]:
        strip(lo, hi, mix(c, "14243a" if hi > 0.27 or lo == -0.42 else "c88e55", n))
    for side in (-1, 1):
        for j in range(15):
            p = (
                j / 15 + sin(j * 745 + side) * 0.016 + side * (0.019 * k + 0.009 * u)
            ) % 1
            x, y = axis(p, -0.085 + 0.145 * side)
            z = 0.39 + 0.94 * p
            with move(x, y, z, z, degrees(atan((119 + 484 * p) / 1405))):
                rect(-6, -4, 13, 5, "1b2336", 1, 1.65)
                rect(-4, -6, 8, 3, "2c2235", 1, 0.97)
                dot(side * 6, -2, 1.57, "fff6cc")
                glow(side * 7, -2, 9 + 5 * n, "ffde8a", 0.58 + 0.31 * n, 0.45)
                dot(-side * 6, -2, 1.35, "ff5941")
                glow(-side * 6, -2, 6, "fa5b33", 0.55 * n)
    for j in range(44):
        p = j / 44
        x, y = axis(p, 0.23)
        h = 8 + p * 16
        a = gap(u, 2.35 + 3.3 * p, 3.35 + 3.3 * p)
        line(x, y, x, y - h, "142435", 0.88 + p)
        dot(x, y - h, 1.5 + p, "ffeda5", 0.28 + 0.72 * a)
        glow(x, y - h, 11 + p * 13, "ff962d", 0.12 + 0.78 * a)
        glow(x, y - h, 24 + p * 22, "ff9a2f", 0.23 * a, 0.48)
        if not a:
            continue
        # Specular streaks start below each lamp's pier, never over the deck.
        foot = pierfoot(p)
        for step in range(13):
            w = step / 13
            xx = x + (2 + 10 * w) * sin(5 * step + 0.35 * j + u * 1.55)
            yy = foot + 3 + w * (25 + 33 * p) + 1.6 * sin(u * 1.32 + step)
            amp = (0.43 + 0.22 * sin(j + u * 2 + step * 2.3)) * (1 - w) * a
            oval(xx, yy, (1.44 + 3 * p) * (1 + w), 0.74 + 0.75 * p, "ffc15b", amp)


def last_ferry(u, n):
    # The boat that took us out earlier passes below the bridge on the way back.
    v = max(0, u - 3.16)
    x = -104 + 997 * (1 - exp(-v / 7.13))
    y = 765 - 122 * (1 - exp(-v / 7.0)) + 0.81 * sin(u * 2.27)
    z = 0.22 - 0.051 * gap(u, 0, 16)
    lights = gap(u, 2.67, 5.93)
    with move(x, y, z, z, 0.84 * sin(1.72 * u)):
        for side in (-1, 1):
            for j in range(72):
                w = (j / 72 + u * 0.34) % 1
                xx = -205 - w * 680
                yy = side * (8 + w * 79) + sin(j * 7) * 4
                oval(
                    xx,
                    yy,
                    37 * w + 6,
                    2 + w * 6,
                    "ffe4b1",
                    0.39 * (1 - w) * gap(w, 0, 0.16),
                )
        oval(0, 2, 306, 10, "06182c", 0.68)
        with move(0, 1, 1, -0.68):
            for j in range(21):
                f.C.save()
                f.C.clipRect(f.sk.Rect.MakeXYWH(-381, -11 * (j + 1), 768, 11.06))
                q.ferry(
                    x=-329 + (11 + j * 1.52) * sin(j * 12 - u * 3.14),
                    y=-252,
                    w=670,
                    h=260,
                    opacity=0.37 * (1 - j / 21),
                )
                f.C.restore()
        q.ferry(x=-329, y=-252, w=670, h=260)
        q.pennant(88, -229, 1, u * 0.75)
        for j, (h, i0, i1) in enumerate([(-109, -247, 174), (-168, -175, 124)]):
            for i in range(i0, i1, 33):
                a = lights * (0.77 + 0.23 * sin(i * 5))
                rect(i, h - 4, 22, 26, "ffd376", a)
                glow(i + 11, h + 6, 54, "ff9523", a * 0.66)
                for step in range(6):
                    w = (step + 0.5) / 6
                    oval(
                        i + 12 + (7 + w * 14) * sin(u * 3 + 2 * step + i),
                        11 + 107 * w,
                        13 + 12 * w,
                        3.72,
                        "ffbf67",
                        a * (1 - w) * (0.49 + 0.22 * sin(u * 1.35 + i + step)),
                    )
        glow(292, -82, 82, "ffcf72", 0.73 * lights)
        dot(291, -84, 7, "fff7bc", lights)


def shores(u, k, n):
    def land(x, y, r, d, h, seed, mode):
        q.isle(x, y, r, d, h, seed, mode)
        if n > 0.001:
            q.isle(x, y, r, d, h, seed, "night", alpha=n * 0.96)

    for i in range(2):
        rr = RNG(111 + i)
        for j in range(11):
            if j in (5, 6):
                continue
            x = j * 159 + (i - 0.5) * 91 + rr.uniform(-33, 54) - k * (3 + i * 4)
            land(
                x,
                365 + i * 33 + rr.uniform(-13, 14),
                rr.uniform(62, 155),
                rr.uniform(6, 17),
                rr.uniform(12, 58),
                rr.randrange(967),
                "farred" if i == 0 else "plum",
            )
    for x, y, r, d, h, seed in [
        (622, 426, 158, 21, 41, 142),
        (1229, 414, 184, 26, 56, 346),
        (1540, 421, 197, 38, 81, 108),
        (215, 472, 376, 40, 119, 243),
        (725, 512, 59, 16, 15, 95),
        (1392, 552, 303, 44, 89, 612),
        (380, 636, 128, 23, 46, 695),
    ]:
        land(x - k * (y - 320) * 0.044, y, r, d, h, seed, "dusk")
    # Shore lights and their reflections turn on in small groups along the coves.
    rr = RNG(1300)
    for x0, y0, w, count in [
        (126, 491, 343, 22),
        (624, 454, 110, 11),
        (1216, 441, 153, 13),
        (1447, 598, 223, 19),
    ]:
        for j in range(count):
            p = (j + 0.34 * rr.random()) / count - 0.5
            x = x0 + w * p - k * (y0 - 343) * 0.044
            y = y0 + rr.uniform(0, 6) + 4 * sin(p * 9) - 43 * p * p
            a = gap(u, rr.uniform(3, 6), rr.uniform(6.6, 8.3))
            b = rr.uniform(0.27, 0.96) * a
            h = rr.uniform(17, 51)
            dot(x, y, rr.uniform(1.01, 2.16), "ffe397", b)
            glow(x, y, 16, "ff8d23", 0.65 * b)
            for step in range(8):
                p = step / 8
                oval(
                    x + sin(u * 2 + j + 5 * step) * (2 + p * 9),
                    y + 7 + h * p,
                    rr.uniform(0.76, 4.5),
                    0.87,
                    "ffbf62",
                    b * (1 - p) * (0.61 + 0.29 * sin(2.2 * u + step * 3 + j)),
                )
    with move(-k * 12, 0):
        piers(k, u, n)
        land(57, 524, 398, 47, 105, 245, "dusk")
        q.isle(1566, 866, 302, 79, 150, 54, "night")
        land(1630, 751, 176, 46, 84, 193, "dusk")
    last_ferry(u, n)
    rr = RNG(87)
    for j in range(54):
        x = rr.uniform(1338, 1710)
        y = 786 + 0.0008 * (x - 1339) ** 2 + rr.uniform(-8, 48)
        z = rr.uniform(0.04, 0.21)
        x -= k * 12
        if j % 2 == 0:
            f.home(x, y, z, True)
        a = gap(u, 1 + 0.07 * j, 3 + 0.07 * j)
        dot(x, y, 1.61, "fff296", 0.58 + 0.42 * a)
        glow(x, y, 13, "fd8324", 0.3 + 0.28 * a)
    q.isle(-54 - k * 31, 918, 469, 65, 196, 501, "night")
    q.pinebough(-104 - k * 39, 85 - 12 * k, 1.32, u * 0.69, 651, True)


def title(u):
    # A single entrance for the name. All text is at rest before the last cadence.
    a = gap(u, 7.08, 8.91)
    if not a:
        return
    with move(526, 190 + (1 - a) * 8, 1, 1, -2):
        for j, char in enumerate("听见千岛湖"):
            w = gap(u, 7.08 + 0.091 * j, 8.55 + 0.091 * j)
            label(
                char,
                [-360, -221, -88, 49, 185][j],
                [-5, 10, -10, 5, -1][j],
                0,
                [151, 148, 152, 150, 153][j],
                "fff2d1",
                w,
                0,
                False,
                0.64,
                0.56,
            )
        seal(373, -52, 1.08, gap(u, 8.04, 9.08), "淳安")
        b = gap(u, 7.95, 9.29)
        label("QIANDAO LAKE", 0, 62, 3, 22.8, "ffe6ae", b, 8.26, True, 0.91, 0.4)
        for sign in (-1, 1):
            line(sign * 157, 53, sign * (157 + 58 * b), 53, "ffe4ad", 1.34, b)
        c = gap(u, 8.54, 9.91)
        label(
            "水下有故城，湖上有千山",
            0,
            123 + (1 - c) * 4,
            1,
            36,
            "fff4d7",
            c,
            5.85,
            True,
            0.98,
            0.37,
        )


def frame(t):
    u = t - START
    # Ease off the pan independently of the physical clocks for traffic,
    # waves and wingbeats. The horizon stays still during the end title.
    k = 7.68 * (1 - exp(-u / 7.68))
    n = gap(u, 3.49, 9.02)
    tilt = gap(u, 1.31, 9.22)
    sx = 996 - 57 * gap(u, -0.96, 6.13)
    mx = 1137 - 2.79 * u
    im = np.zeros((round((900 + HEADROOM) * f.S), round(1600 * f.S), 4), dtype=np.uint8)
    surface = f.sk.Surface(im)
    f.A = im
    f.C = surface.getCanvas()
    f.C.scale(f.S, f.S)
    with move(0, HEADROOM):
        sky(u, k, n, sx, mx)
        lake(u, n, sx, mx)
        shores(u, k, n)
    f.C.flush()
    view = surface.makeImageSnapshot()

    def draw(_):
        f.C.drawImageRect(
            view,
            f.sk.Rect.MakeXYWH(0, -HEADROOM + tilt * 145, 1600, 900 + HEADROOM),
            f.samp,
        )
        if u > 1:
            rr = RNG(813)
            for j in range(22):
                x = rr.uniform(-36, 1708) + 44 * sin(u * 0.43 + j) + 9 * u
                y = rr.uniform(723, 966) - 5.9 * u + 17 * sin(u * 0.7 + j * 1.44)
                a = (0.5 + 0.5 * sin(u * rr.uniform(0.69, 1.5) + j * 31)) ** 2 * gap(
                    u, 2, 5
                )
                r = rr.uniform(1, 2.5)
                glow(x, y, 10 * r, "ffbc5b", 0.41 * a)
                dot(x, y, r, "ffe8a3", 0.95 * a)
        q.caption(u, 4.81, "天屿夕照", "TIANYU MOUNTAIN")
        title(u)

    return f.frame(draw, 0)
