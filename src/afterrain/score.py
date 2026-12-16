"""A score for 15 tableaux. The rain pattern (3+3+2) returns as the tide."""

from functools import lru_cache

import numpy as np
from beijing.mix import meter, space
from beijing.orchestra import Orchestra
from beijing.synth import air, arc, band, drum, freq, place, tau, time, tone
from numpy import exp, sin
from scipy import ndimage
from scipy.io import wavfile

from .edit import BASE, LENGTH, R

rng = np.random.default_rng(89207)


def track():
    return np.zeros((R * LENGTH, 2), dtype=np.float32)


music = Orchestra()
music.score = track()
bow, horn, strings, pluck, arp = (
    music.bow,
    music.horn,
    music.chord,
    music.string,
    music.arp,
)
pluckbus = track()
beats = track()
objects = track()
water = track()
drop = wavfile.read("../assets/drop.wav")[1].astype(float) / 32768


def sample(at, rate, v, p=0, bus=water, reverse=False):
    a = np.interp(np.arange(0, len(drop) - 1, rate), np.arange(len(drop)), drop)
    if reverse:
        at -= len(a) / R
        a = a[::-1]
    place(bus, at, a, v, p)


@lru_cache(None)
def felt(midi, hard):
    f = freq(midi)
    dur = min(5.2, 2 + 810 / f)
    t = time(dur)
    y = np.zeros_like(t)
    # The two unisons of a softly struck piano beat against one another.
    for h in range(1, 14):
        strength = np.sin(0.467 * h) / (h**1.16) * 2.2
        strength *= exp(-((f * h / (2500 + hard * 2300)) ** 2))
        w = tau * f * h * np.sqrt(1 + 0.00018 * h * h)
        d = (0.75 + 0.9 * min(1.55, 270 / f)) / (1 + 0.09 * h**1.44)
        wave = sin(w * t + 0.062 * (1 - exp(-53 * t))) + 0.77 * sin((w + tau * 0.39 * h) * t)
        y += strength * wave * exp(-t / d) * (0.41 + 0.35 * exp(-t / 0.16))
    body = air(np.random.default_rng(midi), t, 105, 594)
    return (y + 0.079 * body * exp(-t / 0.037)) * arc(t / 0.004) * arc((dur - t) / 0.49)


def key(at, m, v=0.1, p=0.12, hard=0):
    place(pluckbus, at, felt(m, hard), v, p)


def keys(at, ns, level, roll=0.038, p=0.1):
    for i, m in enumerate(ns):
        key(at + i * roll, m, level * (1 - 0.11 * i), p + 0.11 * i)


def glass(at, m, v, p=0, life=1, mat=0):
    f = freq(m)
    t = time(life * 3.5)
    ratios = (
        [1, 2.003, 3.013, 4.022, 5.44],
        [1, 1.49, 2.08, 2.57, 3.91],
        [1, 2.64, 4.54, 6.27, 8.14],
    )[mat]
    y = 0
    for i, h in enumerate(ratios):
        y += sin(tau * f * h * t) * exp(-t * (1.23 + i**1.31) / life) * 0.52**i
    y += 0.024 * air(rng, t, 800, 3240) * exp(-t / 0.012)
    place(objects, at, y * arc(t / 0.0025) * arc((life * 3.5 - t) / 0.25), v, p)


def sub(at, m, v, d=0.55, attack=0.006):
    t = time(d)
    f = freq(m)
    w = tau * f * (t + 0.020 * (1 - exp(-t * 50)))
    env = arc(t / attack) * arc((d - t) / min(0.29, d * 0.74)) * exp(-0.98 * t)
    place(beats, at, env * (0.93 * sin(w) + 0.32 * sin(2 * w) + 0.17 * sin(3 * w)), v, 0)


def wood(at, m, v, p=-0.18, span=0.11):
    t = time(span * 3)
    w = tau * freq(m) * (t + 0.0017 * (1 - exp(-235 * t)))
    y = (sin(w) + 0.45 * sin(w * 1.52) + 0.42 * sin(w * 2.39)) * exp(-t * 4 / span)
    y += air(rng, t, 300, 1950) * exp(-t * 8 / span) * 0.35
    place(beats, at, arc(t / 0.0014) * y, v, p)


def beat(at, f, v, p=0, k=1):
    drum(rng, beats, at, f, v, p, k)


def run(at, notes, beat_s, v, pan, decay=0.48):
    for j, n in enumerate(notes):
        if n:
            pluck(
                at + j * beat_s + rng.uniform(-0.008, 0.008),
                n,
                v * (1 if j % 4 in (0, 3) else 0.61),
                pan + 0.07 * sin(j * 1.6),
                decay,
                0,
                True,
            )


@lru_cache(None)
def silk_pair(midi, life):
    """Two lightly struck strings on one bridge. Hold pitch and damp the treble early."""
    f = freq(midi)
    dur = 3.0 * life
    t = time(dur)
    y = np.zeros_like(t)
    for h in range(1, 12):
        w = tau * h * f * np.sqrt(1 + 0.000055 * h * h)
        strength = sin(0.71 * h) / (0.65 * h**1.23)
        strength *= exp(-((f * h / 3560) ** 2))
        decay = life * (0.66 + 0.09 * (390 / f)) / (1 + 0.14 * h**1.42)
        twin = 0.56 * sin(w * 0.99931 * t) + 0.44 * sin(w * 1.00072 * t)
        y += strength * twin * exp(-t / decay)
    # The bridge sound is short and shared across the entire range.
    body = (0.18 * sin(tau * 187 * t) + 0.11 * sin(tau * 304 * t)) * exp(-t / 0.041)
    return (y + body) * arc(t / 0.009) * arc((dur - t) / 0.25)


def answer(notes, level, side=0.15, life=1):
    """The piano quietly doubles the strong beats below the struck strings."""
    for i, (at, m, weight) in enumerate(notes):
        v = level * weight
        p = side + 0.048 * sin(i * 1.36)
        place(pluckbus, at, silk_pair(m, life), v, p)
        if weight >= 0.9:
            key(at + 0.018, m - 12, 0.35 * v, -0.62 * p)


def swell(at, d, lo, hi, v, pan, bus=beats):
    t = time(d)
    y = air(rng, t, lo, hi) * arc(t / (d * 0.72)) ** 2 * arc((d - t) / (d * 0.3))
    place(bus, at, y, v, pan)


def score():
    # A short rising call, and an answering phrase. E G A, D B.
    sample(0.29, 1.0, 0.22, -0.43)
    key(0.5, 52, 0.112, -0.21)
    key(0.87, 55, 0.111, -0.04)
    key(1.25, 57, 0.152, 0.18)
    keys(1.96, [38, 50, 57, 62], 0.113, 0.027, -0.24)
    strings(0.49, 2.76, [43, 50, 55, 59], 0.059, 0.99, 0.81)
    # The answer grows out of the piano, still quiet enough for the oars.
    answer([(2.32, 74, 0.68), (2.83, 71, 0.77)], 0.094, 0.16, 1.17)
    strings(2.96, 2.07, [36, 48, 55, 59, 64], 0.063, 0.55, 0.6)
    keys(3.05, [36, 48, 55, 62], 0.084, 0.051, -0.12)
    answer([(3.45, 64, 0.67), (3.82, 67, 0.81), (4.2, 69, 0.91), (4.7, 71, 0.66)], 0.089)
    sample(5.39, 0.52, 0.10, 0.41, reverse=True)
    # Percussive silk, wood and single droplets on a syncopated grid.
    for k, (root, ns) in enumerate(
        [
            (43, [50, 55, 59, 64]),
            (36, [48, 55, 59, 64]),
            (43, [50, 55, 59, 62]),
            (38, [50, 57, 62, 66]),
            (36, [48, 55, 59, 64]),
        ]
    ):
        a = 5.5 + 2 * k
        sub(a, root - 12 if root >= 40 else root, 0.165, 0.86)
        sub(a + 0.74, root, 0.097, 0.36)
        sub(a + 1.5, root + 7, 0.083, 0.345)
        run(a, [ns[i] if i >= 0 else 0 for i in (0, -1, 1, 2, -1, 1, 3, 2)], 0.25, 0.099, -0.32)
        key(a, root, 0.08)
        for j in (0, 3, 6):
            wood(a + j * 0.25, 58 + 2 * j, 0.063, 0.2, 0.126)
            sample(a + j * 0.25 + 0.021, [0.85, 0.7, 0.6, 1.16][j % 4], 0.052, 0.36, beats)
        wood(a + 0.49, 44, 0.065, -0.44)
        wood(a + 1.375, 70, 0.053, 0.45)
        wood(a + 1.407, 76, 0.031, 0.26)
        if k % 2:
            beat(a, 113, 0.082, -0.1, 0.45)
        if k > 1:
            strings(a - 0.03, 1.88, [root, ns[1], ns[2]], 0.054, 0.3, 0.49)
    # Let the umbrella introduce the accents. Leave a half-bar for the rain.
    answer(
        [
            (6.74, 62, 0.46),
            (7.0, 64, 0.61),
            (7.76, 67, 0.79),
            (8.24, 69, 0.68),
            (8.50, 71, 0.98),
            (9.25, 67, 0.57),
            (9.51, 62, 0.91),
            (9.89, 64, 0.62),
            (10.26, 67, 1.00),
            (11.01, 71, 0.84),
            (11.74, 69, 0.51),
            (12.24, 74, 0.88),
            (12.63, 69, 0.59),
            (13.02, 66, 0.78),
            (13.52, 64, 0.78),
            (13.89, 67, 0.62),
            (14.26, 69, 0.93),
            (14.99, 71, 0.68),
        ],
        0.131,
        0.19,
        0.93,
    )
    arp(15.20, 0.092, [52, 55, 59, 62, 64, 67, 71, 74, 79], 0.059, 0.12, 1.12)
    strings(15.42, 1.04, [38, 50, 57, 62, 69], 0.085, 0.3, 0.39)
    swell(15.74, 0.91, 149, 1281, 0.019, -0.17)
    # A wide, legato response at the tea terraces.
    beat(16.5, 74, 0.123, 0.1, 1.04)
    sub(16.48, 31, 0.164, 1.65, 0.05)
    for a, ns in [(16.48, [43, 50, 59, 62, 69]), (18.78, [36, 48, 55, 59, 64])]:
        strings(a, 2.4, ns, 0.093, 0.52, 0.88)
        keys(a, ns[:3], 0.1, 0.048, -0.35)
    answer(
        [
            (16.53, 67, 0.91),
            (17.12, 71, 0.69),
            (17.45, 74, 0.98),
            (18.12, 71, 0.55),
            (18.81, 67, 0.75),
            (19.51, 72, 0.68),
            (20.21, 71, 0.56),
            (20.88, 67, 0.36),
        ],
        0.116,
        -0.16,
        1.24,
    )
    key(18.46, 74, 0.088, 0.35)
    key(18.82, 76, 0.094, 0.46)
    key(19.54, 79, 0.068, 0.55)
    key(20.19, 74, 0.083, 0.04)
    # A kettle and the rim of a cup replace the instruments.
    key(21.61, 52, 0.066, -0.1)
    key(22.44, 55, 0.056, 0.03)
    key(23.28, 57, 0.068, 0.2)
    glass(24.11, 83, 0.068, -0.07, 0.63, 2)
    glass(24.748, 76, 0.067, 0.08, 0.72, 2)
    # The teacup rings out into G6. Keep the fish and bubbles in the foreground.
    strings(24.56, 3.69, [43, 50, 59, 62, 67], 0.06, 0.84, 0.91)
    strings(28.31, 2.27, [36, 48, 55, 64], 0.071, 0.43, 0.8)
    strings(30.4, 2.51, [38, 50, 57, 64, 69], 0.068, 0.54, 0.54)
    for i, ns in enumerate(
        (
            [50, 55, 59, 62, 67, 69],
            [43, 55, 59, 62, 64, 67],
            [48, 55, 59, 62, 67, 71],
            [50, 57, 62, 64, 69, 74],
        )
    ):
        for j, m in enumerate(ns):
            key(24.75 + i * 2 + j * 0.3333, m, 0.077 - 0.006 * j, -0.47 + 0.084 * j)
    # The piano has a full bar before the right-hand reply. The flower opens on E.
    answer(
        [
            (26.07, 62, 0.41),
            (26.42, 64, 0.52),
            (26.76, 67, 0.76),
            (27.43, 71, 0.85),
            (28.09, 74, 0.62),
            (28.55, 76, 0.82),
            (29.42, 72, 0.54),
            (29.77, 67, 0.59),
            (30.42, 69, 0.77),
            (31.09, 74, 0.81),
            (31.76, 69, 0.45),
        ],
        0.111,
        0.23,
        1.13,
    )
    arp(32.11, 0.068, [50, 54, 57, 62, 66, 69, 74, 78, 81], 0.053, -0.49, 1)
    for a, ns in [
        (32.87, [43, 55, 62, 67, 71]),
        (34.92, [38, 50, 57, 66, 69]),
        (36.48, [36, 48, 55, 64, 67]),
    ]:
        beat(a + 0.08, 83, 0.104, -0.23, 0.66)
        strings(a, 1.81, ns, 0.079, 0.46, 0.52)
        arp(a + 0.08, 0.167, ns[1:] + [ns[2], ns[1]], 0.081, 0.11, 0.86)
    answer(
        [
            (33.02, 67, 0.77),
            (33.67, 71, 0.92),
            (34.03, 74, 0.78),
            (34.66, 71, 0.48),
            (35.03, 69, 0.88),
            (35.71, 74, 0.74),
            (36.52, 76, 0.82),
            (37.18, 72, 0.46),
        ],
        0.116,
        -0.23,
        1.13,
    )
    # Incense and a very long temple bell. Leave air before the downbeat.
    glass(37.97, 47, 0.141, -0.19, 2.17, 1)
    glass(38.04, 59, 0.071, 0.23, 1.68, 1)
    strings(38.13, 3.32, [40, 47, 54, 59], 0.038, 1.38, 1.02)
    pluck(39.73, 71, 0.061, 0.21, 1.27)
    pluck(40.72, 76, 0.049, -0.29, 1.22)
    horn(41.39, 47, 1.66, 0.068, -0.08)
    for j in range(10):
        beat(
            42.01 + 1.65 * (1 - (1 - j / 10) ** 1.51),
            85 - 2 * j,
            0.03 + j * 0.006,
            (-1) ** j * 0.32,
            0.38,
        )
    swell(42.61, 1.16, 130, 1550, 0.043, 0.04)
    # The small umbrella rhythm returns, now written for full drums and bass.
    for k, ns in enumerate(
        (
            [40, 47, 55, 59, 62],
            [36, 43, 52, 55, 59],
            [38, 45, 54, 57, 64],
            [43, 50, 55, 59, 62],
            [36, 48, 55, 59, 67],
        )
    ):
        a = 44 + k * 2
        strings(a - 0.06, 2.06, ns, 0.111, 0.219, 0.58)
        horn(a - 0.04, ns[1], 1.66, 0.062, -0.2)
        sub(a, ns[0] - 12 if k in (0, 3) else ns[0], 0.293, 1.44)
        for j in [0, 3, 6]:
            beat(a + 0.25 * j, 71 + j * 4, 0.226 if j == 0 else 0.131, (-1) ** j * 0.163, 0.84)
            bow(a + 0.25 * j, ns[1], 0.289, 0.137, -0.27, 0.083, 0.134)
        if k < 4:
            beat(a + 1.808, 133, 0.109, 0.47, 0.41)
            beat(a + 1.935, 152, 0.076, -0.36, 0.37)
            swell(a - 0.07, 0.71, 1700, 5140, 0.018, -0.4 if k % 2 else 0.4)
        run(a, [ns[j] + 12 for j in [1, 3, 2, 4, 2, 3, 4, 2]], 0.25, 0.085, 0.34, 0.85)
        keys(a, ns[:4], 0.078, 0.02, -0.13)
    # Carry the same three accents across the tide. Let the chord section
    # lift the hook from below, leaving the high end for the fireworks.
    for k, line in enumerate(
        [(64, 67, 69), (67, 71, 74), (66, 69, 74), (67, 71, 74), (67, 72, 76)]
    ):
        a = 44 + k * 2
        intensity = [0.97, 0.81, 0.88, 1.08, 0.92][k]
        answer(
            [(a + 0.01, line[0], 0.96), (a + 0.752, line[1], 0.83), (a + 1.49, line[2], 0.75)],
            0.156 * intensity,
            -0.14,
            1.06,
        )
        for j, n in enumerate(line):
            bow(a + 0.75 * j, n - 12, 0.49 if j < 2 else 0.33, 0.086 * intensity, 0.06, 0.15, 0.245)
    beat(54.006, 69, 0.194, 0, 0.92)
    sub(54, 31, 0.237, 0.86)
    keys(54, [43, 50, 59, 62, 67], 0.133, 0.022, -0.29)
    # The snow erases the pulse. Reprise the call at almost half speed.
    for a, n, v in [
        (55.98, 64, 0.098),
        (56.69, 67, 0.092),
        (57.38, 69, 0.105),
        (58.47, 74, 0.084),
        (59.47, 71, 0.072),
    ]:
        key(a, n, v, -0.22)
        glass(a + 0.017, n + 12, v * 0.26, 0.26, 1.38)
    strings(59.95, 2.95, [36, 48, 55, 59, 64], 0.057, 0.92, 1.0)
    strings(62.5, 2.42, [38, 50, 57, 62, 69], 0.059, 0.87, 0.87)
    keys(60.6, [48, 55, 62, 64], 0.085, 0.126, -0.36)
    keys(62.86, [50, 57, 62, 66], 0.084, 0.14, -0.29)
    # Leave the three lights by themselves before the soft final response.
    answer([(62.44, 62, 0.5), (63.45, 66, 0.68), (64.16, 69, 0.75)], 0.084, 0.17, 1.1)
    strings(64.99, 3.64, [31, 43, 50, 59, 62, 69], 0.076, 1.05, 1.63)
    keys(65.08, [43, 50, 59, 62], 0.121, 0.05, -0.32)
    answer(
        [
            (65.44, 67, 0.65),
            (66.02, 71, 0.77),
            (66.5, 74, 0.63),
            (67.24, 71, 0.61),
            (68.15, 67, 0.68),
        ],
        0.095,
        0.18,
        1.32,
    )
    key(68.77, 55, 0.086, -0.2)
    glass(68.85, 79, 0.034, 0.36, 0.99)
    sample(70.32, 0.85, 0.13, 0.13)


def splash(at, v, pan, length=0.57):
    t = time(length)
    env = arc(t / (0.16 * length)) * arc((length - t) / (0.83 * length))
    y = air(rng, t, 105, 590) + 0.42 * air(rng, t, 670, 1930)
    place(water, at, env * y, v, pan + 0.13 * t / length)
    for j in range(23):
        g = rng.random() ** 1.5
        span = 0.046 + 0.07 * rng.random()
        x = time(span)
        f = rng.uniform(510, 2600) * (1 - 0.51 * g)
        ph = tau * f * (x + 0.94 * x * x / span)
        place(
            water,
            at + g * length,
            (sin(ph) + 0.23 * sin(2.06 * ph)) * arc(x / 0.003) * exp(-x * 8 / span),
            v * rng.uniform(0.25, 1.07) * (1 - g * 0.61),
            pan + rng.uniform(-0.22, 0.22),
        )


def chirp(at, p, vel):
    for j, (a, b, c, len_) in enumerate(
        [
            (0, 1700, 2660, 0.136),
            (0.154, 2510, 1870, 0.183),
            (0.421, 1940, 2450, 0.152),
            (0.579, 2220, 2160, 0.089),
        ]
    ):
        t = time(len_)
        u = t / len_
        ph = tone(
            (b + (c - b) * arc(u) + sin(u * tau) * 211 + 44 * sin(t * 176)) * (0.89 + 0.13 * vel)
        )
        place(
            objects,
            at + a,
            (sin(ph) + 0.12 * sin(2 * ph)) * sin(np.pi * u) ** 1.71,
            0.018 * vel * (1 - 0.09 * j),
            p,
        )


def foley():
    for at, v, p in [
        (0.17, 0.057, -0.48),
        (1.92, 0.031, -0.32),
        (3.74, 0.039, -0.24),
        (13.51, 0.048, 0.11),
        (15.44, 0.051, -0.07),
        (33.56, 0.037, 0.38),
        (35.43, 0.041, 0.12),
        (37.41, 0.029, -0.15),
        (61.72, 0.024, 0.19),
        (65.44, 0.043, -0.52),
        (67.54, 0.045, -0.38),
        (69.51, 0.037, -0.3),
    ]:
        splash(at, v, p, 0.68)
        wood(at + 0.045, 47, v * 1.51, p, 0.23)
        sample(at + 0.57, 0.69, v * 0.81, p + 0.09)
    for a, p, v in [
        (2.16, 0.76, 0.95),
        (10.83, -0.61, 0.7),
        (16.97, 0.51, 0.99),
        (19.64, -0.56, 0.78),
        (29.78, 0.38, 0.8),
        (34.56, -0.55, 0.65),
    ]:
        chirp(a, p, v)
    # The umbrella releases with a little wooden click.
    swell(5.46, 0.84, 211, 1494, 0.037, 0.13, objects)
    wood(6.185, 46, 0.141, 0.15, 0.21)
    wood(6.226, 54, 0.103, -0.22)
    for j in range(101):
        a = rng.uniform(5.61, 12.77)
        p = rng.uniform(-0.76, 0.76)
        v = rng.uniform(0.012, 0.047) * (1 if a < 8.1 else 0.61)
        wood(a, rng.uniform(57, 83), v, p, 0.041)
        sample(a, rng.uniform(0.77, 1.45), v * 0.5, p)
    for j in range(8):
        a = 7.906 + 0.5 * j
        wood(a, 39 + j % 2, 0.088, (-1) ** j * 0.18, 0.17)
        splash(a + 0.017, 0.022, (-1) ** j * 0.18, 0.144)
    for a, n in [(12.3, 81), (12.53, 88), (14.09, 77), (20.97, 74)]:
        glass(a, n, 0.039, 0.54, 0.48, 2)
    # Poured water rises in pitch as the cup fills.
    glass(21.56, 79, 0.102, 0.32, 0.78, 2)
    glass(21.594, 71, 0.055, 0.13, 0.47, 2)
    for j in range(183):
        u = rng.random()
        a = 21.93 + 1.81 * u
        k = 0.55 + u * 0.65
        x = time(0.093)
        y = sin((x + x * x * 7) * tau * rng.uniform(586, 2057) * k) * exp(-x * 75) * arc(x / 0.002)
        place(water, a, y, 0.038 * (0.24 + 0.76 * sin(np.pi * u) ** 0.47), rng.uniform(-0.28, 0.2))
    splash(21.94, 0.032, -0.1, 1.62)
    sample(23.94, 0.92, 0.083, 0.07)
    sample(24.74, 0.56, 0.121, 0.04)
    for j in range(16):
        sample(
            24.92 + rng.uniform(0, 3.29),
            rng.uniform(0.68, 1.72),
            rng.uniform(0.029, 0.076),
            rng.uniform(-0.61, 0.54),
        )
    splash(27.84, 0.043, 0.11, 0.41)
    sample(29.9, 0.91, 0.076, -0.27)
    for a in [32.87, 34.08, 36.12, 45.12, 46.22, 48.42]:
        for j in range(2):
            swell(a + j * 0.39, 0.29, 183, 1230, 0.021, 0.46 - 0.52 * j, objects)
    for j, (at, m) in enumerate([(38.61, 83), (39.04, 88), (39.36, 86), (41.15, 83), (42.33, 76)]):
        glass(at, m, 0.054, 0.56, 1.01, 2)
    # Three independent moving surf fronts. No continuous noise bed.
    for a, d, v, p in [
        (43.965, 2.605, 0.065, -0.54),
        (45.36, 2.82, 0.107, 0.45),
        (46.84, 3.28, 0.148, -0.1),
    ]:
        for side in (-1, 1):
            t = time(d)
            q = t / d
            env = arc(q / 0.49) * arc((1 - q) / 0.51)
            y = (
                air(rng, t, 34, 216)
                + air(rng, t, 320, 1289) * 0.35
                + air(rng, t, 1031, 4930) * 0.12
            )
            place(
                water,
                a + 0.086 * side,
                y * env * (0.89 + 0.125 * sin(t * 17)),
                v * 0.49,
                p + 0.31 * side + 0.24 * sin(4 * q),
            )
        splash(a + 0.61, v * 0.51, p, 0.97)
    # Delayed bursts across the river, from the two sides of the stereo image.
    for j, (at, p) in enumerate(
        [(51.49, -0.42), (52.18, 0.55), (52.86, 0.17), (53.05, 0.69), (53.775, -0.34)]
    ):
        x = time(0.89)
        w = air(rng, x, 43, 318) + 0.29 * air(rng, x, 412, 1540)
        place(objects, at, w * arc(x / 0.013) * exp(-x * 6.7), 0.117 if j in [1, 4] else 0.073, p)
        for i in range(20):
            u = rng.uniform(0.08, 0.94)
            t = time(0.052)
            y = air(rng, t, 670, 2600) * arc(t / 0.002) * exp(-t * 116)
            place(
                objects,
                at + u,
                y,
                rng.uniform(0.018, 0.042) * (1 - u),
                p + rng.uniform(-0.22, 0.22),
            )
    for j in range(7):
        a = 55.73 + 0.5222 * j
        t = time(0.253)
        y = air(rng, t, 100, 715) + 0.21 * air(rng, t, 600, 2711)
        place(objects, a, y * arc(t / 0.024) * exp(-t * 19), 0.048 - 0.003 * j, (-1) ** j * 0.16)
    for at, m, p in [(60.69, 72, -0.5), (61.71, 76, 0.06), (63.07, 79, 0.52)]:
        glass(at, m, 0.059, p, 1.21)
        sample(at + 0.008, 1.12, 0.04, p)


def mix():
    score()
    foley()
    master(BASE / "audio")


def master(out):
    """Print the current stems into a separate mix directory for each edit."""
    out.mkdir(parents=True, exist_ok=True)
    hall = space(rng, band(music.score, 44, 11600), 1.84, 0.39, 0.033)
    hall += space(rng, band(pluckbus, 49, 11700), 2.02, 0.38, 0.029)
    hall += space(rng, band(beats, 30, 12800), 0.89, 0.215, 0.018)
    fx = space(rng, band(objects, 46, 10200), 1.71, 0.28, 0.021) + space(
        rng, band(water, 42, 10700), 0.87, 0.168, 0.011
    )
    t = time(LENGTH)
    for a, b in [
        (5.69, 6.45),
        (21.47, 24.52),
        (37.8, 39.13),
        (46.16, 49.43),
        (55, 56.55),
        (69.02, 71.23),
    ]:
        hall *= 1 - 0.17 * (arc((t - a + 0.27) / 0.5) * arc((b - t + 0.32) / 0.57))[:, None]
    for s, k in [(fx, "foley"), (hall, "score")]:
        wavfile.write(out / (k + ".wav"), R, s.astype(np.float32))
    # Hold back the music before the tide. Preserve the level contrast at the snowfall.
    where = np.array(
        [
            0,
            1,
            5.5,
            8,
            11,
            15,
            16.5,
            20.9,
            21.45,
            24.8,
            27.9,
            33.1,
            37.7,
            38.5,
            43.5,
            44,
            46,
            48,
            49.6,
            50,
            51.3,
            54.5,
            54.98,
            56,
            60,
            65,
            69.9,
            72,
        ]
    )
    levels = [
        3,
        2.1,
        2.4,
        4.8,
        3.1,
        3.8,
        4.2,
        3.8,
        0.1,
        0.3,
        1.2,
        2,
        2.3,
        0.1,
        0,
        1.8,
        2.6,
        1,
        1.4,
        3.3,
        2.2,
        1.5,
        0.2,
        2,
        1.2,
        3.8,
        2.7,
        0.5,
    ]
    y = hall + fx * 10 ** (np.interp(t, where, levels)[:, None] / 20)
    y *= (1 - 0.78 * arc((t - 43.615) / 0.202) * arc((44 - t) / 0.035))[:, None]
    y = band(y, 32, 15400)

    def db(x):
        return 10 ** (x / 20)

    env = np.sqrt(np.mean(y.reshape(-1, 48, 2) ** 2, axis=(1, 2)))
    avg = np.sqrt(ndimage.gaussian_filter1d(env * env, 153))
    reduce = -0.32 * np.maximum(0, 20 * np.log10(avg + 1e-9) + 19.8)
    y *= np.repeat(db(reduce), 48)[:, None]
    y *= (arc(t / 0.16) * arc((LENGTH - t - 0.074) / 1.58))[:, None]
    for _ in range(2):
        loud, peak = meter(y, out / "mix.wav")
        print("LUFS / peak", loud, peak, flush=True)
        y *= db(-16.05 - loud)
        pk = np.max(abs(y).reshape(-1, 48 * 2), axis=1)
        comp = np.minimum(1, 0.799 / (ndimage.maximum_filter1d(pk, 47) + 1e-9))
        y *= np.repeat(ndimage.gaussian_filter1d(comp, 5), 48)[:, None]
    loud, peak = meter(y, out / "mix.wav")
    print("final", loud, peak)
    print("RMS dB per second", np.round(10 * np.log10((y.reshape(LENGTH, -1) ** 2).mean(1)), 1))
    assert peak < -0.72


if __name__ == "__main__":
    mix()
