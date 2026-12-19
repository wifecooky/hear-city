"""Chengdu visitor. Step and wrist rig adapted from the Suzhou project. Feet plant in street coordinates, the fan is a rigid body at the grip."""

from math import pi, sin, cos, floor, radians, degrees, atan2, sqrt, hypot, tau
import grip as fingers
from ink import (
    move,
    poly,
    oval,
    dot,
    line,
    rect,
    lin,
    vert,
    lerp as L,
    smooth,
    clip,
    path,
)


def E(a, b, t):
    return smooth((t - a) / (b - a))


def phase(t):
    return (t - 10.975) / 0.60


def track(k):
    # The seventh landing closes a short final stride.
    return 228 + min(k, 5) * 111 + (28 if k > 5 else 0)


def girl_pos(t):
    u = phase(t)
    brake = E(4.62, 6.06, u)
    xc = 228 + (u - 0.5) * 111
    if u > 5:
        a = min(u - 5, 1.12) / 1.12
        xc = 727.5 + (111 * 1.12) * (a - 0.5 * a * a) + 7.34 * smooth(a)
    y = (
        693
        + (4.15 * cos(tau * (u - 0.04)) + 0.68 * sin(pi * u)) * (1 - brake)
        + 3 * brake
    )
    return xc, y, u * 0.5, brake


def foot(t, leg):
    u = phase(t)
    k = min(6 - leg, int(floor((u - leg) * 0.5)) * 2 + leg)
    s = u - k
    if k >= 5:
        s = min(s, 0.42)
    a = E(1.14, 2, s)
    xx = L(track(k), track(k + 2), a)
    height = 24 * sin(pi * max(0, min(1, (s - 1.14) / 0.86))) ** 1.4
    rot = -11 * (1 - E(0, 0.20, s)) + 29 * E(0.9, 1.36, s) - 40 * E(1.44, 1.99, s)
    # Pivot on the heel at impact, then the ball of the foot up to toe-off.
    pivot = -12 if rot < 0 else 32
    xx += pivot * (1 - cos(radians(rot)))
    y = 696 + leg * 4 - height - pivot * sin(radians(rot))
    return xx, y, rot, height


def wrist(t,fan=True):
    x, y, q, k = girl_pos(t)
    v = E(14.24, 16.21, t)
    beat = cos(tau * q - 0.22) * (1 - k)
    hx = x + 94 + 12.2 * beat + 28 * v
    hy = y - 211 - 101 * v - 3.4 * beat - 2 * sin(2 * pi * q) * (1 - k)
    rot = (21 + 6 * cos(tau * q - 0.54) * (1 - k)) * (1 - v) + 3.2 * sin(pi * v)
    if fan:
        turn = E(15.63,16.37,t)*(1-E(18.13,19.07,t))
        twitch = sin((t-16.08)*4.96)
        hx += 2.6*twitch*turn-7.3*E(18.23,19.49,t)
        rot += 10.7*twitch*turn + 11.3*E(18.17,19.46,t)
        hy += 4.7*sin(t*3.19)*turn+43*E(18.22,19.62,t)
        # After the curtain call the wrist drops past the top of the balustrade.
        lower=E(20.13,21.25,t)
        hx-=65*lower
        hy+=63*lower
        # Let the forearm lower first, then fan out of sight behind the bowl.
        rot-=15*lower+18*E(20.80,21.53,t)
    else:
        # Settle the sugar bird gently after raising it, then turn towards the call.
        lift=E(15.36,16.72,t)
        hx+=5.0*lift-12*E(17.76,19.51,t)
        hy+=7.1*expulse(t,16.23,.55)-5*lift+18*E(17.75,19.27,t)
        rot+=-8*lift+12*E(16.31,17.46,t)-7*E(18.19,19.51,t)
        rot+=1.25*sin(4.2*t)
    hy+=2.2*sin(t*2.56)*E(15.37,16.17,t)
    return hx, hy, rot, hx + 76 * sin(radians(rot)), hy - 76 * cos(radians(rot))


def hinge(a, b, r, s, bend=1):
    x, y = a
    u, v = b
    d = max(0.001, hypot(u - x, v - y))
    c = min(r, max(-r, (r * r - s * s + d * d) / (2 * d)))
    h = sqrt(max(0, r * r - c * c)) * bend
    return x + ((u - x) * c - (v - y) * h) / d, y + ((v - y) * c + (u - x) * h) / d


def shoes(t):
    x, y, q, b = girl_pos(t)
    joints = []
    for j in (0, 1):
        xx, yy, rot, h = foot(t, j)
        a = radians(rot)
        ax = xx + 15 * sin(a)
        ay = yy - 15 * cos(a)
        hip = (x - 7 + 8 * j, y - 204)
        knee = hinge(hip, (ax, ay), 109, 105, -1)
        joints.append((xx - x, knee[0] - x, h))
        oval(xx + 9, 698 + j * 4, 36 - h * 0.44, 4, "303936", 0.27 - h * 0.007)
        # The underskirt occludes thigh and knee. Only the section below the hem emerges.
        k = L(0, 1, min(1, max(0, (y - 59 - ay) / (knee[1] - ay))))
        knee = (L(ax, knee[0], k), L(ay, knee[1], k))
        line(*knee, ax, ay, "e1bc8b" if not j else "fff1d2", 18)
        line(knee[0] - 6, knee[1], ax - 6, ay, "a26b54", 2, 0.57)
        with move(xx, yy, rot=rot):
            poly(
                [
                    (-12, -21),
                    (-6, -16, 3, -13, 11, -15),
                    (17, -10, 28, -16, 34, -8),
                    (36, 0, 28, 0),
                    (-12, 0),
                    (-15, -6, -12, -21),
                ],
                "173642" if j else "132434",
            )
            poly([(-11, -19), (-2, -13, 6, -11, 12, -14)], "d47845", 1, 1.9)
            poly([(-13, -4), (1, -2, 30, -1, 33, -6)], "f3c889", 1, 2.3)
            for k in range(3):
                oval(21 + k * 2, -8 - 2 * sin(k), 2, 1.1, "eac27d")
    return joints


def skirt(t, j):
    _, _, q, stop = girl_pos(t)
    a = 1 - stop
    wave = a * sin(q * tau - 0.64)
    # The displaced hem follows the knees half a beat late.
    back = min(-76, min(0.63 * x + 0.37 * k for x, k, h in j) - 38) - 18 * a + 7 * wave
    front = max(63, max(0.53 * x + 0.47 * k for x, k, h in j) + 25)
    h = -39 - 4 * a - 3 * wave
    hem = [
        (-38, -216),
        (37, -216),
        (51, -151, front + 3, -91, front, h - 4),
        (front * 0.38, h + 6, -36, h + 12, back, h - 6),
        (back + 21, h - 26, -51, -138, -38, -216),
    ]
    poly(hem, lin(back, 0, front, 0, "142f43", "295766", "388479", "285b5d", "418978"))
    with clip(path(hem)):
        for i in range(14):
            u = i / 13
            x = L(-41, 37, u)
            m = L(back, front, u) + wave * 8
            Y = h - 10 + 21 * sin(pi * u)
            v = 8 * sin(3 * u + q * tau) * a
            poly(
                [
                    (x, -199),
                    (x + v, -115, m - 2, Y - 66, m - 9, 0),
                    (m + 4, 3),
                    (m + 5, Y - 52, x + v + 7, -147, x, -199),
                ],
                "042d46",
                0.13 + 0.09 * cos(i * 2),
            )
            poly(
                [(x + 3, -199), (x + v, -142, m - 7, Y - 42, m, Y)], "becc9a", 0.38, 1.3
            )
        for p, w, c in ((4, 7, "123941"), (7, 2, "e6bd76"), (15, 1.5, "8abb94")):
            poly(
                [
                    (back - 2, h - 6 - p),
                    (-36, h + 12 - p, front * 0.38, h + 6 - p, front + 6, h - 4 - p),
                ],
                c,
                0.9,
                w,
            )
        for i in range(10):
            x = L(back + 13, front - 12, i / 9)
            y = h - 27 + 9 * sin(i * pi / 9)
            for a1 in range(4):
                dot(
                    x + 3 * cos(a1 * pi / 2),
                    y + 3 * sin(a1 * pi / 2),
                    1.8,
                    "ffda8b",
                    0.65,
                )
    with move(-43, -194, rot=9 + 7 * wave):
        poly(
            [
                (-9, -2),
                (5, -3),
                (6, 49, -24, 97, -35, 111),
                (-39, 103),
                (-23, 82, -14, 44, -9, -2),
            ],
            "b73b25",
        )
        poly([(-4, 3), (-4, 49, -20, 81, -36, 106)], "ff9851", 0.82, 2)


def portrait(t, q, stop, fan):
    v = E(14.25, 16.01, t)
    lean = (1 - stop) * sin(tau * q - 0.3)
    look=(-9*E(17.82,18.63,t)-3.2*E(18.91,19.48,t)) if fan else 8.5*E(16.31,17.74,t)-3*E(18.26,19.1,t)
    if fan:look+=29*E(20.13,21.13,t)-16.8*E(22.64,23.52,t)
    with move(4+2.2*lean+2*sin(2*t)*stop,-389+1.2*stop*sin(3*t),.91,rot=1.7*lean+1.4+5.6*sin(v*pi)-5.2*v+look+1.52*sin(t*3)*stop):
        dark = "182937"
        # Smooth dark crown behind a separate cheek and jaw.
        poly(
            [
                (-39, 22),
                (-64, -6, -47, -66, 0, -60),
                (33, -61, 45, -41, 42, -14),
                (17, 9, 5, 22, -17, 24),
            ],
            lin(-18, -65, 19, 11, "3e4951", dark),
        )
        with move(-38, -33, rot=3 * lean):
            dot(-7, -4, 25, dark)
            oval(-8, -7, 20, 19, "273e48")
            for i in range(4):
                poly(
                    [(-25, -3), (-29, -17, -15, -28 + i * 4, 1, -22 + i * 4)],
                    "a9a999",
                    0.36,
                    1.25,
                )
        poly(
            [
                (-7, 7),
                (3, -38, 10, -48, 21, -40),
                (38, -35, 41, -26, 41, -16),
                (42, -11, 46, -8, 49, -4),
                (49, -2, 44, -2, 44, 0),
                (43, 3, 45, 4, 42, 6),
                (45, 9, 42, 9, 41, 11),
                (40, 14, 42, 21, 34, 23),
                (25, 25, 11, 20, 6, 13),
                (-6, 21),
            ],
            lin(11, 27, 36, -35, "df8c60", "ffcb98", "ffe0ae"),
        )
        poly(
            [
                (-41, -21),
                (-11, -73, 31, -61, 41, -24),
                (34, -35, 27, -38, 22, -38),
                (21, -26, 9, -16, 7, 0),
                (-3, 16, -27, 19),
            ],
            dark,
        )
        for i in range(5):
            poly(
                [(-39, -19 + i * 3), (-21, -58 + i * 0.6, 5, -60 + i, 26, -44)],
                "8f9691",
                0.27,
                1,
            )
        poly([(22, -36), (20, -25, 12, -12, 16, 5)], "382c2a", 0.85, 1.35)
        poly([(24, -36), (20, -22, 15, -23, 16, -1)], "382c2a", 0.54, 0.65)
        oval(5, 0, 7.6, 11, "f1ae7b")
        poly([(2, 1), (1, -8, 9, -8, 8, 0), (3, -1, 5, 5)], "a25344", 0.67, 1.45)
        oval(26, 1, 10, 5.3, "f4866a", 0.39, blur=2.5)
        blink = max(expulse(t, z, 0.082) for z in [11.84, 14.52, 16.39, 18.24])
        poly([(24, -19), (31, -23, 38, -20)], "714037", 0.95, 2.3)
        with move(33, -10+(.95 if not fan else -.54)*E(16.3,16.63,t), 1, 1 - 0.92 * blink):
            poly([(-6, -2), (0, -6, 6, -3, 6, -1), (3, 2, -2, 2, -6, -2)], "fff1d3")
            oval(1 + 1.3 * v, -1.5, 2.9, 3.1, "402e2a")
            dot(2 + 1.2 * v, -2.9, 0.87, "fffadf")
        poly(
            [(26, -12), (30, -14 + 5 * blink, 37, -15 + 6 * blink, 39, -11)],
            "422d2b",
            1,
            1.84,
        )
        line(28, -12, 25, -14, "392b2b", 1.35)
        poly([(37, 6), (40, 3, 42, 4, 44, 5), (43, 9, 39, 9, 37, 6)], "ae403a")
        line(37, 6, 42, 6, "88342c", 0.85)
        dot(4, 9, 3, "ffda82")
        with move(4, 10, rot=4 + 9 * lean+3.7*sin(t*4.8)-.48*look):
            line(0, 0, 0, 14, "eea54d", 1)
            oval(0, 15, 2.8, 4.5, "bde6cc")
            dot(0, 14, 1.1, "fff5cd")
        with move(-45, -17, rot=7 * lean - 5 * stop):
            poly(
                [
                    (0, -2),
                    (14, 68, -65, 101, -75, 145),
                    (-45, 131, -91, 116, -45, 49),
                    (-24, 19, -51, 2, -7, -6),
                ],
                lin(-47, 0, 9, 10, "1d3544", "334756", "162634"),
            )
            for k in range(4):
                poly(
                    [(-9 - k * 4, -1), (-7 - k * 9, 60, -77, 112, -69, 132)],
                    "77828a",
                    0.34,
                    1.5,
                )
            for j in range(2):
                u = 26 * (1 - stop) + 7 * sin(3.7 * t + j * 0.88)
                poly(
                    [
                        (-9, 0),
                        (-38, 19, -39 - u, 79, -93 - u, 88 + 28 * j),
                        (-41 - u, 99 + 18 * j, -19, 19, -1, 1),
                    ],
                    "b7301f" if j else "f77136",
                )
        line(-71, -44, -14, -19, "edc16b", 3.1)
        for i in range(5):
            a = i * tau / 5
            dot(
                -49 + 9 * cos(a), -28 + 9 * sin(a), 6.3, "cc3824" if i % 2 else "ff7b46"
            )
        dot(-49, -28, 5, "ffe1a0")
        dot(-72, -44, 4.3, "ade1be")
        for i in range(4):
            poly([(-38,-21-3*i),(-28,-47,2,-62+i*2,17,-48+i*.6)],"b7bca0",.37,.6)
        for j in range(6):
            u=tau*j/6
            dot(-49+4*cos(u),-28+4*sin(u),1.1,"d98332")
        with move(-59,-35,rot=3.6*sin(4*t)-look*.84):
            poly([(0,0),(-18,4,-12,18,-12,24)],"e4ac58",1,.68)
            for j in range(4):
                dot(-12,-1+6*j,1.52,"ffe297")
            oval(-12,24,2.33,3.76,"bbdfb2")
            dot(-12.6,22,1,"ffffde")


def expulse(t, a, w):
    return 1 - E(0.03, w, abs(t - a))


def arm_pose(t, grip, q, stop):
    hx, hy, r = grip
    sx = -4 + cos(tau * q - 0.4) * (1 - stop) * 5
    sy = -312 - 2 * E(14.1, 15.52, t)
    a = radians(r)
    rx, ry = hx - 17 * cos(a) - 6 * sin(a), hy - 17 * sin(a) + 6 * cos(a)
    ex, ey = hinge((sx, sy), (rx, ry), 81, 84)
    return sx,sy,ex,ey,rx,ry


def held_sleeve(joints):
    sx,sy,ex,ey,rx,ry=joints
    # Two tailored curved sleeve panels meet at a flexing elbow.
    angle = degrees(atan2(ey - sy, ex - sx))
    with move(sx, sy, rot=angle):
        poly(
            [
                (-16, -9),
                (-10, -28, 13, -26, 20, -24),
                (78, -21),
                (107, -15, 109, 16, 86, 33),
                (46, 38, 12, 31, -6, 19),
                (-12, 13, -18, 1, -16, -9),
            ],
            vert(-26, 32, "a8dfc2", "468e85", "297476", "194346"),
        )
        poly([(-8, -17), (19, -27, 58, -18, 71, -21)], "ffeabd", 0.7, 1.8)
        for i in range(3):
            poly(
                [(6 + 3 * i, 10), (27, 21, 55, 22 + 4 * i, 73, 23 + i)],
                "9f462a",
                0.47,
                1.25,
            )
        for j in range(10):
            yy=1+11*sin(.46*j)
            xx=14+j*5.4
            with move(xx,yy,rot=29*j):
                poly([(0,0),(0,-5,4,-7,5,-5),(4,-1,0,0)],'c6db9d',.65)
                dot(0,0,.84,'ffecab',.94)
    length = hypot(ry - ey, rx - ex)
    with move(ex, ey, rot=degrees(atan2(ry - ey, rx - ex))):
        n = length - 18
        poly(
            [
                (-12, -16),
                (6, -18, n - 19, -27, n, -23),
                (n + 1, 19),
                (35, 33, -3, 33),
                (-26, 29, -30, 7, -12, -16),
            ],
            vert(-23, 33, "a1d6ad", "488d7d", "26626b"),
        )
        poly([(-21, 17), (-7, 34, 32, 26, n, 19)], "af4627", 0.9, 1.6)
        poly([(-6, -16), (11, -23, 30, -17, 40, -22)], "fef1c2", 0.65, 1.4)
        for i in range(3):
            poly(
                [(-16, 13 + i * 4), (2, 9, 9, -6 + i, 30, -10 + i * 3)],
                "bc5324",
                0.45,
                1.1,
            )
        poly([(n - 14, -23), (n + 1, -25), (n + 2, 20), (n - 13, 23)], "284c52")
        for j in (-14, -2):
            line(n + j, -22, n + j, 20, "f4c77d", 1.25)
        for z in range(5):
            with move(n - 6, -16 + 8 * z):
                poly([(-3, 0), (0, -3), (3, 0), (0, 3), (-3, 0)], "f4cc84", 1, 1)
        poly([(n + 1, -23), (n + 9, -20), (n + 9, 16), (n + 1, 19)], "ffedbc")
        line(n + 1, -22, n + 1, 20, "904527", 1.2)
        poly([(n + 1, -23), (n + 9, -20), (n + 9, 16), (n + 1, 19)], "b07442", 0.9, 1.2)


def girl(t, silk,tassel=True):
    x, y, q, b = girl_pos(t)
    hx, hy, r, fx, fy = wrist(t,tassel)
    legs = shoes(t)
    with move(x, y):
        # Far sleeve counter-swings to the stepping foot.
        with move(-17, -302, rot=8 + 27 * cos(q * tau-.28) * (1 - b)):
            line(0, 12, 0, 128, "1b5550", 35)
            rect(-16, 119, 33, 17, "f4c684", 1, 3)
            poly(
                [
                    (-10, 129),
                    (10, 129),
                    (9, 148),
                    (5, 163, 1, 166, -7, 168),
                    (-14, 160, -13, 149, -10, 129),
                ],
                "efb57c",
            )
            for j in range(3):
                line(-7 + 4 * j, 151, -10 + 4 * j, 165 - j, "c4774e", 0.95)
            oval(7, 147, 4, 8, "fbc68c")
        skirt(t, legs)
        poly(
            [
                (-21, -391),
                (14, -391),
                (13, -345),
                (28, -323),
                (-2, -303),
                (-31, -336),
                (-13, -354),
            ],
            vert(-381, -331, "cd805b", "f6b782"),
        )
        poly(
            [
                (-20, -348),
                (32, -315),
                (48, -279),
                (40, -245, 41, -231, 44, -216),
                (54, -191),
                (-65, -196),
                (-45, -243, -69, -300, -36, -324),
            ],
            lin(-50, -300, 42, -208, "143b4a", "69b4ab", "3b8985"),
        )
        poly(
            [(-41, -315), (-31, -344), (-11, -352), (22, -327), (39, -300), (34, -281)],
            "288487",
        )
        poly([(-15, -353), (22, -329), (18, -315), (-32, -338)], "fff0c3")
        poly(
            [
                (-37, -336),
                (9, -314, 38, -269, 39, -219),
                (50, -207),
                (42, -282, 5, -318, -32, -341),
            ],
            "155858",
        )
        for i in range(3):
            line(24, -271 + i * 18, 43, -273 + i * 18, "803a21", 1.8)
            dot(31, -272 + i * 18, 3, "ffd47b")
        poly([(-51, -224), (44, -219), (47, -202), (-56, -207)], "a33222")
        line(-50, -220, 41, -214, "fcad5a", 2.4)
        poly([(-58, -197), (-8, -187, 52, -192)], "f4b562", 1, 3)
        portrait(t, q, b,tassel)
        grip = hx - x, hy - y, r
        joints = arm_pose(t,grip,q,b)
        sx,sy,ex,ey,rx,ry=joints
        tilt = degrees(atan2(ry-ey,rx-ex))-r
        with move(*grip[:2],rot=r):
            fingers.far_thumb(tassel)
        if tassel:
            # Only one tassel; it swings in world space with a delayed response.
            a = radians(r)
            with move(
                hx - x - 15 * sin(a),
                hy - y + 15 * cos(a),
                rot=4-7*sin((t-16.24)*4.96)*E(15.7,16.42,t)*(1-E(18.13,19.4,t))
                + 14 * sin(tau * q - 0.8) * (1 - b)
                + 8 * sin(t * 6.5) * E(14, 14.7, t) * (1 - E(15.25, 16.85, t)),
            ):
                poly(
                    [(0, 0), (-2, 8, -2, 14, 0, 20), (3, 15, 2, 6, 0, 0)], "983c2c", 1, 1.5
                )
                dot(0, 21, 4.4, "cb562e")
                dot(-1, 20, 1.55, "ffc06b")
                rect(-3, 25, 6, 6, "f7bd60", 1, 1)
                for i in range(9):
                    p = i - 4
                    poly(
                        [
                            (p * 0.62, 31),
                            (p * 0.84, 42, p * 1.55 + 3 * sin(t * 4), 61 + i % 3),
                        ],
                        "bb3323" if i % 3 else "f77b39",
                        1,
                        1.5,
                    )
        silk(fx - x, fy - y, 46, t, r, False)
        with move(*grip[:2],rot=r):
            # A small increase in pressure as the stick comes to rest.
            close=.75*expulse(t,16.14,.71)+.52*expulse(t,17.77,.52)
            fingers.brush_hand(tilt,tassel,close if not tassel else 0.)
        held_sleeve(joints)
