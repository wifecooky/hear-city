"""Pedestrian animation for the three Beijing street scenes.

All contact positions are derived from distance along the ground.  Camera
translation / projection happens outside the pose, never in the foot clock.
"""

from dataclasses import dataclass
from math import atan, cos, degrees, hypot, pi, radians, sin, sqrt

import film as f
from film import (
    angleof,
    between,
    clamp,
    clip,
    dot,
    draw,
    elbow,
    lerp,
    lin,
    line,
    mix,
    move,
    oval,
    path,
    plus,
    poly,
    rect,
    smooth,
    tapered,
)

TAU = 2 * pi
SOLE = 3.45
HEEL = -3.75
TOE = 9.65
TOE_OFF = 0.602


@dataclass
class Foot:
    ankle: tuple
    angle: float
    lift: float
    phase: float
    point: float


def foot(phase, step, grade=0, small=False):
    # Roll down from a heel strike, stay flat, pivot over the toe.
    # The heel or toe is a fixed world-space point throughout each roll.
    q = phase % 1
    u = clamp((q - TOE_OFF) / (1 - TOE_OFF))
    scale = clamp(step / (30 if small else 32), 0.62, 1.08)
    front = -13.5 * scale * (1 - smooth(q / 0.098) + smooth((q - 0.835) / 0.127))
    rear = 32.7 * scale * smooth((q - 0.391) / 0.234) * (1 - smooth((q - 0.666) / 0.194))
    roll = radians(front + rear)
    base = step * (0.475 - 2 * q + 2 * smooth(u))
    pivot = lerp(HEEL, TOE, smooth((q - 0.17) / 0.16) * (1 - smooth((q - 0.704) / 0.126)))
    # During swing the heel folds up early, then the toe clears the paving.
    lift = (5.16 if small else 4.66) * scale * sin(pi * u) ** 1.42 * (1 + 0.37 * cos(pi * u))
    if 0 < u < 1:
        lift += max(0, (TOE - pivot) * sin(roll), (HEEL - pivot) * sin(roll))
    r = atan(grade)
    a = r + roll
    # Contact point on the grade, followed by inverse shoe rotation.
    anchor = base + pivot * cos(r)
    ax = anchor - pivot * cos(a) + SOLE * sin(a)
    ay = anchor * grade - pivot * sin(a) - SOLE * cos(a) - lift
    return Foot((ax, ay), a, lift, q, pivot)


def pose(cycle, step, small=False, grade=0):
    phase = cycle % 1
    feet = [foot(phase + 0.5, step, grade, small), foot(phase, step, grade, small)]
    upper, lower = (20.1, 19.4) if small else (22.9, 22.1)
    stride = step / (30 if small else 32)
    wave = phase * TAU
    # Forward momentum, pelvic rotation and the small dip under load.
    drift = 0.36 * sin(2 * wave - 0.37)
    flex = (0.685 if not small else 0.828) * stride**2 * (1 + cos(2 * wave - 0.651))
    height = -(upper + lower + SOLE) + 0.12 + flex
    roots = []
    for ft in feet:
        dx = drift + 1.29 * cos(TAU * ft.phase - 0.09)
        dy = 0.23 * sin(TAU * ft.phase + 0.52)
        roots.append((dx, dy))
        reach = (
            ft.ankle[1] - sqrt(max(0, (upper + lower - 0.085) ** 2 - (ft.ankle[0] - dx) ** 2)) - dy
        )
        # Smooth two-foot support rather than popping at knee extension.
        height = 0.5 * (height + reach + hypot(height - reach, 0.18))
    legs = []
    for (dx, dy), ft in zip(roots, feet):
        root = (dx, height + dy)
        knee = elbow(root, ft.ankle, upper, lower, -1)
        legs.append((root, knee, ft))
    return legs, (drift, height), wave


def shadow(z, sg, legs):
    # A diffuse cast shadow plus the two contact patches under the shoes.
    with move(0, 0, sg * z, z):
        oval(-sg * 11, 1.22, 28, 3.09, "492632", 0.14, 0, 1.2 * z)
        oval(-sg * 8, 0.96, 21, 2.37, "4f2637", 0.135)
        for _, _, ft in legs:
            px = ft.ankle[0] + lerp(2.56, ft.point, smooth(abs(ft.angle) / 0.21))
            pressure = 1 - clamp(ft.lift / 4.57)
            oval(px - 4 * sg, 1.14, 12.1, 1.62, "372331", 0.089 + 0.097 * pressure)
            oval(px, 0.39, 7.9 - 4.21 * abs(sin(ft.angle)), 1.08, "291927", 0.41 * pressure)


def trouser(leg, near, style, detail):
    hip, knee, ft = leg
    child = style == "kid"
    x, y = ft.ankle
    pants = {"kid": "433240", "camera": "394857", "man": "233348", "mother": "422436"}.get(
        style, "273243"
    )
    ink = pants if near else mix(pants, "191623", 0.59)
    edge = mix(pants, "d3c5ad", 0.27) if near and detail else None
    shade = mix(ink, "140d21", 0.46) if detail else None
    r = 0.94 if child else 1
    tapered(hip, knee, 5.91 * r, 4.06 * r, ink, edge, shade)
    cuff = between(knee, ft.ankle, 0.894)
    tapered(knee, ft.ankle, 3.56 * r, 2.35 * r, "d2b789" if child else "292432")
    tapered(knee, cuff, 4.1 * r, 3.22 * r, ink, edge, shade)
    if detail:
        with move(*cuff, rot=angleof(knee, cuff) - 90):
            rect(-3.55, -1.98, 7.1, 2.8, mix(ink, "8c7771", 0.17), 1, 0.54)
            line(-3.06, 0.45, 3.06, 0.45, "100f1e", 0.76, 0.67)
        with move(*knee, rot=angleof(knee, ft.ankle) - 90):
            poly([(-3.67, -1.73), (-0.4, -0.05, 2.14, -1.3)], "100d16", 0.56, 0.79)
    with move(x, y, rot=degrees(ft.angle)):
        leather = "8c341f" if child else ("3a1d25" if style == "mother" else "231f28")
        if not near:
            leather = mix(leather, "0c1021", 0.58)
        poly(
            [
                (HEEL, 3.4),
                (HEEL, -1.86),
                (-2, -1.63, -1, -0.54, 2, -2.02),
                (4.33, -0.42, 5.2, 0.34, 7.53, 0.51),
                (9.2, 0.62, TOE, 1.26, TOE, 3.41),
            ],
            leather,
        )
        if detail:
            line(-3.45, 2.85, 9.27, 2.85, "eed6a1" if near else "967157", 1.19)
            line(3.5, -0.55, 5.2, 0.79, "ffc690" if child else "978c79", 0.79)
            if child:
                line(-0.6, -1.2, 1.4, 2.3, "ffdbc3", 1.45)
        else:
            line(-3, 2.97, 9.12, 2.97, "ab8764", 0.94)


def extend(start, angle, length):
    return plus(start, sin(angle) * length, cos(angle) * length)


def gesture(t, start, end, ease):
    return smooth((t - start) / ease) * smooth((end - t) / ease)


def figure(
    x,
    y,
    z,
    sg,
    distance,
    step,
    offset,
    style,
    c,
    t,
    *,
    grade=0,
    link=None,
    look=0,
    point=0,
    photo=0,
    rest=False,
    bridge=False,
):
    """x,y are the projected ground point. Distance is in the same units as x."""
    if x < -110 or x > 1710:
        return
    child = style == "kid"
    parasol = style in ("rose", "ivory")
    skirt = style in ("mother", "rose", "ivory")
    detail = z > 0.74 and not bridge
    cycle = offset + distance / (2 * step * z)
    legs, hip, w = pose(cycle, step, child, sg * grade)
    if rest:
        hip = (0.65 + 1.1 * sin(t * 1.48 + offset * 7), -47.11 + 0.24 * sin(2 * t))
        legs = []
        for j, xx in enumerate([-9, 9.7]):
            root = plus(hip, j * 2.44 - 1, 0)
            ft = Foot((xx, -SOLE + xx * grade * sg), atan(grade * sg), 0, 0.5 * j, 0)
            legs.append((root, elbow(root, ft.ankle, 22.9, 22.1, -1), ft))
    momentum = 0 if rest else cos(w - 0.19)
    ease = 0 if rest else cos(2 * w - 0.92)
    shoulder = plus(
        hip,
        1.97 + 0.42 * ease + 0.68 * point + 1.34 * photo - 6.31 * sg * grade,
        -(21.62 if child else 24.52) - 0.38 * ease + 0.3 * sin(3.17 * t + offset * TAU),
    )
    head = plus(shoulder, 0.93 + 1.38 * photo, -11.56 - 0.49 * ease)
    light = mix(c, "ffdd9a", 0.38)
    dark = mix(c, "1e142d", 0.42)
    with move(x, y):
        if not bridge:
            shadow(z, sg, legs)
        with move(0, 0, z * sg, z):
            for j, limb in enumerate(legs):
                trouser(limb, j, style, detail)

            def arm(near):
                # The arm on each side counter-rotates against that hip.
                side = 1 if near else -1
                a = plus(shoulder, -1.2 - 1.46 * momentum * side, -0.45 + 0.48 * side)
                long, short = (14.62, 13.87) if child else (17.84, 16.64)
                swing = side * (0 if rest else cos(w - 0.24))
                power = (1.15 if child else 0.98) * clamp(step / 32, 0.76, 1.09)
                if rest:
                    power = 0.05
                if link and not child:
                    power *= 0.77
                e = extend(a, radians(-7.4 - 22.6 * swing * power), long)
                h = extend(e, radians(12.8 - 24 * side * cos(w - 0.41) * power), short)
                hold = link is not None and near != child
                if hold:
                    h = ((link[0] - x) * sg / z, (link[1] - y) / z)
                    e = elbow(a, h, long, short, -1 if child else 1)
                elif style == "camera":
                    h = plus(
                        shoulder,
                        11.42 + (0 if near else 6.1) - 1.66 * photo,
                        11.8 - 22.83 * photo + (0.09 if near else 1.5),
                    )
                    e = elbow(a, h, long, short)
                elif parasol and near:
                    h = plus(shoulder, 17.7 + 0.96 * momentum, 13.13 + 0.65 * ease)
                    e = elbow(a, h, long, short)
                elif point and near:
                    goal = plus(a, 24.14 + sin(t * 4.42), -11.37 + 1.5 * cos(t * 3.57))
                    # Lead with the elbow as the child reaches towards the tram.
                    h = between(h, goal, point)
                    h = plus(h, 5.8 * sin(point * pi), 0)
                    e = elbow(a, h, long, short)
                ink = c if near else dark
                if parasol and near:
                    f.oilpaper(
                        h,
                        -7 + 1.32 * sin(t * 2.71) + 0.96 * momentum,
                        "b91e1a" if style == "rose" else "e99e43",
                        "ffd180" if style == "rose" else "ffeeb5",
                        t,
                    )
                fore = between(e, h, 0.817 if detail else 0.768)
                edge = light if near and detail else None
                shade = dark if detail else None
                tapered(a, e, 4.79, 3.86, ink, edge, shade)
                tapered(e, fore, 4.06, 4.61 if skirt else 3.16, ink, edge, shade)
                if detail:
                    with move(*fore, rot=angleof(e, h)):
                        r = 4.14 if skirt else 3.09
                        line(-1.7, -r, -1.7, r, "ebc578" if skirt else dark, 0.96)
                        line(-0.17, -r, -0.17, r, "ffe5a5" if skirt else light, 0.87)
                skin = "f3a769" if near else "c67b4c"
                tapered(fore, h, 1.93, 1.83, skin)
                if hold:
                    dot(*h, 2.75, skin)
                    if not child:
                        line(h[0] - 0.72, h[1] - 1.71, h[0] + 1.96, h[1] - 0.97, "ffca87", 1.34)
                elif style == "camera" and near:
                    with move(h[0] + 3, h[1] - 0.6, rot=4 - 6 * photo):
                        rect(-5, -3.7, 10, 7.36, "192532", 1, 1.33)
                        rect(3.4, -2.56, 5.06, 5.69, "25232b")
                        rect(7.32, -2.73, 1.51, 6.09, "7998a1")
                        rect(-2, -5.3, 4, 2.16, "141921")
                        dot(-3.63, -1.74, 0.77, "ebe5c1")
                        line(-5, 1, -3.41, 0.53, skin, 2.81)
                elif parasol and near:
                    dot(*h, 2.68, skin)
                    line(h[0] - 1, h[1] - 0.96, h[0] + 1.8, h[1] - 1.36, "ffd595", 0.92)
                else:
                    spread = point if near else 0
                    with move(*h, rot=angleof(e, h) + 6.5 * (1 - spread)):
                        poly(
                            [
                                (-1.89, -1.8),
                                (1.66, -2.54, 4.27, -1.69, 4.4, 0.05),
                                (4.1, 2.42, 0.56, 2.36, -1.68, 1.74),
                            ],
                            skin,
                        )
                        line(-0.93, -1.21, 1.58, -2.05, "ffbc79" if near else skin, 1.51)
                        if spread:
                            line(
                                1, -0.92, 2.22 + 5.8 * spread, -0.97 - 0.8 * spread, "ffbf77", 1.78
                            )

            arm(False)
            if skirt:
                # Pleats respond to the leading knee, with a delayed trailing hem.
                edge = max(k[0] for a, k, q in legs)
                hem = hip[1] + (29.6 if style == "mother" else 35.6)
                wave = 1.89 * sin(2 * w - 1.34)
                front = 14.42 + 0.38 * (edge - 9)
                back = -20.8 + 1.69 * sin(w - 0.85) + 0.69 * wave
                cloth = {"mother": "aa372a", "ivory": "2d6771", "rose": "e7ba77"}[style]
                p = path(
                    [
                        (-8.46, hip[1] - 5),
                        (8.64, hip[1] - 5),
                        (11, hip[1] + 6, front - 1.6, hem - 17, front, hem - 2),
                        (7, hem + 1.75, -9, hem + 2.7, back, hem - 0.67 * wave - 1.76),
                        (back + 6.3, hem - 16, -12, hip[1] + 2, -8.46, hip[1] - 5),
                    ]
                )
                draw(
                    p,
                    lin(
                        back,
                        hem,
                        front,
                        hem,
                        mix(cloth, "3c1629", 0.44),
                        cloth,
                        mix(cloth, "ffb35b", 0.39),
                    ),
                )
                with clip(p):
                    for j in range(5):
                        x1 = lerp(back, front, 0.09 + 0.191 * j)
                        poly(
                            [(j * 3 - 7, hip[1] - 3), (x1 + 2, hem - 13, x1 + wave, hem + 4)],
                            "601f29",
                            0.28,
                            1.46,
                        )
                    poly(
                        [
                            (back - 1, hem - 5.32 - 0.6 * wave),
                            (-10, hem - 1, 6, hem - 1, front + 2, hem - 5),
                        ],
                        "ffdc91",
                        0.92,
                        1.29,
                    )
            # The torso leans a little over the supporting ankle.
            hx, hy = hip
            sx, sy = shoulder
            cut = hy + (-2.2 if skirt else 6.12)
            body = lin(-12, sy, 12, sy, dark, c, light)
            poly(
                [
                    (hx - 10.88, cut),
                    (hx - 8.46, hy - 12, sx - 13.1, sy + 1.7, sx - 2, sy - 3.15),
                    (sx + 6.7, sy - 4.56, sx + 8.2, sy + 3.3, sx + 8.7, sy + 8.14),
                    (hx + 9.7, hy - 4.6, hx + 10.61, cut - 0.51),
                    (hx + 4, cut + 1.9, hx - 5.7, cut + 2.01, hx - 10.88, cut),
                ],
                body,
            )
            if skirt:
                poly(
                    [
                        (sx - 4.01, sy - 3.4),
                        (sx + 6.9, sy + 6.8),
                        (sx + 7.56, sy + 1.1),
                        (sx + 4.38, sy - 3.3),
                    ],
                    "ffdf9c",
                )
                poly([(sx - 6, sy - 2.59), (sx, sy + 5.4, sx + 7.97, sy + 9)], "ffe5ad", 1, 1.51)
                poly(
                    [(hx - 9.44, cut - 1.32), (hx - 1, cut + 1.39, hx + 10, cut - 1.75)],
                    "f5b252",
                    1,
                    2.87,
                )
                tail = -24 + 2.7 * sin(4.87 * t + offset * TAU)
                poly(
                    [
                        (hx - 7, cut - 2),
                        (hx - 14, cut - 0.3, tail + 3, cut + 11, tail, cut + 12 + 0.57 * wave),
                        (hx - 16, cut + 9, hx - 14, cut + 7, hx - 7, cut + 1),
                    ],
                    c,
                )
            elif child:
                line(sx - 5, sy - 0.5, sx + 6, sy + 0.67, "c94227", 3.38)
                poly(
                    [
                        (sx - 5, sy - 1),
                        (sx - 10, sy + 3, sx - 19, sy + 3 + 2 * sin(5 * t)),
                        (sx - 14, sy + 9, sx - 7, sy + 3, sx - 4, sy + 3),
                    ],
                    "c74324",
                )
                dot(sx + 6, sy + 7.2, 1.16, "9c4f2c")
                dot(sx + 6, sy + 13, 1.09, "9c4f2c")
            elif detail:
                poly(
                    [(sx - 4, sy - 2), (sx + 6, sy + 6), (sx + 7, sy + 1), (sx + 4, sy - 2)],
                    "e7e0c3",
                )
                poly([(sx + 5, sy + 5), (sx + 7, sy + 11, hx + 8, cut - 1.44)], dark, 0.74, 0.85)
                line(hx - 9, cut - 1.07, hx + 9, cut - 1.07, dark, 1.28, 0.85)
                for j in range(3):
                    dot(sx + 6 + 0.18 * j, sy + 9 + 5.77 * j, 0.79, "f4c581")
            if style in ("camera", "mother"):
                dx = -10.44 + 1.55 * sin(w - 0.755)
                dy = hy + 0.9 + 0.54 * sin(2 * w - 1.17)
                poly([(sx + 5.6, sy - 2), (-1, sy + 12, dx, dy - 2.52)], "663529", 1, 2.54)
                with move(dx, dy, rot=2.5 + 5.85 * sin(w - 1.04)):
                    rect(-5.84, -4.14, 11.68, 11.29, "71362a", 1, 2.12)
                    rect(-5.83, -4.21, 11.66, 5.84, "b16733", 1, 1.69)
                    dot(0.35, 1.53, 1.14, "ffc777")
            # Stabilise the gaze above the hips. Looking up is independent of gait.
            tilt = (
                (0.97 if not child else -3.8)
                - look
                + 1.08 * sin(w + 0.1)
                + 1.23 * sin(2.21 * t + offset * 5)
            )
            f.bridgehead(
                *head, 1.156 if child else 0.978, tilt, "ivory" if style == "woman" else style, t
            )
            if detail and child:
                with move(*head, 1.156, 1.156, tilt):
                    dot(-7.23, -8.59, 2.11, "ae3224")
                    dot(-6.82, -8.47, 0.93, "ffd860")
            arm(True)


def foreground(t):
    # The slower walkers keep near the shops. The photographer plants
    # both feet before bringing the camera up to his eye.
    figure(
        445,
        708,
        1.024,
        1,
        0,
        30,
        0.47,
        "camera",
        "295165",
        t,
        photo=gesture(t, 0.52, 4.86, 0.83),
        rest=True,
    )
    figure(155 + 42 * t, 753, 1.039, 1, 42 * t, 26.51, 0.09, "ivory", "b54226", t)
    figure(
        922 - 84.3 * t,
        786,
        1.369,
        -1,
        84.3 * t,
        33.4,
        0.296,
        "man",
        "36556b",
        t,
        look=3.7 * gesture(t, 1.24, 3.76, 0.86),
    )
    # A shared point in the world binds the two wrists. The daughter
    # can take shorter steps and look up without dragging her mother.
    dist = 84 * t
    x = dist - 10
    step = 0.490 * 84 / 1.58
    phase = 0.476 + dist / (2 * 1.58 * step)
    child_dist = dist + 1.04 * sin(3.45 * t + 0.17)
    hand = (
        x + 34.4 + 0.94 * sin(TAU * phase - 0.3),
        842 - 77.2 - 1.21 * cos(TAU * phase - 0.5) - 0.74 * sin(4.7 * t),
    )
    notice = gesture(t, 1.15, 4.25, 0.75)
    figure(
        x,
        842,
        1.58,
        1,
        dist,
        step,
        0.476,
        "mother",
        "9d3527",
        t,
        link=hand,
        look=6.73 * gesture(t, 1.87, 4.85, 0.97) - 4.1 * gesture(t, 0.1, 1.95, 0.67),
    )
    figure(
        51 + child_dist,
        842,
        1.14,
        1,
        child_dist,
        31.4,
        0.171,
        "kid",
        "e19126",
        t,
        link=hand,
        point=notice,
        look=5.82 + 13.3 * gesture(t, 0.78, 4.52, 0.72),
    )


# Ground-plane blocking, far to near. x at first frame, foot line, zoom,
# signed speed, distance from one contact to the next, style and coat.
STREET = (
    (820, 593, 0.243, 10.7, 27.8, "man", "274658"),
    (846, 594, 0.254, 10.7, 25.2, "woman", "ba3d14"),
    (762, 600, 0.33, -14.5, 26.9, "man", "c05831"),
    (675, 604, 0.332, 14.8, 27.7, "mother", "21626c"),
    (701, 605, 0.34, 14.8, 29.1, "man", "4e586b"),
    (642, 619, 0.39, -11.3, 23.2, "man", "45665c"),
    (523, 646, 0.53, 17.7, 24.2, "man", "214d5c"),
    (556, 647, 0.54, 17.7, 25.5, "mother", "cc582a"),
    (674, 659, 0.544, -27.3, 29.4, "man", "683646"),
    (368, 684, 0.682, 33.2, 29.2, "man", "b5652c"),
    (336, 685, 0.62, 33.2, 30.5, "woman", "417a72"),
)
COURT = (
    (224, 799, 0.48, 24, 30, "man", "b13d24"),
    (257, 800, 0.49, 24, 25.91, "woman", "297275"),
    (536, 801, 0.48, -26.4, 31.6, "man", "3a4857"),
    (659, 802, 0.536, 0, 29.3, "camera", "4b4b59"),
    (917, 802, 0.512, -24.1, 27.8, "mother", "a23d24"),
    (883, 803, 0.414, -24.1, 25.5, "kid", "df9025"),
    (1149, 803, 0.512, 24.9, 28.2, "man", "cc7334"),
    (1201, 804, 0.552, 24.9, 29.9, "ivory", "307575"),
    (1387, 806, 0.53, -29.21, 29.8, "woman", "953644"),
    (1464, 807, 0.487, -29.21, 31, "man", "31566c"),
    (476, 812, 0.62, 27.02, 26.5, "man", "335267"),
    (420, 813, 0.604, 27.02, 26.2, "ivory", "ac3324"),
    (1092, 814, 0.601, -26.2, 27.8, "rose", "ab3227"),
    (1032, 815, 0.621, -26.2, 32.1, "man", "32536e"),
)


def visitors(t, cast):
    for i, (x, y, z, v, step, style, col) in enumerate(cast):
        lead = (i * 0.4219 + 0.135) % 1
        photo = gesture(t, 0.91, 5.02, 0.95) if style == "camera" else 0
        d = abs(v) * t
        figure(
            x + v * t,
            y,
            z,
            1 if v >= 0 else -1,
            d,
            step,
            lead,
            style,
            col,
            t,
            photo=photo,
            rest=not v,
            look=11.4 * gesture(t, 0.54, 5.96, 1.32) if not v or i in (2, 7) else 0,
        )


def bridge_visitors(t, origin):
    # The bridge is panned by the camera. Walkers are attached to its own
    # coordinate system, with each shoe aligned to the tangent of the deck.
    for i, (s, v, z, step, style, col) in enumerate(
        [
            (134, 16.6, 0.323, 28.8, "man", "524150"),
            (177, 16.6, 0.314, 27, "woman", "813f32"),
            (369, -14.2, 0.341, 26.51, "man", "283342"),
            (481, -19.1, 0.345, 31, "woman", "6d3b32"),
            (571, 18.71, 0.349, 29.45, "man", "3d3743"),
            (615, 18.71, 0.32, 28.1, "mother", "863635"),
            (731, -15.64, 0.306, 30.2, "man", "504054"),
            (862, -18, 0.347, 30.5, "woman", "763834"),
            (956, -18, 0.337, 28.8, "man", "3c3442"),
        ]
    ):
        x = s + t * v
        q = x / 0.67 - 801
        y = 417 + 0.67 * (32 + 0.000126 * q * q)
        figure(
            origin + x,
            y,
            z,
            1 if v > 0 else -1,
            abs(v) * t,
            step,
            (0.21 + i * 0.382) % 1,
            style,
            col,
            t,
            grade=0.000252 * q,
            bridge=True,
        )
