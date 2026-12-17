"""Two exposures from the same camera. An unplanned visit, then an invitation."""

from walkabout import *

RAIL = 747
BIRD = 65.5
FALL = 64


def reticle(a=1, focus=0):
    if a <= 0.001:
        return
    col = mix("fff8de", "92f8cf", focus)
    for x, dx in ((98, 1), (1502, -1)):
        for y, dy in ((71, 1), (829, -1)):
            for w, c, b in [(8, "261823", 0.38), (3.4, white, 0.95)]:
                curve([(x, y + 74 * dy), (x, y), (x + 93 * dx, y)], c, w, a * b)
    for x, d in [(718, 1), (882, -1)]:
        for w, c, b in [(5, "1d1e22", 0.42), (2.4, col, 1)]:
            curve(
                [(x + 26 * d, 401), (x, 401), (x, 499), (x + 26 * d, 499)], c, w, b * a
            )
    dot(800, 450, 3.4, col, a)
    for i in range(-9, 10):
        x = 800 + 16 * i
        line(x, 817, x, 817 - (16 if not i % 3 else 7), white, 2, a * 0.88)
    rect(791 + int(43 * (1 - focus)), 790, 18, 4, col, a)
    if focus > 0:
        dot(1461, 788, 7, col, focus * a)


def hall(t, z, cx, cy):
    with move(800 - z * cx, 450 - z * cy, z):
        imp.palace(t, flock=False)
    shade(0.46)


def tight(t):
    k = E(t, 0.18, 1.7) - E(t, 2.0, 3.88)
    hall(0.6 + t * 0.29, 1.963 - 0.24 * E(t, 1.63, 3.9), 777 + 145 * k, 411 - 66 * k)
    reticle(1, 0)


def mask(t):
    k = E(t, 0, 2.8)
    hall(1.92 + 0.153 * t, 1.22 - 0.182 * k, 783 + 17 * k, 411 + 29 * k)
    v = t - 4
    if v > -1.8:
        fly(
            817 + 1071 * v,
            471 - 130 * v + 9 * sin(v * 8),
            4.9 + 0.79 * v,
            1.72 + v,
            1.56,
            1,
            -5,
            bank=0.12,
            wh=True,
        )


def spoil(t):
    mask(t)
    reticle(1 - E(t, 3.87, 3.99), E(t, 1.67, 1.83))
    rect(0, 0, 1600, 900, "fff5cb", 0.36 * E(t, 3.932, 4))


def panorama(t, k):
    art.heaven(t, 3, 1048, 129 + 33 * k, 81, 343)
    art.mountains(t, 3, 284 + 82 * k)
    z = 0.888 - 0.23 * k
    y = 238 + 69 * k
    imp.citadel(x=800 - 1500 * z + 31 * (0.5 - k), y=y, w=3000, h=1004, z=z, scale=1.27)
    rect(
        0,
        y - 86,
        1600,
        210,
        vert(y - 83, y + 121, ("fed298", 0), ("ffe1a6", 0.6), ("fad096", 0)),
    )
    glow(1066, 239, 563, "ffcf69", 0.42)
    art.sparkle(t, 96, 31)


def reveal(t):
    k = E(t, 0.13, 7.03)
    panorama(t, k)
    with move(-320, 703 + 274 * k, 1.23):
        m.copse(797, False, w=2291, h=452)
    for d in (-1, 1):
        pillar(800 + d * (562 + 527 * k), 230)
    with move(-427, -20 - 351 * k):
        rect(0, 0, 2456, 153, "16283a")
        arch.frieze(0, 27, 2466, 111, 24)
    art.branch(t, True, -467 - 195 * k, -242 - 73 * k, 1.01, 107)
    art.scatter(t, 288, 9)
    shade(0.28)
    if t < 1.06:
        pillar(800 - 1210 * t, 577)
    q = E(t, 3.12, 4.22) - E(t, 6.61, 7.94)
    glow(336, 751, 613, "221128", q * 0.88, 0.34)
    word("景山", 114, 771 + 12 * (1 - q), 84, white, q, 0, 5, False, 0.78)
    line(324, 712, 324, 778, gold, 2.7, q)
    word("万春亭", 358, 770 + 12 * (1 - q), 65, white, q, 0, 5, False, 0.78)


def foreground(t, bird=True):
    panorama(t, 1.02 + 0.022 * sin(0.61 * t))
    eve.timber(x=-133, y=RAIL, w=2457, h=361, z=0.9, scale=1.26)
    if bird and t >= 1.05:
        with move(1221 + 976 * 0.796, RAIL - 682 * 0.796, -0.796, 0.796):
            arrival.draw_landing(t - 1.5, fixed_camera=True)
    shade(0.33)


def empty(t):
    foreground(t - 11, False)
    reticle(E(t, 0.21, 1.06), E(t, 1.29, 1.49))


def waitfor(t):
    art.heaven(t, 3, 1241, 202, 103)
    art.mountains(t, 3, 499)
    m.hutongs(-207 - 17 * t, 526, 0.795, 73)
    m.copse(94, False, x=-39, y=541, w=2271, h=458, z=0.94)
    glow(1164, 286, 825, "ffbf57", 0.48)
    pillar(133, 331)
    eve.timber(x=-116, y=814, w=2457, h=356, z=0.84)
    up = 1 - E(t, 0.3, 1.54) + E(t, 5.22, 6.71)
    tilt = 7 - 19 * E(t, 1.32, 3.08) + 6 * E(t, 4.5, 5.56)
    with move(
        603 - 32 * sin(0.43 * t), 417 + 5 * cos(2 * t), 1.69 + 0.083 * sin(t * 0.55)
    ):
        traveller(t + 1.08, up, tilt, E(t, 1.85, 3.61))
    art.scatter(t, 311, 8)
    shade(0.47)
    a = E(t, 2.08, 2.71) - E(t, 4.96, 5.64)
    glow(1219, 550, 547, "1d1329", a * 0.74, 0.36)
    word("这回，等你入镜。", 1224, 567, 62, white, a, 0, 2, True, 0.8)


def guest(t):
    foreground(t)
    reticle(1 - E(t, 5.83, 5.98), E(t, 0.36, 0.58))
    rect(0, 0, 1600, 900, "fff3db", 0.41 * E(t, 5.93, 6))


@lru_cache(2)
def still(final):
    old = f.A, f.C, f.S
    f.S = 1.2
    try:
        a = f.frame(foreground if final else mask, 6 if final else 4)
        return sk.Image.fromarray(a, colorType=sk.ColorType.kRGBA_8888_ColorType)
    finally:
        f.A, f.C, f.S = old


def photo(final, x, y, z, rot, caption=""):
    with move(x, y, z, rot=rot):
        h = 1114 if caption else 986
        for j in range(5):
            rect(
                -849 - j * 2, -484 + j, 1704 + 4 * j, h + 14 + 2 * j, "190b18", 0.097, 5
            )
        rect(
            -846,
            -494,
            1692,
            h,
            lin(-750, -510, 615, 613, "fff9e6", "ffe9c9", "fff6dc"),
            1,
            4,
        )
        f.C.drawImageRect(still(final), sk.Rect.MakeXYWH(-800, -450, 1600, 900), f.samp)
        if caption:
            word(caption, 0, 569, 85, "59322a", 1, 0, 5)


def oops(t):
    rect(0, 0, 1600, 900, rad(710, 409, 958, "94432b", "391f28", "201327"))
    k = 1 - (1 - clamp(t / 0.91)) ** 3
    photo(
        False, 800, 450 - 50 * k, 1 - 0.297 * k - 0.006 * t, -3.2 * k, "咦，谁抢了镜？"
    )
    rect(0, 0, 1600, 900, "ffefbb", 0.81 * (1 - E(t, -0.02, 0.18)))


@cached
def leaves():
    rng = RNG(672)
    rect(
        0,
        0,
        1600,
        900,
        lin(14, 0, 1598, 924, "2b121e", "522022", "93301a", "671d22", "311828"),
    )
    for j in range(1100):
        x, y = rng.uniform(0, 1600), rng.uniform(0, 900)
        oval(
            x,
            y,
            rng.uniform(0.6, 16),
            0.63,
            rng.choice(("ffd079", "221626")),
            rng.uniform(0.018, 0.085),
        )
    for j in range(2):
        line(38 + 9 * j, 0, 38 + 9 * j, 900, "f2b56b", 0.81, 0.72)
    for j in range(18):
        line(11, 18 + 53 * j, 43, 18 + 53 * j, "240e1b", 4.8)
        line(12, 18 + 53 * j, 43, 18 + 53 * j, "ea9958", 1.56, 0.87)


def album(t):
    leaves(w=1600, h=900)
    k = E(t, 1.1, 3.87)
    art.branch(t, False, -201, -276, 0.77, 88, 1)
    art.branch(t, True, -403, -206, 1.03, 601, 0)
    a = E(t, 3.23, 4.45)
    glow(1274, 263, 411, "401423", 0.74 * a, 0.43)
    photo(False, 1292 + 672 * (1 - E(t, 2.75, 4.45)), 568, 0.269, 6.8, "第一张也留着。")
    photo(
        True, 800 - 237 * k, 450 - 52 * k, 1 - 0.447 * k, -3.1 * k, "景山万春亭，向南看"
    )
    with move(1271, 277 + 23 * (1 - a), 0.655):
        word("听见北京", -16, 0, 157, "ffefc4", a, 0, 5, True, 0.7)
        seal(323, -53, 1.26, a, "金秋")
    word("等一声鸽哨", 1260, 349, 43, "ffdf9f", a, 1, 7, True, 0.62)
    for d in (-1, 1):
        line(1265 + 142 * d, 333, 1265 + 191 * d, 333, "ffca74", 1.8, a)
    shade(0.29)
    rect(0, 0, 1600, 900, "fff5cc", 0.74 * (1 - E(t, -0.014, 0.18)))
