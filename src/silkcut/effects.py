"""A picture-locked effects reel, entirely separate from the instrument parts."""

import numpy as np
from scipy.io import wavfile
from beijing.synth import air, arc, band, place, time
from beijing.mix import space
from afterrain.quiet_lake import blade, STEMS
from .players import blank, OUT, R, LENGTH, sound

rng = np.random.default_rng(501702)
uniform = rng.uniform


def brush(bus, at, sec, level, lo, hi, pan=0, spread=0, peak=0.43):
    t = time(sec)
    x = t / sec
    rise = arc(x / peak)
    fall = arc((1 - x) / (1 - peak))
    wrinkles = np.interp(x, np.linspace(0, 1, 13), uniform(0.42, 1.18, 13))
    y = air(rng, t, lo, hi) * rise * fall * wrinkles
    place(bus, at, y, level, pan + spread * (x - 0.5))


def hit(bus, at, amp, p, f, life=0.022):
    t = time(7 * life)
    body = air(rng, t, 0.72 * f, 1.38 * f)
    edge = air(rng, t, 2.1 * f, 4.3 * f)
    y = (body + 0.28 * edge * np.exp(-t / 0.008)) * np.exp(-t / life) * arc(t / 0.0018)
    place(bus, at, y, amp, p)


def rain(bus):
    # A rolling fold of cloth, then the wooden catch. Drops come in gusts.
    for at, d, a, lo, hi, p in [
        (5.41, 0.62, 0.015, 118, 582, -0.13),
        (5.47, 0.66, 0.009, 676, 3250, 0.22),
        (5.80, 0.44, 0.016, 176, 921, 0.06),
        (6.17, 0.39, 0.005, 626, 2633, -0.22),
    ]:
        brush(bus, at, d, a, lo, hi, p, 0.38, 0.68)
    for at, v, f in [
        (5.62, 0.024, 304),
        (6.116, 0.042, 196),
        (6.143, 0.027, 491),
        (6.20, 0.012, 335),
    ]:
        hit(bus, at, v, 0, f)
    for at, width, n, v, pan in [
        (5.98, 0.84, 31, 0.013, -0.24),
        (6.69, 0.98, 47, 0.012, 0.23),
        (7.50, 1.20, 71, 0.008, 0.03),
        (8.75, 1.39, 43, 0.007, -0.21),
        (10.10, 1.56, 66, 0.008, 0.17),
        (11.22, 0.84, 19, 0.005, -0.36),
    ]:
        for _ in range(n):
            f = uniform(578, 1650)
            hit(
                bus,
                at + width * rng.beta(1.6, 2),
                v * uniform(0.14, 1.24),
                pan + uniform(-0.56, 0.56),
                f,
                uniform(0.002, 0.011),
            )
    for j in range(8):
        at = 7.906 + 0.5 * j + uniform(-0.016, 0.016)
        pan = -0.26 + j * 0.063
        v = (0.91 - 0.28 * abs(j - 3.5) / 3.5) * (0.86 if j % 2 else 1)
        brush(bus, at - 0.083, 0.154, 0.012 * v, 354, 2770, pan, 0.07, 0.69)
        hit(bus, at, 0.043 * v, pan, uniform(127, 169), 0.032)
        hit(bus, at + uniform(0.044, 0.076), 0.018 * v, pan, 343)
        brush(bus, at + 0.042, 0.175, 0.006 * v, 841, 3805, pan, 0.11, 0.23)
    brush(bus, 11.64, 0.83, 0.009, 190, 1255, 0.1, -1.06, 0.55)
    brush(bus, 11.80, 0.59, 0.004, 1043, 4788, 0.1, -1.17, 0.56)
    for at, p, w, g in [(12.67, -0.22, 1.02, 0.021), (14.6, 0.17, 0.85, 0.016)]:
        blade(bus, at, p, w, g)


def tea(bus):
    for at, p in [(16.54, 0.25), (17.06, -0.32), (18.27, -0.21), (19.51, 0.26), (20.48, 0.06)]:
        for _ in range(7):
            brush(
                bus,
                at + uniform(-0.19, 0.17),
                uniform(0.055, 0.31),
                uniform(0.0015, 0.005),
                545,
                uniform(2204, 5356),
                p + uniform(-0.23, 0.2),
                0.13,
            )
        hit(bus, at, 0.011, p, 456, 0.008)
    hit(bus, 21.48, 0.031, -0.13, 322, 0.017)
    sound(bus, "fx202", 21.50, 0.0037, 0.32, -0.12, 0.74, tail=0.24)
    # Closely spaced splashes allow the stream to build and break up without a glissando.
    for t, p, w, v in [
        (22.13, -0.13, 0.48, 0.014),
        (22.55, -0.06, 0.72, 0.019),
        (22.99, 0.01, 0.81, 0.021),
        (23.50, 0.09, 0.79, 0.018),
        (23.87, 0.1, 0.5, 0.010),
    ]:
        blade(bus, t, p, w, v * 0.44)
    pipe = blank()
    for _ in range(582):
        pos = uniform(0, 1)
        env = arc(pos / 0.16) * arc((1 - pos) / 0.27)
        f = uniform(345, 1170) * (1 + 0.28 * pos)
        hit(
            pipe,
            21.93 + 2.06 * pos,
            env * uniform(0.003, 0.018),
            -0.12 + 0.25 * pos + uniform(-0.1, 0.1),
            f,
            uniform(0.002, 0.0063),
        )
    for start, seconds in [(21.91, 1.33), (22.39, 1.44), (22.9, 1.12)]:
        brush(bus, start, seconds, 0.003, 570, 3910, 0.04, 0.15, 0.38)
    # Reflections inside the small cup emphasize the middle register.
    segment = slice(21 * R, 25 * R)
    stream = pipe[segment]
    bus[segment] += stream + 0.69 * band(stream, 940, 1560, 3)
    hit(bus, 24.28, 0.026, 0.07, 302)
    hit(bus, 24.31, 0.010, 0.12, 655, 0.009)
    for t, p, w, v in [
        (24.91, 0.03, 0.57, 0.008),
        (25.48, -0.25, 0.71, 0.021),
        (27.88, 0.34, 0.98, 0.025),
        (29.39, 0.13, 0.45, 0.009),
        (31.21, -0.16, 0.4, 0.011),
        (32.92, -0.3, 0.66, 0.013),
        (34.76, 0.24, 0.8, 0.009),
    ]:
        blade(bus, t, p, w, v)


def wings(bus, at, pan, amp):
    for i, d in enumerate([0.41, 0.31]):
        s = at + i * 0.31
        brush(bus, s, d, amp, 127, 653, pan, 0.29, 0.31)
        brush(bus, s + 0.045, 0.24, amp * 0.29, 740, 3125, pan, 0.31, 0.32)
        amp *= 0.61


def river(bus):
    for at, p, g in [(33.05, -0.53, 0.013), (34.19, -0.12, 0.009), (36.28, 0.35, 0.007)]:
        wings(bus, at, p, g)
    # Slow the recorded bell for the temple. Let the smaller bells answer across the water.
    sound(bus, "fx202", 37.89, 0.012, 4.56, 0.19, 0.27, tail=1.13)
    sound(bus, "fx101", 39.79, 0.0039, 1.38, -0.31, 0.68, tail=0.66)
    sound(bus, "fx104", 41.51, 0.0035, 1.33, 0.14, 0.83, tail=0.47)
    for t, p, w, g in [
        (45.45, -0.29, 3.35, 0.019),
        (46.96, 0.28, 4.1, 0.028),
        (47.82, -0.06, 3.78, 0.032),
    ]:
        for shift in [-0.45, 0.45]:
            start = t - w * 0.55 + uniform(-0.12, 0.12)
            brush(bus, start, w, g * 0.78, 41, 183, p + shift, 0.17, 0.55)
            brush(bus, start + w * 0.1, w * 0.83, g * 0.34, 185, 790, p + shift, 0.14, 0.56)
            brush(bus, start + w * 0.25, w * 0.69, g * 0.122, 851, 4042, p + shift, 0.24, 0.48)
        for _ in range(4):
            blade(bus, t + uniform(-0.3, 0.97), p + uniform(-0.3, 0.32), uniform(0.63, 1.2), 0.011)
    wings(bus, 47.61, -0.15, 0.018)
    wings(bus, 49.64, 0.31, 0.016)


def render():
    rate, old = wavfile.read(STEMS / "foley.wav")
    assert rate == R and old.shape == (R * LENGTH, 2)
    points = [
        (0, 1),
        (1.99, 1),
        (2.17, 0.29),
        (2.88, 0.29),
        (3.12, 1),
        (5.22, 1),
        (5.46, 0),
        (51.12, 0),
        (51.47, 0.47),
        (54.78, 0.47),
        (55.16, 0),
        (64.88, 0),
        (65.07, 1),
        (72, 1),
    ]
    bus = blank()
    rain(bus)
    tea(bus)
    river(bus)
    for j in range(7):
        at = 55.73 + 0.5222 * j
        p = (-1) ** j * 0.16
        weight = 1 - 0.074 * j
        hit(bus, at, 0.032 * weight, p, 204, 0.049)
        brush(bus, at - 0.032, 0.238, 0.017 * weight, 342, 1795, p, 0.1, 0.34)
        for _ in range(17):
            hit(bus, at + uniform(0.007, 0.108), 0.005 * weight, p, uniform(886, 1874), 0.004)
    blade(bus, 61.46, 0.18, 1.26, 0.009)
    blade(bus, 63.92, 0.28, 1.09, 0.006)
    y = space(rng, band(bus, 42, 13000), 1.02, 0.23, 0.015)
    y += old * np.interp(time(LENGTH), *zip(*points))[:, None]
    assert np.isfinite(y).all()
    wavfile.write(OUT / "dry-effects.wav", R, y.astype("float32"))
    print("Effects", y.shape, abs(y).max())


if __name__ == "__main__":
    render()
