"""Moving point sources for the pigeons, pedestrians, tram, bicycle and boat."""

import numpy as np
from numpy import exp, sin

from .synth import air, arc, drum, place, tau, time, tone, track


class Foley:
    def __init__(self):
        self.rng = np.random.default_rng(418)
        self.calls = track()
        self.cues = track()

    def perform(self):
        self.birds()
        self.details()
        return self.calls, self.cues

    def whistle(self, at, d, f, v, p0, p1, shape=0, stop=False):
        # A gourd plus two unequal bamboo pipes. Airflow changes the relative
        # strengths of three resonances more than it changes their pitches.
        t = time(d)
        q = t / d
        shift = [0, 0.11, 0.19, 0.32][shape % 4]
        if stop:
            b = arc(q / 0.25) * arc((1 - q) / 0.45)
            speed = 1.009 + 0.022 * arc(q / 0.43) - 0.093 * arc((q - 0.51) / 0.48)
        else:
            b = arc(q / 0.454) * arc((1 - q) / 0.523)
            speed = 0.974 + 0.046 * arc(q / 0.31) - 0.032 * arc((q - 0.468) / 0.388)
        # Time-varying angle of incidence during wing strokes.
        wing = sin(tau * (3.89 * t + shift) + 0.36 * sin(t * 5.89))
        shimmer = 0.069 * wing + 0.085 * sin(tau * (1.19 * t + shift) + 0.32)
        a = (
            f
            * speed
            * (1 + 0.0023 * wing + 0.0029 * sin(13.11 * t + shape) + 0.0016 * sin(23.7 * t + 0.28))
        )
        voice = np.zeros_like(t)
        for k, (ratio, gain) in enumerate(((1, 1), (1.503, 0.63), (2.007, 0.24), (3.01, 0.063))):
            ph = tone(
                a
                * ratio
                * (1 + 0.0028 * sin((4.73 + 1.36 * k) * t + 0.24 * k + shape) + 0.003 * k * (1 - b))
            )
            turn = 0.60 + 0.38 * sin(q * 4.74 + 0.95 * k + shift * 3 - 0.85)
            y = sin(ph) + 0.113 * sin(2 * ph + 0.37) + 0.039 * sin(3 * ph + 0.52)
            y += 0.028 * air(self.rng, t, f * ratio * 0.84, f * ratio * 1.16)
            voice += y * gain * (0.24 + turn) * (0.9 + shimmer * (-1) ** k)
        env = (0.11 + 0.89 * b**0.82) * arc(q / 0.132) * arc((1 - q) / 0.16)
        pan = p0 + (p1 - p0) * arc(q)
        place(self.calls, at, voice * env, v, pan)

    def flap(self, at, v, p, d=1):
        # Each feather stroke has a low body, the snap of primary feathers
        # and a softer upstroke. Silent between strokes.
        for dt, span, f, g in [
            (0, 0.109, 195, 1),
            (0.016, 0.078, 518, 0.52),
            (0.04, 0.069, 927, 0.26),
            (0.111, 0.083, 369, 0.48),
        ]:
            t = time(span * d)
            u = t / (span * d)
            h = f * self.rng.uniform(0.84, 1.16) / d
            y = air(self.rng, t, h * 0.61, h * 1.57) * 0.66
            y += 0.33 * sin(tau * h * (t - 0.19 * t * u) + self.rng.uniform(0, tau))
            place(self.cues, at + dt * d, y * sin(np.pi * u) ** 2.35, v * g, p)

    def passby(self, cut, middle, span, offset, phase, sg, v):
        # Solve for downstrokes using the same phase and glide curve as the rig.
        t = np.arange(middle - span, middle + span, 0.001)
        u = t - cut + offset
        ph = tau * 3.91 * u + phase + 0.32 * sin(u * 4.6 + phase)
        for i in np.flatnonzero(np.diff(np.floor((ph - 3.72) / tau)) > 0):
            k = (t[i] - middle) / span
            size = 0.2 + 0.8 * arc(0.51 + 0.76 * np.cos(3.68 * u[i] + phase))
            self.flap(
                t[i] - 0.044,
                v * (0.16 + 0.84 * np.cos(np.pi * 0.5 * k) ** 2) * size,
                sg * 0.92 * k,
                self.rng.uniform(0.86, 1.09),
            )

    def birds(self):
        self.whistle(0.195, 2.64, 392, 0.093, -0.55, 0.41)
        self.whistle(3.08, 2.18, 440, 0.065, -0.84, 0.68, 1)
        self.whistle(3.77, 2.02, 586, 0.031, -0.57, 0.85, 2)
        for j in range(3):
            self.passby(3, 4.76 + j * 0.32, 1.39, 0, 4.1 * j, 1, 0.079 / (1 + 0.36 * j))
        self.whistle(7.13, 3.03, 439, 0.048, -0.73, 0.86, 3)
        self.passby(149 / 24, 8.54, 1.81, 0.47, 2.45, 1, 0.073)
        self.whistle(16.13, 3.43, 370, 0.075, -0.8, 0.82, 2)
        self.passby(379 / 24, 17.99, 2.06, 0.137, 1.56, 1, 0.118)
        self.whistle(20.04, 2.53, 440, 0.032, -0.45, 0.63, 2)
        self.whistle(26.7, 2.16, 391, 0.029, 0.62, -0.37, 3)
        self.passby(29.5, 32.36, 1.91, 0, 1.8, -1, 0.051)
        self.passby(29.5, 33.02, 2.04, 0, 5.2, -1, 0.084)
        self.whistle(31.43, 3.13, 440, 0.051, 0.81, -0.78, 1)
        self.whistle(47.01, 3.24, 440, 0.042, 0.71, -0.79)
        self.passby(46, 48.8, 1.95, 0, 0.7, -1, 0.061)
        self.whistle(50.31, 1.684, 391, 0.104, -0.86, 0.26, 0, True)
        for j, on in enumerate([50.56, 50.9, 51.232, 51.569, 51.9, 52.228]):
            self.flap(
                on - 0.041,
                [0.052, 0.084, 0.106, 0.115, 0.105, 0.052][j],
                [-0.91, -0.71, -0.32, 0.02, 0.17, 0.17][j],
                1.21,
            )

    def metal(self, at, f, bank, v, p, life=1, hard=0.002):
        d = max(x[2] for x in bank) * life * 5
        t = time(d)
        y = 0
        for h, a, tail in bank:
            ph = self.rng.uniform(-0.26, 0.26)
            y += (
                a
                * exp(-t / (tail * life))
                * (sin(t * tau * f * h + ph) + 0.33 * sin(t * tau * f * h * 1.0037 + ph))
            )
        y += 0.051 * air(self.rng, t, 367, 2180) * exp(-t / (0.018 + hard))
        place(self.cues, at, y * arc(t / hard) * arc((d - t) / (0.16 * d)), v, p)

    def knock(self, at, h, v, p, d=0.07):
        t = time(6 * d)
        y = sum(
            a * exp(-t / (d * s)) * sin(tau * h * k * t)
            for k, a, s in [
                (1, 0.91, 1),
                (1.518, 0.58, 0.71),
                (2.604, 0.51, 0.47),
                (4.429, 0.271, 0.32),
            ]
        )
        y += air(self.rng, t, 462, 2871) * 0.31 * exp(-t / (0.346 * d))
        place(self.cues, at, y * arc(t / 0.00172) * arc((6 * d - t) / d), v, p)

    def tram(self):
        brass = [
            (1, 0.86, 0.35),
            (1.018, 0.27, 0.31),
            (1.53, 0.33, 0.22),
            (2.107, 0.4, 0.16),
            (3.51, 0.216, 0.12),
            (4.63, 0.137, 0.099),
        ]
        for i, at in enumerate([11.56, 12.058]):
            self.knock(at - 0.033, 527, 0.045, 0.25 + i * 0.064, 0.021)
            self.metal(at, 788 - 2 * i, brass, 0.085 + 0.009 * i, 0.25 + 0.067 * i)
        # Rails and wheels, followed by the tread of two pedestrians.
        for i in range(7):
            a = 10.99 + i * 0.638 - 0.011 * i * i
            p = 0.11 + 0.089 * i
            v = 0.046 + 0.042 * sin(np.pi * (i + 0.1) / 7)
            self.knock(a, 109, v, p)
            self.knock(a + 0.145 - i * 0.005, 147, v * 0.64, p, 0.088)
            self.metal(
                a + 0.034,
                412,
                [(1, 0.73, 0.139), (1.38, 0.46, 0.11), (2.478, 0.31, 0.094)],
                v * 0.4,
                p,
            )
        for i in range(8):
            a = 11.31 + i * 0.49 + self.rng.uniform(-0.044, 0.044)
            p = -0.34 - 0.051 * i
            v = 0.046 if i % 2 else 0.051
            self.knock(a, self.rng.uniform(158, 193), v, p, 0.047)
            self.knock(a + 0.071, 284, v * 0.58, p, 0.03)

    def bicycle(self):
        bright = [
            (1, 0.82, 0.294),
            (1.004, 0.39, 0.251),
            (1.58, 0.19, 0.113),
            (2.232, 0.21, 0.115),
            (3.096, 0.103, 0.054),
            (3.88, 0.064, 0.038),
        ]
        for i, (a, g) in enumerate([(43.09, 1), (43.238, 0.83), (43.427, 0.7)]):
            self.knock(a - 0.021, 683, 0.045, -0.13 + 0.065 * i, 0.018)
            self.metal(a, 1346 - 4 * i, bright, 0.083 * g, -0.13 + 0.065 * i, 0.97 + 0.2 * i)
        for j in range(43):
            t = j * 0.091 + self.rng.uniform(-0.003, 0.004)
            v = (0.008 + 0.013 * arc(t / 1.2) * arc((4.1 - t) / 0.98)) * (
                1 + 0.38 * np.cos(t * 9.4)
            )
            p = -0.67 + 0.248 * t
            self.knock(41.77 + t, self.rng.uniform(530, 765), v, p, 0.011)
            if j % 7 == 0:
                self.knock(41.79 + t, 147, 0.047, p, 0.046)
            if not j % 3:
                self.metal(41.752 + t, 2838, [(1, 1, 0.031), (1.414, 0.32, 0.02)], v * 0.36, p)

    def drop(self, at, f, v, p):
        # Ring-up of an entrained bubble; smaller drops are higher and shorter.
        decay = 0.025 * (440 / f) ** 0.68 + 0.004
        t = time(5.5 * decay)
        ph = tone(f * (1 + 0.177 * (1 - exp(-t / decay))))
        y = sin(ph) * exp(-t / decay) * arc(t / 0.002) * arc((t[-1] - t) / decay)
        place(self.cues, at, y, v, p)

    def dip(self, at, v, p, span, wood=False):
        t = time(span)
        k = t / span
        # Two short displacements and ripples. Keep the texture low and local.
        for h, level, delay, sg in [
            (185, 0.61, 0, -0.041),
            (421, 0.41, 0.058, 0.057),
            (911, 0.168, 0.093, 0.022),
        ]:
            env = arc(k / 0.18) * arc((1 - k) / 0.68)
            y = air(self.rng, t, h * 0.68, h * 1.46) * env * (0.78 + 0.263 * sin(31.8 * t + h))
            place(self.cues, at + delay, y, v * level, p + sg)
        for j in range(28):
            a = self.rng.random() ** 1.48
            f = self.rng.uniform(198, 946) * (1 + 0.87 * a)
            self.drop(
                at + a * span,
                f,
                v * (0.21 + 0.29 * self.rng.random()) * (1 - 0.69 * a),
                p + self.rng.uniform(-0.14, 0.14),
            )
        if wood:
            self.knock(at - 0.061, 228, v * 0.82, p, 0.064)
            self.knock(at + 0.032, 273, v * 0.42, p, 0.053)
            t = time(0.264)
            ph = tone(374 + 67 * sin(t * 11.7) + 7.4 * sin(tau * 34.61 * t))
            place(
                self.cues,
                at + 0.47,
                arc(t / 0.064) * arc((0.264 - t) / 0.13) * (sin(ph) + 0.47 * sin(2 * ph)),
                0.26 * v,
                p,
            )
            for j in range(6):
                self.drop(
                    at + 0.69 + j * 0.076 + self.rng.uniform(-0.022, 0.022),
                    self.rng.uniform(612, 1625),
                    v * (0.39 - j * 0.042),
                    p + 0.05,
                )

    def details(self):
        self.tram()
        self.dip(25.597, 0.061, -0.39, 0.42)
        self.dip(26.392, 0.052, 0.33, 0.52)
        self.dip(27.72, 0.044, -0.19, 0.36)
        self.dip(28.45, 0.058, 0.42, 0.48)
        self.dip(35.99, 0.094, -0.65, 0.618, True)
        self.dip(37.19, 0.044, 0.5, 0.421)
        self.dip(38.009, 0.117, -0.371, 0.71, True)
        self.dip(39.35, 0.047, 0.174, 0.39)
        self.dip(40.251, 0.107, 0.012, 0.63, True)
        self.bicycle()
        drum(self.rng, self.cues, 46.033, 66, 0.233, 0.11, 1.41)
        drum(self.rng, self.cues, 46.992, 82, 0.135, 0.13, 0.89)
        drum(self.rng, self.cues, 47.417, 59, 0.195, 0.09, 1.27)
        self.metal(
            48.338,
            146.82,
            [
                (0.501, 0.36, 1.38),
                (1, 0.88, 1.28),
                (1.202, 0.32, 0.82),
                (1.501, 0.53, 1.04),
                (2.027, 0.37, 0.58),
                (2.78, 0.194, 0.44),
                (3.197, 0.23, 0.56),
                (4.172, 0.153, 0.29),
                (5.411, 0.09, 0.14),
                (6.76, 0.081, 0.1),
                (9.13, 0.074, 0.12),
            ],
            0.103,
            0.27,
            0.98,
            0.009,
        )
        self.knock(48.335, 131, 0.092, 0.26, 0.113)
        # Feet contact the rail at 52.00, then weight transfers and wings settle.
        for at, h, v, p, d in [
            (51.995, 367, 0.113, 0.13, 0.056),
            (52.039, 244, 0.097, 0.22, 0.062),
            (52.117, 588, 0.056, 0.15, 0.029),
            (52.21, 449, 0.044, 0.236, 0.039),
            (52.381, 319, 0.047, 0.16, 0.041),
        ]:
            self.knock(at, h, v, p, d)
        t = time(0.185)
        place(
            self.cues,
            52.241,
            sin(np.pi * t / t[-1]) ** 2 * air(self.rng, t, 580, 1640),
            0.016,
            0.126,
        )
