"""The traveller, her sightline and the climb. Everything is drawn at scene scale."""

from traveller import *


def intro(t):
    m.qianmen(t)
    shade(0.39)
    a = E(t, -0.13, 0.46) - E(t, 4.31, 4.98)
    with move(90, 578 + (1 - a) * 55, rot=-2):
        with layer(a):
            rect(-9, 8, 739, 223, "281829", 0.35, 9)
            rect(
                0, 0, 725, 212, lin(0, 210, 689, 0, "f6d399", "fff1cc", "ffeab9"), 1, 5
            )
            for i in range(14):
                dot(21 + i * 52, 11, 4.4, "884225", 0.52)
            line(45, 99, 673, 99, "cb9d6b", 1.4)
            word("北京旅行手记", 46, 77, 43, "8a3e23", 1, 1, 4, False)
            word("拍一张故宫全景", 43, 178, 78, "34212a", 1, 0, 4, False)
            seal(661, 61, 0.85, 1, "金秋")
            curve(
                [(278, 189), (380, 184, 489, 189, 542, 180)],
                "cc4423",
                3.5,
                E(t, 2.43, 2.78),
            )


def wall(t, shift=0, r=0.62):
    art.heaven(t, 2, 1252, 169, 81)
    art.mountains(t, 2, 415)
    m.hutongs(-222 + shift * 0.2, 282, 0.911, 617)
    with move(-381 + shift, 192):
        m.redwall(x=-2, y=23, w=2310, h=662)
        m.shade(x=-13 + 11 * sin(1.83 * t), y=26, w=1120, h=641, opacity=0.7)
        m.shade(x=1120, y=19, w=1120, h=641, opacity=0.45)
        arch.frieze(0, 0, 2310, 67, 33)
        with move(0, -94, 1, 0.51):
            m.caps(91, True, x=-7, w=2322, h=236)
        rect(0, 519, 2310, 55, "5c4241")
        rect(0, 504, 2310, 16, "8d725a")
        for j in range(28):
            line(j * 91, 521, j * 91, 572, "332f37", 2.2)
    rect(0, 761, 1600, 200, vert(753, 937, "b28864", "f6c682", "dca573"))
    for j in range(20):
        line(708 + 88 * (j - 9), 760, 810 + 227 * (j - 9), 904, "966951", 1.7, 0.76)
    for y in (765, 779, 806, 859):
        line(0, y, 1600, y, "715747", 1.1)
    glow(1257, 239, 694, "ff9f42", r, 0.81)
    art.branch(t, False, -335, -165, 0.945, 87, 1)


def lift(t):
    wall(t, -19 * t, 0.41)
    up = E(t, 1.28, 2.84)
    with move(
        648 + 40 * up, 391 + 32 * up + 2 * cos(3.6 * t), 1.49 + 0.23 * E(t, 0, 4)
    ):
        traveller(t, up, -9 + 3 * sin(t * 1.8), 0.26)
    art.scatter(t, 526, 9)
    shade(0.42)


def backtime(t):
    # Integrate a smooth accelerate/cruise/brake curve to keep the stance anchored.
    s = clamp((t - 0.27) / 3.43)

    def ramp(x):
        return x * x / 0.32 if x < 0.16 else x - 0.08

    return 2 * ((ramp(s) if s <= 0.5 else 0.84 - ramp(1 - s)) / 0.84)


def retreat(t):
    k = backtime(t)
    wall(t, 0, 0.34)
    z = 7.09
    step = 21.0
    legs, hip, ph = walk.pose(0.029 - k, step)
    x = 1080 - z * 2 * step * k
    with move(x, 821):
        walk.shadow(z, 1, legs)
        with move(0, 0, z):
            for side, leg in enumerate(legs):
                walk.trouser(leg, side, "camera", True)
            with move(hip[0], hip[1] - 40, 0.095):
                traveller(t + 2.11, 1, 0, 0)
    art.branch(t, True, -657, -174, 1.09, 251, 1)
    art.scatter(t, 88, 12)
    shade(0.46)


def follow(t):
    wall(t, 58 - 45 * t, 0.38)
    up = 1 - E(t, 0.18, 1.35)
    with move(673 - 95 * E(t, 0.3, 3), 426, 1.82):
        traveller(t + 2.2, up, 5 - 23 * E(t, 0.7, 2.48), E(t, 0.65, 1.6))
    art.scatter(t, 122, 8)
    shade(0.41)


def corner(t):
    imp.corner(t, flock=False)
    fly(
        -173 + 497 * t,
        258 - 25 * t + 56 * sin(1.27 * t),
        0.81 - 0.087 * t,
        4 + t,
        1.56,
        1,
        -7,
        bank=0.17,
        wh=True,
    )
    shade(0.28)


@cached
def woods():
    rng = RNG(772)
    for j in range(5):
        for i in range(22):
            x = 127 + i * 96 + rng.uniform(-36, 36)
            y = 414 + abs(x - 1175) * 0.37 + rng.uniform(-29, 30) + j * 110
            r = rng.uniform(77, 142)
            art.grove(x, y, r, rng.choice((0, 1, 2, 2, 3, 4, 4)), rng, 0.84)
    rect(0, 965, 2220, 150, "352335")


@cached
def wanchun():
    with move(370, 466):
        rect(-245, -25, 490, 96, "986144")
        arch.marble(-226, -17, 452, 0.89)
        for i in range(-3, 4):
            x = i * 61
            rect(
                x - 7,
                -150,
                14,
                129,
                lin(x - 7, 0, x + 7, 0, "67201c", "c63615", "692021"),
            )
        for i, (y, w, h) in enumerate(
            [(-147, 555, 72), (-236, 486, 70), (-323, 414, 78)]
        ):
            arch.frieze(-0.367 * w, y - 5, 0.734 * w, 34, 14)
            if i < 2:
                arch.hallbody(0, y - 39, w * 0.59, 51, 7)
            arch.roof(0, y, w, h, "gold", "lower" if i < 2 else "hip", 0.53)
        arch.tablet(0, -107, "万春亭", 0.86)


def signpost():
    for x in (86, 340):
        rect(x, 29, 42, 510, lin(x, 0, x + 42, 0, "3d2023", "965036", "371421"))
        rect(x - 3, 2, 48, 48, "603324", 1, 6)
        rect(x - 3, 18, 48, 5, "e9a955")
    pts = [(0, 34), (426, 34), (512, 128), (426, 222), (0, 222)]
    poly(pts, vert(29, 230, "ca7652", "78311e", "522424"))
    poly(pts, "4c191c", 1, 8)
    poly(
        [(13, 48), (418, 48), (490, 128), (418, 208), (13, 208), (13, 48)],
        "eba764",
        1,
        3,
    )
    word("景山", 53, 109, 49, "ffda88", 1, 1, 7, False)
    word("万春亭", 47, 188, 74, white, 1, 0, 4, False)
    for x in (335, 371):
        curve([(x, 95), (x + 33, 128), (x, 161)], "ffe6a0", 8)
    for x in (103, 358):
        for y in (57, 200):
            dot(x, y, 4.8, "472323")


def find(t):
    k = E(t, 0.15, 4.87)
    art.heaven(t, 3, 711, 188, 74)
    art.mountains(t, 3, 471)
    with move(1000 - 87 * k, 426 + 51 * k, 1 + 0.174 * k):
        rect(-1603, 305, 3000, 400, "42352c")
        wanchun(x=-264, y=-342, w=740, h=553, z=0.716, scale=1.45)
        woods(x=-1175, y=-388, w=2215, h=1080, scale=1.26)
    glow(721, 236, 643, "ffcf60", 0.36)
    fly(
        -131 + 378 * t,
        298 - 48 * t + 42 * sin(1.31 * t),
        0.87 - 0.118 * t,
        t + 8,
        1.56,
        1,
        -9,
        wh=True,
    )
    art.branch(t, True, -348 - 174 * k, -112 - k * 42, 1.07, 661)
    art.branch(t, False, -502, -202 + 0.6 * k, 1.14, 241)
    with move(96 - 470 * k, 416 + 157 * k, 1.03 + k * 0.27, rot=-2):
        signpost()
    art.scatter(t, 673, 14)
    shade(0.53)


@cached
def stairwood():
    R = RNG(3551)
    for j in range(4):
        for i in range(27):
            x = 100 + i * 123 + R.uniform(-53, 53)
            art.grove(
                x,
                212 + 113 * j + R.uniform(-74, 72),
                R.uniform(72, 165),
                R.choice([1, 2, 3, 4]),
                R,
                1.2,
            )
    rect(1, 511, 3528, 651, "493024")
    for j in range(3):
        for i in range(27):
            art.grove(
                89 + i * 133,
                531 + 142 * j + R.uniform(-66, 66),
                R.uniform(115, 183),
                R.choice([1, 2, 3, 4]),
                R,
                0.96,
            )
    for j in range(21):
        x = 120 + 153 * j + R.uniform(-64, 64)
        w = R.uniform(27, 65)
        y = R.uniform(616, 1100)
        curve(
            [(x, y), (x + 25, y - 280, x - 116, y - 581, x - 83, -25)],
            lin(x - w, 0, x + w, 0, "211d2a", "60412d", "b97439"),
            w,
            0.93,
        )
        for i in [-1, 1]:
            curve(
                [(x - 23, y - 365), (x - 36, y - 420, x + i * 233, y - 712)],
                "492625",
                w * 0.38,
            )
        art.grove(x + 16, 105 + 51 * sin(j * 27), 152, R.choice([0, 1, 2]), R, 1.14)
        art.grove(x, y + 71, 149, R.choice([1, 2, 3, 4]), R, 1.13)


def pillar(x, w):
    with move(x, 0, w / 220, 1):
        rect(
            -110,
            -7,
            220,
            929,
            lin(-110, 0, 110, 0, "471220", "b33017", "7d1b1a", "361428", "261729"),
        )
        line(-79, 0, -79, 906, "f57530", 5, 0.76)
        rect(-144, 749, 288, 191, vert(749, 914, "cf6535", "882321", "421d25"), 1, 6)
        rect(-141, 774, 286, 11, "491c22")


def ascent(t):
    k = t / 6
    p = t * 1.84
    stride = E(p % 1, 0.09, 0.81)
    count = floor(p) + stride
    art.heaven(t, 3, 1270, 242, 88)
    stairwood(x=-215 - 609 * k, y=-164 + 114 * k, w=3450, h=1210, scale=1)
    glow(1191, 244, 887, "ffdd74", 0.54)
    for i in range(-4, 19):
        x = 164 * i + 73 - 1422 * k
        y = 1281 - 69 * i + 610 * k
        rect(x, y, 165, 615, vert(y, y + 83, "ffd797", "c29069", "98644d", "67443f"))
        rect(x - 5, y, 171, 14, "ffe1a1")
        if not i % 3:
            rect(
                x + 64,
                y - 161,
                40,
                168,
                lin(x + 62, 0, x + 100, 0, "957967", "ffdfa3", "b57f53"),
            )
            dot(x + 84, y - 171, 26, "ffdfa1")
            line(x + 84, y - 104, x + 575, y - 309, "d59251", 25)
            line(x + 84, y - 111, x + 575, y - 318, "ffe2ac", 13)
    with move(
        440 + 180.4 * p - 1422 * k + 3 * sin(tau * p),
        525 - 76 * (0.62 * count + 0.38 * p) + 610 * k,
        1.18,
        rot=3.2 + sin(p * pi),
    ):
        traveller(
            t, 0.043 + 0.025 * sin(t * 5), -15 + 2 * cos(p * pi), 0.64, cos(p * pi)
        )
    art.branch(t, True, -222 - 601 * k, -202, 1.143, 82)
    art.scatter(t, 179, 17)
    if t > 4.85:
        pillar(2192 - 1210 * (t - 4.85), 577)
    shade(0.48)
