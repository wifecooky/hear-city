"""Side view of a staggered departure. Fixed lens, accelerating centre of mass."""

from design import *

# launch, starting foot position, size, forward speed, initial climb, rise rate, wing frequency
birds = (
    (20.07, 450, 750, 0.64, 364, 238, 108, 4.36),
    (20.22, 390, 797, 0.70, 336, 274, 127, 4.54),
    (20.54, 328, 731, 0.605, 351, 232, 96, 4.12),
    (20.67, 282, 779, 0.68, 315, 265, 136, 4.78),
    (20.88, 214, 747, 0.60, 334, 214, 105, 4.52),
    (21.03, 141, 789, 0.70, 316, 283, 127, 4.19),
    (21.22, 68, 742, 0.61, 303, 231, 99, 4.60),
)


def flight(t, j):
    start, x0, y0, base, v, boost, climb, hz = birds[j]
    age = t - start
    u = max(0.0, age)
    crouch = bell(age, -0.085, 0.054)
    z = base * (1 + 0.17 * E(u, 0, 2.2) - 0.12 * E(u, 2.2, 4.8))
    x = x0 + v * (u - 0.218 * (1 - exp(-u / 0.218)))
    # A leg push followed by a lift to cruising speed, without linear growth.
    h = boost * (1 - exp(-u * 1.88)) + climb * u
    h += (108, 30, 0, 0, 0, 0, 0)[j] * (1 - exp(-3.5 * u)) * exp(-0.47 * max(0, u - 0.97) ** 2)
    ph = tau * (u * (hz - 0.68) + 0.51 * (1 - exp(-1.34 * u)) - 0.067 * u * u)
    lift = E(u, 0, 0.14)
    y = (
        y0
        - 18 * base
        - h
        + base * 4.9 * crouch
        + lift * z * (2.3 * sin(ph + 0.32) + 1.45 * sin(6.4 * u))
    )
    pitch = (-29 * exp(-u * 1.61) - 6.8 - 2.15 * sin(ph)) * lift
    return x, y, z, age, ph, pitch, y0


def bones(g, ph, near):
    # Flap in a plane across the bird. On recovery the wrist bends back and
    # the outer feathers lag. The far shoulder projects ahead of the near one.
    side = -1 if near else 1
    q = ph + 0.061 * side
    fold = (0.5 - 0.5 * sin(q)) ** 2.35
    root = (2.4 + side * 1.7, -3.6)
    a = 0.19 + 1.15 * cos(q)
    b = 0.14 + 1.21 * cos(q - 0.29)
    c = 0.13 + 1.25 * cos(q - 0.69)
    elbow = (-8 + side * 3 * g, -6 - 13 * g * sin(a))
    wrist = (
        -17 + g * (18 + side * 7 + 5 * sin(q) - 13 * fold),
        -7 - g * (14 * sin(a) + 19 * sin(b)),
    )
    tips = []
    for k in range(9):
        r = k / 8
        span = (9 + 29 * (1 - (1 - r) ** 1.31) - 4.3 * E(r, 0.84, 1.0)) * (1 - 0.33 * fold)
        sweep = sin(c - 0.17 * (1 - r))
        dx = (-32 + 34 * r) + side * 6.7 * r - 7 * fold - 6 * (1 - sweep * sweep)
        dy = -span * sweep + 5 * (1 - r)
        tips.append((lerp(-44 + 8 * r, wrist[0] + dx, g), lerp(1 - 8 * r, wrist[1] + dy, g)))
    return root, elbow, wrist, tips


def airfoil(g, ph, near):
    base = "fcfcf4" if near else "b7d4e2"
    light = "fffee6" if near else "e1f3f5"
    shade = "91afc4" if near else "7394ac"
    root, e, w, tips = bones(g, ph, near)
    if g < 0.1:
        if near:
            poly(
                [(6, -6), (-3, -15, -21, -9, -42, 3), (-31, -1, -13, 10, 2, 5), (7, 2, 6, -6)],
                vert(-9, 6, base, "a8c4d5"),
            )
            curve([(-39, 2), (-30, 2, -20, 1)], shade, 1.2)
            curve([(-33, 0), (-16, -2, -9, 0)], "fffef6", 1.65)
        return
    tip = tips[-1]
    edge = [
        (root[0] + 4, -3),
        (e[0] + 11, e[1], w[0] + 4, w[1]),
        (w[0] + 4, w[1] * 0.57 + tip[1] * 0.43, tip[0], tip[1]),
    ]
    poly(
        [*edge, *tips[-2::-1], (-25, 1), (-16, 9, 4, 6, root[0] + 4, -3)],
        lin(*w, 0, 5, light, base, shade),
    )
    # Overlapping rounded remiges widen on the power stroke and stack edge-on.
    for k, (x, y) in enumerate(tips):
        r = k / 8
        anchor = (w[0] - 9 * (1 - r), w[1] + 0.5 * (1 - r))
        length = hypot(x - anchor[0], y - anchor[1])
        if length < 0.6:
            continue
        a = atan2(y - anchor[1], x - anchor[0])
        width = 2.5 - 0.6 * r
        with move(*anchor, rot=degrees(a)):
            poly(
                [
                    (-1, -width),
                    (length * 0.73, -width * 1.32, length + 1, -0.7),
                    (length + 2, 1, length * 0.55, width),
                    (-0.5, width),
                ],
                lin(0, 0, length, 0, mix(base, shade, 0.16), mix(base, light, 0.63)),
            )
            line(length * 0.54, width * 0.69, length - 0.8, 0.25, shade, 0.64, 0.62)
    poly(
        [
            (7, -4),
            (e[0] + 13, e[1] - 2, w[0] + 4, w[1] - 1),
            (w[0] - 3, w[1] - 3, w[0] - 11, w[1] + 1),
            (-23, 3, -7, 10, 3, 5),
            (8, 2, 7, -4),
        ],
        lin(*w, 4, 4, light, base, mix(base, shade, 0.39)),
    )
    curve([(6, -4), (e[0] + 11, e[1] - 1, w[0] + 4, w[1])], light, 1.73)
    for n in (0.27, 0.52):
        x, y = tween(e, w, n)
        curve([(x + 2, y), (x - 3, y + 3, x - 8, y + 1)], shade, 1.3, 0.61)


def dove(t, j):
    x, y, z, age, q, tilt, ground = flight(t, j)
    if x > 1770 or y < -157:
        return
    if age < 0.74:
        oval(x, ground, 38 * z, 4 * z, ink, 0.32 * (1 - E(age, 0, 0.74)), 0, 1)
    fly = E(age, -0.146, 0.061)
    tuck = E(age, 0.051, 0.29)
    peck = bell((t + 0.35 * j) % 1.53, 0.8, 0.199) * (1 - fly)
    with move(x, y, z, rot=tilt):
        for n in (0, 1):
            tx = lerp(-4 + n * 8, -24 + n * 4, tuck)
            ty = lerp(min(17.3, (ground - y) / z - 0.73), 6, tuck) + 4 * bell(age, 0.06, 0.034)
            curve([(-3, 6), (tx - 3, ty - 3), (tx, ty), (tx + 7 - 14 * tuck, ty)], "bc673c", 2.15)
        fan = E(age, -0.04, 0.38) - 0.65 * E(age, 0.73, 1.5)
        for k in range(-2, 3):
            with move(-15, 3, rot=5 + 5 * fly * sin(q - 0.53) + k * (3 + 4 * fan)):
                poly(
                    [(0, -5), (-34, -2), (-40, 1, -37, 4), (-3, 6)], "b6cedd" if k % 2 else "ebf3f1"
                )
                line(-37, 1, -27, 1, "809eb3", 1.5)
        airfoil(fly, q, False)
        poly(
            [
                (-32, 1),
                (-21, -10, -6, -11, 11, -16),
                (27, -21, 34, -7, 23, 6),
                (15, 16, -3, 17, -32, 1),
            ],
            vert(-17, 12, "fffcde", "fdfdf9", "abc7da"),
        )
        with move(17 + 10 * fly + 7 * peck, -15 + 6 * fly + 16 * peck, rot=peck * 28):
            poly([(-10, -4), (-21, 12), (-2, 21, 9, 9), (10, 0)], "f9fcf5")
            dot(0, 0, 10.7, "fffdf4")
            curve([(-7, -8), (4, -14, 10, -3)], "ffdda6", 1.54)
            poly([(9, -1), (20, 4), (9, 5)], "de753e")
            dot(4, -1, 2.92, "e39749")
            dot(4, -1, 2.16, ink)
            dot(4.7, -1.6, 0.73, snow)
        airfoil(fly, q, True)


def flock(t):
    for j in sorted(range(len(birds)), key=lambda k: birds[k][2]):
        dove(t, j)
