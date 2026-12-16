"""City gates, imperial halls, carved roof ornaments and marble terraces."""

from math import sin

from film import RNG, cached, dot, lin, line, move, oval, poly, rect, vert
from finish import label

from .art import bricks

palette = {
    "gold": ("512022", "8b380f", "d7770e", "f8af1d", "ffe385", "08706b"),
    "green": ("132332", "143835", "1c6458", "2b9681", "8ac191", "03464d"),
    "slate": ("1b1e2a", "293141", "43505b", "657280", "acb4ab", "135256"),
    "blue": ("0d1a2b", "192d43", "245679", "377fa6", "96cece", "155261"),
    "night": ("091827", "0c1a2c", "132e44", "27435a", "9e8563", "183d48"),
}


def phoenix(x, y, z, flip, pal):
    a, b, c, d, e, _ = palette[pal]
    with move(x, y, -z if flip else z, z):
        poly(
            [
                (-13, 0),
                (-21, -7, -19, -18, -12, -26),
                (-21, -20, -13, -6, -4, -6),
                (-2, -15, -10, -26, -1, -34),
                (11, -42, 1, -54, -6, -48),
                (10, -59, 21, -47, 14, -32),
                (11, -20, 20, -13, 14, -9),
                (17, 1),
            ],
            vert(-43, 1, d, b, a),
        )
        poly(
            [
                (-3, -47),
                (12, -53, 18, -41, 9, -34),
                (1, -22, 15, -17, 12, -7),
                (-2, -12, -4, -32, 4, -36),
                (11, -41, 6, -48, -3, -47),
            ],
            c,
        )
        poly([(-3, -46), (11, -53, 18, -41, 10, -32), (3, -24, 13, -19, 14, -13)], e, 0.88, 2.3)
        line(-7, -43, 9, -5, d, 3)
        for j in range(4):
            dot(-6 + j * 4, -8 + sin(j) * 3, 3, d)
            dot(-6 + j * 4, -9 + sin(j) * 3, 1.5, e)


def beast(x, y, z, pal, i):
    a, b, c, d, e, _ = palette[pal]
    with move(x, y, z, z, -12):
        poly(
            [
                (-10, 2),
                (-7, -2, -14, -8, -7, -17),
                (-8, -9, -3, -7, 2, -9),
                (4, -12, 0, -14, 5, -17),
                (10, -19, 8, -15, 11, -14),
                (17, -14, 15, -10, 9, -9),
                (6, -6, 8, -3, 12, 1),
            ],
            vert(-16, 2, e, c, b),
        )
        oval(-1, -6, 5, 4, d)
        dot(6, -14, 2.5, c)
        if i % 3 == 1:
            poly([(2, -13), (-2, -23, -5, -14, -7, -19), (-4, -9, 4, -10, 2, -13)], d)
        line(-9, -11, 4, -6, e, 1.4)
        dot(7, -15, 1, a)
        line(-9, 0, 11, 0, d, 2.7)


def roof(x, y, w, h, pal="gold", form="hip", ratio=0.64, seed=30):
    """Eave line is y=0 in the middle. Tile rolls fan out towards the returns."""
    a, b, c, d, e, green = palette[pal]
    rng = RNG(seed)
    grey = pal in ("slate", "night")
    with move(x, y):
        k = w * 0.5
        r = k * ratio
        m = min(w * 0.019, h * 0.165)
        lift = h * (0.067 if form == "hut" else 0.225 if form != "lower" else 0.43)

        def low(s):
            return -lift * (abs(s) ** 7.6) - 2 * abs(s)

        def upper(s):
            return -h - 0.37 * m * abs(s) ** 5

        def P(s, u):
            return (
                (r + (k - r) * u) * s,
                upper(s) + (low(s) - upper(s)) * (1.46 * u - 0.46 * u * u),
            )

        base = [P(j / 50, 1) for j in range(-50, 51)]
        top = [P(j / 20, 0) for j in range(-20, 21)]
        poly(base + [(X, Y + 1.05 * m) for X, Y in reversed(base)], vert(-lift, m, a, b, a))
        for j in range(-41, 42):
            s = j / 42
            Y = low(s)
            X = s * k
            line(X, Y, X, Y + 1.08 * m, green, m * 0.2, 0.84)
            dot(X, Y + 0.83 * m, m * 0.096, e)
        poly(
            top
            + [P(1, j / 22) for j in range(1, 23)]
            + base[::-1]
            + [P(-1, j / 22) for j in range(22, 0, -1)],
            vert(-h, 0, b, c, d, c, b),
        )
        N = max(10, int(w / max(2.5, min(12, m * 0.53))))
        step = w / N
        for j in range(N):
            s = (j + 0.5) * 2 / N - 1
            p0 = P(s, 0)
            p1 = P(s, 1)
            slope = (p0[0] + p1[0]) * 0.5
            trace = [p0, (slope, p0[1] + (p1[1] - p0[1]) * 0.73, *p1)]
            poly(trace, rng.choice([c, d, e]), rng.uniform(0.22, 0.68), step * 0.84)
            poly(trace, a, 0.64, step * 0.31)
            poly(
                [
                    (p0[0] + step * 0.154, p0[1]),
                    (
                        slope + step * 0.17,
                        p0[1] + (p1[1] - p0[1]) * 0.73,
                        p1[0] + step * 0.18,
                        p1[1],
                    ),
                ],
                e,
                rng.uniform(0.4, 0.99),
                step * 0.167,
            )
            if w > 230:
                for row in range(1, int(h / (step * 1.13))):
                    X, Y = P(s, row / int(h / (step * 1.13)))
                    line(X - step * 0.26, Y, X + step * 0.10, Y, b, step * 0.095, 0.45)
            X, Y = p1
            oval(X, Y, step * 0.48, step * 0.46, b)
            dot(X + 0.05 * step, Y - 0.08 * step, step * 0.343, d)
            if w > 340:
                dot(X + 0.08 * step, Y - 0.11 * step, step * 0.18, e)
        if form not in ("hut", "lower"):
            poly(top, b, 0.88, m * 0.71)
            poly([(X, Y - 0.25 * m) for X, Y in top], d, 1, m * 0.45)
            poly([(X, Y - 0.45 * m) for X, Y in top], e, 0.95, m * 0.10)
            for sg in [-1, 1]:
                phoenix(sg * r, -h - 0.31 * m, m * 0.038, sg == -1, pal)
            for j in range(-11, 12):
                dot(r * j / 12, -h - 0.22 * m, m * 0.11, e, 0.54)
        if form == "hut":
            line(-r, -h, r, -h, a, m * 0.52)
            line(-r, -h - 0.15 * m, r, -h - 0.15 * m, e, m * 0.16, 0.87)
        for sg in [-1, 1]:
            hip = [P(sg, j / 20) for j in range(21)]
            poly(hip, b, 1, m * 0.54)
            poly([(X, Y - 0.22 * m) for X, Y in hip], d if not grey else "418576", 1, m * 0.41)
            poly([(X, Y - 0.38 * m) for X, Y in hip], e, 1, m * 0.116)
            if form != "hut":
                poly(
                    [
                        (sg * (k - 0.9 * m), -lift * 0.84),
                        (sg * (k + m * 0.58), -lift, sg * (k + 0.78 * m), -lift - 0.91 * m),
                        (
                            sg * (k + 0.9 * m),
                            -lift + 0.46 * m,
                            sg * (k - 0.6 * m),
                            -lift + 0.27 * m,
                        ),
                    ],
                    d,
                )
                if w > 244:
                    with move(0, 0, sg, 1):
                        for j in range(6 if form == "lower" else 9):
                            bx, by = P(1, 1 - j * 0.05)
                            beast(bx, by - m * 0.38, min(0.84, m * 0.022), pal, j)
        poly([(X, Y + m * 0.41) for X, Y in base], d if not grey else "507872", 0.84, m * 0.123)
        poly([(X, Y + m * 0.9) for X, Y in base], green, 0.8, m * 0.13)


def frieze(x, y, w, h, n, shade=False):
    with move(x, y):
        rect(0, 0, w, h, "102334")
        for a, b, c in [
            (0, 0.06, "a7662a"),
            (0.09, 0.17, "184e51"),
            (0.22, 0.05, "bc8640"),
            (0.28, 0.36, "0f5867"),
            (0.69, 0.05, "e0ad59"),
            (0.8, 0.14, "247464"),
        ]:
            rect(0, h * a, w, b * h, c)
        step = w / n
        for j in range(n):
            X = step * (j + 0.5)
            poly(
                [
                    (X - step * 0.38, h * 0.45),
                    (X - step * 0.22, h * 0.23),
                    (X + step * 0.22, h * 0.23),
                    (X + step * 0.38, h * 0.45),
                    (X + step * 0.21, h * 0.66),
                    (X - step * 0.21, h * 0.66),
                ],
                "193754",
            )
            oval(X, h * 0.44, step * 0.145, h * 0.192, "977231", 1, max(h * 0.042, 0.37))
            oval(X, h * 0.44, step * 0.074, h * 0.139, "d8a851")
            for sg in [-1, 1]:
                for i in range(3):
                    U = X + sg * (0.19 + i * 0.072) * step
                    poly(
                        [
                            (U - h * 0.076, h * 0.46),
                            (U, h * 0.20, U + h * 0.054, h * 0.42),
                            (U + h * 0.16, h * 0.64, U + h * 0.25, h * 0.4),
                        ],
                        "84b799",
                        0.95,
                        h * 0.045,
                    )
                dot(X + sg * step * 0.402, h * 0.45, h * 0.094, "eace76")
            if j % 2 == 0:
                rect(X - step * 0.58, 0, step * 0.16, h, "2a8178")
                line(X - step * 0.5, 1, X - step * 0.5, h, "dfb24f", h * 0.05)
            for i in range(4):
                U = X + (i - 1.5) * step * 0.25
                rect(U - h * 0.06, -h * 0.38, h * 0.12, h * 0.43, "0d2430")
                rect(U - h * 0.18, -h * 0.18, h * 0.36, h * 0.11, "367567")
                dot(U, -h * 0.13, h * 0.055, "f7bf62")
        if shade:
            rect(0, -h * 0.17, w, h * 1.18, "131222", 0.47)


def hallbody(x, y, w, h, n, lit=False, openb=False):
    with move(x - w / 2, y - h):
        rect(0, 0, w, h, vert(0, h, "331625", "712828", "b53c1f"))
        step = w / n
        for i in range(n):
            g = step * 0.093
            L = i * step + g
            for j in range(4):
                left = L + j * (step - 2 * g) / 4
                tw = (step - 2 * g) * 0.24
                rect(left, 0, tw, h, "711c16")
                rect(
                    left + tw * 0.13,
                    0.21 * h,
                    tw * 0.74,
                    h * 0.494,
                    vert(
                        0.17 * h,
                        h * 0.71,
                        "581a17" if lit else "161525",
                        "ffbb64" if lit else "53222b",
                    ),
                )
                for k in range(1, 4):
                    line(
                        left + tw * 0.25 * k,
                        0.2 * h,
                        left + tw * 0.25 * k,
                        0.71 * h,
                        "ba6531",
                        tw * 0.035,
                        0.7,
                    )
                for k in range(8):
                    yy = h * (0.21 + k * 0.062)
                    line(left, yy, left + tw, yy, "ec9a47", tw * 0.046, 0.43)
                rect(left + 0.11 * tw, h * 0.75, tw * 0.78, h * 0.18, "ac3720")
                poly(
                    [
                        (left + 0.22 * tw, h * 0.788),
                        (left + 0.8 * tw, h * 0.788),
                        (left + 0.8 * tw, h * 0.905),
                        (left + 0.22 * tw, h * 0.905),
                        (left + 0.22 * tw, h * 0.788),
                    ],
                    "e78c42",
                    0.75,
                    0.66,
                )
                dot(left + 0.59 * tw, 0.723 * h, 0.032 * h, "da9a4c")
            if openb and i in (n // 2 - 1, n // 2, n // 2 + 1):
                rect(i * step, 0.18 * h, step, h * 0.82, vert(0, h, "141323", "341422", "26111a"))
                rect(i * step + 0.15 * step, 0.24 * h, step * 0.055, h * 0.7, "a73e29")
                rect(i * step + 0.21 * step, 0.87 * h, step * 0.50, h * 0.05, "bf5d25", 0.8)
        for j in range(n + 1):
            x = j * step
            v = min(h * 0.082, step * 0.116)
            rect(
                x - v, 0, v * 2, h, lin(x - v, 0, x + v, 0, "481421", "a62319", "e74821", "91211c")
            )
            rect(x - v * 1.31, 0.98 * h, 2.62 * v, 0.047 * h, "dcac73")
            rect(x - v, 0.21 * h, v * 2, h * 0.046, "c98a38")
        rect(
            -3,
            0,
            w + 6,
            h * 0.92,
            vert(0, h * 0.91, ("1a1022", 0.81), ("2e1925", 0.48), ("401a19", 0)),
        )
        frieze(-0.025 * w, 0, w * 1.05, h * 0.24, int(n * 1.4))
        rect(-6, h, w + 12, h * 0.035, "660c11")


def marble(x, y, w, z=1, night=False):
    h = 36 * z
    c = "f6dca4" if not night else "717a85"
    a = "998578" if not night else "342834"
    b = "d4bc9a" if not night else "4c4952"
    rect(x, y - h * 0.72, w, h * 0.72, a)
    for i in range(5):
        yy = y - h * (0.035 + 0.155 * i)
        rect(x, yy, w, h * 0.069, c if i != 2 else b)
    n = max(1, int(w / (46 * z)))
    for j in range(n + 1):
        X = x + w / n * j
        rect(
            X - h * 0.087,
            y - h * 0.81,
            h * 0.174,
            h * 0.81,
            lin(X - h * 0.114, 0, X + h * 0.084, 0, a, b, c),
        )
        oval(X, y - h * 0.86, h * 0.119, h * 0.13, c)
        line(X - h * 0.12, y - h * 0.71, X + h * 0.12, y - h * 0.71, c, 1.7 * z)
        if j < n:
            for i in range(2):
                oval(X + (i + 0.5) * w / (n * 2), y - h * 0.4, h * 0.19, h * 0.14, c, 0.8, z * 1.25)


def stairs(x, y, w, h, num=11, z=1):
    hue = ["9d8674", "ffe8bc", "ebcda0"]

    def pt(u, d):
        return x + u * w * (0.5 + 0.15 * d), y + h * d

    for j in range(num):
        a = j / num
        b = (j + 1) / num
        poly([pt(-1, a), pt(1, a), pt(1, b), pt(-1, b)], "ac927e")
        line(*pt(-1, a), *pt(1, a), "f9dcb2", h / num * 0.47)
    for c in (-1, -0.235, 0.235, 1):
        poly([pt(c - 0.033, 0), pt(c + 0.033, 0), pt(c + 0.033, 1), pt(c - 0.033, 1)], "e9c691")
        for j in range(3):
            line(*pt(c + 0.035 * (j - 1), 0), *pt(c + 0.035 * (j - 1), 1), hue[j], 0.017 * w)
        for j in range(5):
            xx, yy = pt(c, j / 4)
            rect(xx - 5 * z, yy - 25 * z, 10 * z, 26 * z, "e3c8a1")
            line(xx - 4 * z, yy - 25 * z, xx - 4 * z, yy, "9d8d78", 2 * z)
            dot(xx, yy - 25 * z, 5 * z, "fce6b8")
        x0, y0 = pt(c, 0)
        x1, y1 = pt(c, 1)
        line(x0, y0 - 17 * z, x1, y1 - 17 * z, "ffe5b2", 4 * z)
    poly([pt(-0.19, 0), pt(0.19, 0), pt(0.19, 1), pt(-0.19, 1)], "e7bc89")
    for j in range(25):
        a = j / 25
        xx, yy = pt(0.1 * sin(a * 16), a)
        oval(xx, yy, w * 0.033, h * 0.045, "ffedc3", 0.98, z * 1.71)


def arch(x, y, w, h, col):
    r = w * 0.5
    poly(
        [
            (x - r, y),
            (x - r, y - h + r),
            (x - r, y - h - 0.33 * r, x + r, y - h - 0.33 * r, x + r, y - h + r),
            (x + r, y),
        ],
        col,
    )


def doorway(x, y, w, h, light="f5a84f"):
    for t, c in [
        (1.36, "4f3741"),
        (1.28, "c59974"),
        (1.18, "533437"),
        (1.01, "251927"),
        (0.84, "100f1b"),
    ]:
        arch(x, y, w * t, h + (t - 1) * w * 0.5, c)
    arch(x + 2, y, w * 0.55, h * 0.71, vert(y - h * 0.71, y, "ef7752", light))


def tablet(x, y, name, z=1):
    with move(x, y, z):
        rect(-53, -17, 106, 34, "602c1b", 1, 3)
        rect(-50, -16, 100, 30, "ffd472", 1, 2)
        rect(-47, -14, 94, 26, "15334a")
        label(name, 0, 7, 1, 21, "ffe68f", 1, 4, True)


@cached
def tower(kind):
    # reference width 1000, centred at 550 with ground at 890
    rr = RNG(148)
    with move(550, 890):
        if kind == "yongding":
            bricks(-354, -287, 708, 287, 22, "655658", "aa9281", rr)
            poly([(-354, -277), (-344, 0), (-368, 0)], "eac293", 0.84)
            rect(-357, -284, 714, 14, "342b39")
            doorway(0, 0, 113, 181, "fff6c8")
            tablet(0, -231, "永定门", 0.74)
            for j in range(23):
                rect(-352 + j * 31, -317, 21, 34, "8a7770")
                rect(-351 + j * 31, -317, 18, 3, "ebbd8d")
            rect(-304, -317, 608, 39, "483236")
            hallbody(0, -311, 568, 155, 5)
            roof(0, -465, 764, 95, "slate", "lower", 0.77)
            hallbody(0, -543, 520, 68, 5)
            roof(0, -607, 695, 158, "slate", "hip", 0.61)
            for j in range(-3, 4):
                rect(j * 78 - 32, -277, 56, 5, "67514c")
        if kind == "arrow":
            bricks(-544, -288, 1088, 288, 25, "695755", "948573", rr)
            rect(-546, -287, 1092, 13, "3c3440")
            doorway(0, 0, 125, 203)
            tablet(0, -242, "正阳门", 0.75)
            bricks(-432, -678, 864, 398, 21, "3d3e41", "79716b", rr)
            for j in range(4):
                Y = -374 - j * 73
                for i in range(13):
                    X = (i - 6) * 64
                    rect(X - 19, Y - 34, 38, 39, "b39a80")
                    rect(X - 18, Y - 32, 34, 36, "1f2230")
                    rect(X - 15, Y - 30, 27, 29, "101a27")
                    rect(X - 14, Y - 30, 4, 30, "9d8c73")
                    if j in (0, 1):
                        poly(
                            [
                                (X - 31, Y - 35),
                                (X, Y - 61, X + 31, Y - 35),
                                (X + 25, Y - 30),
                                (X - 28, Y - 30),
                            ],
                            "caba9e",
                        )
            rect(-443, -361, 886, 12, "c1ad90")
            for x in range(-414, 433, 22):
                rect(x, -371, 13, 16, "f0d5a4")
            frieze(-432, -659, 864, 28, 29)
            roof(0, -669, 987, 64, "slate", "lower", 0.82)
            frieze(-366, -740, 732, 30, 25)
            roof(0, -741, 956, 104, "slate", "hip", 0.76)
        if kind in ("drum", "bell"):
            bell = kind == "bell"
            w = 605 if bell else 838
            a = "424253" if bell else "6d1f27"
            b = "796364" if bell else "c33c24"
            bricks(-w / 2, -298, w, 298, 24, a, b, rr)
            for x in [0] if bell else [-221, 0, 221]:
                doorway(x, 0, 85 if bell else 103, 167, "ffbe57")
            rect(-w / 2 - 2, -306, w + 4, 22, "381d28")
            marble(-w / 2, -304, w, 1.05, True)
            rect(-w / 2, -352, w, 57, "492637" if not bell else "362837")
            if bell:
                bricks(-235, -687, 470, 346, 23, "372937", "795a56", rr)
                for j in range(-1, 2):
                    doorway(j * 137, -357, 68, 185, "ffae57")
                tablet(0, -601, "钟楼", 0.92)
                roof(0, -685, 665, 134, "night", "hip", 0.53)
            else:
                hallbody(0, -342, 674, 124, 7, True)
                roof(0, -461, 877, 63, "night", "lower", 0.77)
                hallbody(0, -510, 688, 151, 7, True)
                for i in range(-3, 4):
                    X = i * 98
                    rect(X - 35, -602, 70, 76, "891f24")
                    rect(X - 25, -594, 50, 57, vert(-594, -539, "522427", "f4893d"))
                    for j in range(-3, 4):
                        line(X + j * 7, -594, X + j * 7, -538, "98271a", 4)
                roof(0, -650, 866, 65, "night", "lower", 0.80)
                frieze(-340, -735, 680, 29, 28)
                roof(0, -734, 867, 108, "night", "hip", 0.66)
                tablet(0, -624, "鼓楼", 0.88)


@cached
def imperial():
    with move(725, 657):
        for j in range(3):
            width = 1030 + j * 136
            yy = -113 + j * 56
            rect(-width / 2, yy, width, 71, vert(yy, yy + 71, "a0775a", "e6bf8c", "9b7867"))
            rect(-width / 2 - 8, yy, width + 16, 10, "ffe4ab")
            marble(-width / 2, yy, width, 0.81)
            for k in range(21):
                X = width * (k / 20 - 0.5)
                oval(X, yy + 8, 6, 7, "ffdfa0")
        hallbody(0, -144, 945, 163, 11, False, True)
        roof(0, -300, 1199, 105, "gold", "lower", 0.81)
        hallbody(0, -391, 856, 81, 11)
        roof(0, -466, 1110, 142, "gold", "hip", 0.61)
        tablet(0, -276, "太和殿", 0.96)
        for x in (-421, 421):
            dot(x, -182, 8, "3c3234")
            line(x, -182, x, -126, "76462b", 8)
            oval(x, -142, 17, 6, "2b2325")
        stairs(0, -120, 359, 185, 24, 1.25)


def brickhall(kind, x, y, k):
    tower(kind, x=x - 550 * k, y=y - 890 * k, w=1100, h=895, z=k, scale=1.46)
