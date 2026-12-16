"""The bicycle and its rider share the same crank angle."""

from math import cos, pi, sin

import film as f
from film import (
    dot,
    line,
    move,
    oval,
    poly,
    rect,
    vert,
)


def cyclist(x, y, z, t, phase, shirt, jersey, hair):
    # Side view. The two pedals share a crank. Solve each knee from its ankle and hip.
    ink = "0b2230"
    metal = "cddeb9"
    skin = "ffb57f"
    shade = "bc5b35"
    with move(x, y, z):
        roll = (x - 800 + 172 * t) / (z * 76)
        ang = roll * 0.67 + phase
        hip = (-43, -112 + 2 * sin(ang * 2))
        shoulder = (10, -202 + 2.8 * sin(ang * 2 - 0.6))
        saddle = (-45, -95)
        hub = (0, 12)
        joint = (81, -70)
        oval(7, 76, 207, 12, "381924", 0.38, 0, 3)
        for xc in [-112, 112]:
            with move(xc, 0):
                dot(0, 0, 74, ink, 1, 8)
                dot(0, 0, 68, "d7dabb", 1, 2.65)
                dot(0, 0, 71, "626456", 1, 1.1)
                for j in range(18):
                    r = roll + j * pi / 9
                    for a in [-0.058, 0, 0.058]:
                        line(
                            0,
                            0,
                            67 * cos(r + a),
                            67 * sin(r + a),
                            ink,
                            0.94,
                            0.31 if not a else 0.127,
                        )
                dot(0, 0, 43, "e5f3d2", 0.09, 43)
                dot(0, 0, 8, ink)
                dot(0, 0, 4, metal)
                oval(54 * cos(roll), 54 * sin(roll), 4, 3.5, "ffac3b")

        def leg(back):
            a = ang + (pi if back else 0)
            pedal = (33 * cos(a), 12 + 35 * sin(a))
            ankle = f.plus(pedal, -9, -13)
            knee = f.elbow(hip, ankle, 85, 83, -1)
            line(*hub, *pedal, ink, 7)
            line(pedal[0] - 12, pedal[1] + 3, pedal[0] + 12, pedal[1] + 3, ink, 6)
            f.tapered(hip, knee, 19, 11, "172437" if back else "223343", "304153", ink)
            f.tapered(knee, ankle, 11, 6, "162239" if back else "2d3440", None, shade)
            f.tapered(knee, f.between(knee, ankle, 0.25), 11, 10, "253442" if not back else ink)
            f.tapered(f.between(knee, ankle, 0.72), ankle, 8, 6, "f5edd4" if not back else "b8c8b5")
            with move(*ankle, rot=4 * sin(a)):
                poly(
                    [(-9, 4), (-7, -1), (4, -4), (11, 2), (27, 5, 26, 11), (22, 13), (-9, 12)],
                    "e2ede3" if not back else "657577",
                )
                line(-9, 11, 25, 11, ink, 3)
                line(8, 3, 4, 8, "eb7433", 2)

        leg(True)
        line(-112, -9, -1, -7, ink, 2)
        line(-112, 9, 0, 31, ink, 2)
        for a, b in [
            ((-112, 0), (-31, -62)),
            ((-112, 0), hub),
            (hub, saddle),
            ((-31, -66), joint),
            (joint, (112, 0)),
            (hub, (85, -55)),
        ]:
            line(*a, *b, ink, 10)
            line(*a, *b, "285659", 6)
        line(88, -54, 76, -120, ink, 6)
        line(76, -109, 110, -115, ink, 8)
        poly([(109, -116), (140, -113, 135, -88, 113, -90)], ink, 1, 6)
        line(-65, -96, -21, -96, ink, 9)
        line(-59, -98, -26, -98, "af5b32", 3)
        dot(*hub, 19, ink)
        dot(*hub, 14, "859289", 1, 3)
        dot(*hub, 6, metal)
        line(-3, -37, 6, -17, "f75629", 10)
        line(-3, -42, 0, -35, metal, 5)
        f.tapered(hip, shoulder, 24, 25, shirt, jersey, "172735")
        f.tapered(hip, f.between(hip, shoulder, 0.24), 23, 22, "293747")
        leg(False)
        with move(*hip, rot=-47):
            rect(7, -24, 17, 45, shirt, 1, 3)
            rect(19, -23, 4, 45, "fff6be")
        poly(
            [
                (3, -192),
                (
                    -71,
                    -217 + 6 * sin(t * 4),
                    -102,
                    -169 + 7 * sin(5 * t),
                    -172,
                    -181 + 11 * sin(4.2 * t),
                ),
                (-163, -164 + 9 * sin(4.2 * t)),
                (-99, -145, -74, -210 + 7 * sin(t * 4), 4, -181),
            ],
            "e73918",
        )
        poly(
            [
                (-1, -193),
                (
                    -71,
                    -217 + 6 * sin(t * 4),
                    -109,
                    -169 + 7 * sin(5 * t),
                    -172,
                    -181 + 11 * sin(4.2 * t),
                ),
            ],
            "ff8d2f",
            1,
            3,
        )
        head = f.plus(shoulder, 18, -43 + 1.1 * sin(2 * t))
        f.tapered(shoulder, head, 13, 10, skin, None, shade)
        with move(*head, 2.52, 2.52, 10 + 2 * sin(t * 2)):
            f.bridgehead(0, 0, 1, 0, "mother" if hair else "man", t)
            poly(
                [(-10, -1), (-15, -12, 2, -18, 11, -8), (13, -6), (1, -5), (-7, 0)],
                vert(-13, 1, "f9e2be", "ae4520", "5f2733"),
            )
            for j in range(3):
                poly(
                    [(-8 + j * 4, -7 - j), (-6 + j * 4, -10 - j, -3 + j * 4, -10 - j)], ink, 1, 1.35
                )
            poly([(-5, -3), (-1, 5), (5, 6)], ink, 0.95, 0.66)
            line(2, -3, 9, -3, ink, 1.1)
            oval(6, -2.1, 2.66, 1.35, "0f4859")
        rect(-8, -224, 43, 20, "d43728", 1, 8)
        poly(
            [(109, -111), (179, -109), (168, -66), (117, -65)],
            vert(-111, -65, "9b6224", "edab48", "7e4d28"),
        )
        for j in range(10):
            line(112 + j * 7, -111, 118 + j * 5, -65, "461e1a", 1.38)
        for j in range(6):
            line(113 + j, -109 + 7 * j, 177 - j * 2, -109 + 7 * j, "53251d", 1.81)
        for j in range(10):
            xx = 117 + 6 * j
            yy = -129 - 11 * abs(sin(j * 17.77)) + 7 * cos(j * 2.71) + 2 * sin(j * 6 + t * 2.5)
            line(xx, -109, xx + 9, yy, "31532b", 2)
            for petal in range(6):
                a = petal * pi / 3
                dot(xx + 9 + 5 * sin(a), yy + 5 * cos(a), 4, "ffbd38" if j % 2 else "f26b23")
            dot(xx + 9, yy, 3, "a23518")
        hand = (89, -117)
        elbow = f.elbow(shoulder, hand, 66, 58, 1)
        f.tapered(shoulder, elbow, 14, 8, skin, None, shade)
        f.tapered(elbow, hand, 9, 5, shirt, jersey, ink)
        f.tapered(shoulder, f.between(shoulder, elbow, 0.56), 17, 13, shirt, jersey)
        with move(*hand, rot=13):
            oval(0, 0, 10, 6, ink)
            oval(5, 3, 6, 5, shade)
            for i in range(3):
                line(3 + i * 2.42, 1, 4.2 + i * 2.24, 5.8 - 0.52 * i, skin, 1.8)
            line(0, 0, 5, 1, skin, 2.72)
