from walk import *
from hats import heading, knitted, earflaps


def boot(x, y, white, skate=True, rot=0):
    # (0,0) is the point directly underneath the ankle on the bearing edge.
    with move(x, y, rot=rot):
        edge = "30304a"
        upper = "fff4cf" if white else "253960"
        toe = "ed5b43" if white else "a47046"
        if skate:
            for x0 in [-14, 21]:
                poly([(x0 - 9, -13), (x0 + 9, -13), (x0 + 5, -3), (x0 - 5, -3)], "9cbbcd")
                line(x0 - 4, -12, x0 - 4, -4, "fafff6", 2)
            poly(
                [(-33, -4), (37, -4), (49, -4, 53, -11), (53, -6), (46, 0, 36, 0), (-32, 0)],
                "435779",
            )
            line(-31, -3, 39, -3, "f7feff", 2)
        with move(0, 0 if skate else 11):
            form = [
                (-22, -57),
                (12, -58),
                (18, -39, 22, -33, 39, -30),
                (51, -28, 54, -17, 47, -14),
                (-22, -14),
                (-26, -25, -21, -32, -22, -57),
            ]
            poly(form, vert(-50, -12, upper, "de9c79" if white else "131d37"))
            curve(
                [(-21, -54), (12, -55), (19, -30, 38, -29), (49, -26, 49, -22)], "ffdfb3", 1.6, 0.9
            )
            rect(-24, -17, 75, 6, edge, 1, 2)
            poly([(-23, -40), (-11, -38, -4, -26, 0, -18), (-23, -18)], toe, 0.98)
            for j in range(4):
                yy = -46 + j * 5
                line(6 + j * 2, yy + 3, 17 + j * 2.4, yy - 1, edge if white else "ffe3b3", 2)
            rect(-25, -61, 42, 11, "ffedcb" if white else "84553a", 1, 3)
            line(-20, -58, 10, -58, "fffdea", 1.8, 0.65)
            dot(-12, -39, 3.5, toe)


def mitt(x, y, angle, girl, openhand=False):
    c1, c2 = ("ff6641", "aa102a") if girl else ("4290aa", "143654")
    with move(x, y, rot=angle):
        poly(
            [
                (-23, -11),
                (-14, -17, 9, -19, 17, -13),
                (26, -8, 24, 5, 17, 10),
                (9, 16, -11, 17, -22, 10),
            ],
            vert(-16, 12, c1, c2),
        )
        curve([(-19, -12), (-7, -16, 9, -19, 16, -13)], cream, 1.55, 0.8)
        poly(
            [
                (-11, -6),
                (-10, -13, -1, -24, 6, -23),
                (11, -23, 12, -18, 6, -14),
                (1, -11, 2, -6, 0, 0),
            ],
            mix(c1, c2, 0.25),
        )
        rect(-26, -14, 10, 28, c2, 1, 3)
        line(-22, -13, -22, 13, cream, 2, 0.8)
        flake(1, 2, 8, cream, 0.9)


def leg(hip, foot, near, girl, skate, rot):
    dx, dy = foot[0] - hip[0], foot[1] - 33 - hip[1]
    d = hypot(dx, dy)
    spread = sqrt(max(28, 96**2 - d**2 * 0.25))
    knee = (hip[0] + dx / 2 + spread * dy / d, hip[1] + dy / 2 - spread * dx / d)
    shade = "623951" if girl else "274468"
    c = shade if near else mix(shade, "101227", 0.46)
    a = (foot[0], foot[1] - 31)
    line(*hip, *knee, c, 48)
    line(*knee, *a, c, 40)
    line(hip[0] + 13, hip[1], knee[0] + 13, knee[1], mix(c, "dad0ad", 0.2), 4, 0.85)
    line(knee[0] + 13, knee[1], a[0] + 10, a[1], mix(c, "8690ad", 0.37), 3)
    curve(
        [(knee[0] - 24, knee[1] - 2), (knee[0] - 7, knee[1] + 2), (knee[0] + 6, knee[1] + 10)],
        ink,
        2,
        0.58,
    )
    rect(foot[0] - 21, foot[1] - 77, 41, 26, "d74734" if girl else "203452", 1, 6)
    for k in range(2):
        line(
            foot[0] - 21, foot[1] - 72 + k * 7, foot[0] + 19, foot[1] - 72 + k * 7, cream, 2.4, 0.76
        )
    boot(*foot, girl, skate, rot)


def head(girl, old, kid, t, turn, tilt=0, smile=1, seed=1, cap=None):
    # face turn from -1 to 1, eyes, nose and ear follow the visible hemisphere
    dark = "4e2932" if girl else ("b8ada2" if old else "302637")
    yaw = heading(turn)
    skin = lin(-40, 30, 39, -30, "e18968", "ffce94", "fff0c7")
    with move(0, 0, 1.13 if kid else 1, rot=tilt):
        if girl:
            oval(-12 * turn, 6, 57, 65, "54293a")
            for j in range(5):
                bx = -43 * turn - 7 * sin(3 * t - 0.54 * j)
                by = 37 + j * 13
                oval(bx, by, 15 - j, 13, "572836")
                line(bx - 7, by, bx + 5, by + 4, "a44b34", 2, 0.85)
            rect(bx - 11, by + 1, 22, 9, "ffaf32", 1, 4)
        oval(0, -7, 57, 57, dark)
        with move(8 * turn, 0):
            poly(
                [
                    (-52, -18),
                    (-53, 30, -35, 55, 0, 55),
                    (36, 55, 52, 31, 52, -19),
                    (40, -58, -39, -66, -52, -18),
                ],
                skin,
            )
            for side in (-1, 1):
                vv = clamp(1.04 - side * turn * 1.27)
                if vv > 0.06:
                    oval(51 * side, 15, 9 * vv, 13, "e48865")
                    oval(52 * side, 13, 4 * vv, 6, "bd5341")
                    if girl and not kid:
                        dot(side * 52, 25, 3.3, cream)
            poly(
                [
                    (-51, -23),
                    (-49, 13),
                    (-38, -13, -7, -21),
                    (-25, -9, -22, -1, -6, -7),
                    (13, -16, 37, -27, 49, 6),
                    (54, -34),
                ],
                dark,
            )
            lid = 1 - 0.97 * bell((t + seed * 0.21) % 3.31, 2.21, 0.086)
            nx = 58 * sin(yaw) - 8 * turn
            for side in (-1, 1):
                vis = clamp(1.64 - side * turn * 1.63)
                if vis < 0.11:
                    continue
                ex = nx + side * (21 - 5 * abs(turn))
                ey = 10 + (1 - vis) * 1.4
                oval(ex - 3 * side, 24, 11 * vis, 6, "ed7354", 0.48)
                curve(
                    [(ex - 8 * vis, ey - 10), (ex + 2, ey - 15, ex + 7 * vis, ey - 11 + side * 2)],
                    "643633",
                    3,
                )
                oval(ex, ey, 4.25 * vis, 6 * lid, "221d30")
                if lid < 0.55:
                    line(ex - 4 * vis, ey, ex + 4 * vis, ey, "46292a", 2)
                elif vis > 0.55:
                    dot(ex + 1, ey - 2, 1.23, "fffae2")
                if old:
                    oval(ex, 11, 14 * vis, 12, "38314a", 1, 2)
                    if side * turn < 0:
                        line(ex + 14 * vis * side, 10, 49 * side, 7, "39374a", 2)
                    curve([(ex - 6, 28), (ex - 3, 31, ex + 4, 30)], "c1715b", 1.28)
            if old:
                line(nx - 7, 10, nx + 7, 10, "41344b", 1.95)
            poly([(nx - 2, 11), (nx + 10 * turn, 19), (nx - 1, 22)], "d47051")
            if not girl:
                with move(nx * 0.94, 29):
                    for s in (-1, 1):
                        with move(0, 0, s, 1):
                            poly([(-2, 0), (6, -9, 13, 0, 19, 3), (12, 6, 4, 5, -2, 1)], dark)
            yy = 32 if girl else 38
            a = nx * 0.83
            curve([(a - 7, yy), (a, yy + 4 + 5 * smile, a + 9, yy - 1.4 * smile)], "963e36", 2.65)
        if cap is None:
            knitted(yaw, girl)
        else:
            cap(yaw)


def fitted_leg(hip, pose, near, girl):
    x, y, a, k, _ = pose
    an = (x + 31 * sin(radians(a)), y - 31 * cos(radians(a)))
    dx, dy = an[0] - hip[0], an[1] - hip[1]
    d = hypot(dx, dy)
    b = sqrt(max(0.01, 99.2**2 - 0.25 * d * d))
    knee = (hip[0] + dx * 0.5 + b * dy / d, hip[1] + dy * 0.5 - b * dx / d)
    col = ["573652", "1c3858"][not girl]
    if not near:
        col = mix(col, "0c183c", 0.57)
    rim = mix(col, "fff0cd", 0.28)
    line(*hip, *knee, col, 48)
    line(*knee, *an, col, 41)
    if near:
        line(hip[0] + 18, hip[1], knee[0] + 15, knee[1], rim, 3, 0.69)
        line(knee[0] + 15, knee[1], an[0] + 11, an[1], rim, 3, 0.75)
    curve(
        [(knee[0] - 18, knee[1] - 3), (knee[0] - 6, knee[1] + 4, knee[0] + 12, knee[1])],
        "0a152d",
        3,
        0.58,
    )
    curve(
        [(knee[0] - 19, knee[1] - 5), (knee[0], knee[1] - 2, knee[0] + 13, knee[1] - 5)],
        rim,
        2,
        0.61,
    )
    with move(x, y, rot=a):
        rect(-21, -57, 42, 21, "67223b" if girl else "1b4561", 1, 5)
        for yy in [-51, -44]:
            rect(-21, yy, 42, 2.7, "ffd393", 0.8)
        boot(0, 0, girl, False)
        for i0 in range(-17, 48, 9):
            rect(i0, -4, 6.5, 4, "151c36", 0.89, 1.1)
        curve([(-21, -9), (17, -6, 45, -11)], "fff4d1", 1.6, 0.85)


def tails(t, cx, cy, phase, girl):
    pts = []
    for j in range(23):
        u = j / 22
        pts.append(
            (
                cx - 21 - 118 * u - 6 * u * sin(t * 2 + 4 * u),
                cy
                + 7
                + 56 * u
                + 10 * u * sin(t * 5.4 - 6 * u)
                + 6 * sin(phase * tau - u * 6) * u
                + 8 * u * u,
            )
        )
    for w, c in [(23, "c8471b"), (20, "ffa520")]:
        curve(pts, c, w)
    for idx in [16, 18]:
        x, y = pts[idx]
        line(x - 4, y - 9, x + 4, y + 9, cream, 3)
    x, y = pts[-1]
    for j in range(4):
        line(x, y - 7 + j * 4, x - 12 - j, y + j * 4 + sin(t * 8 + j) * 3, "e4992a", 2.4)


def actor(t, x, y, z, d, girl, *, phase, span, look, tilt):
    with move(x, y, d * z, z):
        col = "db3227" if girl else "175679"
        lit = "ff7443" if girl else "32839a"
        deep = "981736" if girl else "0d2f53"
        hy = -223 + 5.2 * cos((phase - 0.064) * 4 * pi)
        cx = 6 + 3.41 * sin((phase - 0.1) * 4 * pi)
        cy = hy - 121 + 1.4 * cos(phase * tau)
        for s in (-1, 1):
            fitted_leg((s * 5, hy), gait(phase, s, span), s > 0, girl)
        scarf = "ffb624" if girl else "f48536"
        tails(t, cx, cy, phase, girl)

        def arms(near):
            wrist, angle = fitted_arm(cx, cy, phase, near, girl)
            v = polar(radians(angle), 14)
            with move(*plus(wrist, v), rot=angle):
                mitt(0, 0, 0, girl)

        arms(False)

        form = [
            (cx - 48, cy + 8),
            (cx - 36, cy - 9, cx + 29, cy - 8, cx + 48, cy + 16),
            (cx + 57, cy + 64, 68, hy + 32),
            (26, hy + 49, -52, hy + 43, -72, hy + 26),
            (-59, hy - 42, cx - 62, cy + 43, cx - 48, cy + 8),
        ]
        poly(form, lin(-64, hy, cx + 48, cy, deep, col, lit))
        with clip(path(form)):
            for j in range(4):
                a = cy + 45 + j * 28
                curve([(-90, a - 10), (1, a + 16, 92, a - 5)], deep, 2, 0.31)
            curve([(cx + 25, cy + 8), (32, hy + 41)], deep, 5, 0.74)
            for j in range(3):
                xx = lerp(cx + 25, 32, j * 0.33)
                yy = cy + 48 + j * 30
                line(xx - 14, yy, xx + 10, yy, ink, 6, 0.92)
                rect(xx - 6, yy - 3, 18, 6, "fbd78f", 1, 2)
            rect(-80, hy + 25, 160, 16, "f9ba67" if girl else deep, 0.84)
        curve([(-57, hy + 31), (-10, hy + 63, 58, hy + 39)], deep, 3, 0.56)
        for n in range(10):
            line(24, cy + 36 + n * 12, 25, cy + 41 + n * 12, "f1e8ba", 1.5, 0.6)
        # neck, wool collar and face
        with move(cx + 9, cy - 55):
            head(
                girl,
                not girl,
                False,
                t,
                look,
                tilt + 2.2 * sin(phase * 4 * pi),
                0.9,
                0 if girl else 5,
            )
        with move(cx, cy + 10, rot=3):
            rect(-57, -13, 112, 36, "af3122", 1, 12)
            rect(-54, -15, 114, 25, vert(-15, 12, "ffda77", scarf), 1, 11)
            curve([(-53, -6), (2, 9, 57, -5)], cream, 2, 0.6)
            rect(23, 0, 26, 57, scarf, 1, 8)
            for n in [37, 45]:
                line(24, n, 48, n, "fff3bf", 3)
        arms(True)
