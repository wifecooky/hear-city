from festival import *
from runner import *


def helmet(t, yaw):
    # Fitted red helmet, chin strap, covered hair
    poly(
        [
            (-75, -4),
            (-91, -101, -43, -126, -11, -127),
            (55, -129, 73, -83, 72, -38),
            (84, -28),
            (68, -23),
            (-45, -24),
            (-53, 25),
            (-78, 23),
        ],
        lin(-81, 0, 87, 0, "651835", "ee261f", "ff7253", "c62422"),
    )
    curve([(-52, 13), (-37, 66, 23, 52)], "462238", 5)
    line(-43, -21, 71, -22, "15203b", 9)
    line(-59, -64, 63, -64, "ffebae", 7)
    curve([(-56, -92), (-18, -130, 28, -105)], "ffe9ae", 5)
    flake(-32, -67, 24, "fffcd3")
    helm(t)


def sled(t):
    tilt, j, *_ = riding(t)
    # The sled, seat, and runner use a common local ground.
    oval(11, 2, 231, 9, "173355", 0.61)
    rect(-212, -21, 433, 18, "12273a", 1, 8)
    poly(
        [
            (-242, -51),
            (-204, -20),
            (179, -21),
            (211, -22, 235, -73),
            (244, -62),
            (235, -1, 178, -1),
            (-201, -3),
            (-236, -16, -242, -51),
        ],
        "faaf29",
    )
    curve([(-227, -29), (-206, -17, -171, -14), (183, -14), (219, -18, 234, -55)], "ffed99", 6)
    sledspray(t)
    rect(-185, -45, 310, 25, "243d54", 1, 12)
    with move(-81, -43 - j):
        for n in [-1, 1]:
            dx = 6 * n
            dy = 9 * n
            with move(dx, dy):
                curve([(2, -21), (118, -71), (218, -30)], "222848" if n < 0 else "3f3762", 64)
                line(73, -74, 112, -85, "7f6592", 5)
                with move(225, -33, 0.95, rot=-53 - 6 * tilt):
                    rect(-27, -36, 55, 54, "883242", 1, 11)
                    boot(0, 19, True, False)
        curve([(-46 - 39 * tilt, -106), (12, -57), (68, -75)], "871435", 41)
        mitt(63, -76, 9, True)
        with move(0, 0, rot=-11 - 17 * tilt):
            rect(-52, -174, 111, 183, vert(-166, 0, "ff8349", "e83226", "94203a"), 1, 48)
            for y in (-31, -61, -89):
                curve([(-49, y), (0, y + 26, 51, y)], "af1b1e", 3, 0.8)
            with move(-5, -202, 1, 1, rot=11 + 9 * tilt):
                head(True, False, False, t, 0.83, 1, 1, cap=lambda yaw: helmet(t, yaw))
            rect(-71, -147, 143, 38, "ffb820", 1, 13)
            curve([(-42, -128), (1, -122, 51, -133)], "d47116", 4)
        sleeve_rider(t, mitt)


def launchpose(t):
    u = t - 49.5
    x = 436 + 28 * u + 56 * u * u
    return x, 604 + 0.18 * (x - 800), 0.888 + 0.06 * E(u, 0, 3), degrees(atan2(0.18, 1))


def launch(t):
    u = t - 49.5
    run = passing(t)
    with camera(800, 434, 1.12):
        park(t, 38 + 0.47 * run)
    poly(
        [(0, 280), (1600, 568), (1600, 900), (0, 900)], vert(411, 912, "8493df", "51dbe4", "123374")
    )
    with move(800, 604, 1, rot=degrees(atan2(0.18, 1))):
        for j in range(8):
            x = ((j * 391 - run + 300) % 3128) - 1436
            if x < 1001:
                rect(x - 19, -414, 38, 308, "143064", 1, 12)
                rect(x - 11, -398, 22, 287, "87ffff", 1, 7)
                dot(x, -408, 27, "fff4c7")
                glow(x, -402, 133, "ffcf83", 0.9)
                flake(x, -343, 42, "ffeded")
        rect(-1120, -154, 2270, 123, vert(-154, -31, "d4ffff", "34c8f3", "1558b0", "4cc7ff"), 0.84)
        rect(-1120, -59, 2270, 149, vert(-60, 88, "1e6898", "ecffff", "94f9f5", "6986fd"))
        for y in [-157, -149, -61, 48, 71]:
            line(-1183, y, 1160, y, "fffedf", 4)
        for j in range(23):
            x = (j * 132 - run) % 3036 - 1568
            line(x, -145, x, -60, "b0eaff", 4)
            line(x, -55, x - 76, 80, "91c6df", 2)
            rect(x, 88, 117, 125, "75edfe" if j % 2 else "5ab8f6", 0.65, 7)
            line(x + 16, 89, x + 16, 200, "affcff", 6)
            line(x + 17, 233, x - 28, 242, "87b8eb", 3)
        rect(-1120, 82, 2270, 11, "cffdff")
    x, y, z, theta = launchpose(t)
    with move(x, y, z, rot=theta):
        sled(t)
    snowing(3 + 0.51 * u + 0.0024 * run, 127, wind=-146)
    tag(t, 49.5, 52.49, "超级冰滑梯", "", True)


def riderboot(side):
    with move(0, 0, side, 1, rot=side * 11):
        rect(-60, -116, 120, 338, "182c52", 1, 43)
        rect(-64, -182, 128, 235, "351e37", 1, 59)
        rect(-60, -176, 120, 172, vert(-176, -4, "fff7c8", "ffde9a", "b15b2f"), 1, 54)
        rect(-53, -115, 106, 84, "9c472d", 1, 29)
        for k in range(4):
            yy = -101 + 20 * k
            line(-44, yy + 4, 39, yy - 3, "ffefce", 7)
            dot(-40, yy + 3, 4, "c39649")
            dot(38, yy - 3, 4, "c39649")
        rect(-67, -21, 134, 40, "fcf7e3", 1, 16)
        for k in range(13):
            x = -56 + 9 * k
            line(x, -15, x + 2, 13, "ce9d7c", 1.58, 0.63)
        curve([(-55, -123), (-29, -182, 18, -185, 46, -151)], "fffae1", 4.81, 0.9)
        rect(-65, 24, 130, 140, lin(-66, 24, 66, 24, "191e3d", "373959", "18223f"), 1, 23)
        curve([(-44, 40), (-53, 93, -45, 140)], "66678e", 6)


def rideclock(t):
    return gliding(t)


def rail(z):
    return 4.4 / (4.4 + z)


def rider(t):
    u = t - 52.5
    f = E(u, 0, 7.5)
    s = rideclock(t)
    h = 435 + 88 * f + 3 * sin(3.2 * u) - 32 * sin(pi * f)
    with camera(800, 450, 1.003 + 0.47 * f, 800, h - 62):
        park(t, 163 + 36 * sin(t * 0.52))
    track(t, h)


def track(t, h):
    u = t - 52.5
    f = E(u, 0, 7.5)
    s = rideclock(t)
    rect(0, h - 1, 1600, 930 - h, vert(h, 934, "fcfdf4", "68c1f5", "272874", "4f5fa0", "adf1ff"))
    with move(800, h, 1, 1, rot=1.12 * sin(u * 2) * sin(pi * f)):
        # Distance projected lane edges and blocks stay on the same horizon.
        unit = 994 - h
        for n in range(-3, 4):
            x = n * 1128
            poly(
                [(0, 0), ((x - 514) * 2, unit * 2), ((x + 514) * 2, unit * 2)],
                vert(0, unit, "fffddd", "b3f9fb", "67c9f9", "677de8", "143c8f"),
            )
            for k in range(-6, 7):
                a = x + k * 79
                line(0, 0, a * 2, unit * 2, "e9ffff", 4, 0.37)
        for k in range(int(s / 2.7) + 37, int(s / 2.7), -1):
            sc = rail(k * 2.7 - s)
            oval(0, (unit - 3) * sc, 505 * sc, 2.1 * sc, "fffdda", 0.6)
            for j in [-2, -1, 0, 1, 2]:
                a = (j * 168 + 81 * sin(31 * k)) * sc
                line(a, sc * unit, 1.08 * a, 1.08 * sc * unit, "f4ffff", 3.5 * sc, 0.64)
        for side in [-1, 1]:
            with move(0, 0, side, 1):
                for lane in [2, 1, 0]:
                    x = 469 + lane * 1128
                    c = unit - 162
                    poly(
                        [(0, 0), (2 * x, 2 * unit), (2 * x, 2 * c)],
                        vert(0, unit, "b4f3ff", "3887dd", "183788", "cc8ada"),
                    )
                    poly(
                        [(0, 0), (2 * x, 2 * c), ((x + 162) * 2, 2 * c)],
                        vert(0, unit, "f3fdff", "94f1fe", "f8dfc4"),
                    )
                    for k in range(int(s / 2.7) + 37, int(s / 2.7) - 1, -1):
                        sc = rail(k * 2.7 - s)
                        line(x * sc, unit * sc, x * sc, c * sc, "b8ffff", 3 * sc, 0.81)
                        line(x * sc, c * sc, (x + 162) * sc, c * sc, "edffff", 5 * sc, 0.71)
                        if lane == 0:
                            col = palette[k % 6]
                            glow((x - 22) * sc, unit * sc, 204 * sc, col, 0.92, 0.29)
                    for yy in [unit - 9, c, c + 14]:
                        line(0, 0, x * 2, yy * 2, "fffcef", 5, 0.9)
                for j in range(int(s / 7.5) + 17, int(s / 7.5) - 1, -1):
                    d = j * 7.5 + 2.44 - s
                    if d < -0.5:
                        continue
                    z = rail(d)
                    if j * 7.5 > 125:
                        continue
                    with move(944 * z, (unit - 158) * z, z):
                        col = palette[j % 6]
                        rect(-26, -974, 52, 1004, "0c2958")
                        rect(-18, -964, 36, 981, col)
                        rect(-8, -956, 12, 965, "fffce4")
                        dot(0, -962, 67, "fff9df")
                        glow(0, -963, 236, "ffd875", 0.92)
                        glow(2, -671, 192, col, 0.54, 2)
                        flake(0, -712, 132, "fffebb", 0.98, j * 14)
        glow(0, 0, 179, "fff1ba", 0.87, 0.71)
    lightpass(t, h, s)
    for j in range(83):
        v = ((0.77 * j + s / 27) * 0.221) % 1
        a = j * 3.63
        if abs(sin(a)) < 0.32:
            continue
        x, y = 994 * cos(a) * v, 596 * sin(a) * v
        line(
            800 + x,
            h + y,
            800 + x * (1 + 0.043 * v),
            h + y * (1 + 0.043 * v),
            "fff9ed",
            1.6 + v * 3,
            v * 0.75,
        )
    f0 = E(u, 6.41, 7.5)
    with move(800, 852 + 197 * f0, 1, rot=0.65 * sin(t * 4)):
        curve([(-174, 10), (0, -66, 174, 10)], "452644", 22)
        curve([(-174, 7), (0, -66, 174, 7)], "ffc239", 12)
        for d in (-1, 1):
            curve([(d * 175, 11), (d * 222, 22), (d * 250, 42)], "211a36", 12)
            with move(d * 249, 36, 2.45, 2.45, rot=-90 + d * 26):
                mitt(0, 0, 0, True)
    for side in [-1, 1]:
        with move(
            800 + side * (95 + 3 * sin(u * 3.6)),
            852 + 5.1 * cos(6 * u + side) + 2.2 * sin(19 * u) + 192 * E(u, 6.41, 7.5),
            0.858,
        ):
            riderboot(side)
