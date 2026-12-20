"""A vermilion ryukin, a young traveller in indigo and a painted Edo wind bell."""

from light import *
from lettering import location
from faces import face, feet, trouser

ivory = "fff3cd"
red = "de3924"
blue = "122d4a"


def tag(t, start, place, stamp="夏", length=3.8):
    a = e(t, start, start + 0.45) * e(t, start + length, start + length - 0.5)
    location(place, stamp, a)


def glint(x, y, s, a=1):
    with move(x, y, s):
        glow(0, 0, 17, "ffdf94", a)
        poly(
            [
                (-3, -2),
                (0, -15),
                (2, -2),
                (11, 0),
                (1.5, 2),
                (0, 14),
                (-2, 2),
                (-12, 0),
            ],
            "fffad3",
            a,
        )


def goldfish(t, live=1, mark=1, design=0):
    """Coordinates point to the right. Delayed tail rays and narrow beating paired fins."""
    v = t * 4.5
    swing = live * (0.68 * sin(v) + 0.25 * sin(1.7 * v))
    w = live * (0.74 * sin(v - 0.78) + 0.26 * sin(1.7 * v - 1.24))
    trail = live * sin(v - 1.6)
    a, b = -59 + 4 * swing, 12 * swing
    # three lobes, each anchored behind the caudal peduncle
    for i in (0, 1, 2):
        h = [-85, 66, -16][i]
        dx = [-170, -186, -198][i] + 15 * trail
        dy = h + w * 33 + 12 * trail
        c1 = h * 0.25 + 36 * swing
        c2 = h * 1.1 + 32 * w
        p = path(
            [
                (a, b),
                (-111, c1 - 8, dx + 59, c2 - 24, dx, dy),
                (dx + 46, dy + 4, dx + 58, dy + 45 - 19 * i, -97, 20 + 16 * swing),
                (-76, 5 + swing * 15, a, b),
            ]
        )
        draw(
            p,
            lin(a, b, dx, dy, "ff6235", "ffb68b", ("fff7df", 0.97), ("fff7df", 0.62)),
            0.94,
        )
        draw(p, "fff6d0", 0.65, 1.9)
        with clip(p):
            for j in range(6):
                curve(
                    [
                        (a, b + j),
                        (-111, c1 + j * 2, dx + 35, c2 + 6 * j, dx, dy + 5 * j),
                    ],
                    "fff5d0",
                    1.2,
                    0.65,
                )
    with move(-17, -24, rot=-6 + swing * 6):
        poly(
            [
                (-47, 19),
                (-51, -12, -71, -27, -82, -28),
                (-38, -33, -15, -61, 22, -32),
                (23, -13, 36, -8, 42, 1),
            ],
            lin(1, -52, 2, 6, "fff7d5", "ff8a3e", "ba2d29"),
        )
        for j in range(7):
            curve(
                [(20 - 6 * j, 0), (21 - 8 * j, -19, -2 - j * 9, -35 + j * 1.6)],
                "ffdf90",
                1.6,
                0.8,
            )
    poly(
        [(-29, 27), (-55, 47, -49, 57, -84, 69), (-31, 71, 1, 50, 7, 31)],
        vert(32, 68, "ea4633", "fff9d7"),
        0.86,
    )
    p = path(
        [
            (-78, b),
            (-53, -4 + b, -50, -61, 6, -57),
            (34, -56, 43, -37, 61, -31),
            (80, -23, 76, -3, 84, 2),
            (86, 4, 80, 7, 82, 9),
            (77, 30, 44, 48, 9, 48),
            (-42, 48, -45, 12 + b, -78, b),
        ]
    )
    draw(p, rad(26, -14, 74, "fff9d9", "fff2cc", "ec8570", "c93620"))
    with clip(p):
        poly(
            [
                (-81, -65),
                (96, -70),
                (89, 6),
                (71, -6, 54, 17, 34, 6),
                (23, -1, 30, -24, 10, -19),
                (-5, -12, -7, 18, -27, 15),
                (-46, 10, -54, 1, -78, 11),
            ],
            rad(3, -39, 80, "ff9942", "f83316", "bc1924"),
        )
        oval(-16, 29, 14, 5, "ffa060", 0.67)
        for j in range(6):
            for i in range(7):
                x = -54 + i * 13 + 6 * (j % 2)
                y = -43 + j * 13
                curve(
                    [(x, y - 5), (x - 8, y, x, y + 6)], "fff3b3", 1.5, 0.46 - 0.04 * j
                )
        curve([(33, -24), (17, -5, 18, 12, 36, 26)], "ba3a21", 2, 0.62)
        curve([(34, -22), (23, -4, 22, 11, 38, 25)], "fffcca", 2, 0.7)
        oval(0, -46, 15, 4, "fff7c7", 0.43)
    with move(16, 13, rot=-11 + live * sin(6.5 * t) * 22):
        poly(
            [(0, 0), (-30, 3, -40, 35, -50, 36), (-15, 47, 1, 23, 0, 0)],
            lin(1, 1, -36, 29, "bf3125", "ff7435", ("fffcea", 0.89)),
            0.87,
        )
        for j in range(4):
            curve(
                [(0, 2), (-8 - j * 2, 16 + j * 1.8, -24 - j * 6, 34)], ivory, 1.45, 0.74
            )
    dot(57, -10, 14, "ffad54")
    dot(57, -10, 11, ivory)
    dot(60, -10, 9 * mark, "2a1624")
    dot(64, -14, 3.8 * mark, "ffffff")
    curve([(74, 7), (77, 9, 82, 6)], "992c29", 1.8)
    curve([(-42, -30), (-18, -69, 19, -58, 32, -43)], "fff9be", 2.6, 0.81)


def vessel(r, back):
    p = path(
        [
            (-r * 0.69, r * 0.71),
            (-1.37 * r, 0.1 * r, -0.85 * r, -1.07 * r, 0, -r),
            (0.85 * r, -1.07 * r, 1.37 * r, 0.1 * r, 0.69 * r, 0.71 * r),
            (0.48 * r, 0.78 * r, -0.48 * r, 0.78 * r, -r * 0.69, r * 0.71),
        ]
    )
    if back:
        draw(
            p,
            lin(
                -r,
                -r,
                r,
                r,
                ("feffeb", 0.34),
                ("b8fffe", 0.18),
                ("007993", 0.12),
                ("fff5ba", 0.53),
            ),
        )
        draw(p, "e1fffa", 0.55, r * 0.018)
        oval(0, 0.7 * r, 0.685 * r, 0.075 * r, "215067", 0.35)
        oval(0, 0.7 * r, 0.684 * r, 0.075 * r, "fffdeb", 0.76, 2.6)
    else:
        with move(sc=r / 100):
            curve([(-82, 25), (-109, -37, -46, -102, -1, -98)], "ffffe6", 2, 0.97)
            curve([(-78, -35), (-68, -61, -42, -76, -24, -79)], "ffffff", 6, 0.81)
            oval(-80, -15, 3.1, 7.7, "ffffff", 0.96)
            curve([(69, 56), (91, 27, 104, -30, 63, -68)], "fff6cd", 2.1, 0.72)
            curve([(-68, 70), (-36, 78, 43, 78, 68, 70)], "f4ffff", 3.2, 0.96)
            for i in range(9):
                line(
                    i * 5 + 16,
                    74 - (i / 4) ** 2,
                    i * 5 + 15,
                    75 - (i / 4) ** 2,
                    "ffffff",
                    1.4,
                    0.82,
                )


def bell(
    t,
    angle=0,
    paper=0,
    style=0,
    st=1,
    thread=260,
    stamp=False,
    mirror=False,
    show=True,
    scarlet=False,
):
    line(0, -thread, 0, -94, "922629", 3.3)
    line(1, -thread, 1, -97, "ffaf6b", 1)
    oval(0, -97, 9, 4, "92cbc6")
    dot(0, -103, 4.4, red)
    vessel(100, True)
    with move(0, -90, rot=angle):
        line(0, 0, 0, 207, "8b2f2b", 2.4, 0.78)
        rect(-4, 102, 8, 78, "d0ece9", 0.74, 3)
        line(1, 107, 1, 177, "f8fffe", 3, 0.9)
        dot(0, 182, 5, "ba3b21")
        with move(0, 204, rot=paper):
            rect(
                -32,
                0,
                64,
                160,
                vert(0, 135, "183d5c", "12637d")
                if not (style or scarlet)
                else "a5392d",
                1,
                2,
            )
            rect(-29, 3, 58, 154, vert(2, 161, "fffddc", "ffe5a3"), 0.98, 1)
            line(-24, 7, -24, 151, "ce7253", 1, 0.72)
            line(24, 7, 24, 151, "ce7253", 1, 0.72)
            dot(0, 6, 3, "bd6341")
            col = "bc291e" if scarlet or style else "146289"
            rect(-29, 3, 58, 154, col, 0.91, 2)
            for i in range(4):
                bloom(
                    10 * sin(i * 3 + 0.6),
                    26 + i * 37,
                    12,
                    "ffedc5",
                    "fea737",
                    41 * i + 5,
                )
            dot(0, 7, 3, "fbca88")
    if not show:
        pass
    elif style:
        for x, y, r in [(-39, -28, 26), (16, -3, 34), (53, 18, 15), (-18, 40, 14)]:
            bloom(x, y, r, "df4250" if style == 1 else "3574cf", ivory, x)
    else:
        with move(8, -6, -0.43 if mirror else 0.43, 0.43, rot=6 if mirror else -6):
            goldfish(0, 0)
        for x, y, r in [(47, -30, 4), (55, -41, 2.7), (50, -49, 1.8)]:
            dot(x, y, r, "fefbef", 0.78, 1.5)
    vessel(100, False)
    glint(51, -77, st, 0.86)


def head(t, ang=0, side=False, look=0, smile=0.7):
    with move(rot=ang):
        face(0, t, 0, look, smile, True, side)
        if side:
            oval(-84, -80, 42, 37, lin(-100, -92, -67, -53, "4a3640", "211b2f"))
            curve([(-114, -93), (-88, -125, -60, -102)], "755465", 4, 0.48)
        x = -72 if side else -56
        for i, c in enumerate(("e73723", "fff7cb", "ff785c")):
            bloom(x + (i - 1) * 13, -66 - i * 8, 13 + 5 * (i == 0), c, "ffbc51", 45 * i)
        for j in (0, 1):
            xx = x - 8 - 8 * j
            yy = -65 + 21 + j * 17
            line(x, -67, xx, yy, "dba65a", 1.9)
            dot(xx, yy, 4.6, "fff3c5")


def robe(t, prof=False):
    # thin indigo yukata, saffron obi with an ivory cord
    rect(-27, 43, 53, 57, "ec9d76")
    p = path(
        [
            (-20, 71),
            (-60, 90, -90, 103, -83, 153),
            (-67, 228),
            (-64, 310),
            (58, 311),
            (64, 162),
            (82, 89, 48, 87, 26, 72),
            (2, 109),
        ]
    )
    draw(p, lin(-84, 135, 57, 108, "0d2c49", "26769a", "125887", "102a55"))
    with clip(p):
        for j in range(4):
            for i in (-1, 0, 1):
                bloom(
                    i * 59 - 11 * j % 19,
                    118 + 52 * j + 22 * i,
                    14,
                    "b6d9d5",
                    "ffe59b",
                    27 * i + j * 18,
                )
        curve([(-35, 76), (-26, 122, 64, 161)], "92b2be", 20)
        curve([(38, 77), (29, 120, -46, 163)], "fffbda", 19)
        curve([(51, 76), (44, 117, -51, 176)], "145573", 11)
    rect(-70, 175, 133, 72, lin(-72, 185, 70, 234, "c94622", "ffac36", "ffdf77"), 1, 9)
    rect(-71, 204, 135, 6, red, 1, 2)
    rect(-69, 208, 133, 2, "fff5c2")
    if prof:
        for i in (-1, 1):
            with move(-75, 200, rot=i * 29):
                rect(-28, -29, 51, 66, "e79436", 1, 10)
                rect(-28, -21, 51, 6, "fcd16b")


def sleeve(a, b, t=0):
    x, y = a
    X, Y = b
    p = path(
        [
            (x - 19, y - 12),
            (x + 7, y - 39, x + 31, y + 3),
            (X + 23, Y - 7),
            (X + 19, Y + 30),
            (X + 14, Y + 63, X - 60, Y + 64),
            (x - 40, y + 105, x - 19, y - 12),
        ]
    )
    draw(p, lin(x - 21, y, X + 10, Y + 10, "102847", "226799", "104479"))
    with clip(p):
        for i in range(4):
            bloom(
                x + 10 + 18 * sin(i * 3.89),
                y + 27 + 41 * i,
                15,
                "95c9cb",
                "ffe599",
                i * 19,
            )
        curve([(X + 20, Y - 12), (X + 4, Y + 17, X - 18, Y + 22)], "7cb6bf", 7)


def walk(x, y, k, dist, t, carry=True):
    phase = (dist - 0.54 * 151) / (179.2 * k)
    with move(x, y, k):
        oval(3, -1, 126, 12, "2a1e32", 0.27)
        a = cos(TAU * (phase - 0.032))
        bob = 4.8 * cos(2 * TAU * (phase - 0.018))
        for i in (0, 1):
            dx, dy, rot = feet(phase + i * 0.5, 89.6)
            near = "ffca9d" if i else "c5775b"
            ankle = (dx + 1, dy - 17)
            knee = (dx * 0.4 - 2 - 1.06 * dy, -128 + bob + dy * 0.24)
            oval(dx + 8, 1, 34, 4, "4a3030", 0.39 * e(dy, -22, -1))
            seg(knee, ankle, near, 25)
            seg(knee, (9, -181), near, 34)
            with move(dx, dy, rot=rot):
                poly(
                    [
                        (-16, -27),
                        (9, -28),
                        (16, -16, 32, -21, 36, -12),
                        (39, -8, 14, -7, -15, -10),
                    ],
                    near,
                )
                rect(-21, -11, 62, 8, "562938", 1, 3)
                rect(-19, -10, 57, 3, "d77f4c", 1, 1)
                for z in (-11, 25):
                    rect(z - 5, -4, 11, 4, "442334")
                curve([(-4, -10), (13, -25, 23, -12)], "b62930", 5)
                line(16, -18, 28, -11, "ee5e34", 3.7)
                line(29, -15, 34, -14, "fff2cf", 1.6)
        with move(0, -513 + bob):
            p = path(
                [
                    (-63, 208),
                    (51, 211),
                    (44, 291, 84, 380, 68 + 5 * a, 456),
                    (32, 469, -37, 466, -75 + 6 * a, 451),
                    (-76, 362, -59, 282, -63, 208),
                ]
            )
            draw(p, lin(-87, 256, 60, 332, "0c2441", "1f668b", "16436a"))
            with clip(p):
                for i in range(8):
                    bloom(
                        38 * sin(3.65 * i) + 8,
                        261 + i * 29,
                        18,
                        "8bbbc3",
                        "ffe5b6",
                        21 * i + 12,
                    )
                curve([(31, 249), (4, 346, 48 - 9 * a, 455)], "79bccc", 3, 0.76)
                curve([(-74, 447), (-15, 468, 65, 448)], "faf1b4", 3, 0.91)
                curve(
                    [(-56, 311), (-29 + a * 9, 384, -48 + 13 * a, 455)],
                    "123656",
                    5,
                    0.44,
                )
            robe(t, True)
            head(t, -4 + 2 * cos(2 * TAU * phase), True)
            gx = 22 + 41 * a
            gy = 259 - 11 * a * a
            sleeve((-33, 114), (gx - 5, gy - 45), t)
            line(gx - 4, gy - 25, gx, gy - 4, "df926b", 20)
            line(gx - 3, gy - 27, gx + 2, gy - 6, "ffcb9a", 18)
            oval(gx, gy - 1, 15, 17, "e3956d")
            if carry:
                with move(gx, gy, rot=9 * sin(TAU * phase - 0.47)):
                    for i in (-1, 1):
                        line(0, 0, i * 27, 47, "6a3724", 3)
                    rect(-53, 43, 105, 102, "f3c487", 1, 3)
                    rect(-53, 43, 82, 102, ivory)
                    with move(-10, 98, 0.23):
                        goldfish(0, 0)
                    rect(-53, 124, 82, 7, red)
            with move(gx, gy, rot=-6 * a):
                oval(-1, -3, 14, 14, lin(-16, -6, 7, 12, "f4ab7f", "ffdaae", "e79567"))
                for q in range(4):
                    xq = -10 + 6 * q
                    yq = 4 + 3 * sin(pi * q / 3)
                    line(xq, -1, xq + 1, yq + 1, "b9684c", 6.8)
                    line(xq, -3, xq + 1, yq, "ffcf9d", 5.9)
                curve([(4, -10), (13, -9, 12, 1)], "dd895e", 10)
                curve([(3, -11), (12, -10, 11, -1)], "ffe0b1", 9)
