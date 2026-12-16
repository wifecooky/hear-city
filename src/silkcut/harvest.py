"""Longjing. Draw a precision grip in profile and pass each shoot to a cupped palm."""

from math import cos, radians, sin, pi, tanh

import film as f
from film import angleof, between, elbow, lerp, lin, move, plus, poly, smooth, vert

TIPS = ((99, -41), (114, -45))
BUD = 0.68
# The wrist is expressed in the same space as the thumb / index contact at (0, 0).
WRIST = (-19.8, -4.35)
DETACH = 0.425
DROP = 0.778


def rotated(origin, point, angle):
    x, y = point
    a = radians(angle)
    return plus(origin, x * cos(a) - y * sin(a), x * sin(a) + y * cos(a))


def picking_arm(shoulder, contact, direction):
    """Solve from a stationary pinch point. The wrist turns with the forearm on the return."""
    angle = direction
    for _ in range(6):
        wrist = rotated(contact, WRIST, angle)
        joint = elbow(shoulder, wrist, 52, 46)
        fore = angleof(joint, wrist)
        angle = fore + 25 * tanh((direction - fore) / 25)
    wrist = rotated(contact, WRIST, angle)
    return elbow(shoulder, wrist, 52, 46), wrist, angle


def pinch(p, angle, close, leaf):
    # The rear fingers relax in sequence. Their tips stay behind the pinch, even when open.
    u = 1 - close
    with move(*p, rot=angle):
        for i, (x, y, tint) in enumerate(
            [(-11.55, 0.44, "c9784d"), (-8.83, 1.42, "e2935a"), (-5.57, 2.16, "ef9a64")]
        ):
            relax = smooth((u - 0.09 * (2 - i)) / 0.82)
            x += relax * (0.07 + 0.86 * i)
            y += relax * (0.46 + 0.22 * i)
            poly(
                [
                    (x - 5.8, -5.64),
                    (x - 2.4, -5.07, x + 0.85, -3.55, x + 0.94, -1.47),
                    (x + 1.1, y - 1.19, x + 0.42, y + 0.68, x - 1.43, y + 0.71),
                    (x - 2.35, y + 0.78, x - 3.55, y - 0.74, x - 3.76, y - 1.78),
                    (x - 3.33, y - 2.71, x - 4.22, -1.1, x - 6.16, -2),
                ],
                vert(-2.4, y + 0.84, "a35539", tint, "bf6947"),
            )
            poly(
                [
                    (x + 0.74, y - 1.94),
                    (x + 0.42, y - 0.48, x - 0.43, y + 0.11, x - 1.19, y + 0.25),
                ],
                "ffbd80",
                0.55,
                0.52,
            )
        # Dorsum into the proximal and distal phalanges of the index. On opening,
        # straighten the last joint and let the fingertip travel slightly beyond the shoot.
        tip = 2.08 * u
        h = -1.46 * u
        poly(
            [
                (-21.45, -8.25),
                (-17.5, -8.16, -14.9, -9.0, -11.18, -8.93),
                (-9.4, -8.95, -6.83, -8.31, -4.35 + 0.74 * tip, -7.51 + 0.3 * h),
                (
                    -3.35 + 0.74 * tip,
                    -7.18 + 0.3 * h,
                    -1.09 + tip,
                    -5.62 + 0.58 * h,
                    0.09 + tip,
                    -4.21 + 0.73 * h,
                ),
                (1.3 + tip, -2.60 + h, 2.00 + tip, -1.20 + h, 1.24 + tip, 0.01 + h),
                (0.44 + tip, 1.04 + h, -0.66 + tip, 0.27 + h, -1.21 + tip, -0.65 + h),
                (
                    -2.0 + tip,
                    -2.06 + h,
                    -3.68 + 0.64 * tip,
                    -3.52 + 0.55 * h,
                    -5.33 + 0.51 * tip,
                    -4.04 + 0.38 * h,
                ),
                (-7.71, -4.92, -9.43, -4.23, -10.13, -3.26),
                (-12.18, -0.31, -15.32, 0.6, -19.98, -0.28),
                (-21.65, -0.38),
                (-20.49, -3.56, -20.77, -6.51, -21.45, -8.25),
            ],
            vert(-8.96, 1.17, "ffcf92", "f2a66b", "cb764c"),
        )
        poly(
            [
                (-19.25, -7.88),
                (-14.8, -8.01, -12.18, -9, -9.12, -8.27),
                (
                    -7.27,
                    -7.92,
                    -5.37 + 0.49 * tip,
                    -7.51 + 0.2 * h,
                    -3.73 + 0.74 * tip,
                    -6.72 + 0.34 * h,
                ),
            ],
            "ffe1ac",
            0.9,
            0.72,
        )
        poly([(-14.15, -6.25), (-12.11, -6.77, -10.84, -6.66, -9.31, -6.20)], "ffcf8c", 0.84, 0.5)
        poly(
            [
                (-4.6 + 0.55 * tip, -7.21 + 0.3 * h),
                (-4.91 + 0.55 * tip, -6.8 + 0.3 * h, -5 + 0.55 * tip, -6.33 + 0.3 * h),
            ],
            "bd7147",
            0.45,
            0.4,
        )
        if leaf is not None:
            loc, tilt = leaf
            off = rotated((0, 0), (loc[0] - p[0], loc[1] - p[1]), -angle)
            f.newbud(*off, BUD, tilt - angle)
        # A small triangular window between the pads closes around the stem.
        x = -1.37 * u
        y = 1.32 * u
        poly(
            [
                (-20.9, -5.65),
                (-16.33, -5.27, -11.43, -4.21, -9.16, -2.11),
                (-6.3, -0.70 + 0.16 * y, -4.55 + 0.36 * x, -0.40 + 0.72 * y, -2.86 + x, -1.22 + y),
                (-1.17 + x, -2.06 + y, 0.38 + x, -1.45 + y, 0.19 + x, -0.13 + y),
                (x, 1.17 + y, -1.49 + x, 1.96 + y, -3.48 + x, 2.11 + y),
                (-7.43 + 0.49 * x, 2.55 + y, -9.49, 1.29 + 0.69 * y, -11.93, 0.46 + 0.31 * y),
                (-15.23, -0.38, -17.81, 0.41, -21.65, -0.38),
                (-21.28, -2.31, -20.95, -4.41, -20.9, -5.65),
            ],
            lin(-9, -4.05, -10.31, 1.75, "f2a86e", "ffc786", "d5794a"),
        )
        poly(
            [
                (-10.42, -2.59),
                (-6.37, -0.54 + 0.27 * y, -4.31 + 0.4 * x, -0.35 + 0.74 * y, -2.86 + x, -1.23 + y),
            ],
            "a85436",
            0.56,
            0.55,
        )
        poly(
            [
                (-3.81 + x, -0.45 + y),
                (-3.15 + x, -1.43 + y, -1.47 + x, -1.68 + y, -0.88 + x, -0.65 + y),
                (-0.57 + x, 0.25 + y, -1.98 + x, 0.81 + y, -3.32 + x, 0.61 + y),
            ],
            "ffdda6",
            0.94,
        )


def cup(p, angle, t, count):
    # Far thumb behind the harvest. Foremost fingers follow one continuous heel.
    with move(*p, rot=angle):
        poly(
            [
                (-5.05, 0.77),
                (-2.0, 0.36, 1, -1.13, 2.22, -2.67),
                (4.40, -4.7, 5.04, -5.25, 6.96, -6.1),
                (8.22, -6.69, 9.27, -5.31, 8.04, -3.92),
                (7.17, -2.91, 6.49, -1.69, 6.28, -0.4),
                (11.82, -1.39, 14.66, -1.86, 18.67, -4.68),
                (20.29, -5.77, 21.77, -4.49, 20.73, -3.22),
                (18.43, -0.19, 16.45, 2.7, 11.85, 4.18),
                (-4.20, 7.98),
            ],
            vert(-5.72, 4.1, "fbb571", "cb774d", "ac5738"),
        )
        for i in range(3):
            f.small_leaf(
                10 + i,
                1.64,
                11 + 2 * (i % 2),
                3.78,
                -53 + 46 * i + 2 * sin(t + i),
                "53782d",
                "c8d954",
            )
        for i in range(count):
            x, y, b = land(i)
            f.newbud(x, y, BUD, b)
        poly(
            [
                (-5.3, 1.03),
                (-1.13, 0.89, 0.98, -0.64, 4.32, -0.19),
                (9.11, 0.36, 11.27, 1.69, 15.65, -0.68),
                (18.44, -2.18, 19.39, -3.05, 21.02, -3.94),
                (22.65, -4.84, 23.82, -3.21, 22.43, -1.71),
                (21.98, -1.26, 21.66, -1.01, 21.33, -0.68),
                (21.9, 0.04, 21.07, 1.08, 19.94, 1.94),
                (17.52, 4.02, 15.39, 5.58, 12.25, 6.61),
                (5.93, 8.95, -0.55, 7.1, -5.11, 8.36),
                (-4.38, 5.67, -4.50, 3.31, -5.30, 1.03),
            ],
            lin(3, -0.3, 6, 7.94, "ffce8a", "f1a369", "ce7448"),
        )
        poly([(5.75, 1.75), (10, 3.27, 14.17, 3.97, 21.33, -0.68)], "b56142", 0.78, 0.56)
        poly([(10.51, 5.28), (13.46, 5.48, 17.49, 3.85, 19.91, 1.97)], "b56142", 0.68, 0.51)
        poly([(9.62, 1.31), (14.17, 2, 18.17, -1.58, 21.21, -3.41)], "ffdc9e", 0.88, 0.67)


def land(n):
    return (9.39, 0.31, -44) if n == 0 else (12.92, 0.62, 23)


def picker(x, y, z, t, c="c64829", flip=1, offset=0):
    with move(x, y, z * flip, z):
        cycle = f.clamp((t + offset) / 2.5, 0, 1.99999)
        n = int(cycle)
        q = cycle - n

        def phase(a, b):
            return smooth((q - a) / (b - a))

        reach = phase(0.0, 0.315)
        grip = phase(0.29, 0.38) * (1 - phase(0.760, 0.829))
        pluck = phase(0.388, DETACH)
        lift = phase(DETACH, 0.597)
        home = phase(0.516, 0.758)
        lower = phase(0.694, DROP)
        ready = phase(0.803, 1)
        active = reach * (1 - home)
        lean = (6.7 + 2 * n) * active - 2.65 * lift * (1 - home) + 1.34 * sin(3.4 * t)
        down = 3.8 * active - 3.0 * lift * (1 - home) + 0.71 * sin(5.2 * t)
        palm = (51.6 + 3 * active, -34.8 + 1.76 * sin(3.1 * t) - 5.42 * home * (1 - ready))
        cup_angle = -5 + 2.1 * sin(2 * t) - 2 * home * (1 - ready)
        lx, ly, la = land(n)
        dest = rotated(palm, (lx, ly), cup_angle)
        # A small tensile pull before separation, then a shallow return arc into the cup.
        idle = (76, -63)
        hand = between(idle, TIPS[n], reach)
        hand = plus(
            hand, -1.1 * pluck - 10 * lift, -2.97 * pluck - 29.8 * lift - 5.2 * sin(pi * reach)
        )
        hand = between(hand, plus(dest, 0, -8.25), home)
        hand = plus(hand, 0, -4.9 * sin(pi * home) + 8.25 * lower)
        hand = between(hand, idle, ready)
        shoulder = (lean - 3, -80 + down)
        direction = -8 + 16 * active - 11 * lift * (1 - home) + 10 * home * (1 - ready)
        joint, wrist, tilt = picking_arm(shoulder, hand, direction)

        far = (24 + lean, -82 + down)
        base = rotated(palm, (-3.6, 4.1), cup_angle)
        f.sleeve(far, elbow(far, base, 44, 37), base, f.mix(c, "533125", 0.31), True, cuff=4.25)
        f.picker_body(c, lean, down, t, 11 + 5 * active - 3 * lift * (1 - home))
        held = None
        for i, tip in enumerate(TIPS):
            pull = pluck * (1 - phase(DETACH, 0.49)) if n == i else 0
            sx, sy = plus(tip, -1.1 * pull, -2.97 * pull)
            poly([(108, 14), (107, -23, sx, sy + 13, sx, sy)], "b5c95b", 1, 1.44)
            for j in range(2):
                f.small_leaf(
                    sx + (0.83 if not i else -0.83),
                    sy + 13 + j * 5,
                    14 + j * 3,
                    6.88,
                    (1 if j else -1) * (33 + 19 * i) + 1.5 * sin(3 * t + i),
                    "4a7624",
                    "a7c83b",
                )
            if i > n:
                f.newbud(sx, sy, BUD, -14 + 23 * i)
            elif i == n and q < DROP:
                # Draw the same bud between the pads before and after detachment.
                point = (sx, sy) if q < DETACH else hand
                held = (point, lerp(-14 + 23 * n, la + cup_angle, home))
        cup(palm, cup_angle, t, n + int(q >= DROP))
        f.sleeve(shoulder, joint, wrist, c, cuff=4.31)
        pinch(hand, tilt, grip, held)
