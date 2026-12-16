"""Small-scale summer foley, original oscillator, filtered noise and physical impact models."""

import numpy as np
from numpy import exp, sin, pi
from scipy.io import wavfile
from beijing.synth import time, air, arc, band, place, tone, R
from beijing.mix import space

from locations import BUILD, REPO

rng = np.random.default_rng(77324)
tau = pi * 2


def clip(d):
    return np.zeros((round(d * R), 2))


def save(name, y, peak=-11, room=0.19):
    if room:
        y = space(rng, y, 0.49, room, 0.019)
    y *= 10 ** (peak / 20) / np.max(np.abs(y))
    y[-2304:] *= arc(np.arange(2304)[::-1] / 2303)[:, None]
    wavfile.write(BUILD / "audio" / (name + ".wav"), R, y.astype("float32"))


def wood(y, at, v, f=302, p=0, life=0.053):
    t = time(life * 9)
    z = 0 * t
    for a, k, d in [
        (1, 1, 0.87),
        (0.74, 1.37, 0.54),
        (0.51, 2.57, 0.48),
        (0.39, 4.53, 0.31),
        (0.11, 6.33, 0.24),
    ]:
        z += a * exp(-t / (d * life)) * sin(tau * f * k * t)
    z += 0.58 * exp(-t / 0.014) * air(rng, t, 173, 1653)
    place(y, at, z * arc(t / 0.0018), v, p)


def brush(y, at, v, d, f, g, p=0.0):
    t = time(d)
    u = t / d
    noise = air(rng, t, f, g)
    z = noise * arc(u / 0.27) * arc((1 - u) / 0.49)
    z *= np.interp(u, np.linspace(0, 1, 16), rng.uniform(0.48, 1.13, 16))
    place(y, at, z, v, p)


def pull(y, at, start, d, amp):
    t = time(d)
    u = t / d
    jitter = air(rng, t, 14, 77)
    pitch = start * (1 - 0.31 * u + 0.055 * sin(t * 35) + 0.026 * jitter)
    phase = tone(pitch)
    creak = 0.66 * sin(phase) + 0.42 * sin(1.98 * phase) + 0.16 * sin(3.06 * phase)
    envelope = (
        arc(u / 0.2)
        * arc((1 - u) / 0.66)
        * (0.6 + 0.22 * sin(12 * u) + 0.18 * sin(52 * u))
    )
    place(y, at, (creak + 0.29 * air(rng, t, 153, 812)) * envelope, amp, -0.08)


# Short excerpts of AugustSandberg's CC0 kayak recording supply the water only.
rate, water = wavfile.read(REPO / "assets/suzhou/water.wav")
if rate != R or water.ndim != 1 or len(water) < round(10.595 * R):
    raise ValueError("Expected at least 10.595 seconds of mono water at 48 kHz")
(BUILD / "audio").mkdir(parents=True, exist_ok=True)


def wet(y, at, d, v, p, start):
    t = time(d)
    z = band(water[round(start * R) : round(start * R) + len(t)], 103, 5960)
    z = z * arc(t / 0.129) * arc((d - t) / min(0.374, d * 0.4))
    z = 0.69 * np.tanh(0.27 * z / (np.std(z) + 1e-9))
    place(y, at, z, v, p + 0.13 * (t / d - 0.5))


for i in range(3):
    s = clip(1.63)
    wood(s, 0.034, 0.184, 251 + 32 * i, life=0.047)
    wood(s, 0.121, 0.06, 384 + 15 * i, life=0.027)
    pull(s, 0.073, 306 + 14 * i, 0.166 + 0.039 * i, 0.192)
    wet(s, 0.078, [0.787, 1.105, 1.215][i], 0.39, 0.04, [0.235, 7.19, 9.38][i])
    save("scull" + str(i), s, -11.8, 0.38)
s = clip(0.92)
wood(s, 0.027, 0.42, 496)
wood(s, 0.108, 0.34, 327)
brush(s, 0.135, 0.125, 0.34, 120, 1174)
wood(s, 0.406, 0.68, 228)
save("bolt", s, -15)
s = clip(1.56)
brush(s, 0.014, 0.101, 1.08, 176, 812)
pull(s, 0.17, 205, 0.342, 0.166)
wood(s, 1.04, 0.29, 269)
save("window", s, -18)
s = clip(0.6)
brush(s, 0.01, 0.29, 0.13, 266, 1110)
wood(s, 0.067, 0.84, 118, life=0.027)
wood(s, 0.129, 0.31, 237, life=0.019)
brush(s, 0.107, 0.112, 0.16, 516, 3152)
save("step", s, -14, 0.34)
s = clip(1.45)
for j, (at, h, d) in enumerate(
    [
        (0.02, 2170, 0.149),
        (0.229, 2933, 0.113),
        (0.366, 2850, 0.166),
        (0.91, 2113, 0.19),
    ]
):
    t = time(d)
    u = t / d
    q = tone(h * (0.91 + 0.17 * sin(u * 3.95) + 0.032 * sin(21 * u)))
    place(
        s,
        at,
        arc(u / 0.12) * arc((1 - u) / 0.48) * (sin(q) + 0.17 * sin(2 * q)),
        1 if j < 3 else 0.43,
        0.02 + 0.06 * j,
    )
save("garden", s, -28, 0.66)
s = clip(0.79)
brush(s, 0.038, 0.35, 0.46, 118, 443)
brush(s, 0.09, 0.16, 0.33, 564, 2223)
save("silk", s, -26)
s = clip(0.87)
wood(s, 0.018, 0.71, 892, 0.02, 0.092)
wood(s, 0.141, 0.33, 1277, -0.065, 0.126)
save("bead", s, -24)
s = clip(0.73)
wet(s, 0.06, 0.44, 0.32, 0.02, 9.92)
save("pond", s, -26)
s = clip(0.72)
for i in range(8):
    brush(s, 0.046 * i, 0.35 - i * 0.032, 0.052, 552, 2426, -0.046 * i)
save("wings", s, -30)
s = clip(1.26)
brush(s, 0.02, 0.12, 0.81, 312, 1362)
brush(s, 0.11, 0.09, 0.62, 1123, 3074)
wood(s, 0.037, 0.10, 316, life=0.016)
save("ink", s, -25)
s = clip(0.94)
wood(s, 0.04, 0.52, 645, life=0.065)
wood(s, 0.113, 0.32, 466, life=0.047)
save("rest", s, -18)
