"""Autumn plane trees on Lingyuan Road and the approach to the stone elephants."""

from light import *


# Growth runs from the buttress (0,0) towards the light, +x points over the road.
# All colour variation is in the coordinates of a particular tree, never a frame.
def flake(g, x, y, w, h, shade, opacity):
    # A lifting edge and two or three eroded lobes, not a regular lozenge.
    n = 19
    a = g.random() * TAU
    b = g.random() * TAU
    pts = []
    for j in range(n):
        theta = j * TAU / n
        v = (
            1
            + 0.21 * sin(3 * theta + a)
            + 0.15 * sin(5 * theta + b)
            + g.uniform(-0.14, 0.12)
        )
        pts.append(
            (x + w * v * cos(theta) + 0.11 * h * sin(theta), y + h * v * sin(theta))
        )
    if h > 13:
        curve(pts[1:7], "fcf3cf", 0.93, 0.25 * opacity)
    poly(pts, shade, opacity)


def tree_pose(g):
    # A continuous, forked silhouette. Inner courtyards of the three main
    # scaffolds are negative space. The trunk flares into several buttresses.
    a = g.uniform(-14, 15)
    b = g.uniform(-38, 34)
    h = g.uniform(-45, 65)
    spread = g.uniform(0.86, 1.18)
    lift = g.uniform(-46, 41)

    def warp(x, y):
        high = e(-y, 270, 543)
        xx = x + a * e(-y, 35, 231) + high * (b + x * (spread - 1))
        return xx, y + h * e(-y, 90, 410) + high * lift * e(x, 20, 150)

    return warp


def main_bole(g, warp, seed):
    def bend(pts):
        return [
            tuple(v for i in range(0, len(pt), 2) for v in warp(*pt[i : i + 2]))
            for pt in pts
        ]

    def band(shape, c, alpha=1):
        poly(bend(shape), c, alpha)

    bole = path(
        bend(
            [
                (-76, 1),
                (-64, -6, -44, -15, -43, -40),
                (-39, -79, -44, -115, -36, -164),
                (-29, -206, -28, -229, -32, -258),
                (-34, -289, -30, -332, -47, -365),
                (-63, -414, -120, -452, -118, -526),
                (-117, -576, -160, -618, -186, -678),
                (-146, -633, -109, -601, -103, -546),
                (-98, -505, -76, -472, -52, -452),
                (-34, -434, -16, -413, -14, -447),
                (-13, -503, -32, -522, -22, -573),
                (-10, -613, -35, -663, 10, -719),
                (-9, -650, 6, -618, 2, -576),
                (-3, -523, 19, -494, 19, -459),
                (20, -421, 23, -417, 49, -444),
                (89, -492, 112, -496, 155, -510),
                (229, -541, 230, -602, 324, -607),
                (248, -582, 245, -521, 169, -490),
                (128, -474, 95, -461, 79, -430),
                (57, -392, 30, -387, 31, -325),
                (30, -282, 41, -279, 39, -232),
                (37, -158, 31, -141, 40, -86),
                (47, -52, 38, -23, 74, -3),
                (60, 1, 51, 0, 40, -4),
                (21, -10, 22, 4, 7, 3),
                (-26, -4, -43, 5, -76, 1),
            ]
        )
    )
    # Silver grey and soft lichen colours, warming towards the sunward side.
    draw(bole, vert(-578, -7, "796451", "b5aa8d", "9d9380", "8c7966", "645348"))
    with clip(bole):
        band(
            [(-49, -10), (-51, -416), (-16, -398), (-1, -124), (-18, -28)],
            "685f56",
            0.36,
        )
        band(
            [
                (-22, -33),
                (-5, -179, -31, -201, -8, -286),
                (-7, -376, -33, -457, -20, -525),
                (80, -524),
                (24, -399, 33, -360, 20, -235),
                (26, -191, 20, -141, 42, -56),
            ],
            "cfc6a4",
            0.5,
        )
        # Adjacent patches of old bark, silver sapwood and cream new skin.
        for i in range(290):
            y = g.uniform(-569, -4)
            u = g.uniform(-1, 1)
            if y < -433:
                x = u * 132 + 17
            else:
                x = u * (37 + 8 * e(y, -118, 0))
            x, y = warp(x, y)
            r = (g.random() ** 2) * 10.5 + 1.7
            palette = ["66594e", "a99778", "807c63", "cbbb93", "efe0b7", "c6bf98"]
            if y > -116:
                palette = ["564747", "735f53", "89775f", "a18c6c", "aa9874"]
            if y < -262:
                palette = ["857660", "b7af8b", "e6dab4", "f7e9be", "c6c19b"]
            c = g.choice(palette)
            flake(g, x, y, r, r * g.uniform(1.05, 1.92), c, g.uniform(0.37, 0.86))
            if r > 9:
                for j in range(3):
                    v = g.uniform(1.4, 3.6)
                    flake(
                        g,
                        x + g.uniform(-10, 10),
                        y + g.uniform(-19, 19),
                        v,
                        v * 1.5,
                        c,
                        0.79,
                    )
        # Darker bark survives in the creases between roots.
        for j in range(44):
            x = g.uniform(-40, 40)
            y = g.uniform(-119, -1)
            curve(
                bend(
                    [
                        (x, y),
                        (
                            x - 2,
                            y - 5,
                            x + 2,
                            y - 9,
                            x + g.uniform(-1, 5),
                            y - g.uniform(13, 27),
                        ),
                    ]
                ),
                g.choice(["443a3a", "ddc58f", "54483f"]),
                g.uniform(0.62, 1.63),
                g.uniform(0.14, 0.44),
            )
        band(
            [
                (-175, 5),
                (-190, -688),
                (-110, -573),
                (-112, -461, -4, -421, -15, -343),
                (-30, -279, -12, -235, -19, -153),
                (-28, -79, -19, -20, -44, 11),
            ],
            "433f44",
            0.31,
        )
        band(
            [
                (18, -1),
                (14, -62, 28, -92, 22, -138),
                (16, -240, 29, -219, 19, -288),
                (6, -367, 26, -395, 54, -438),
                (104, -507, 209, -526, 247, -571),
                (337, -611),
                (291, 6),
            ],
            vert(-368, 4, ("ffe7b0", 0.34), ("fde8af", 0.24), ("ffdb99", 0.08)),
        )
        band(
            [
                (72, -1),
                (50, -12, 39, -13, 32, -38),
                (23, -88, 31, -113, 26, -135),
                (19, -226, 47, -237, 23, -309),
                (26, -339, 21, -381, 57, -410),
                (42, -349, 44, -188, 92, 8),
            ],
            vert(-367, 0, ("fff6ce", 0.64), ("ffefc0", 0.42), ("efc78b", 0.08)),
        )
        # Long moulding along the inner forks, gradually fading towards the root.
        band(
            [
                (-5, -294),
                (-12, -364, 12, -448, -93, -484),
                (-10, -404, -26, -371, -5, -294),
            ],
            "55493e",
            0.32,
        )
        band(
            [
                (12, -293),
                (16, -397, 41, -429, 116, -479),
                (45, -453, 3, -400, 12, -293),
            ],
            "635243",
            0.35,
        )
        band(
            [
                (-10, -204),
                (-14, -106, -7, -24, -40, 4),
                (-72, 10),
                (-14, -34, -32, -146, -10, -204),
            ],
            "4b3b3c",
            0.28,
        )
        band(
            [
                (6, -148),
                (-1, -74, -6, -10, 20, 14),
                (57, 3),
                (10, -14, 20, -33, 6, -148),
            ],
            "645040",
            0.32,
        )
        for i in range(5):
            x = g.uniform(-30, 15)
            y = g.uniform(-420, -100)
            band(
                [
                    (x - 37, y - 22),
                    (x + 29, y - 1, x + 31, y + 9),
                    (x + 50, y + 41),
                    (x + 27, y + 15, x - 11, y + 9, x - 39, y - 1),
                ],
                "58444a",
                0.12,
            )
        if seed in (1, 7):
            xx, yy = warp(g.uniform(-24, 18), g.uniform(-329, -155))
            with move(xx, yy, g.uniform(0.49, 0.96), rot=g.choice([-21, 17])):
                poly(
                    [(-9, 33), (-7, 4, -20, -3, -1, -23), (12, -2, 9, 11, -9, 33)],
                    "705d50",
                    0.43,
                )
                oval(0, 0, 8, 14, "a49069", 0.58)
                oval(-0.4, -0.5, 6, 11, "645144", 0.66)
                oval(0.5, 1, 4, 7.1, "95795e")
                oval(0.5, 2, 2.2, 5.2, "635044", 0.7)


def spray(x, y, r, angle, c, alpha):
    with move(x, y, r, rot=angle):
        poly(
            [
                (0, 0),
                (-0.39, -0.05),
                (-0.29, -0.23),
                (-0.64, -0.55),
                (-0.29, -0.51),
                (-0.23, -0.68),
                (-0.16, -0.56),
                (0.01, -1.13),
                (0.16, -0.62),
                (0.26, -0.7),
                (0.22, -0.47),
                (0.66, -0.58),
                (0.32, -0.2),
                (0.44, -0.1),
            ],
            c,
            alpha,
        )


FALL = (
    ("784231", "ab592c", "d7802f", "ffbc47", "ffdf80"),
    ("96602f", "ce792a", "efa12e", "ffce59", "fff196"),
    ("7c392b", "b2542b", "db672c", "f69e3c", "ffd56d"),
    ("555536", "898039", "bc9a36", "ecc04a", "f9de7c"),
    ("87552e", "b47128", "e89927", "fdbf39", "fff1b0"),
)


def foliage(g, x, y, r, pal, thin=False):
    # Small, grouped, lobed leaf silhouettes along a broken canopy edge.
    if not thin:
        for j in range(6):
            a = j * TAU / 6
            oval(
                x + r * cos(a) * 0.34,
                y + r * sin(a) * 0.30,
                r * 0.43,
                r * 0.36,
                pal[0 if j < 3 else 1],
                0.95,
            )
    for j in range(18 if not thin else 8):
        a = g.uniform(0, TAU)
        d = r * g.uniform(0.23, 0.83)
        u = x + cos(a) * d
        v = y + sin(a) * d * 0.74
        k = int(clamp(round(1.24 + (y - v) * 2 / r + g.uniform(-0.7, 0.7)), 0, 3))
        size = r * g.uniform(0.12, 0.26)
        if not thin:
            oval(u, v, size * 1.13, size * 0.76, pal[k])
        for i in range(5):
            m = g.uniform(0, TAU)
            xx = u + size * cos(m) * 0.94
            yy = v + size * sin(m) * 0.75
            col = pal[int(clamp(k + g.choice([0, 1, 1, 2]), 0, 4))]
            spray(xx, yy, size * g.uniform(0.48, 1.09), degrees(m) + 90, col, 0.92)
            if i == 2:
                oval(xx, yy, r * 0.036, r * 0.021, pal[4], 0.88)


def limb(ctrl, r0, r1, tone):
    # A tapered ribbon along each Bezier, never a round-ended stick.
    left = []
    right = []
    edge = []
    for j in range(21):
        v = j / 20
        u = 1 - v
        a, b, c, d = ctrl
        x, y = [
            a[k] * u**3 + 3 * b[k] * u * u * v + 3 * c[k] * u * v * v + d[k] * v**3
            for k in (0, 1)
        ]
        dx, dy = [
            u * u * (b[k] - a[k]) + 2 * u * v * (c[k] - b[k]) + v * v * (d[k] - c[k])
            for k in (0, 1)
        ]
        t = lerp(r1, r0, u**1.32) / max(0.01, hypot(dx, dy))
        left.append((x + dy * t, y - dx * t))
        right.append((x - dy * t, y + dx * t))
        edge.append((x - dy * t * 0.43, y + dx * t * 0.43))
    poly(left + right[::-1], tone)
    if r0 > 5:
        poly(edge + right[::-1], "f1c580", 0.35)


def crown(g, warp):
    boughs = [
        ((-87, -477), (-151, -505), (-173, -473), (-212, -576), 12),
        ((-103, -539), (-99, -598), (-66, -598), (-90, -735), 9),
        ((-9, -515), (2, -581), (106, -587), (73, -720), 12.5),
        ((-9, -563), (-34, -617), (-90, -618), (-112, -672), 9),
        ((117, -482), (174, -505), (126, -612), (212, -677), 10),
        ((175, -503), (249, -553), (307, -461), (404, -591), 11),
        ((226, -553), (246, -583), (351, -653), (374, -734), 6),
        ((59, -431), (101, -476), (199, -419), (294, -508), 8),
        ((289, -599), (340, -601), (391, -624), (412, -683), 5),
        ((-27, -418), (-61, -465), (-29, -586), (-64, -606), 6),
    ]
    for j, (*points, r) in enumerate(boughs):
        if j >= 6 and g.random() < 0.27:
            continue
        a, b, c, d = [warp(*p) for p in points]
        d = (clamp(d[0] + g.uniform(-26, 26), -215, 450), d[1] + g.uniform(-31, 23))
        c = (c[0] + g.uniform(-14, 14), c[1] + g.uniform(-26, 26))
        tone = g.choice(["8a6a50", "826044", "6e5441", "907152"])
        limb([a, b, c, d], r, 0.9, tone)
        for side in (1, -1):
            t = g.uniform(0.4, 0.74)
            u = 1 - t
            x, y = [
                a[k] * u**3 + 3 * b[k] * t * u * u + 3 * c[k] * t * t * u + d[k] * t**3
                for k in (0, 1)
            ]
            dx = g.uniform(28, 86) * side
            dy = -g.uniform(46, 117)
            limb(
                [
                    (x, y),
                    (x + dx * 0.64, y - 11),
                    (x + dx * 0.53, y + dy * 0.74),
                    (x + dx, y + dy),
                ],
                r * 0.34,
                0.35,
                tone,
            )
            if j in (3, 5, 7, 9):
                foliage(g, x + dx, y + dy, g.uniform(21, 38), g.choice(FALL), True)


@lru_cache(14)
def tree(seed):
    def gen():
        g = random.Random(394167 + seed)
        with move(224, 852):
            # Distant masses, woody structure, sunlit foreground sprays.
            for i in range(31):
                x = g.uniform(-198, 445)
                y = g.uniform(-810, -597) + 0.067 * x
                foliage(g, x, y, g.uniform(65, 132), g.choice(FALL))
            warp = tree_pose(random.Random(136 + seed * 31))
            crown(g, warp)
            main_bole(g, warp, seed)
            for i in range(21):
                x = g.uniform(-189, 442)
                y = g.uniform(-715, -532) + 0.088 * x
                foliage(g, x, y, g.uniform(39, 89), g.choice(FALL))
            for i in range(20):
                x = g.uniform(-205, 434)
                y = g.uniform(-596, -467) + 0.083 * x
                foliage(g, x, y, g.uniform(20, 56), g.choice(FALL), True)
            soften_sides(690, 862, 64)

    return plate(690, 862, gen)


def soften_sides(w, h, overlap):
    # Where two adjacent crowns meet, keep a soft irregular outline.
    for shader in (
        lin(
            0,
            0,
            w,
            0,
            ("ffffff", 0),
            "ffffff",
            "ffffff",
            ("ffffff", 0),
            pos=[0, overlap / w, 1 - overlap / w, 1],
        ),
        vert(0, overlap, ("ffffff", 0), "ffffff"),
    ):
        p = paint(shader)
        p.setBlendMode(sk.BlendMode.kDstIn)
        ink.C.drawRect(sk.Rect.MakeXYWH(0, 0, w, h), p)


@lru_cache(6)
def verge(seed):
    """A second row of slim trunks visible in the windows between the veterans."""

    def gen():
        g = random.Random(seed * 211 + 62)
        for i in range(6):
            x = g.uniform(26, 371)
            h = g.uniform(316, 427)
            with move(
                x,
                463 - g.uniform(1, 20),
                g.uniform(0.57, 1.26),
                1,
                rot=g.uniform(-5, 6),
            ):
                tint = g.choice(["82715a", "a27750", "795c4a", "925c42"])
                limb([(0, 0), (-9, -h * 0.37), (17, -h * 0.82), (8, -h)], 12, 3, tint)
                for k in [-1, 1]:
                    limb(
                        [
                            (3, -h * 0.47),
                            (-1, -h * 0.74),
                            (k * 46, -h * 0.76),
                            (k * 69, -h * 0.94),
                        ],
                        5,
                        0.6,
                        tint,
                    )
                foliage(g, 8, -h, 91, g.choice(FALL))
        for j in range(16):
            x = g.uniform(20, 388)
            foliage(
                g,
                x,
                g.uniform(320, 447),
                g.uniform(46, 88),
                g.choice(
                    [
                        FALL[3],
                        FALL[2],
                        FALL[0],
                        ("464b37", "786c3b", "a59b47", "bfac4a", "f6d06b"),
                    ]
                ),
            )
        rect(
            0,
            0,
            404,
            469,
            vert(100, 465, ("ffcf76", 0.37), ("f9b854", 0.16), ("743c32", 0.45)),
        )
        soften_sides(404, 469, 39)

    return plate(404, 469, gen)
