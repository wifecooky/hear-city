"""Shibuya looking west. The same corner at two different times of day."""

from orange import *
from lettering import shop_letter

roads = [
    (172, 849, 1137, 388, 214),
    (502, 385, 1516, 836, 204),
    (-80, 528, 322, 839, 193),
    (372, 378, 1224, 377, 98),
    (1304, 374, 1726, 614, 159),
    (-148, 944, 1696, 919, 170),
]


def bar(a, b, d, h, n, colour):
    x, y = a
    u, v = b
    # Parallel strips recede towards the other kerb.
    dx = u - x
    dy = (v - y) * 2
    l = hypot(dx, dy)

    def pos(r, s):
        f = lerp(y, v, r)
        k = (0.63 + 0.00045 * f) * s
        return (x + r * dx - dy / l * k, f + 0.5 * dx / l * k)

    for j in range(n):
        r = (j + 0.24) / n
        q = (j + 0.79) / n
        poly([pos(r, -d), pos(q, -d), pos(q, d), pos(r, d)], colour, 0.83)


def wall_sign(x, y, w, word, fill, inkcol, icon):
    # Vertical blades sit on their own bays, with a short visible support and edge.
    sz = w * 0.63
    h = w * (1.22 + 0.735 * len(word))
    with move(x, y):
        for a in (0.14, 0.84):
            rect(-6, a * h, w + 11, 5, "322f46")
        rect(5, 6, w, h, "211d37", 0.68, 3)
        rect(-1, -1, w + 2, h + 2, "332743", 1, 3)
        rect(
            0,
            0,
            w,
            h,
            lin(
                0, 20, w, 22, mix(fill, "fffad1", 0.2), fill, mix(fill, "452a45", 0.15)
            ),
            1,
            2,
        )
        for s in (3, w - 3):
            line(s, 3, s, h - 3, inkcol, 1, 0.39)
        line(4, w * 0.87, w - 4, w * 0.87, inkcol, 1, 0.59)
        with move(w * 0.5, w * 0.47, w / 54):
            c = inkcol
            if icon == "book":
                for k in (-1, 1):
                    with move(0, 0, k, 1):
                        poly(
                            [(1, 9), (2, -9), (9, -14, 17, -11), (17, 6), (9, 4, 1, 9)],
                            c,
                        )
                        curve([(2, 12), (9, 9, 20, 9), (20, -7)], c, 1.4)
            elif icon == "coffee":
                poly([(-15, -3), (11, -3), (10, 13, -12, 13, -15, -3)], c)
                oval(11, 2, 5, 4, c, 1, 2.5)
                for i in (-5, 2):
                    curve([(i, -6), (i - 4, -10, i + 5, -10, i, -15)], c, 1.65)
                line(-16, 12, 15, 12, c, 2.3)
            elif icon == "disc":
                for rad0 in (4, 9, 14):
                    ring(0, 0, rad0, c, 2)
                dot(0, 0, 3, c)
                line(0, -11, 0, -7, fill, 4.6)
            elif icon == "camera":
                rect(-16, -9, 32, 21, c, 1, 4)
                rect(-8, -13, 16, 6, c, 1, 2)
                dot(0, 1, 8, fill)
                ring(0, 1, 4, c, 2)
            else:
                bloom(0, -1, 15, c, "f76b64", 12)
        for j, ch in enumerate(word):
            shop_letter(ch, w / 2, w * (1.53 + j * 0.735), sz, inkcol)
        for v in (6, h - 6):
            dot(w * 0.5, v, 1.4, inkcol, 0.64)


def crossing_signs():
    wall_sign(343, 87, 59, "書店", "314571", "fff4d4", "book")
    wall_sign(460, 125, 51, "珈琲", "ffedc8", "74394b", "coffee")
    wall_sign(591, 143, 45, "音楽", "bd4252", "fff2c8", "disc")
    wall_sign(994, 134, 43, "写真", "236066", "fff2dd", "camera")
    wall_sign(1388, 87, 47, "花屋", "397577", "fff8db", "bloom")
    # Leave the mouths of side streets visible between shopfronts.
    with move(844, 221):
        for side in (-1, 1):
            rect(side * 97 - 3, -27, 6, 112, "4e3546")
            dot(97 * side, -25, 4, "fff7cd")
        rect(-101, -22, 202, 41, "422e44", 1, 5)
        rect(-98, -19, 196, 34, "fff4da", 1, 4)
        rect(-95, -17, 190, 30, "a4393f", 1, 4)
        text("センター街", 0, 8, 24, "ffeec4", True)
        for x in (-79, 79):
            glint(x, -2, 0.6, 0.83)
    # The screen advertises a camera and echoes the two friends' photographs.
    with move(1054, 3):
        rect(-5, -6, 324, 266, "181d3c", 1, 7)
        rect(0, 0, 314, 252, "202e49", 1, 5)
        with crop(6, 5, 302, 201):
            rect(6, 4, 302, 205, lin(13, 21, 277, 190, "144376", "287d99", "85d9cc"))
            dot(159, 110, 91, "ffe9b8")
            for j in range(12):
                x = (j * 77) % 306 + 4
                y = (j * 119) % 217 + 7
                with move(x, y, 0.26 + 0.18 * (j % 4), rot=37 * j):
                    poly(
                        [
                            (0, 0),
                            (-22, -5, -29, -21, -30, -27),
                            (-19, -38, -6, -40, -2, -36),
                            (0, -28),
                            (4, -38),
                            (21, -36, 25, -33, 30, -26),
                            (10, -16, 3, -7, 0, 0),
                        ],
                        "ffce63" if j % 2 else "fff3ba",
                    )
                    line(0, 0, 0, 12, "ffd578", 2)
            with move(155, 118, 1.52, rot=-9):
                rect(-65, -32, 136, 78, "23384c", 0.28, 10)
                rect(-55, -42, 19, 11, "2d3046", 1, 3)
                rect(-23, -42, 52, 14, "fff2cc", 1, 4)
                rect(-67, -34, 134, 73, "fff0cb", 1, 8)
                rect(-66, -14, 132, 48, "b13143", 1, 4)
                for k in range(5):
                    line(45 + k * 3, -8, 45 + k * 3, 29, "842a40", 1.5)
                rect(34, -29, 18, 12, "392d40", 1, 4)
                dot(-48, -24, 3, "c14649")
                for r, c in [
                    (33, "512238"),
                    (30, "ffe2ab"),
                    (26, "20304a"),
                    (21, "3b8193"),
                    (15, "19213c"),
                ]:
                    dot(0, 2, r, c)
                oval(-9, -8, 7, 4, "fffbd5", 0.92)
                dot(11, 11, 3, "8be1db")
            for j in range(3):
                glint(245 + 21 * j, 37 + 26 * j, 1.41 - 0.33 * j, 0.97)
        for x in (21, 293):
            line(x - 6, 230, x + 6, 230, "f0c894", 2)
        text("SHIBUYA", 157, 244, 37, "ffedbe", True)
        for x in range(6, 308, 10):
            dot(x, 254, 1.4, "ffc573")
    rect(1449, 44, 95, 219, "4c2537", 1, 6)
    rect(1445, 39, 94, 221, vert(39, 262, "ef5644", "ac2240"), 1, 5)
    for s in (-1, 1):
        line(1492 + s * 41, 45, 1492 + s * 41, 254, "ffd98b", 2)
    for j, ch in enumerate("渋谷"):
        shop_letter(ch, 1492, 132 + 84 * j, 69, "fff1cf")
    for y in (57, 239):
        line(1461, y, 1523, y, "ffd289", 2)


@lru_cache(2)
def blocks(dark):
    def paint_city():
        rnd = random.Random(136)
        rect(
            0,
            0,
            1600,
            900,
            vert(
                0, 375, "172857" if dark else "c27377", "694678" if dark else "ffda96"
            ),
        )
        rect(
            0,
            300,
            1600,
            600,
            vert(
                300,
                912,
                *(
                    ["212c49", "414570", "253656"]
                    if dark
                    else ["805b6d", "ae7b75", "665667"]
                ),
            ),
        )
        # The opening into the shopping street.
        for j in range(27):
            x = 550 + j * 39
            y = rnd.uniform(139, 217)
            rect(x, y, 58, 327 - y, "3f3f68" if dark else "885e71")
            for n in range(6):
                line(
                    x + 5,
                    y + 20 * n + 13,
                    x + 29,
                    y + 20 * n + 13,
                    "ffd595",
                    5,
                    rnd.uniform(0.15, 0.99),
                )
        for j, (x, w, h, y) in enumerate(
            [
                (-93, 340, 415, 404),
                (192, 158, 335, 351),
                (329, 141, 252, 323),
                (442, 135, 203, 313),
                (565, 127, 196, 317),
                (682, 69, 162, 298),
                (752, 72, 126, 301),
                (956, 128, 195, 316),
                (1062, 314, 410, 335),
                (1367, 119, 328, 346),
                (1483, 172, 408, 411),
            ]
        ):
            c = (
                ["274b64", "3e3a65", "2d395d", "60516e"][j % 4]
                if dark
                else ["864e5c", "895c65", "5b4966", "a0706b"][j % 4]
            )
            rect(x, y - h, w, h, lin(x, 0, x + w, 0, c, "262846" if dark else "55445c"))
            rect(x, y - h, w, 7, "ffca78")
            for b in range(1, h // 29):
                for n in range(w // 26):
                    z = x + 8 + 25 * n
                    rect(
                        z,
                        y - 29 * b,
                        19,
                        18,
                        rnd.choice(["ffdb89", "7edade", "fffac8", "ff976d", "10192d"]),
                        rnd.uniform(0.35, 0.95) if dark else rnd.uniform(0.3, 0.64),
                    )
            for a in range((w - 10) // 38):
                rect(x + 6 + a * 38, y - 42, 34, 34, "ffcd78", 0.83)
                rect(x + 6 + a * 38, y - 48, 34, 10, "d44834")
        # Curved corner tower, distinct rim light at dusk.
        rect(
            98,
            -23,
            190,
            394,
            lin(91, 0, 290, 0, "313850", "a2a4a9", "6a7697", "393856"),
        )
        for j in range(19):
            rect(103 + 10 * j, -30, 2, 371, "fff7bd", 0.35)
        for j in range(6):
            curve([(93, j * 63), (168, j * 63 + 21, 289, j * 63)], "14213d", 7)
        rect(86, 78, 213, 105, lin(76, 0, 282, 10, "1a2040", "344d76", "362743"), 1, 7)
        glow(194, 130, 141, "fc7b67", 0.24, 0.55)
        for d in (84, 176):
            curve([(95, d), (184, d + 7, 290, d)], "f08980", 1.5, 0.72)
        text("109", 194, 162, 93, "ffd0a9", True)
        rect(132, 285, 116, 69, "1d253c")
        for j in range(4):
            rect(140 + 28 * j, 296, 20, 58, "ffc176", 0.85)
        crossing_signs()
        rect(1045, 268, 323, 63, "162a56")
        for j in range(13):
            rect(1052 + 24 * j, 271, 18, 46, "ffedb0", 0.81)
        for i in range(150):
            x = rnd.uniform(0, 1600)
            k = rnd.uniform(3, 21)
            rect(
                x,
                359,
                k,
                rnd.uniform(90, 525),
                vert(
                    357,
                    795,
                    (
                        rnd.choice(["f8ae6b", "fa9684", "9abbff", "aaeeff"]),
                        rnd.random() * 0.24,
                    ),
                    ("3f527b", 0),
                ),
            )
        for a, b, x, y, d in roads:
            bar(
                (a, b),
                (x, y),
                d * 0.49,
                0,
                int(hypot(a - x, (b - y) * 2) / 60),
                "bec9dd" if dark else "ffedc3",
            )
        for j in range(2):
            x = -1 if j else 1601
            with move(x, 325, 1 if j else -1, 1):
                poly(
                    [(-20, -22), (277, -12), (435, 26), (194, 181), (-16, 189)],
                    "313d53" if dark else "856878",
                )
                curve([(0, 185), (175, 181), (429, 28)], "fff3bc", 6)
                for m in range(3):
                    a = 36 + 68 * m
                    rect(a, 38, 14, 91, "2f263a")
                    for n in range(20):
                        dot(
                            a + rnd.uniform(-52, 51),
                            rnd.uniform(-36, 57),
                            rnd.uniform(14, 34),
                            rnd.choice(["133646", "124f50", "315c53", "5d7247"]),
                        )
                for i in range(13):
                    line(16 * i, 158, 16 * i, 176, "2c273a", 6)
                line(0, 157, 194, 157, "dfc285", 5)
        for x, y in [
            (272, 389),
            (545, 324),
            (687, 318),
            (971, 320),
            (1348, 365),
            (1401, 385),
            (1491, 456),
        ]:
            line(x, y - 99, x, y, "171f3d", 4)
            glow(x, y - 99, 54, "ffb35b", 0.91)
            dot(x, y - 99, 8, "fff5c2")
        glow(843, 275, 231, "8e94f0" if dark else "ffc275", 0.29 if dark else 0.38)

    return plate(1600, 900, paint_city)


def little(x, y, k, side, phase, coat, hair, j, toward, dirx=1, diry=0):
    with move(x, y, k * side, k):
        oval(0, 1, 26, 5, "161425", 0.39)
        z = cos(TAU * phase)
        bob = 1.6 * cos(2 * TAU * phase)
        skin = "e39e69" if j % 4 else "bc7253"
        cap = "172336" if j % 3 else "433752"
        for n in range(2):
            trouser(
                phase + n * 0.5,
                33,
                2 * (1 - 2 * n),
                38,
                bob,
                cap if n else "25243d",
                "292435" if j % 3 else ivory,
                0.255,
                dirx,
                diry,
            )
        with move(0, -79 + bob):
            a = -10 * z
            line(1, 7, 9 + a, 36, skin, 7)
            rect(-15, 0, 31, 53, coat, 1, 10)
            if j % 4 == 1:
                poly([(-11, 17), (10, 16), (22, 62), (-21, 63)], coat)
                rect(-16, 24, 31, 10, "ffa85a")
            if j % 4 == 0:
                rect(-20, 1, 21, 37, "674843", 1, 7)
            line(-6, 10, -4 - a, 37, coat, 10)
            dot(-4 - a, 38, 4, skin)
            if j % 3 == 1:
                ring(-1 - a, 40, 6, "80543c", 2)
                rect(-12 - a, 44, 23, 18, ivory, 1, 2)
            # On the nearly horizontal roads show the profile rather than
            # the back of the head. Keep the fringe above the eye.
            profile = abs(toward) < 70
            oval(-2, -10, 15, 17, hair)
            if toward >= 0 or profile:
                oval(5, -6, 12, 14, skin)
                if profile:
                    dot(16, -4, 2, skin)
                oval(-2, -16, 16, 10, hair)
                oval(-9, -7, 9, 14, hair)
                dot(11, -6, 1.65, "231e28")
                dot(0, -4, 3.1, skin)
            else:
                oval(0, -4, 15, 12, hair)
                dot(13, -2, 2.7, skin)
            if j % 4 == 1:
                dot(-9, -25, 8, hair)
                dot(-4, -21, 3, "ffb559")


def rivers(t, night):
    # Positions are in the crosswalk plane. Each person keeps the same lane,
    # stride and starting phase as the camera pulls back.
    rng = random.Random(974)
    stream = []
    coats = (
        "fff0c2",
        "7e9ea6",
        "df7356",
        "162d53",
        "ffe9c3",
        "577396",
        "e3b64e",
        "fff9df",
        "624868",
        "343854",
        "b74950",
        "237577",
    )
    elapsed = t - 2.43
    for n, (a, b, x, y, d) in enumerate(roads):
        dx = x - a
        dy = (y - b) * 2
        L = hypot(dx, dy)
        count, lanes = ((27, 3), (27, 3), (10, 2), (10, 2), (9, 2), (13, 2))[n]
        for main in [1, -1]:
            near = main * dy < 0 or n == 5
            pitch = 88 if near else 68
            front = (541, 485, 268, 387, 233, 821)[n]
            for lane in range(lanes):
                head = front - rng.uniform(0, 126)
                pace = rng.uniform(102, 119) if near else rng.uniform(73, 91)
                for j in range(lane, count, lanes):
                    speed = pace + rng.uniform(-6, 6)
                    dist = (
                        head
                        - pitch * (j // lanes)
                        + rng.uniform(-13, 13)
                        + speed * elapsed
                    )
                    if night:
                        dist = rng.uniform(0.055, 0.927) * L + speed * (t - 2.5) * 0.66
                    z = main * d * 0.45 * (lane + rng.uniform(0.25, 0.75)) / lanes
                    p = dist / L if main == 1 else 1 - dist / L
                    xx = a + p * dx - z * dy / L
                    yy = b + (p * dy + z * dx / L) * 0.5
                    # Keep the waiting line on the pavement, clear of shop fronts.
                    if yy < 393:
                        depth = 393 - yy
                        yy = 393 - depth / (1 + depth / 83)
                        xx += 12 * sin(2.79 * j) * e(depth, 0, 92)
                    k = rng.uniform(0.90, 1.09) * (0.39 + (yy - 210) * 0.00104)
                    cadence = rng.uniform(1.12, 1.38)
                    ph = rng.random() + elapsed * cadence
                    stride = speed / (66 * cadence * k)
                    coat = rng.choice(coats)
                    hair = rng.choice(
                        ("19253c", "492634", "322237", "242235", "272334")
                    )
                    style = rng.randrange(12)
                    if not -46 < xx < 1646 or not 261 < yy < 1098:
                        continue
                    stream.append(
                        (
                            yy,
                            xx,
                            k,
                            main,
                            ph,
                            coat,
                            hair,
                            style,
                            main * dy,
                            dx / L * stride,
                            main * dy / L * 0.5 * stride,
                        )
                    )
    if night:
        for j in range(2):
            p = 0.42 + (t - 2.5) * 0.049
            stream.append(
                (
                    879 - p * 461 + 36 * j,
                    196 + p * 965 + 41 * j,
                    1.21,
                    1,
                    t * 1.04 + j * 0.1,
                    "cd4742" if j else "16608c",
                    "2b1c2f",
                    1,
                    -1,
                )
            )
    for yy, xx, *z in sorted(stream):
        little(xx, yy, *z)


def signalbox(x, y, k, go):
    with move(x, y, k):
        rect(-6, 0, 12, 296, "222a3d")
        rect(-26, -16, 54, 114, "141c2e", 1, 10)
        for j in range(2):
            c = "4ef8ac" if j else "ff5d49"
            with move(0, 13 + 54 * j):
                dot(0, 0, 23, "374055")
                if j == go:
                    glow(0, 0, 46, c, 0.68)
                    dot(0, -13, 4, c)
                    line(0, -7, -2, 3, c, 6)
                    for n in (-1, 1):
                        line(-1, 3, n * (9 if j else 3), 14, c, 4)
                        line(0, -6, n * (11 if j else 7), 1, c, 3)
