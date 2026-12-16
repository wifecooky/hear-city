"""Hand-painted sectioned hull and arched bamboo cabin, projected in the local boat frame."""

from math import sin, cos, pi, sqrt
from ink import line, poly, rect, move, dot, oval, lin, glow, mix, lerp as L
from walk import hinge
from course import oar


def bank_wake(b):
    """Follow the trail left a fraction of a second ago, including through the bend."""
    t = b.t
    c = "ffc885" if b.night else "fff8d3"
    z = b.size
    for i in range(10):
        a = (t * 0.665 + i / 10) % 1
        last = b.ago(1.51 * a)
        x, y = last.screen(*oar(t - 1.51 * a)[4])
        w = (8 + 62 * a) * last.size
        k = sin(pi * a) * (0.29 + 0.20 * cos(oar(last.t)[0] * 2))
        oval(x, y, w, w * last.pitch, c, k, max(0.72, 1.85 * z))
    # Bubbles born at the stem peel away down both sides and stay in world space.
    for sign in [-1, 1]:
        for i in range(15):
            a = (t * 0.30 + i / 15 + sign * 0.028) % 1
            last = b.ago(a * 2.75)
            u = 201 - 191 * a
            v = sign * (28 + 102 * a + 5 * sin(i * 6.7 + a * 2))
            x, y = last.screen(u, v)
            w = last.size * (5 + 18 * a) * (1 + 0.46 * sin(6.4 * i))
            poly(
                [(x - w, y - 0.6), (x - 2, y + 2 * z, x + w, y)],
                c,
                (1 - a) * sin(a * pi) * 0.72,
                max(0.85, z * 2.6),
            )
    for m in (-1, 1):
        for j in range(6):
            a = (t * 0.82 + j / 6) % 1.0
            u = 231 - a * 147
            w = 16 + a * 57 + 2 * sin(j + t)
            p = [b.screen(u + v, m * (w - 0.22 * v)) for v in (-28, -16, -2, 9, 21)]
            poly(p, c, 0.73 * sin(pi * a) ** 2, z * 2.5)
            if j % 2:
                dot(*p[2], z * 2, c, 0.7 * sin(pi * a))


class Paint:
    def __init__(self, b, reflect):
        self.b = b
        self.ref = reflect
        self.t = b.t
        self.z = b.size
        self.sign = -0.91 if reflect else 1.0
        self.d = b.night
        self.bob = 1.53 * sin(2.6 * b.t + 0.52) + 0.45 * sin(4.32 * b.t)
        self.trim = 0.005 * sin(b.t * 2.6 - 0.8)
        self.roll = 0.013 * cos(b.t * 2.38)
        self.shade = (1 - b.light) * 0.57

        def colour(day, night):
            return mix(
                night if self.d else day, "242e43" if self.d else "263e46", self.shade
            )

        self.colour = colour
        self.wood = colour("823e26", "653836")
        self.dark = colour("301d1c", "151e30")
        self.deep = colour("352829", "202538")
        self.rail = colour("d08846", "c37542")
        self.edge = colour("ffd483", "ffae5c")
        self.stripe = colour("aa5031", "903931")
        self.braid = colour("60321d", "492229")

    def at(self, a, b, h):
        return self.b.screen(
            a, b, (h + self.bob + self.trim * a + self.roll * b) * self.sign
        )

    def line(self, A, B, c, w=1, k=1):
        line(*self.at(*A), *self.at(*B), c, max(0.3, w * self.z), k)

    def face(self, points, c, alpha=1, w=0):
        poly([self.at(*pt) for pt in points], c, alpha, self.z * w)

    def hull(self):
        f = self.face
        z = self.z
        # Full breadth amidships, flared gunwales, upturned stem, short transom.
        stations = [
            (-295, 35, 68),
            (-268, 60, 57),
            (-223, 71, 49),
            (-158, 76, 44),
            (-63, 78, 41),
            (24, 78, 41),
            (125, 75, 44),
            (182, 69, 48),
            (229, 56, 54),
            (260, 39, 61),
            (288, 15, 72),
            (301, 2, 81),
        ]

        def chine(i, s, level):
            x, w, h = stations[i]
            a = 1 - level
            return (x * (1 - 0.17 * a * a), s * w * (1 - 0.34 * a), -1.4 + level * h)

        def join(s, a):
            return [chine(i, s, a) for i in range(len(stations))]

        # Paint the broad bottom first. Near and far planks meet exactly at the bow.
        f(join(-1, 0) + join(1, 0)[::-1], self.dark)
        for side in (-1, 1):
            for low, r, c in [
                (0, 0.32, self.deep),
                (0.32, 0.55, self.dark),
                (0.55, 0.77, self.wood),
                (0.77, 1, self.braid),
            ]:
                f(join(side, low) + join(side, r)[::-1], c)
            for depth, c, w in [
                (0.09, self.stripe, 2.1),
                (0.36, self.stripe, 1.6),
                (0.58, self.rail, 1.9),
                (0.78, self.dark, 2.5),
                (0.93, self.edge, 3.9),
            ]:
                f(join(side, depth), c, 0.94, w)
        f(join(-1, 1) + join(1, 1)[::-1], self.wood)
        f(
            [
                (-256, -57, 51),
                (208, -59, 51),
                (265, 0, 62),
                (202, 55, 51),
                (-258, 53, 51),
            ],
            self.rail,
            0.78,
        )
        for i in range(-242, 251, 23):
            w = min(60, (275 - abs(i)) * 0.92)
            self.line((i, -w, 50), (i, w, 50), self.dark, 1.7, 0.88)
        for s in (-1, 1):
            f(join(s, 1), self.wood, 1, 8)
            f(join(s, 1), self.edge, 0.93, 3.3)
            for i in range(2, 10):
                a, v, k = chine(i, s, 0.68)
                dot(*self.at(a, v, k), 1.65 * z, self.edge, 0.83)
        self.line((244, 0, 1), (301, 0, 82), self.wood, 8)
        self.line((247, 0, 3), (301, 0, 82), self.edge, 2.7)
        # Carved prow and small brass eyes.
        for side in (-1, 1):
            for u, v in [(187, 65), (-175, 69)]:
                x, y = self.at(u, side * v, 23)
                oval(x, y, (4 + 4 * self.b.side) * z, z * 5.3, self.rail, 0.86)
                dot(x, y, z * 2.6, self.dark)
        f([(262, -27, 61), (285, -10, 73), (295, 0, 74), (263, 27, 61)], self.wood)
        f([(272, -23, 73), (285, 0, 80), (271, 22, 72)], self.edge, 1, 2)
        # A coil of mooring rope lies on the foredeck.
        for k in range(4):
            oval(
                *self.at(208, 23, 54 + k * 2),
                (15 - k) * z,
                4.2 * z,
                self.edge,
                0.9,
                1.75 * z,
            )

    def rower(self):
        t = self.t
        ph, pin, hand, heel, wet, tip = oar(t)
        q = sin(ph - 0.22)
        z = self.z
        reach = self.at
        ink = self.colour("182d35", "101c2c")
        teal = self.colour("22626b", "253b55")
        celadon = self.colour("659e90", "598581")
        cloth = self.colour("6fa9a0", "91a484")
        skin = self.colour("da925d", "d38855")
        straw = self.colour("edb055", "ed9948")
        pelvis = (-197 + 5.3 * q, 41 + 9 * q, 97 - 2.3 * sin(2 * ph))
        neck = (-200 + 7 * q, 43 + 10 * q, 146 - 3.5 * sin(2 * ph + 0.43))

        def chain(A, B, C, c, w):
            self.line(A, B, c, w)
            self.line(B, C, c, w * 0.84)

        for j, foot in enumerate([(-229, 11, 54), (-176, 54, 54)]):
            knee = (
                (-239 if not j else -169) + 6 * q,
                foot[1] + 4 * q,
                77 - 4 * sin(2 * ph),
            )
            chain(pelvis, knee, foot, teal if j else ink, 17.6)
            a = foot[0]
            self.line((a - 7, foot[1], 53), (a + 11, foot[1], 53), ink, 9)
            self.line((a - 6, foot[1] + 2, 58), (a + 9, foot[1] + 2, 58), "e5d6ad", 2)
        hx, hy = reach(*hand)
        nx, ny = reach(*neck)
        px, py = reach(*pelvis)

        # The near hand guides the rope and the far hand rolls the shaft over the pin.
        def arm(x, y, u, v, front):
            # Keep the elbow in the same half-space during a stroke, including the instant
            # at which the projected hand crosses the shoulder.
            ex, ey = hinge((x, y), (u, v), z * 28, z * 26, -self.sign)
            line(x, y, ex, ey, cloth if front else teal, 13 * z)
            line(ex, ey, u, v, celadon, 10 * z)
            line(L(ex, u, 0.54), L(ey, v, 0.54), u, v, skin, 8.5 * z)
            line(
                L(ex, u, 0.41),
                L(ey, v, 0.41),
                L(ex, u, 0.53),
                L(ey, v, 0.53),
                self.edge,
                11 * z,
            )
            oval(u, v, 6 * z, 5.2 * z, skin)

        arm(nx - 8 * z, ny + 6 * z * self.sign, hx, hy, False)
        with move(px, py, z, z * self.sign):
            a = (nx - px) / z
            c = (ny - py) / (z * self.sign)
            poly(
                [
                    (a - 12, c),
                    (a - 20, c + 3, a - 13, c + 24),
                    (-19, 9),
                    (18, 9),
                    (a + 18, c + 9, a + 10, c),
                ],
                lin(-21, -29, 17, -15, ink, teal, celadon),
            )
            line(-16, -1, 16, -2, self.stripe, 5)
            poly([(-13, -11), (a - 1, -22, a - 7, c + 2)], cloth, 0.5, 1.4)
            line(-10, -1, -19, 12, self.stripe, 3)
        with move(nx, ny, z, z * self.sign, rot=-3 * q * self.sign):
            rect(-5, -9, 12, 14, skin)
            poly(
                [
                    (-13, -22),
                    (10, -24),
                    (12, -13),
                    (15, -9),
                    (11, -8),
                    (9, -3),
                    (4, -1),
                    (-8, -4),
                ],
                skin,
            )
            poly([(-13, -27), (7, -26), (1, -15), (-5, -11), (-6, -4), (-13, -8)], ink)
            line(4, -14, 9, -14, ink, 1.6)
            dot(-2, -11, 2.65, skin)
            poly([(-14, -22), (-6, 6, 6, 1, 14, -21)], self.braid, 1, 1.3)
            with move(0, -22, rot=3 + 2.1 * q):
                oval(0, 0, 30, 4, self.braid)
                poly(
                    [(-31, 0), (-2, -18), (32, -1), (17, 3, -12, 3, -31, 0)],
                    lin(-30, -5, 30, -5, "9a552d", straw, self.edge),
                )
                for j in range(-4, 5):
                    line(-2, -17, j * 6.1, 0, self.braid, 0.9, 0.5)
                line(-31, -1, 30, -1, self.edge, 1.9)
                line(-9, -13, 7, -13, self.braid, 2.1)
            poly([(-11, -1), (0, 8, 12, -1)], self.edge, 0.96, 3.5)
        # Oar emerges at exactly the point used by the displacement shader.
        self.line(heel, wet, self.dark, 8.8)
        self.line(heel, wet, self.rail, 5)
        self.line(heel, wet, self.edge, 1.2)
        X, Y = self.b.screen(*wet)
        x, y = reach(*pin)
        line(
            L(x, X, 0.54), L(y, Y, 0.54), X, Y, self.wood, z * (7.5 + 3 * sin(ph) ** 2)
        )
        if not self.ref:
            line(X, Y, *reach(*tip), "183b42", 9 * z, 0.28)
            oval(X, Y, 24 * z, 4.1 * z, "fff2bd", 0.84, 1.45 * z)
        self.line(pin, (-279, 44, 49), self.dark, 9)
        dot(x, y, 5.4 * z, self.rail)
        dot(x - 1.5 * z, y - 2 * z, 2.3 * z, self.edge)
        grip = (hx + z * (7.8 + 2 * cos(ph)), hy + self.sign * z * (15 + 2 * cos(ph)))
        poly([(hx, hy), grip, reach(-206, 56, 52)], self.edge, 0.89, z * 2.5)
        arm(nx + 8 * z, ny + 7 * z * self.sign, *grip, True)
        line(hx - 5 * z, hy - 1 * z, hx + 3 * z, hy - 1 * z, skin, 8.6 * z)
        line(hx - 6 * z, hy + 1 * z, hx - 1 * z, hy + 4 * z, self.edge, 3.3 * z)
        for i in range(3):
            line(
                grip[0] + (i * 2 - 2) * z,
                grip[1] - 2 * z,
                grip[0] + (i * 2 - 3) * z,
                grip[1] + 1.6 * z,
                self.edge,
                z * 1.3,
            )
        for i in range(3):
            line(
                hx - 4 * z + i * 2.7 * z,
                hy - 3.5 * z,
                hx - 2 * z + i * 2.7 * z,
                hy + 0.4 * z,
                self.edge,
                1.38 * z,
            )

    def cabin(self):
        # A barrel of woven bamboo is bent over timber hoops. Each end is open.
        f = self.face
        spar = self.line
        far = -145
        near = 154
        umber = self.colour("6c3d24", "402934")
        blind = self.colour("896340", "564245")
        interior = self.colour("244642", "382a31")
        beam = self.colour("596046", "493637")
        w = 66
        for side in (-1, 1):
            v = side * w
            f([(far, v, 45), (near, v, 45), (near, v, 75), (far, v, 75)], self.braid)
            spar((far, v, 72), (near, v, 72), self.edge, 3.4)
            spar((far, v, 53), (near, v, 53), self.rail, 2)
            for a in range(-135, 150, 21):
                spar((a, v, 54), (a, v, 72), self.rail, 2.8)
            # A rolled split-bamboo blind. The gap between it and the ledge is transparent.
            f(
                [(far, v, 95), (near, v, 95), (near, v, 131), (far, v, 131)],
                beam if side == 1 else interior,
            )
            for a in range(-138, 151, 8):
                spar((a, v, 96), (a, v, 125), blind, 3.4)
            for k in [95, 101, 119]:
                spar(
                    (far, v, k), (near, v, k), self.rail if k == 95 else self.dark, 1.8
                )
            for a in (-141, -55, 47, 147):
                spar((a, v, 44), (a, v, 132), self.dark, 9.7)
                spar((a, v, 45), (a, v, 132), self.rail, 3.7)
                for k in (69, 97, 115, 119):
                    spar((a - 4, v, k), (a + 4, v, k), self.edge, 1.55)
            if side == -1:
                # Seat, small curtains, and a lit cabin under the awning at dusk.
                f(
                    [(far, -63, 52), (near, -63, 52), (near, 62, 52), (far, 62, 52)],
                    self.braid,
                )
                for k in [0, 4]:
                    f(
                        [
                            (-109, 32, 52 + k),
                            (102, 32, 52 + k),
                            (102, 49, 67 + k),
                            (-109, 49, 67 + k),
                        ],
                        self.wood,
                    )
                f(
                    [
                        (-134, -67, 68),
                        (-134, -67, 120),
                        (-111, 65, 120),
                        (-122, 65, 68),
                    ],
                    interior,
                )
                if self.d:
                    x, y = self.at(19, 3, 101)
                    glow(x, y, self.z * 92, "ff952a", 0.6, 0.75)
                    dot(x, y, 9 * self.z, "ffca62", 0.75)
        # Screen at the front, framed by a pair of short ties.
        f([(96, -64, 68), (96, -64, 127), (96, 64, 127), (96, 64, 68)], interior, 0.64)
        for side in [-1, 1]:
            v = side * 65
            f(
                [
                    (148, v, 65),
                    (148, v * 0.77, 65),
                    (148, v * 0.65, 127),
                    (148, v, 127),
                ],
                self.stripe,
            )
            spar((148, v * 0.76, 66), (148, v * 0.63, 127), self.edge, 1.55)
            spar((149, v, 82), (149, v * 0.76, 81), self.edge, 3.1)

        # Elliptical cross-section swept along the length of the hull.
        def cross(u, a, extra=0):
            return (
                u,
                (81 + extra) * sin(a),
                120 + (69 + extra) * cos(a) - 3.8 * cos(u * 0.018),
            )

        count = 24
        sections = [-pi * 0.5 + pi * i / count for i in range(count + 1)]
        # Draw the far rafter, then stop the visible wicker ribs at the tangent of the roof.
        # Their rear arc must disappear behind the thatch as the boat turns broadside.
        spar((-161, -80, 119), (168, -80, 119), self.dark, 8.6)
        spar((-161, -80, 121), (168, -80, 121), self.rail, 2.7)
        d = self.b.size / 1870.0
        lo, hi = -pi * 0.5, pi * 0.5
        for _ in range(13):
            a = (lo + hi) * 0.5
            test = (
                self.b.side * sin(a) / 81 + (self.b.pitch - 120 * d) * cos(a) / 69 - d
            )
            if test > 0:
                hi = a
            else:
                lo = a
        exposed = [lo + (pi * 0.5 - lo) * j / count for j in range(count + 1)]
        # Undercoat avoids pale hairlines between adjacent painted strips.
        f(
            [cross(-161, a) for a in exposed]
            + [cross(170, a) for a in reversed(exposed)],
            umber,
        )
        for j, (a, b) in enumerate(zip(exposed, exposed[1:])):
            k = 0.12 + 0.78 * cos((a + b) / 2 + 0.19)
            c = mix(umber, self.colour("f2c982", "c89564"), k)
            f(
                [cross(u, a) for u in [-160, -70, 0, 77, 170]]
                + [cross(u, b) for u in [170, 77, 0, -70, -160]],
                c,
            )
            f(
                [cross(u, b) for u in [-160, -70, 0, 77, 170]],
                self.edge if j % 2 else umber,
                0.4,
                1.25,
            )
        for j in range(-159, 171, 8):
            f([cross(j, a) for a in exposed], umber, 0.45, 1.5)
        for u in (-162, -94, -9, 79, 166):
            f([cross(u, a, 1) for a in exposed], self.dark, 1, 6.8)
            f([cross(u + 2, a, 2) for a in exposed], self.rail, 0.84, 1.65)
        spar((-161, 80, 119), (168, 80, 119), self.dark, 8)
        spar((-161, 80, 122), (168, 80, 122), self.edge, 2.7)
        # The front hoop reads as a semi-circle when facing the camera.
        f(
            [cross(169, a) for a in sections] + [(169, 80, 119), (169, -80, 119)],
            self.braid,
        )
        f([cross(170, a, -7) for a in sections], interior)
        for i in range(13):
            a = (i - 6) * pi / 13.0
            spar(
                (171, 15 * sin(a), 121 + 12 * cos(a)),
                (171, 70 * sin(a), 121 + 54 * cos(a)),
                self.rail,
                1.85,
                0.95,
            )
        f(
            [(171, 23 * sin(a), 121 + 19 * cos(a)) for a in sections],
            self.rail,
            0.93,
            2.3,
        )
        f([(171, 14 * sin(a), 121 + 11 * cos(a)) for a in sections], self.stripe)
        f([cross(171, a, -2) for a in sections], self.edge, 0.94, 3.1)
        f([cross(171, a, -10) for a in sections], self.rail, 0.92, 2.5)
        spar((174, -80, 118), (174, 80, 118), self.dark, 8.5)
        spar((174, -80, 120), (174, 80, 120), self.edge, 2.85)
        if self.d:
            X, Y = self.at(167, -3, 149)
            glow(X, Y, 54 * self.z, "ffad49", 0.43, 0.72)
        # The varnished rim stays in front of the sculler’s boots.
        self.line((-252, 69, 50), (-153, 78, 44), self.wood, 5.3)
        self.line((-252, 69, 52), (-153, 78, 46), self.edge, 2.2)

    def bow(self, lamp):
        # End of the crosspiece carries a suspended lantern on the visible side.
        self.line((211, 34, 54), (211, 34, 153), self.dark, 6)
        self.line((211, 34, 54), (211, 34, 153), self.rail, 2.8)
        self.line((202, 19, 147), (244, 59, 147), self.dark, 5.8)
        self.line((204, 22, 149), (244, 59, 149), self.edge, 1.5)
        self.line((211, 34, 131), (229, 49, 147), self.braid, 4)
        x, y = self.at(239, 54, 147)
        with move(x, y, self.z, self.z * self.sign, rot=-2.0 * sin(self.t * 2.52)):
            lamp(0, 21, 0.765, self.t, 1 if self.d else 0)
        # Little upright stem and red tie mark the leading end.
        self.line((277, -16, 72), (304, 1, 86), self.rail, 5.1)
        self.line((277, 18, 72), (303, 1, 85), self.edge, 3.6)
        self.face([(296, -7, 82), (287, 12, 78), (291, 11, 55)], self.stripe)

    def draw(self, lamp):
        # Reverse depth order for the specular image under the waterline.
        if self.ref:
            self.rower()
            self.cabin()
            self.bow(lamp)
            self.hull()
        else:
            self.hull()
            self.rower()
            self.cabin()
            self.bow(lamp)


def render(b, lamp, fade, reflection):
    t = b.t
    z = b.size
    if reflection:
        x, y = b.screen(0, 0)
        # Shadow lies along the keel on the water plane.
        for h in range(2):
            hull = []
            for s in (-1, 1):
                for j in range(19):
                    u = s * (j - 9) / 9
                    hull.append(
                        b.screen(246 * u, s * (68 + h * 19) * sqrt(max(0, 1 - u * u)))
                    )
            poly(hull, "082c34", 0.29 - h * 0.105)
        with fade(0.48 + 0.12 * b.light):
            Paint(b, True).draw(lamp)
        if b.night:
            u, v = b.screen(239, 54, 0)
            light(u, v, z, t)
    else:
        bank_wake(b)
        Paint(b, False).draw(lamp)
        for s in (-1, 1):
            # Broken glints of water hugging the near planks.
            for i in range(8):
                k = (i / 8 + t * 0.32) % 1
                u = 245 - 430 * k
                v = s * (6 + 59 * sin(k * pi) ** 0.49)
                points = [
                    b.screen(u + j, v - 0.23 * j * s * (1 - k))
                    for j in (-26, -18, -5, 2, 15)
                ]
                poly(
                    points,
                    "ffdc94" if b.night else "ffefd0",
                    0.49 * sin(pi * k) ** 0.7,
                    z * 2.05,
                )


def light(x, y, z, t):
    for j in range(40):
        a = j * 0.39
        v = j / 40
        radius = z * (5 + 13 * v) * (1.3 + 0.69 * sin(17 * a + t * 2))
        oval(
            x + z * (6 * sin(a * 18 + t * 1.34) + v * 10 * cos(3 * a - t)),
            y + z * (j * 4.73 + 2 * cos(a * 2 + t)),
            radius,
            1.15 + z * 0.95,
            "ffb24c",
            (0.58 + 0.3 * cos(10 * a + t)) * (1 - v),
        )
    glow(x, y + 23, 48 * z, "ff9229", 0.54, 2.67)
