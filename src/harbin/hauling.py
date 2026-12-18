from people import *


def harvest_time(t):
    return (
        0.06 * E(t, 1.77, 2.45)
        + 0.446 * E(t, 2.15, 3.55)
        + 0.404 * E(t, 3.59, 4.95)
        + 0.09 * E(t, 4.93, 5.85)
    )


def block_loc(t):
    q = harvest_time(t)
    return 769 + q * 74, 810 - 164 * q


def haul_pose(t, j, d):
    a = t - 0.057 * j + 0.034 * d
    force = (
        E(a, 1.92, 2.99)
        - 0.78 * E(a, 3.12, 3.68)
        + 0.78 * E(a, 3.72, 4.64)
        - 0.43 * E(a, 4.99, 5.93)
    )
    offset = E(a, 2.94, 3.38) + E(a, 4.48, 5.19)
    legs = [42 * (E(a, 2.73, 3.22) + E(a, 4.37, 4.97)), 42 * (E(a, 3.29, 3.72) + E(a, 4.84, 5.43))]
    anchor = (800 + d * (477 + 177 * j), 606 + 82 * j)
    scale = 0.83 + 0.128 * j
    hip = (5 + 21 * offset + 22 * force, -121 - 7 * force + 4 * sin(6 * t))
    top = hip[0] + force * 57 - 30, hip[1] - 91
    hand = (top[0] - 130 + 62 * force, top[1] + 49 - 10 * force)
    bx, by = block_loc(t)
    knot = (bx + 213 * d, by - 70 - 43 * j)
    rope = ((knot[0] - anchor[0]) * d / scale, (knot[1] - anchor[1]) / scale)
    palm = plus(hand, polar(atan2(rope[1] - hand[1], rope[0] - hand[0]), 43))
    return anchor, scale, hip, top, hand, rope, palm, legs, force


def puller(t, j, d, front=False):
    anchor, z, hip, top, hand, rope, palm, legs, f = haul_pose(t, j, d)
    with move(*anchor, d * z, z):

        def arm(p, near):
            u = (top[0] + (8 if near else -4), top[1] + 7)
            length = hypot(p[0] - u[0], p[1] - u[1])
            theta = atan2(p[1] - u[1], p[0] - u[0])
            mid = plus(
                tween(u, p, 0.5), polar(theta - pi / 2, sqrt(max(36, 78**2 - 0.25 * length**2)))
            )
            c = ("a63b26" if j == 0 else "864940") if near else "682336"
            curve([u, mid, p], "491a32", 40)
            curve([u, mid, p], c, 35)
            line(*u, *mid, "ffbc74", 3, 0.48)
            line(*tween(mid, p, 0.6), *tween(mid, p, 0.83), "522639", 36)

        if not front:
            oval(18 + legs[0], 0, 124, 14, ink, 0.27)
            for n in (1, 0):
                foot = (legs[n] + 58 - 121 * n, -12 - 20 * abs(sin(pi * legs[n] / 42)))
                knee = (0.48 * (hip[0] + foot[0]) - 39 + 12 * n, -68 + foot[1] * 0.57)
                curve([hip, knee, foot], "283353" if n == 0 else "162139", 42)
                rect(foot[0] - 42, foot[1] - 15, 68, 27, "462435", 1, 8)
                line(foot[0] - 41, foot[1] + 9, foot[0] + 24, foot[1] + 9, "d89456", 4)
            arm(palm, False)
            torso = degrees(atan2(top[0] - hip[0], hip[1] - top[1]))
            with move(*hip, rot=torso):
                rect(
                    -51,
                    -125,
                    102,
                    143,
                    lin(-48, 0, 49, 0, "763233", "dd562d" if j == 0 else "a44b31", "85343a"),
                    1,
                    32,
                )
                for k in range(4):
                    line(-45, -40 - 19 * k, 42, -40 - 19 * k, "541932", 2, 0.67)
                    line(-29, -41 - 19 * k, -8, -41 - 19 * k, "ffd18c", 4)
                rect(-51, -23, 102, 16, "492137")
                rect(-28, -21, 16, 11, "e9bd6d")
            with move(top[0] - 11, top[1] - 44, 0.625, 0.625):
                head(False, False, False, t + j * 0.4, -0.91, -7 + 8 * f, 0.31, 1 + j, cap=earflaps)
                rect(-60, 43, 144, 31, "d6211c", 1, 12)
                glow(-84, 33, 79, "fffdeb", 0.45 * bell(t, 3.32 + j * 0.15, 0.53))
        else:
            arm(hand, True)
            end = plus(hand, polar(atan2(hand[1] - rope[1], hand[0] - rope[0]), 37))
            line(*end, *rope, "51232b", 13)
            line(*end, *rope, "bc7945", 8)
            length = hypot(rope[0] - end[0], rope[1] - end[1])
            for k in range(0, round(length), 9):
                x, y = tween(end, rope, k / length)
                line(x - 3, y - 4, x + 3, y + 4, "ffce77", 2.6, 0.87)
            for p in [palm, hand]:
                oval(*p, 23, 19, "102b43")
                oval(p[0] - 7, p[1] - 10, 15, 9, "2f5165")
                for k in range(-1, 2):
                    line(p[0] + k * 9, p[1], p[0] + k * 9 - 2, p[1] + 13, "4a6683", 2)
            dot(*rope, 11, "804227")
            dot(*rope, 5, "ffe4a3")


def spray(t, x, y):
    g = R(91)
    for j in range(146):
        u = t - 2.12 - g.random() * 1.35
        side = 1 if j % 2 else -1
        v = g.uniform(50, 315)
        w = g.uniform(-23, 102)
        r = g.uniform(1.3, 4.3)
        if 0 < u < 0.77:
            py = 813 - v * u + 547 * u * u
            if py < 824:
                oval(x + side * (225 + u * w * 3), py, r, r * 1.76, "e8ffff", 0.78)
    for n in range(13):
        v = (t * 0.91 + n * 0.447) % 1
        oval(
            x - 245 + n * 41,
            813 + 9 * sin(n * 4),
            1 + v * 66,
            1 + v * 4,
            "a9f3ff",
            (1 - v) * 0.54,
            1.65,
        )
