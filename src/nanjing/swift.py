"""Fork-tailed swallow. Project two tapered wings, from shoulder to carpal joint to the tip."""

from light import *
from math import radians

indigo = "17233b"


def swallow(
    x,
    y,
    s,
    t,
    pitch=0,
    bank=0.48,
    flap=0.65,
    fold=0,
    legs=0,
    look=0,
    beak=0,
    side=1,
    seed=0,
    glide=0.12,
    depth=0,
):
    # local origin is breast centre. Extended toes at y=39.
    phase = beat(t, seed)
    bank += 0.073 * sin(5 * t) + 0.022 * sin(phase)
    pitch += 1.55 * sin(phase - 0.43) * flap
    y += s * 2.1 * flap * sin(phase - 0.6)
    with move(x, y, side * s * (1 - 0.35 * depth), s, rot=pitch * side):
        for a in (-1, 1):
            d = 10 + 22 * abs(bank) + 2 * sin(7 * t + a) + 2 * flap * sin(phase - 0.78)
            with move(-38, 0, 1, a, rot=-1.4 + sin(t * 8) * 3):
                py = lerp(d, 11, fold) + 9 * depth
                poly(
                    [
                        (7, -2),
                        (-7, 4, -43, py * 0.84, -84, py),
                        (-50, py - 10, -42, 0, -15, -4),
                        (0, -6),
                    ],
                    "1d2f49",
                )
                curve([(-5, 1), (-43, py - 5, -81, py)], "56768a", 1.65)
                oval(-33, py * 0.53, 6.5, 2.3, "f6e6b7", 0.9)
        wing(-1, phase, flap, bank, fold, glide, depth)
        bod = [
            (-63, 1),
            (-24, -13, 7, -41, 37, -18),
            (61, -4, 33, 29, -1, 24),
            (-21, 24, -45, 8, -63, 1),
        ]
        poly(bod, vert(-23, 22, "36637e", "172037", "192238"))
        poly(
            [
                (-49, 6),
                (-18, 6, -11, 15, 26, -1),
                (42, 6, 20, 27, -4, 25),
                (-24, 23, -31, 13, -49, 6),
            ],
            vert(-4, 25, "fffced", "fcd9ad", "e19c7e"),
            1 - 0.82 * depth,
        )
        if legs > 0.001:
            for j in [-1, 1]:
                with move(j * 8, 21, 1, legs):
                    curve([(0, 0), (-5, 7), (1, 16), (8, 17)], "533c3e", 2.9)
                    curve([(-1, 14), (2, 17, 10, 18)], "301d29", 1.95)
                    line(1, 16, -5, 18, "503439", 2)
        with move(31, -11 + 1.9 * sin(t * 6) * (1 - fold), rot=look):
            p = [
                (-23, 2),
                (-13, -32, 26, -32, 23, 1),
                (20, 16, 1, 25, -8, 21),
                (-12, 11),
            ]
            poly(p, rad(2, -21, 35, "4f849d", "1d344e", "10192c"))
            poly(
                [(22, -7), (16, -5, 19, -15, 10, -19), (20, -16, 23, -9, 22, -7)],
                "f77f42",
            )
            poly(
                [
                    (19, 1),
                    (20, 13, 7, 21, -6, 16),
                    (-12, 6, -4, 2, -4, 1),
                    (4, 3, 12, 1, 19, 1),
                ],
                vert(0, 16, "e44f32", "ff8a47"),
            )
            poly([(16, -2), (36, 0), (15, 4)], "1b1a26")
            poly([(15, 2), (36, 1 + beak * 7), (15, 6)], "623a33")
            line(16, 1, 32, 1, "fdb767", 1.2)
            dot(8, -6, 5.5, "f7c780")
            dot(8, -6, 4.9, "080f25")
            dot(9, -7.5, 2.3, "ffffff")
            curve([(-7, -18), (6, -25, 15, -17)], "a7c9cd", 1.6, 0.65)
        wing(1, phase, flap, bank, fold, glide, depth)


def featherwind(x, y, t, u=1):
    for i in range(16):
        px = (i * 0.67 + t * 1.8) % 1
        dot(
            x - 410 * px,
            y + px * (sin(i * 11 + t) * 73 + 60),
            1.5 + (1 - px) * (i % 6),
            "e6ba54",
            u * (1 - px),
        )


def spray(t, px=0, py=0):
    if t < 0 or t > 1.7:
        return
    g = random.Random(79)
    for i in range(69):
        a = g.random() * TAU
        u = g.random() * 0.64 + t * 0.54
        r = 55 + u * g.uniform(12, 245)
        d = (3 + g.random() ** 4 * 13) * (1 - u) * e(t, 0, 0.2)
        if u >= 1:
            continue
        x = px + r * cos(a)
        y = py + r * sin(a) - 15 * t
        dot(x, y, d, "273140" if i % 6 else "bf5826", 1 - u)


def drop(x, y, r, t=0):
    for j in range(11):
        a = j * 2.4
        dot(
            x + r * 0.34 * cos(a),
            y + r * 0.33 * sin(a),
            r * (0.59 + 0.145 * cos(j * 27)),
            indigo,
            0.4,
        )
    dot(x, y, 0.78 * r, rad(x - 0.4 * r, y - 0.4 * r, r, "3d556a", "1c283a", "141d2a"))


def droplet(t, x, y, sz):
    with move(x, y, sz):
        poly(
            [
                (-4, -64),
                (-5, -21, -24, -11, -21, 4),
                (-18, 31, 23, 29, 21, 0),
                (20, -13, 6, -21, -4, -64),
            ],
            vert(-64, 22, "b4deeb", "809fc5", "f2fdea"),
            0.73,
        )
        oval(-7, -1, 6, 11, "ffffff", 0.8)


def joints(side, phase, strength, roll, fold, glide, depth=0):
    # Anatomical left and right share the beat. Lift with a flexed wrist on the return.
    ang = phase - 0.045 * side
    up = (1 - cos(ang)) * 0.5
    flex = strength * up
    bank = 0.55 * roll + 0.06
    hum = 0.15 + glide * 0.44 + strength * (0.86 * sin(ang) + 0.11 * sin(2 * ang))
    tip = (
        0.11
        + 0.36 * glide
        + strength * (0.98 * sin(ang - 0.57) + 0.14 * sin(2 * ang - 0.32))
    )

    def proj(l, elev, sweep):
        # Project a fixed length segment from the bird's banking frame.
        tilt = side * bank + elev
        spread = l * cos(sweep)
        # A yaw toward the vanishing point exposes more of the transverse span.
        k = 1 - 0.35 * depth
        return (
            -l * sin(sweep)
            - 0.12 * depth * l
            + (0.235 + 0.47 * depth) * side * cos(tilt) * spread / k,
            -spread * sin(tilt),
        )

    hx, hy = proj(49, hum, -0.18 + 0.42 * flex)
    rx, ry = proj(68, tip, 0.72 + 0.49 * flex - 0.15 * strength * cos(ang))
    x = lerp(hx + 1, -11, fold)
    y = lerp(hy - 7, -14, fold)
    X = lerp(hx + rx + 1, -94, fold)
    Y = lerp(hy + ry - 7, 3, fold)
    return x, y, X, Y, flex


def wing(side, phase, strength, roll, fold, glide, depth=0):
    x, y, X, Y, flex = joints(side, phase, strength, roll, fold, glide, depth)
    # The same outline is projected for the whole turn.
    # The inner coverts and the long outer primaries live on either side of the wrist.
    lead = [
        (11, -8),
        (11 + 0.36 * x, -5 + 0.38 * y, x + 4, y + 2, x, y),
        (
            x - 0.08 * (x - X),
            y + 0.34 * (Y - y),
            X + 12 - 7 * flex,
            Y * 0.91 + 0.09 * y,
            X,
            Y,
        ),
    ]
    by = lerp(y * 0.72 + Y * 0.28, 3, fold)
    bx = x - 39 - 7 * flex
    if Y > 0:
        u = e(Y, 0, 32)
        bx = lerp(bx, min(X + 1, x - 29), u)
        by = lerp(by, min(0.65 * Y, y + 6), u)
        lead[2] = tuple(
            lerp(c, v, u)
            for c, v in zip(
                lead[2], (x + 6, y + 0.29 * (Y - y), X + 12, 0.79 * Y + 0.21 * y, X, Y)
            )
        )
    fin = [
        (X - 5, Y * 0.69 + by * 0.31, bx + 1, by),
        (bx - 6, by * 0.77 + 1, -36, 6, -17, 3),
        (-8, 6),
    ]
    cl = "35546d" if side == 1 else "294055"
    shade = "10172e" if side == 1 else "1b2641"
    if depth > 0:
        stretch = 1 / (1 - 0.35 * depth)
        # Pull both the trailing edge and the feathers with the outer wing.
        bx -= 18 * stretch * depth
        lead[2] = tuple(
            lerp(p, q, depth)
            for p, q in zip(
                lead[2],
                (x + 0.27 * (X - x), y * 0.72 + Y * 0.28, X - 7 * stretch, Y + 2, X, Y),
            )
        )
        fin = [
            (X - 6 * stretch, Y * 0.69 + by * 0.31, bx + 1, by),
            (bx - 6, by * 0.77 + 1, -36, 6, -17, 3),
            (-8, 6),
        ]
    p = path(lead + fin)
    draw(p, lin(7, 0, X, Y, cl, "1c3049", shade))
    with clip(p):
        for j in range(7):
            k = j / 7
            tx = lerp(X, bx, k) - 5 * sin(pi * k)
            ty = lerp(Y, by, k)
            curve(
                [(-7 - 4 * j, -3), (x - 4 - 5 * j, 0.7 * y, tx, ty)],
                "6487a4",
                1.06,
                0.57 - 0.032 * j,
            )
            curve(
                [(x - 6 - 4 * j, 0.68 * y), (x - 8 - 4 * j, 0.75 * y, tx - 2, ty)],
                "0a1526",
                1.3,
                0.7,
            )
        curve(
            [(6, -8), (x + 5, y * 0.8, x, y), (x - 19, y - 0.05 * Y, bx, by)],
            "4a7990",
            4.6,
            0.44,
        )
        curve([(-12, -6), (x - 7, y * 0.69, x - 19, y * 0.82)], "6f9ab1", 2, 0.6)
    curve(lead, "98bcc6" if side == 1 else "67859b", 1.35, 0.8)


def beat(t, seed=0):
    return TAU * (4.55 * t + 0.081 * sin(4.4 * t) + 0.043 * cos(9.55 * t)) + seed
