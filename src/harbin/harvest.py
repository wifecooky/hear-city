"""The journey of the first block of ice, from river to postcard."""

from icecity import *


def crystal(w, h, t, night=False):
    x = -w / 2
    r = R(150)
    corners = [(x, 0), (x + 5, -h), (-x, -h + 1), (-x - 4, -2)]
    poly(
        corners,
        lin(
            x,
            0,
            -x,
            0.5 * h,
            *(
                ["3b78c8", "beffff", "5acbda", "5b9fdf", "2d4494"]
                if night
                else ["446b9a", "80d0e6", "cdf4f6", "71cbde", "4791b6"]
            ),
        ),
    )
    with clip(path(corners)):
        rect(x, -h, w, h, vert(-h, 0, ("fffefa", 0.68), ("dcffff", 0), ("124880", 0.6)))
        for k in range(53):
            x0 = r.uniform(x, -x)
            a = r.uniform(1, 19)
            poly(
                [(x0, 3), (x0 + a, 3), (x0 + a * 0.3, -h * r.uniform(0.29, 1))],
                "cfffff",
                r.uniform(0.06, 0.38),
            )
        for k in range(61):
            x0, y = r.uniform(x, -x), r.uniform(-h, 0)
            dot(x0, y, r.uniform(0.6, 3.5), "f2ffff", r.uniform(0.23, 0.8))
            if k % 6 == 1:
                curve(
                    [(x0 + 9, y - 62), (x0 - 5, y - 8), (x0 + 6, y), (x0 - 18, y + 37)],
                    "e9feff",
                    1.7,
                    0.59,
                )
        for dx in [0, 34, 151]:
            u = (t * 32) % (w * 1.4) - w * 0.6 + dx
            poly([(u, -h), (u + 24, -h), (u - h * 0.52, 0), (u - h * 0.52 - 27, 0)], "ffffee", 0.17)
    poly(
        [(x + 5, -h), (x + 66, -h - 46), (-x + 58, -h - 46), (-x, -h)],
        vert(-h - 46, -h, "f7ffff", "a4def4"),
    )
    poly(
        [(-x, -h), (-x + 58, -h - 46), (-x + 57, -46), (-x - 4, 0)],
        lin(-x, 0, -x + 57, 0, "185989", "80dbfa", "2567a3"),
    )
    for xx in [x + 7, -x - 3]:
        line(xx, 0, xx, -h, "eaffff", 5, 0.87)
    curve([(x, -h), (-x, -h), (-x + 58, -h - 46)], "ffffee", 6)
    curve([(x + 3, -6), (-x - 4, -4), (-x + 54, -46)], "d7ffff", 5)
    star(x + 7, -h, 16 + 10 * sin(t * 4.3))
    glow(x + 7, -h, 67, "fff4ad", 0.74)


def shatter(t):
    rect(0, 0, 1600, 900, vert(0, 880, "184270", "449dbf", "90d9dd", "2b6d9d", "072954"))
    glow(930, 191, 815, "fff9cf", 0.88, 0.67)
    r = R(1588)
    for k in range(180):
        x, y = r.uniform(0, 1600), r.uniform(0, 920)
        oval(x, y, r.uniform(2, 17), 1.9, "efffff", r.uniform(0.14, 0.41))
        if k % 9 == 0:
            line(x, y, x + r.uniform(38, 300), y - 39, "ffefd2", 1.4, 0.58)
    for x0, y0 in [(208, 392), (1368, 334), (566, 794)]:
        with move(x0, y0):
            for j in range(26):
                xx = r.uniform(-120, 116)
                yy = r.uniform(-72, 30)
                oval(xx, yy, 5 + 7 * r.random(), 3, "1870a3", 0.37)
                oval(xx - 2, yy - 2, 4, 1.6, "ebfbff", 0.87)
    shake = sum(bell(t, k + 0.021, 0.028) for k in [0.48, 1.24])
    with camera(801, 498, 1 + 0.12 * t, 800 + 3 * shake, 498 + 7 * shake):
        for n, c in enumerate([0.48, 1.24]):
            r = R(12 + n)
            age = t - c
            if age < 0:
                continue
            for j in range(11):
                x, y = 783, 565
                a = j * 0.572 + 0.04 + 0.13 * n
                for f in range(8):
                    d = (
                        r.uniform(35, 135)
                        * E(age, 0.009 * f, 0.046 + 0.012 * f)
                        * (0.61 + 0.38 * n)
                    )
                    q = a + r.uniform(-0.58, 0.58)
                    xx = x + d * cos(q)
                    yy = y + 0.46 * d * sin(q)
                    line(x, y, xx, yy, "174f7d", 13 - f, 0.71)
                    line(x, y + 4, xx, yy + 4, "f0ffff", (9 - f) * 0.73, 0.95)
                    if r.random() < 0.48:
                        line(
                            xx,
                            yy,
                            xx + 0.46 * d * cos(a + 0.65),
                            yy + 0.28 * d * sin(a + 0.65),
                            "e7ffff",
                            2.4,
                            0.89,
                        )
                    x, y = xx, yy
            for j in range(33):
                dt = age - r.uniform(0.0, 0.054)
                v = r.uniform(0, 1)
                x = 781 + dt * r.uniform(-1110, 1110)
                y = 572 - 1841 * v * dt + 2870 * dt**2
                if dt < 0 or y > 582 + 80 * v:
                    continue
                with move(x, y, r.uniform(0.3, 1.36), rot=dt * r.uniform(-939, 890)):
                    poly([(-12, 7), (-9, -17), (20, -4), (3, 6)], "d9ffff")
                    poly([(-12, 7), (-1, -3), (20, -4)], "69b6e0")
            glow(787, 560, 202, "fffcd7", 0.7 * bell(age, 0.045, 0.118), 0.48)
        lift = (
            1
            - E(t, 0.16, 0.48)
            + 0.97 * E(t, 0.54, 0.87) * (1 - E(t, 0.9, 1.24))
            + 0.85 * E(t, 1.35, 1.83)
        )
        oval(797, 569, 136, 21, "123959", 0.28 - 0.22 * lift, 0, 8)
        with move(787 + 83 * lift, 569 - 314 * lift, 1, rot=14):
            rect(
                -41,
                -1200,
                82,
                1036,
                lin(-41, 0, 41, 0, "51291e", "df9946", "885023", "442933"),
                1,
                5,
            )
            poly(
                [(-48, -317), (48, -317), (38, -85), (3, 4), (-36, -85)],
                lin(-44, 0, 44, 0, "172440", "98b1cf", "172540", "374473"),
            )
            for y in (-318, -304, -211):
                rect(-50, y, 100, 14, vert(y, y + 14, "cec9ac", "405273"), 1, 4)
            poly(
                [(-33, -90), (0, -118), (35, -89), (3, 4)],
                lin(-33, 0, 34, 0, "cef0f5", "7ca4bd", "202d46"),
            )
    tag(t, -0.09, 1.74, "哈尔滨", "松花江", True)


from hauling import puller, harvest_time, block_loc, spray


def extraction(t):
    q = harvest_time(t)
    front, base = block_loc(t)
    with camera(800, 450 + 28 * (1 - q), 1.084 - 0.084 * q):
        plate(river, w=2200, h=576, x=-89 - 83 * q)
        plate(ice)
        for j in range(27):
            little(437 + j * 31, 553 + j % 3 * 4, 0.48 + 0.21 * (j % 3), t * 0.02, j)
        for j in range(14):
            xx = 35 + j * 126
            line(xx, 556, xx, 441, "512739", 3)
            poly(
                [
                    (xx, 444),
                    (xx + 39, 452 + 3 * sin(t * 4 + j)),
                    (xx + 54, 464),
                    (xx + 32, 486 + 3 * cos(t * 5 + j)),
                    (xx, 481),
                ],
                "d42e20",
            )
        poly([(458, 638), (1021, 634), (1294, 827), (219, 840)], "e8ffff")
        poly(
            [(458, 650), (1021, 645), (1271, 814), (243, 829)],
            vert(642, 812, "184469", "277b9a", "0b466e"),
        )
        for d in [-1, 1]:
            x = 770 + d * 193
            line(x, 818, x + 101, 592, "56313a", 42)
            line(x + 4, 814, x + 105, 593, "b7773a", 25)
        for d in [-1, 1]:
            for j in range(2):
                puller(t, j, d)
        oval(front, base + 7, 266, 21, "162741", 0.42, 0, 6)
        with move(front, base):
            with move(0, 13, 1, -0.59):
                with layer(0.18):
                    crystal(524, 161, t)
            crystal(524, 161, t)
            for j in [-1, 1]:
                x = j * 213
                line(x, -165, x + 1, 0, "5c4539", 14)
                line(x - 2, -165, x, 0, "e6be83", 6)
                line(x, -165, x + 61, -205, "806044", 12)
            r = R(3)
            for j in range(58):
                p = (t * 1.61 + r.random()) % 1
                x = r.uniform(-258, 253)
                length, width = 19 + 53 * r.random(), r.uniform(0.64, 3.9)
                if base + 168 * p * p > 815:
                    continue
                line(
                    x,
                    -4,
                    x,
                    min(811 - base, length * (1 - q * 0.81) * (0.72 + 0.28 * sin(p * 6))),
                    "dcffff",
                    width,
                    0.69,
                )
                oval(x, 166 * p * p, 2, 4 + p * 6, "e8ffff", 0.86 * (1 - p))
        for d in [-1, 1]:
            for j in [0, 1]:
                puller(t, j, d, True)
        spray(t, front, base)
        for j in range(19):
            x = 440 + j * 32
            y = 813 + 10 * sin(j * 2.7 + t * 6)
            oval(x, y, 47, 3, "b6ffff", 0.51)
        glow(585, 302, 398, "fff6b9", 0.39)
    snowing(t, 85)
    tag(t, 1.91, 5.94, "松花江采冰节", "头冰出水", True)


def bloom(t):
    for sgn in [-1, 1]:
        with move(0, 0, sgn, 1):
            a = sin(t * 3 + sgn) * 12
            poly(
                [
                    (0, 23),
                    (23, 60, 16, 132, 91 + a, 176),
                    (104 + a, 142),
                    (140 + a, 144),
                    (52, 89, 111, 50, 22, 12),
                ],
                lin(20, 80, 119, 47, "871a39", "e7281e", "fe6334", "ab1136"),
            )
            curve([(34, 35), (50, 71, 39, 112, 102 + a, 155)], "ffca75", 2, 0.79)
    for j in range(14):
        with move(0, 0, rot=360 * j / 14):
            h = 95 + 9 * sin(3.86 * j)
            poly(
                [
                    (-5, 0),
                    (-21, -39, -43, -h + 6, -13, -h),
                    (3, -h - 10, 32, -h - 4, 28, -h + 22),
                    (18, -40, 7, -6, 0, 0),
                ],
                lin(-25, -40, 29, -62, "a20e30", "f2261d", "ff6339", "a60c1c"),
            )
            curve([(-19, -h + 5), (-9, -h - 9, 14, -h - 9, 22, -h + 1)], "ffcb77", 2.1, 0.96)
    for j in range(9):
        with move(0, 0, rot=j * 40 + 14):
            poly(
                [(-16, 4), (-43, -72, 11, -91, 25, -41), (21, -17, 18, -9, 5, 6)],
                lin(-17, 0, 24, 0, "ad1027", "fe6529", "e11124", "970424"),
            )
            curve([(-23, -35), (-27, -58, 4, -82, 20, -50)], "ffb866", 2)
    dot(0, 0, 29, rad(0, -11, 39, "ffcc5c", "ed3823", "a00426"))


def roseice(t, night=False):
    oval(13, 175, 410, 57, "132956", 0.31)
    poly([(-399, 150), (-324, 75), (410, 75), (342, 150)], "ee9d57")
    rect(-399, 141, 742, 67, vert(141, 208, "ce3034", "861638", "441947"))
    poly([(343, 142), (410, 75), (410, 141), (343, 208)], "4b253f")
    for yy in [142, 197]:
        rect(-399, yy, 743, 5, "ffd380")
    with move(-19, 136):
        crystal(610, 234, t, night)
        rect(-303, -133, 607, 56, vert(-135, -80, "a10c2b", "fe4121", "ea1323", "a80829"))
        poly([(304, -133), (362, -179), (362, -122), (304, -77)], "b72a2c")
        rect(-26, -234, 61, 234, lin(-25, 0, 24, 0, "af121c", "ff5023", "d91827"))
        poly([(-26, -234), (35, -280), (97, -280), (35, -234)], "f84029")
        with move(10, -109, 0.95):
            bloom(t)
    text("松 花 江 头 冰", -19, 183, 39, "ffe9a7", True, 1, True)
    if night:
        glow(28, 62, 556, "ff9263", 0.17, 0.69)


def grasp(x, y, d, t):
    with move(x, y, d, 1, rot=d * -8):
        with move(-35, 65, rot=23):
            rect(
                -79,
                -23,
                162,
                491,
                lin(-82, 0, 77, 0, "7a1828", "dc1d25", "ff6941", "a2132e"),
                1,
                47,
            )
            rect(-86, 11, 176, 63, "a51632", 1, 11)
            for y0 in [30, 52]:
                rect(-86, y0, 175, 5, "ffc34f")
        oval(-6, -23, 81, 93, lin(-89, -25, 44, 35, "9b172e", "fe4e2a", "b41120"))
        flake(-31, 1, 32, "ffecbf", 0.95, t)


def postpose(t):
    if t < 19:
        f = E(t, 8.08, 10.44)
        lower = E(t, 12.09, 13.8)
        return (
            800 - 5 * f - 296 * lower,
            438 - 44 * f + 11 * sin(3 * t) * f + 989 * lower,
            2.36 - 0.27 * E(t, 6, 8.1) - 1.15 * f,
            -4.8 * f + 1.15 * sin(t * 2) * f - 13 * lower,
        )
    lift = 1 - E(t, 43.42, 44.99)
    lower = E(t, 45.86, 47.38)
    return (
        800 + 112 * lift - 184 * lower,
        415 + 906 * lift + 947 * lower,
        1.023 - 0.13 * (lift + lower),
        -19 * lift - 14 * lower,
    )


def postcard(t):
    x, y, z, a = postpose(t)
    tm = min(8.16, t)
    with move(x, y, z, rot=a):
        for s in [1, -1]:
            grasp(-s * 443, 193, s, t)
        rect(-461, -261, 930, 639, "1a1933", 0.52, 6)
        rect(-466, -272, 932, 636, vert(-277, 350, "fffbdf", "fffcec", "f8e7bd"), 1, 3)
        with clip(path([(-435, -245), (435, -245), (435, 241), (-435, 241)])):
            with move(-521, -276, 0.648):
                plate(river, w=2200, h=577, k=1)
                plate(ice)
                snowing(tm, 149)
            glow(-165, -94, 293, "ffe591", 0.44)
            roseice(tm)
            if t < 8.2:
                snowing(t, 43)
        # The postmark and the warm mittens lie in front of the print.
        with layer(E(t, 8.2, 8.94)), move(328, -169, rot=12):
            for rr in [77, 68]:
                dot(0, 0, rr, "ab2b1c", 0.96, 3)
            flake(0, -20, 28, "aa201a")
            line(-63, 6, 63, 6, "a52d17", 2)
            text("哈尔滨", 0, 39, 32, "a62716", True, 1, True)
        text("冰雪大世界，亮灯见！", 4, 324, 62, "612937", True, 1, True)
        for s in [1, -1]:
            with move(-s * (444 + 74 * (1 - E(t, 8.4, 9.24))), 155, s, 1, rot=s * -31):
                oval(5, 9, 98, 47, "51182f", 0.32)
                rect(-64, -44, 158, 85, vert(-45, 43, "ff8860", "ed3920", "ac1533"), 1, 42)
                curve([(-33, -39), (61, -42, 72, -30)], "ffce83", 4, 0.87)
                for yy in [-6, 5]:
                    line(24, yy, 54, yy, "c31e1e", 1.5, 0.6)
