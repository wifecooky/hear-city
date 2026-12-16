"""Original score for 听见北京. Cue times are seconds from the first frame."""

import numpy as np
from numpy import exp, sin

from .synth import air, arc, drum, freq, place, tau, time, tone, track


def harmonics(phase, profile, high=1):
    # Sum the partials via a Chebyshev recurrence.
    y = sin(phase)
    co = 2 * np.cos(phase)
    last = 0
    ret = y * profile[0]
    for k, g in enumerate(profile[1:], 2):
        last, y = y, co * y - last
        ret += y * g * (1 if k < 3 else high)
    return ret


class Orchestra:
    def __init__(self):
        self.rng = np.random.default_rng(22324)
        self.score = track()

    def bow(self, at, m, d, level, p, attack=0.41, tail=0.52, path=0, solo=False):
        f = freq(m)
        profile = [
            1,
            0.56,
            0.34,
            0.19,
            0.13,
            0.085,
            0.068,
            0.057,
            0.034,
            0.025,
            0.018,
            0.011,
            0.006,
        ]
        # Broad violin/cello bridge formants. Each desk has its own tuning,
        # attack, breath, vibrato onset and bow change.
        prof = np.array(profile) * [
            0.84
            + 0.58 * exp(-(((h * f - 410) / 215) ** 2))
            + 0.4 * exp(-(((h * f - 1890) / 740) ** 2))
            for h in range(1, 14)
        ]
        prof *= np.exp(-((np.arange(1, 14) * f / 4200) ** 2))
        t = time(d + tail)
        players = [(-4.5, -0.33, 0.54), (4.1, 0.36, 0.53), (-0.38, 0.03, 0.48)]
        if solo:
            players = [(0, -0.03, 0.94), (1.68, 0.17, 0.27)]
        for j, (detune, pan, weight) in enumerate(players):
            a, b = self.rng.uniform(0, tau, 2)
            dip = path * exp(-t / 0.068)
            vib = (
                (7 if solo else 4.6)
                * sin(tau * self.rng.uniform(4.55, 5.52) * t + a + 0.35 * sin(t * 6 + b))
                * arc(t / 0.38)
            )
            cents = detune + vib + 1.8 * sin(t * 5.8 + b) + dip - 4.3 * exp(-t / 0.055)
            phase = tone(f * np.exp2(cents / 1200)) + b
            en = arc(t / min(attack * (0.91 + 0.082 * j), d * 0.83)) * arc((d + tail - t) / tail)
            motion = (
                0.89 + 0.065 * sin(t * 5.7 + b) + 0.089 * sin(t * 2.51 + a) + 0.035 * sin(t * 11.3)
            )
            y = harmonics(phase, prof, (0.47 + 0.39 * en) * motion)
            place(
                self.score,
                at + j * 0.014 + self.rng.uniform(0, 0.012),
                y * motion * en,
                level * weight,
                p + pan,
            )

    def chord(self, at, d, notes, level, att=0.55, tail=0.68):
        for j, n in enumerate(notes):
            self.bow(
                at + 0.031 * j,
                n,
                d - 0.033 * j,
                level * [1, 0.77, 0.61, 0.51, 0.42, 0.32][j],
                [0, 0.22, -0.26, 0.32, -0.29, 0.03][j],
                att,
                tail,
            )

    def horn(self, at, m, d, v, p):
        t = time(d + 0.67)
        f = freq(m)
        env = arc(t / min(0.48, d * 0.65)) * arc((d + 0.67 - t) / 0.71)
        for j in [-1, 1]:
            ph = tone(f * (1 + j * 0.0018 + 0.0013 * sin(t * 13 + j) - 0.018 * exp(-t / 0.085)))
            y = harmonics(ph, [0.91, 0.93, 0.41, 0.27, 0.133, 0.051, 0.022], env**2)
            place(self.score, at + 0.017 * j, env * y, v * 0.61, p + 0.24 * j)

    def bamboo(self, at, m, d, v, p=0.2, bend=-39, release=0.18):
        t = time(d + release)
        env = arc(t / min(0.109, d * 0.41)) * arc((d + release - t) / release)
        f = freq(m)
        vib = arc(t / 0.4) * (5.5 * sin(30 * t + 0.56 * sin(4 * t)) + 0.93 * sin(14 * t))
        hz = f * np.exp2(
            (bend * exp(-t / 0.045) + vib - 13 * (1 - arc((d + release - t) / release))) / 1200
        )
        ph = tone(hz)
        dynamic = 0.96 + 0.038 * sin(8.48 * t + 0.88) + 0.024 * sin(28 * t)
        y = harmonics(ph, [1, 0.216, 0.161, 0.052, 0.018, 0.008], dynamic * env)
        y += air(self.rng, t, 690, 2460) * (0.004 + 0.011 * exp(-t / 0.09))
        place(self.score, at, y * env * dynamic, v, p)

    def string(self, at, m, v, p=0.05, life=1, bend=0, mute=False):
        # Silk string with a dispersive bridge and short, resonating wood body.
        f = freq(m)
        d = life * (1.02 if mute else 3.25)
        t = time(d)
        br = self.rng.uniform(0.166, 0.245)
        ph = tone(
            f
            * np.exp2(
                (
                    bend * arc((t - 0.17) / 0.235)
                    + 4.8 * exp(-t / 0.053)
                    + 1.97 * sin(27.2 * t) * arc(t / 0.37)
                )
                / 1200
            )
        )
        y = np.zeros_like(t)
        for h in range(1, min(15, round(6200 / f))):
            damp = (0.81 if not mute else 0.184) * life / (0.72 + 0.23 * (h**1.38))
            amp = sin(np.pi * br * h) / (h**1.26) / sin(np.pi * br)
            amp *= 0.78 + 0.5 * exp(-(((h * f - 513) / 267) ** 2))
            y += amp * sin(ph * h * (1 + 0.000042 * h * h)) * exp(-t / damp)
        y += 0.046 * air(self.rng, t, 230, 1850) * exp(-t / 0.018)
        y += 0.19 * sin(251 * tau * t) * exp(-t / 0.046)
        place(self.score, at, y * arc(t / 0.0037) * arc((d - t) / 0.213), v, p)

    def arp(self, at, gap, notes, v, side=-0.37, life=1, mute=False):
        for i, n in enumerate(notes):
            self.string(
                at + i * gap + self.rng.uniform(-0.008, 0.007),
                n,
                v * (0.87 + 0.115 * np.cos(i * 1.71)),
                side + i * 0.024,
                life,
                0,
                mute,
            )

    def pipe(self, line, p=0.18):
        for at, m, d, v, bend in line:
            self.bamboo(at, m, d, v, p, bend)

    def compose(self):
        # D, F#, A, B. The first two tones start in the whistle. The plucked
        # answer waits until it has passed. Tempo breathes with each movement.
        self.string(2.28, 50, 0.115, -0.18, 1.58)
        self.string(3.09, 57, 0.085, -0.24, 1.2)
        self.chord(2.98, 3.14, [38, 57, 62], 0.061, 1.57, 0.86)
        self.string(4.33, 66, 0.078, 0.26, 1.16)
        self.arp(5.42, 0.184, [45, 52, 57, 64], 0.074, 0.22, 1)
        self.chord(5.9, 2.72, [38, 45, 54, 57, 64], 0.105, 0.66, 0.7)
        self.chord(8.43, 2.06, [35, 47, 54, 62], 0.079, 0.54, 0.64)
        self.pipe(
            [
                (6.18, 62, 0.82, 0.094, -62),
                (7.02, 66, 0.48, 0.089, -22),
                (7.56, 69, 1.06, 0.103, -21),
                (8.64, 71, 0.47, 0.091, -49),
                (9.12, 69, 0.89, 0.085, 18),
            ]
        )
        self.string(8.63, 59, 0.098, -0.32, 1.59)
        self.string(10.13, 64, 0.076, -0.34, 0.9)
        # Lighter street scherzo. Bells of the tram take the upper part.
        self.chord(10.58, 2.13, [43, 50, 59], 0.071, 0.4, 0.65)
        self.chord(12.67, 2.45, [45, 52, 57, 62], 0.065, 0.55, 0.72)
        self.arp(10.74, 0.264, [43, 50, 59, 62], 0.103, -0.4, 0.87, True)
        self.arp(11.82, 0.268, [55, 50, 55], 0.077, -0.25, 0.91, True)
        self.arp(12.88, 0.264, [45, 52, 57, 64, 69, 66], 0.09, 0.19, 0.99, True)
        self.string(14.5, 62, 0.092, 0.15, 0.97)
        self.string(14.99, 57, 0.068, 0.14, 1.23)
        self.bamboo(13.14, 66, 0.48, 0.057, -0.24, -33)
        self.bamboo(13.69, 64, 0.47, 0.065, -0.23, 24)
        self.bamboo(14.21, 62, 0.92, 0.073, -0.18, 14)
        # Mounted figurines. A cello answer beneath the passing bird.
        self.chord(15.51, 2.22, [35, 47, 54], 0.083, 0.51, 0.75)
        self.chord(17.72, 2.17, [31, 43, 50, 59], 0.074, 0.68, 0.71)
        self.bow(15.77, 54, 1.31, 0.074, -0.12, 0.36, 0.32, -35, True)
        self.bow(17.07, 52, 0.53, 0.061, -0.11, 0.19, 0.29, 21, True)
        self.bow(17.68, 50, 1.51, 0.068, -0.13, 0.31, 0.44, 19, True)
        self.arp(19.35, 0.123, [45, 50, 57, 62, 69], 0.072, -0.38, 1.2)
        # Taihe Hall. A broad statement for cello and low brass.
        self.chord(19.67, 2.82, [38, 45, 54, 57, 62], 0.111, 0.61, 0.81)
        self.chord(22.37, 2.69, [43, 50, 59, 66], 0.089, 0.65, 0.91)
        self.horn(19.84, 50, 1.5, 0.072, 0.09)
        self.horn(21.3, 54, 1.03, 0.063, 0.13)
        self.horn(22.31, 55, 2.03, 0.061, 0.11)
        for on, n, d, vol in [
            (19.94, 62, 1.28, 0.091),
            (21.2, 66, 0.58, 0.091),
            (21.81, 69, 0.6, 0.079),
            (22.42, 71, 1.24, 0.087),
            (23.64, 69, 0.64, 0.077),
            (24.27, 66, 0.84, 0.067),
        ]:
            self.bow(on, n, d, vol, -0.17, 0.23, 0.335, -17)
        self.string(22.48, 47, 0.125, -0.35, 1.29)
        self.arp(24.32, 0.238, [59, 62, 66], 0.057, 0.29, 1.41)
        self.chord(25.17, 2.25, [40, 47, 55, 62], 0.059, 0.72, 0.73)
        self.string(25.81, 52, 0.107, -0.12, 1.4)
        self.string(26.57, 59, 0.097, -0.02, 1.12, 2)
        self.string(27.11, 64, 0.082, 0.17, 1.36, 172)
        self.chord(27.41, 1.99, [33, 45, 52, 62], 0.088, 0.58, 0.8)
        self.horn(27.65, 52, 1.39, 0.045, -0.13)
        self.arp(28.55, 0.146, [45, 52, 57, 64, 69, 76], 0.08, -0.41, 1.23)
        # The entire axis comes into view at Jingshan. The top line breaks
        # through the octave here, and only here.
        self.chord(29.09, 2.23, [35, 47, 54, 62, 66], 0.108, 0.62, 0.78)
        self.chord(31.17, 2.14, [31, 43, 50, 59, 66], 0.121, 0.43, 0.71)
        self.chord(33.18, 1.27, [33, 45, 52, 57, 64], 0.102, 0.33, 0.61)
        self.chord(34.25, 1.65, [38, 45, 54, 62], 0.097, 0.31, 0.86)
        for on, m, d, g in [
            (29.23, 54, 1.03, 0.057),
            (30.21, 57, 1.02, 0.068),
            (31.19, 59, 1.83, 0.072),
            (33.15, 57, 0.93, 0.067),
            (34.21, 54, 1.37, 0.048),
        ]:
            self.horn(on, m, d, g, 0.21)
        for on, m, d, g in [
            (29.17, 66, 0.89, 0.076),
            (30.09, 69, 0.51, 0.087),
            (30.55, 71, 0.62, 0.081),
            (31.19, 74, 1.39, 0.092),
            (32.52, 76, 0.59, 0.066),
            (33.09, 73, 1.04, 0.076),
            (34.13, 74, 1.17, 0.077),
        ]:
            self.bow(on, m, d, g, -0.12, 0.287, 0.34, -24)
        self.arp(29.48, 0.26, [47, 54, 57, 62, 66, 69, 71], 0.081, -0.25, 1.08)
        self.arp(31.41, 0.268, [43, 50, 55, 59, 62, 66, 71], 0.075, -0.36, 0.93)
        self.arp(33.41, 0.265, [52, 57, 64], 0.074, 0.26, 0.98)
        self.string(34.37, 50, 0.114, -0.31, 1.62)
        # An unhurried answer from the lake with deliberate space for oars.
        self.chord(35.94, 2.16, [43, 50, 59], 0.059, 0.82, 0.78)
        self.chord(38.07, 2.98, [38, 45, 54, 64], 0.065, 0.69, 0.85)
        self.pipe(
            [
                (36.28, 71, 0.64, 0.062, -111),
                (36.91, 69, 1, 0.078, 36),
                (38.42, 66, 0.4, 0.074, -38),
                (38.86, 64, 0.37, 0.064, 35),
                (39.22, 62, 1.17, 0.079, 11),
            ],
            -0.18,
        )
        self.string(37.39, 59, 0.072, 0.23, 1.32)
        self.string(39.67, 57, 0.082, 0.27, 1, 6)
        self.string(40.44, 54, 0.066, 0.16, 1.3)
        # Bicycle in the lane. The picked strings are the turning spokes.
        self.chord(41.13, 2.34, [40, 47, 55], 0.064, 0.57, 0.63)
        self.chord(43.38, 2.34, [45, 52, 57, 62], 0.066, 0.49, 0.62)
        self.arp(41.18, 0.234, [47, 52, 55, 59, 62, 64], 0.098, -0.41, 0.98, True)
        self.string(42.62, 67, 0.075, -0.24, 1.16)
        self.arp(43.51, 0.234, [45, 52, 57, 62, 66], 0.094, -0.13, 1.1, True)
        self.string(44.72, 64, 0.072, 0.29, 0.9)
        self.string(45.19, 57, 0.071, 0.26, 0.89)
        self.bamboo(44.11, 69, 0.34, 0.054, 0.15, -48)
        self.bamboo(44.52, 66, 0.49, 0.062, 0.17, 36)
        self.bamboo(45.02, 64, 0.65, 0.056, 0.13, 19)
        # Drum and bell towers. Leave the upper voices to the metal.
        self.chord(45.88, 2.35, [35, 47, 54, 62], 0.083, 0.6, 0.92)
        self.chord(48.16, 2.14, [38, 45, 54], 0.069, 0.68, 0.82)
        self.horn(46, 50, 0.98, 0.052, 0.17)
        self.horn(47.06, 54, 0.94, 0.045, 0.19)
        self.bow(47.87, 57, 1.42, 0.057, -0.25, 0.52, 0.64, -39, True)
        # No sustaining accompaniment over the last approach. The note on
        # the rail is the start of a final arpeggio, heard in half time.
        self.string(52.67, 50, 0.092, -0.22, 1.71)
        self.string(53.43, 57, 0.076, 0.19, 1.28)
        self.string(54.06, 66, 0.067, 0.25, 1.41)
        self.chord(54.08, 1.83, [43, 50, 59, 66], 0.067, 0.84, 0.94)
        self.chord(55.93, 2.26, [38, 45, 54, 62, 69], 0.08, 0.67, 1.58)
        self.pipe(
            [
                (54.71, 69, 0.57, 0.066, -63),
                (55.28, 71, 0.53, 0.069, -14),
                (55.85, 69, 0.65, 0.078, 11),
                (56.52, 66, 0.48, 0.076, 21),
                (57.01, 62, 1.06, 0.067, 48),
            ],
            -0.07,
        )
        self.arp(56.28, 0.211, [45, 50, 57, 62], 0.065, 0.25, 1.1)
        self.string(57.71, 74, 0.056, -0.13, 1.21)
        for at, h, v, p, life in [
            (6.19, 62, 0.159, -0.03, 0.9),
            (8.58, 86, 0.094, -0.12, 0.72),
            (15.81, 59, 0.154, 0.11, 1.06),
            (18.73, 91, 0.078, 0.13, 0.57),
            (19.25, 88, 0.094, 0.14, 0.64),
            (19.57, 97, 0.074, -0.15, 0.54),
            (19.99, 57, 0.203, 0.06, 1.15),
            (21.19, 86, 0.091, 0.15, 0.79),
            (22.46, 62, 0.146, 0.07, 1.08),
            (24.32, 88, 0.072, -0.19, 0.77),
            (27.69, 67, 0.101, 0.16, 0.79),
            (28.57, 85, 0.104, 0.04, 0.62),
            (28.91, 92, 0.093, -0.19, 0.62),
            (29.17, 97, 0.077, 0.24, 0.64),
            (29.47, 60, 0.199, 0.03, 1.28),
            (30.52, 84, 0.091, 0.26, 0.83),
            (31.37, 56, 0.175, -0.07, 1.08),
            (32.59, 94, 0.086, 0.26, 0.68),
            (33.29, 67, 0.134, 0.02, 0.91),
            (34.32, 60, 0.116, 0.08, 0.89),
            (55.2, 61, 0.084, 0, 1.16),
        ]:
            drum(self.rng, self.score, at, h, v, p, life)
        return self.score
