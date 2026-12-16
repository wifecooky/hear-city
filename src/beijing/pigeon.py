"""Beijing pigeons. Project the wings, tail and feet at the requested time."""

from math import atan2, cos, degrees, hypot, pi, sin, tau

import skia as sk

import film as f
from film import (
    RNG,
    angleof,
    between,
    clamp,
    clip,
    dot,
    lin,
    line,
    move,
    oval,
    path,
    plus,
    poly,
    rad,
    rect,
    smooth,
    vert,
)

from .wing import geometry, plumage


def whistle(x, y, z):
    with move(x, y, z, z, 12):
        for i in (-1, 1):
            x = i * 8
            rect(
                x - 2.3, -10, 4.6, 14, lin(x - 2, 0, x + 2, 0, "571f13", "e88728", "762615"), 1, 0.7
            )
            oval(x, -10, 2.4, 1.1, "ffc978")
            oval(x, -10, 1.74, 0.68, "341419")
            line(x - 2, -7, x + 2, -7, "471520", 1)
        dot(0, -4, 7.54, rad(3, -8, 13, "ffde77", "e38021", "933011", "441123"))
        oval(0, -10.3, 5.7, 2.27, "511719")
        oval(0.1, -10.41, 4.75, 1.62, "f9a332")
        oval(0.04, -10.09, 3.8, 1.02, "1c1121")
        poly([(-5, -7.3), (-2, -5.9, 3, -6.1, 5, -7.5)], "ffe3a6", 0.72, 0.56)
        for j in range(-1, 2):
            line(j * 5 - 1.4, 0.6, j * 5 + 1, 5, "8d3219", 1.53)
            line(j * 5 - 0.7, 0.5, j * 5 + 1.4, 5, "ffb734", 0.58)
        line(-10, 1, 10, 1, "412133", 1.52)
        line(-5, 2.3, 5.6, 2.3, "b23214", 0.96)


def tail_feathers(drop, spread, wh, white, detail, posture):
    # Back-to-front vanes fan out for braking. The whistle travels with the
    # central pair, tied just forward of the dark subterminal band.
    root = (-37, -2 + 4 * posture)
    travel = -86 + 11 * spread
    if not detail:
        poly(
            [(-29, -10), (travel - 36, drop - 6), (travel - 40, drop + 6), (-30, 6)],
            "425472" if not white else "dadacb",
        )
        return
    low, mid, hi = ("233550", "526682", "b3c0c7") if not white else ("8998ad", "ced2d4", "fff5d8")
    for i in [3, 2, 1, 0, -1, -2, -3]:
        j = i / 3
        tip = (root[0] + travel + j * j * (4.1 + 8.2 * spread), drop + j * (6.2 + 18 * spread))
        p = plus(root, 0, j * 3.8)
        length = hypot(tip[0] - p[0], tip[1] - p[1])
        with move(*p, rot=angleof(tip, p)):
            w = 3.67 + spread * 1.89
            poly(
                [
                    (4, -4),
                    (-length * 0.21, -4.3, -length * 0.72, -w, -length + 1.17, -w),
                    (-length - 1.64, -w + 0.25, -length - 1.86, w, -length + 0.61, w),
                    (-length * 0.54, w + 0.5, -17, 4.7, 5, 4.36),
                ],
                lin(-length, 0, 0, 0, hi, mid, low, mid, low, pos=[0, 0.046, 0.176, 0.48, 1]),
            )
            poly(
                [
                    (-length * 0.72, -w),
                    (-length * 0.76, -0.42, -length * 0.745, w),
                    (-length * 0.91, w),
                    (-length * 0.915, 0, -length * 0.886, -w),
                ],
                low,
                0.75,
            )
            poly(
                [(-length + 2, -w * 0.74), (-length * 0.6, -w * 0.54, -13, -1.38)], hi, 0.54, 0.487
            )
    if wh:
        q = 0.733
        p = between(root, (root[0] + travel, drop), q)
        angle = degrees(atan2(root[1] - drop, -travel))
        with move(*p, rot=angle):
            oval(0, -4, 12.9, 3.6, "192333", 0.61)
            for s in [-5.8, 5.8]:
                poly(
                    [(s + 1, -8 - 6.81 * spread), (s + 1.6, -4, s + 0.32, 1.69, s - 1.18, 3.57)],
                    "c89157",
                    0.86,
                    0.93,
                )
            with move(0, -7.28 - 6.81 * spread, rot=-10):
                whistle(0, 0, 0.86)


def face(t, white, detail, blink):
    top, dark = ("aebfc9", "374f69") if not white else ("fff3db", "9baab2")
    poly(
        [
            (-17, 5),
            (-19, -16, -4, -23, 10, -15),
            (19, -10, 20, 3, 11, 10),
            (6, 15, -6, 17, -17, 16),
        ],
        vert(-18, 17, top, "526980" if not white else "e5dccf", dark, (dark, 0)),
    )
    poly([(-16, -7), (-10, -23, 12, -21, 16, -6), (9, -14, -5, -17, -16, -7)], "ffecc0", 0.87)
    # Bill, lower mandible, cere and aperture.
    poly(
        [
            (11, 1),
            (17, -3, 27, -1, 31, 3.4),
            (31, 4.12, 29.3, 5.18),
            (28.8, 2.93, 23, 3.12, 13, 6.1),
        ],
        vert(-1.58, 5.1, "9c8170", "232637", "101329"),
    )
    poly([(13, 1), (21.2, 0, 28, 1.43, 30.3, 3.2)], "ffca90", 0.87, 1.07)
    poly([(11, 0.79), (14, -4.69, 16, -3.62, 21, -0.66), (21, 1.51, 15, 2.4, 11, 0.79)], "ead1ab")
    if detail:
        line(14.8, 3.67, 26.4, 2.87, "cdaf96", 0.39, 0.66)
        poly([(12.42, -0.04), (15.6, -5, 17.43, -1.12, 20.14, -0.91)], "fff8ca", 0.87, 0.66)
        oval(17.6, -0.61, 1.07, 0.51, "734e49")
    with move(2, -3):
        dot(0, 0, 4.29, "302d42")
        dot(0.06, -0.21, 3.57, "ec9a36")
        dot(0.12, -0.22, 2.38, "111829")
        if detail:
            poly([(-3.77, -2), (-2.32, -5.48, 2.93, -5.1, 4.05, -1.19)], "ffe5aa", 0.92, 0.713)
            poly([(-3.18, 2.43), (-1.75, 4.6, 1.7, 4.47, 3.71, 2.1)], "c58158", 0.65, 0.38)
            dot(-1.36, 0.96, 0.37, "93abbb")
        dot(0.96, -1.3, 0.85, "fffce2")
        if blink > 0.001:
            # Follow the rounded eye with a closing crescent, then reopen.
            with clip(
                path(
                    [
                        (-4.38, 0),
                        (-4.38, -5.71, 4.38, -5.71, 4.38, 0),
                        (4.38, 5.71, -4.38, 5.71, -4.38, 0),
                    ]
                )
            ):
                v = -4.99 + 6.33 * blink
                poly(
                    [
                        (-5, -6),
                        (5, -6),
                        (5, v - 1.85),
                        (1.24, v + 0.63, -2.12, v + 0.6, -5, v - 1.93),
                    ],
                    dark,
                )
                poly(
                    [
                        (-5, 6),
                        (5, 6),
                        (5, 4.98 - 5 * blink),
                        (1.23, 6.62 - 5 * blink, -3, 6.72 - 5 * blink, -5, 4.9 - 5 * blink),
                    ],
                    dark,
                )
                poly(
                    [(-4.5, v - 1.57), (-1.68, v + 0.32, 1.43, v + 0.36, 4.51, v - 1.57)],
                    "172a3b",
                    1,
                    0.51,
                )


def fuselage(t, posture, white, detail, nod, reach, stabilise, blink):
    # Rounded sternum. The head counter-rotates as the body pitches.
    p = posture
    c = "758ea5" if not white else "d1ccbd"
    poly(
        [
            (-65, -2 + 8 * p),
            (-46, -8, -26, -27, 13, -24),
            (47, -25, 66 - 11 * p, -12, 48 - 6 * p, 13),
            (25, 39, -28, 26, -65, -2 + 8 * p),
        ],
        vert(-24, 26, "a9bccb", c, "e9dccb", "b08b83" if not white else "d2b9a5"),
    )
    poly([(-56, 1), (-18, 16, 14, 31, 37, 13), (10, 39, -31, 18, -56, 1)], "373c5b", 0.27)
    if detail:
        for j in range(5):
            x = 11 + 5 * j
            y = 20 - j * 0.88
            poly([(x, y), (x - 0.8, y + 1.33, x - 4.38, y + 1.27)], "f6ebd4", 0.55, 0.62)
    with move(14 - 4 * p + reach, 4 - 5 * p + stabilise, rot=7 - 25 * p + 0.57 * sin(t * 2)):
        cols = (
            ("182a43", "42596c", "26766b", "5a385f", ("8c7b8a", 0))
            if not white
            else ("c0c9d4", "c7cbc9", "f3e5c6", "bdbbbb", ("adacb2", 0))
        )
        poly(
            [
                (-28, -9),
                (-8, -16, 5, -18, 13, -38),
                (24, -53, 43, -46, 43, -32),
                (40, -16, 49, -8, 36, 12),
                (23, 24, 2, 15, -7, 8),
            ],
            vert(-44, 11, *cols),
        )
        if detail and not white:
            for j in range(26):
                x = 10 + 3.46 * (j % 7) + 1.24 * cos(8 * j)
                y = -18 + (j // 7) * 4.92 + 2.92 * sin(j * 0.55)
                col = "a5e9c2" if j < 12 else "e0b0e3"
                poly(
                    [(x + 2.85, y - 1.42), (x + 0.1, y + 1.12, x - 2.61, y - 0.47)],
                    col,
                    0.24 + 0.23 * (0.5 + 0.5 * sin(j * 1.61 + t * 2)),
                    0.88,
                )
            poly([(40, -27), (40, -20, 43.06, -11, 42, -7)], "b0e4cb", 0.38, 0.67)
        with move(29, -34, rot=-6 + 19.5 * p + nod):
            face(t, white, detail, blink)


def flapping(
    ph, side, strength, bank, white, level, *, brake=0, closing=0, yaw=0.24, shutter=0, shadow=False
):
    def sample(a):
        wing = geometry(a, side, strength, bank, brake, closing, yaw)
        plumage(wing, white, level, shadow)

    if shutter <= 0.009 or level < 2 or closing > 0.1:
        sample(ph)
        return
    # Integrate wing motion through a short, weighted shutter. The eye,
    # bill and body remain sharp. Integer weights sum to 255.
    area = sk.Rect.MakeLTRB(-166, -187, 145, 165)
    f.C.saveLayer(area, None)
    for j, weight in enumerate([5, 14, 26, 42, 81, 42, 26, 14, 5]):
        p = sk.Paint(Alphaf=weight / 255, BlendMode=sk.BlendMode.kPlus)
        f.C.saveLayer(area, p)
        sample(ph + shutter * (j - 4) / 4)
        f.C.restore()
    f.C.restore()


def silhouette(ph, amp, bank):
    col = "231831"
    for side in (-1, 1):
        flapping(ph, side, amp, bank, False, 0, yaw=0.10, shadow=True)
    poly(
        [
            (-119, -9),
            (-65, -8, -42, -6, -21, -18),
            (4, -25, 18, -23, 29, -33),
            (31, -54, 61, -46, 60, -29),
            (77, -24),
            (60, -21),
            (48, 6, 27, 19, 7, 19),
            (-34, 23, -62, 7, -85, 7),
            (-118, 11),
            (-122, 5, -123, -6, -119, -9),
        ],
        col,
    )


def fly(x, y, z, t, phase=0, sg=1, ang=0, power=1, bank=0, wh=False, white=False, shadow=False):
    ph = tau * t * 3.91 + phase + 0.32 * sin(t * 4.6 + phase)
    drive = smooth(0.51 + 0.76 * cos(3.68 * t + phase))
    amp = power * (0.042 + 0.958 * drive)
    bob = amp * 3.21 * sin(ph - 0.87)
    turn = 0.088 * sin(t * 2.61 + phase) + 0.066 * cos(t * 1.53 - phase)
    bank = clamp(bank * 0.72 + turn, -0.197, 0.32)
    yaw = 0.227 + 0.063 * sin(t * 1.91 + 0.64 * phase)
    pitch = ang + sg * (amp * 1.32 * sin(ph - 1.32) + 1.8 * sin(t * 1.71 + phase))
    with move(x, y + z * bob, z * sg, z, pitch):
        if shadow:
            silhouette(ph, amp, bank)
            return
        level = 2 if z > 0.5 else 1 if z > 0.30 else 0
        blur = 0.089 * amp if level >= 2 else 0
        flapping(ph, -1, amp, bank, white, level, yaw=yaw, shutter=blur)
        tail_feathers(
            -1.6 + 2.94 * amp * sin(ph - 1.51) + 2.45 * sin(t * 2.36),
            0.072 + 0.12 * (1 - drive) + 0.04 * sin(t * 2.1 + phase),
            wh,
            white,
            z > 0.36,
            0,
        )
        if level:
            # Feet are tucked under the vent with the toes pointing aft.
            for j in [-1, 1]:
                poly([(-18, 12), (-30, 16 + j, -31, 11, -37, 12 + j * 1.5)], "914a49", 0.94, 1.82)
        fuselage(
            t, 0, white, level > 0, -pitch * sg * 0.78 + 0.52 * sin(t * 4), 1.95, -bob * 0.44, 0
        )
        flapping(ph, 1, amp, bank, white, level, yaw=yaw, shutter=blur)


def group(t, x, y, z, direction=1, n=7, seed=15):
    rng = RNG(seed)
    for i in range(n):
        a = rng.uniform(0, pi * 2)
        xx = x + direction * z * (rng.uniform(-136, 129) - 274 * i + 71 * sin(t * 1.44 + a))
        yy = y + z * (65 * sin(t * 1.94 + a) + (-1) ** i * rng.uniform(77, 298))
        w = z * rng.uniform(0.64, 1.19)
        if -190 < xx < 1790:
            # Offset the glide and the roll for every bird, preserving the
            # phase of the four close passes in the sound edit.
            ft = t * (1 + 0.048 * sin(i * 4.19 + seed))
            fly(
                xx,
                yy,
                w,
                ft,
                a,
                direction,
                ang=3.7 * sin(a + t),
                bank=0.19 * sin(a + t),
                white=bool(i % 3 == 1),
            )
