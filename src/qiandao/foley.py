"""Score and sync the 60-second Foley edition using only the original drop for sound."""

import json
import math
import random
import re
import subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from drop import R, drop
from scipy.io import wavfile
from scipy.signal import butter, lfilter, sosfilt
from timeline import BUILD, CUTS, FOLEY

# The five gestures contain timing and amplitude only. All sound starts in drop.py.
pulse = json.loads(Path("../assets/qiandao-rhythm.json").read_text(encoding="utf-8"))
FOLEY.mkdir(exist_ok=True)

assert CUTS == [0, 80, 224, 352, 480, 640, 784, 864, 992, 1136, 1280, 1440]
assert R == 48000
rate, master = wavfile.read(BUILD / "mix.wav")
assert master.shape == (60 * R, 2) and rate == R
n = len(master)
details = np.zeros((n, 2))
t = np.arange(n) / R


def filt(y, f, mode="lowpass"):
    return sosfilt(butter(2, f, fs=R, btype=mode, output="sos"), y, axis=0)


def unit(x):
    return x / max(np.max(abs(x)), 1.0e-12)


def u(length):
    return np.arange(round(length * R)) / R


def ramp(t, a, b):
    x = np.clip((t - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def window(a, b, c, d):
    return ramp(t, a, b) * ramp(t, d, c)


def cue(sec, y, level, pan, under=False, *, target=details, space=1.0):
    i = round(sec * R)
    L = len(y)
    chan = np.clip(np.broadcast_to(pan, (L,)), -0.86, 0.86)
    a = (y * level)[:, None] * np.sqrt(np.array([1 - chan, 1 + chan]).T)
    assert i >= 0 and i + L <= n
    target[i : i + L] += a
    echoes = (
        [(0.043, 0.18), (0.105, 0.123), (0.189, 0.08), (0.32, 0.037)]
        if under
        else [(0.031, 0.104), (0.104, 0.066), (0.231, 0.048), (0.345, 0.025)]
    )
    wet = filt(a, 1180 if under else 2280)
    for j, (dt, g) in enumerate(echoes):
        k = i + round(dt * R)
        m = min(n - k, L)
        if m > 0:
            target[k : k + m] += wet[:m, :: -1 if j % 2 == 0 else 1] * g * space


def bubble(f, decay, rise):
    s = u(5 * decay)
    # Accelerating playback of the same drop, then a very short decay.
    rate = (f / 1174.66) * (1 + rise * (1 - np.exp(-s / (0.43 * decay))))
    pos = np.cumsum(rate)
    x = np.interp(pos, np.arange(len(drop)), drop, right=0)
    y = x * np.exp(-s / decay) * ramp(s, 0, 0.002) * ramp(s, s[-1], s[-1] * 0.73)
    return unit(filt(y, min(f * 3.8, 2440)))


def vibrate(freq, decay, span):
    # The transient of the dry drop excites each damped resonant mode.
    a = u(span)
    hit = np.zeros_like(a)
    hit[:1220] = drop[:1220] * np.exp(-a[:1220] * 210)
    pole = np.exp(-1 / (decay * R))
    tone = lfilter([1], [1, -2 * pole * np.cos(2 * np.pi * freq / R), pole * pole], hit)
    return unit(tone * ramp(a, 0, 0.003) * ramp(a, span, 0.72 * span))


# From the ferry down through the waterline. Sparse drops float out to the sides.
for sec, pan, f, mag in [
    (13.32, 0.32, 650, 0.045),
    (13.48, 0.36, 735, 0.032),
    (13.83, 0.41, 500, 0.047),
    (14.19, 0.43, 740, 0.048),
    (14.27, 0.35, 610, 0.042),
    (14.41, 0.18, 490, 0.053),
]:
    cue(sec, bubble(f, 0.036, 0.21), mag, pan)
at = 352 / 24
s = u(0.72)
body = (
    0.62 * vibrate(99, 0.127, 0.72)
    + 0.48 * vibrate(143, 0.096, 0.72)
    + 0.39 * vibrate(184, 0.082, 0.72)
)
cue(at - 0.098, unit(body * ramp(s, 0, 0.064)), 0.133, 0.06, True)
for delta, f, p, mag in [
    (-0.173, 275, 0.25, 0.069),
    (-0.096, 261, 0.075, 0.085),
    (-0.014, 307, -0.12, 0.105),
    (0.084, 387, -0.23, 0.084),
    (0.147, 517, -0.35, 0.072),
    (0.192, 625, -0.44, 0.064),
    (0.337, 391, 0.35, 0.058),
    (0.39, 463, 0.31, 0.049),
    (0.51, 663, 0.27, 0.04),
]:
    cue(at + delta, bubble(f, 0.050 if f < 400 else 0.030, 0.64), mag, p, True)
# The bubble emitter is attached to the mouth of the guide fish in scenes.guide.
for k, f, g in [
    (3, 420, 0.077),
    (4, 618, 0.092),
    (6, 389, 0.086),
    (7, 508, 0.080),
    (9, 455, 0.099),
    (10, 648, 0.077),
    (13, 365, 0.078),
    (15, 599, 0.072),
]:
    a = k / (0.91 * 4.0)
    xpos = -219 + 176 * a + 63 * np.sin(0.64 * a) + 19 * np.sin(1.87 * a) + 155
    pan = 0.78 * (xpos / 800 - 1)
    cue(at + a, bubble(f, 0.043, 0.54), g, pan, True)
    if k in (4, 7, 9, 13):
        cue(at + a + 0.071, bubble(f * 1.38, 0.024, 0.47), g * 0.56, pan + 0.055, True)

# Bicycle bell: inharmonic resonances and a slightly detuned companion mode.
# The two chimes follow the handlebars, with no looped wheel bed.
span = 1.64
s = u(span)
bell = unit(
    sum(
        g * vibrate(f, d, span)
        for f, d, g in [
            (1174.66, 0.39, 1),
            (1178.1, 0.325, 0.47),
            (2346, 0.219, 0.28),
            (3078, 0.122, 0.132),
            (3981, 0.059, 0.057),
        ]
    )
)
for sec, vol in [(37.63, 0.124), (37.863, 0.096)]:
    pan = 0.86 * ((174 + 129 * (sec + s - 36) + 105) / 800 - 1)
    cue(sec, bell, vol, pan)
# The second bike answers, more distant.
s = u(1.23)
second = unit(
    sum(
        g * vibrate(f, d, 1.23)
        for f, d, g in [(1568, 0.235, 1), (1571.8, 0.184, 0.48), (3095, 0.105, 0.155)]
    )
)
for sec, vol in [(39.38, 0.069), (39.57, 0.052)]:
    cue(sec, second, vol, 0.86 * ((681 + 117 * (sec + s - 36) + 78) / 800 - 1))
for sec in [36.49, 36.61, 38.89, 38.992, 40.12]:
    click = unit(vibrate(472, 0.008, 0.084) + 0.29 * vibrate(1960, 0.004, 0.084))
    cue(sec, click, 0.033, 0.82 * ((174 + 129 * (sec - 36)) / 800 - 1))

# The effects bus and the new music bus are separate so a musical swell can
# open to the sides while a close sound remains in focus on a phone speaker.
score = np.zeros_like(details)


def pan_at(x):
    return np.clip(0.80 * (x / 800.0 - 1), -0.84, 0.84)


def modes(dur, bank, attack=0.004):
    sec = u(dur)
    parts = sum(vol * vibrate(hz, tau, dur) for hz, tau, vol in bank)
    return unit(parts * ramp(sec, 0, attack))


def wingbeat(when, x, velocity, size, seed):
    # Short bent cloth-like stroke. Use the same three impulses from the
    # onomatopoeia, compressed into a single filmed downstroke.
    rng = np.random.default_rng(seed)
    span = 0.26
    sec = u(span)
    y = np.zeros(len(sec))
    for offset, weight in pulse["wing"]:
        h = round(offset * 0.083 * R)
        air = sum(
            rng.uniform(-1, 1) * vibrate(f, rng.uniform(0.023, 0.046), span)
            for f in rng.uniform(95, 420 + 270 * offset, 11)
        )
        y[h:] += weight * unit(air[: len(y) - h]) * ramp(sec[: len(y) - h], 0, 0.028)
    y = unit(y * ramp(sec, 0.004, 0.031) * ramp(sec, span, span * 0.51))
    # Keep the low stroke, separate the brief feather tip from the strings.
    # Only close, strong strokes get the cluster of short higher resonances.
    if size > 0.026:
        tip = np.zeros_like(y)
        for f in rng.uniform(570, 1740, 22):
            mode = vibrate(f, rng.uniform(0.012, 0.027), span)
            a = rng.uniform(0.029, 0.066)
            env = ramp(sec, a, a + 0.019) * ramp(sec, a + 0.085, a + 0.021)
            tip += rng.uniform(-1.0, 1.0) * unit(mode * env)
        y = unit(y + 0.57 * unit(tip))
        size *= 1.78
    cue(when - 0.056, y, size, pan_at(x + velocity * (sec - 0.056)), space=0.43)


def flock(st, length, base, speed, gap_x, phase0, omega, phase1, tilt, vol, seed):
    # Interpolate the strongest part of the downstroke of the near wing
    # through film.wing_pose (upper arm, wrist and tip reach it in sequence).
    for k in range(-1, 11):
        age = (math.pi + 0.50 + 2 * math.pi * k - phase0) / omega
        px = base + age * speed + gap_x
        if not 0.12 < age < length - 0.16 or not 32 < px < 1576:
            continue
        amp = np.clip(0.5 + 0.62 * np.sin(phase1 + tilt * age), 0, 1)
        gain = vol * (0.17 + 0.83 * amp) * (0.54 + 0.46 * np.sin(np.pi * px / 1600))
        if gain >= 0.012:
            wingbeat(st + age, px, speed, gain, seed + 10 + k)


def call(on, time_scale, gain, at_x, variant=0, notes=4):
    # Pitch sweeps read a time-varying piece of the isolated ringing tail.
    for j, (dt, w) in enumerate(pulse["bird"][:notes]):
        width = [0.127, 0.094, 0.157, 0.108][j] * (1 + variant * 0.13)
        sec = u(width)
        q = sec / width
        contour = [
            (1736, 2322, 1874),
            (2022, 2558, 2140),
            (1841, 2260, 1584),
            (1638, 2118, 1539),
        ][j]
        a, b, c = [f * (1 - 0.13 * variant) for f in contour]
        hz = np.interp(q, [0, 0.11, 0.46, 0.71, 1], [a, a * 1.05, b, 0.38 * b + 0.62 * c, c * 0.84])
        hz *= 1 + 0.013 * np.sin(q * 17 + 0.5 * j) + 0.007 * np.sin(q * 49)
        read = 0.138 + np.cumsum(hz / 1174.66) / R
        y = np.interp(read * R, np.arange(len(drop)), drop) * np.exp((read - 0.138) / 0.137)
        y *= ramp(q, 0, 0.23) * ramp(q, 1, 0.41) * (0.80 + 0.2 * np.sin(q * 11.3 + j))
        px = at_x + 94 * (dt * time_scale + sec)
        cue(on + time_scale * dt, unit(y), gain * w, pan_at(px), space=1.13)


def lap(when, px, vol, size, seed, spread=0.04):
    # One lap has weight below the waterline and a short, broken crest above.
    rng = np.random.default_rng(seed)
    body = modes(
        0.42,
        [
            (136 * size, 0.071, 0.55),
            (196 * size, 0.052, 0.63),
            (255 * size, 0.051, 0.37),
            (341 * size, 0.036, -0.37),
            (485 * size, 0.024, 0.18),
        ],
        0.026,
    )
    p = pan_at(px)
    cue(when, body, vol, p, space=0.71)
    for j, (offset, w) in enumerate(pulse["bubble"][:5]):
        tm = 0.008 + offset * 0.183 + rng.uniform(-0.008, 0.011)
        f = size * rng.uniform(315, 861) * (1 + 0.12 * j)
        y = bubble(f, rng.uniform(0.015, 0.029), rng.uniform(0.29, 0.75))
        cue(
            when + tm,
            y,
            vol * rng.uniform(0.46, 0.78) * w,
            p + rng.uniform(-spread, spread),
            space=0.56,
        )


def wake(on, spacing, base, speed, vol, seed):
    for j, (offset, weight) in enumerate(pulse["wave"][:4]):
        x = base + offset * spacing * speed
        lap(
            on + offset * spacing,
            x,
            vol * weight,
            [1.05, 0.96, 1.21, 0.91][j],
            seed + j,
        )


# 00–03.33 | Keep the first 64,000 stereo samples silent. The central bead
# returns after .744 s, while smaller droplets follow the actual ballistic arcs.
hit = 32 / 24
cue(
    hit + 0.009,
    modes(0.44, [(147, 0.077, 0.63), (218, 0.05, 0.4), (294, 0.041, 0.31)], 0.009),
    0.069,
    -0.24,
)
rr = random.Random(342)
landings = []
for j in range(35):
    delay = rr.uniform(0, 0.098)
    v = rr.uniform(231, 593)
    vx = rr.choice([-1, 1]) * rr.uniform(76, 437)
    radius = rr.uniform(1.83, 7.2)
    rr.uniform(-0.09, 0.1)
    if j % 3 == 0:
        pos = 490 + np.sign(vx) * 51 + v * vx / 819
        landings.append((delay + v / 819, pos, radius))
last = 0
for tm, px, r in sorted(landings):
    if tm - last > 0.069 and tm < 0.71 and r > 2.8:
        cue(hit + tm, bubble(3890 / r, 0.022, 0.43), 0.0057 * r, pan_at(px), space=0.6)
        last = tm
cue(hit + 0.744, bubble(738, 0.064, 0.22), 0.106, -0.30, space=1.55)
cue(hit + 0.808, bubble(943, 0.032, 0.14), 0.038, -0.27)

# 03.33–14.67 | From the distant swallow group to the egrets and ferry.
call(4.19, 0.7, 0.031, 337)
flock(80 / 24, 6, -230, 218, 0, 0, 6.4, 0, 1.76, 0.038, 40)
flock(80 / 24, 6, -230, 218, -113, 1.15, 6.4, 2.6, 1.76, 0.025, 75)
lap(7.97, 845, 0.044, 1.23, 298)
lap(8.601, 773, 0.032, 1, 265)
boat = 224 / 24
wake(boat + 0.38, 0.96, 423 + 0.38 * 153 + 238, 153, 0.095, 321)
flock(boat, 3.4, 1394, -107, 0, 0, 8.14, 0, 1.87, 0.032, 98)
flock(boat, 3.4, 1394, -101, 115, 4.72, 8.35, 1, 1.87, 0.028, 108)
lap(12.45, 423 + 3.12 * 153 - 242, 0.052, 0.94, 379, 0.09)

# 19–26.67 | Same guide fish crosses into the old town. Each bubble is
# quieter as the fish gets further away. Sound lingers under the central arch.
for k, f, vol in [
    (17, 453, 0.071),
    (18, 326, 0.064),
    (20, 439, 0.056),
    (23, 357, 0.051),
    (26, 312, 0.043),
    (28, 463, 0.054),
    (32, 486, 0.047),
    (34, 421, 0.058),
    (35, 539, 0.047),
    (37, 448, 0.042),
]:
    a = k / (0.91 * 4.0)
    xpos = -219 + 176 * a + 63 * np.sin(0.64 * a) + 19 * np.sin(1.87 * a)
    z = (1.75 - 0.82 * ramp(a, 3.22, 7.3)) * (1 + 0.32 * ramp(a, 7.63, 10.79))
    p = pan_at(xpos + 104 * z)
    if xpos > 1570:
        continue
    cue(at + a, bubble(f, 0.045, 0.54), vol, p, True, space=1.3)
    if k in (17, 23, 32, 35):
        cue(at + a + 0.077, bubble(f * 1.34, 0.027, 0.42), vol * 0.55, p - 0.046, True)
deep_chime = modes(
    4.75,
    [
        (123.47, 1.16, 1),
        (247.25, 1.06, 0.73),
        (245.4, 0.98, 0.52),
        (367.8, 0.765, 0.23),
        (566.47, 0.601, 0.18),
        (821, 0.497, 0.14),
        (1077.1, 0.217, 0.115),
        (1437, 0.11, 0.063),
    ],
    0.041,
)
cue(19.944, deep_chime, 0.127, 0.087, True, space=1.7)
cue(20.44, filt(deep_chime, 475), 0.047, -0.48, True)
cue(20.809, filt(deep_chime, 356), 0.028, 0.51, True)
for i, (sec, f, g, p) in enumerate(
    [(21.51, 516, 0.068, -0.52), (23.59, 385, 0.058, 0.58), (25.13, 467, 0.082, -0.23)]
):
    for j, (dt, w) in enumerate(pulse["bubble"][0 : 2 + i]):
        cue(
            sec + dt * 0.47,
            bubble(f * (1 + 0.21 * j), 0.037, 0.33),
            g * math.sqrt(w),
            p + 0.032 * j,
            True,
            space=1.6,
        )
# The camera resurfaces from the top down, with the short wake now above us.
surface = 640 / 24
for i, (d, hz, gn, pan) in enumerate(
    [
        (-0.69, 217, 0.053, 0.05),
        (-0.472, 251, 0.052, 0.13),
        (-0.29, 348, 0.073, 0.15),
        (-0.176, 468, 0.076, -0.25),
        (-0.108, 532, 0.074, 0.21),
        (-0.043, 648, 0.065, 0.31),
        (0.04, 853, 0.07, -0.08),
        (0.181, 1020, 0.05, -0.24),
        (0.42, 830, 0.056, 0.32),
    ]
):
    cue(
        surface + d,
        bubble(hz, 0.043 if i < 4 else 0.033, 0.61 - 0.042 * i),
        gn,
        pan,
        i < 6,
    )
lap(surface + 0.026, 735, 0.126, 0.9, 421, 0.27)


# 26.67–36 | Three brief masses of water below the station, with individual
# drops at each lip. The rise of the lake answers the opening ripples.
def surge(sec, px, volume, seed):
    rng = np.random.default_rng(seed)
    span = 1.55
    a = u(span)
    depth = sum(
        rng.uniform(-1, 1) * vibrate(freq, rng.uniform(0.20, 0.44), span)
        for freq in rng.uniform(67, 186, 21)
    )
    depth = unit(depth * ramp(a, 0, 0.178) * ramp(a, span, 0.73))
    cue(sec, depth, volume, pan_at(px) * 0.6)
    for j in range(24):
        age = rng.triangular(0.046, 0.24, 1.04)
        height = np.sin(np.pi * (age + 0.05) / 1.2) ** 0.51
        freq = rng.uniform(167, 579)
        x = px + rng.uniform(-213, 213)
        cue(
            sec + age,
            bubble(freq, rng.uniform(0.018, 0.039), rng.uniform(0.26, 0.79)),
            volume * rng.uniform(0.12, 0.36) * height,
            pan_at(x),
            space=0.64,
        )


for j, (dt, weight) in enumerate(pulse["wave"][:3]):
    surge(surface - 0.145 + dt * 1.61, [733, 1030, 648][j], weight * 0.111, 422 + j)
flock(surface, 6, -180, 221, 0, 0, 6.26, 0, 1.92, 0.058, 135)
flock(surface, 6, -180, 221, -128, 2.34, 6.26, 1, 1.92, 0.042, 162)
flock(surface, 6, -180, 221, -256, 4.68, 6.26, 2, 1.92, 0.035, 187)
for j, (dt, wt) in enumerate(pulse["bubble"][:5]):
    cue(
        33.21 + dt * 1.73,
        bubble([356, 414, 562, 632, 903][j], 0.044, 0.34),
        0.061 * math.sqrt(wt),
        [-0.4, -0.22, 0.16, 0.33, 0.43][j],
    )
call(34.55, 0.52, 0.025, 508, 1, notes=3)

# 41.33–53.33 | The tree crosses right to left. Mast fittings, bow and white
# egrets each move along a distinct path. The birds fly against the sail.
sail = 992 / 24
wingbeat(sail, 780, -2980, 0.048, 864)
wake(sail + 0.636, 1.16, 241 + 0.636 * 101 + 182, 101, 0.096, 2013)
lap(46.19, 241 + 101 * (46.19 - sail) + 182, 0.074, 0.99, 683, 0.08)
line = modes(
    0.36,
    [(644, 0.056, 0.84), (1215, 0.08, 0.47), (1847, 0.053, 0.26), (2560, 0.022, 0.1)],
)
for j, (x, weight) in enumerate(pulse["bell"]):
    age = 1.82 + x * 0.60
    cue(sail + age, line, 0.059 * weight, pan_at(241 + 101 * age))
flock(sail, 6, 1721, -217, 0, 0, 7.81, 0, 1.75, 0.041, 259)
flock(sail, 6, 1721, -217, 130, 2.67, 7.916, 1, 1.75, 0.061, 290)
flock(sail, 6, 1721, -217, 260, 5.34, 8.022, 2, 1.75, 0.042, 314)
call(48.48, 0.84, 0.032, 373, 1)
lap(50.82, 1003, 0.047, 0.85, 218)
cue(52.49, bubble(778, 0.066, 0.18), 0.052, 0.26, space=1.39)

# 53.33–60 | Short high overtones on the calligraphic reveal; space before
# the last ripple. One full-strength droplet at 58 s is restored below.
night = 1280 / 24
for j, (x, hz) in enumerate(zip([182, 339, 489, 648, 803], [784, 988, 1174.66, 1318.51, 1568])):
    if j in (0, 2, 4):
        shimmer = modes(
            1.35,
            [(hz, 0.254, 1), (hz * 1.004, 0.213, 0.35), (hz * 2.03, 0.098, 0.12)],
            0.044,
        )
        cue(
            night + 0.91 + 0.244 * j,
            shimmer,
            [0.033, 0, 0.024, 0, 0.017][j],
            pan_at(x) * 0.69,
            space=1.24,
        )
stamp = modes(0.54, [(288, 0.056, 0.73), (431, 0.062, 0.6), (809, 0.034, 0.31)], 0.006)
cue(night + 2.23, stamp, 0.046, pan_at(1008))
cue(58.563, bubble(711, 0.058, 0.27), 0.036, 0.4)
cue(58.92, bubble(851, 0.041, 0.24), 0.018, -0.15)


# Original counterline. Use the water transient to excite a small string
# section and a rounded flute voice, with independent tuning, bow and release.
def line_note(on, midi, length, volume, location, style="bow", attack=0.43, tail=0.56):
    a = u(length)
    f = 440 * 2 ** ((midi - 69) / 12)
    profile = {
        "bow": (1, 0.42, 0.25, 0.126, 0.086, 0.049, 0.023, 0.016),
        "wind": (1, 0.25, 0.175, 0.035, 0.024),
        "reed": (1, 0.19, 0.067, 0.024),
    }[style]

    def voice(detune, phase):
        cents = (0.0022 if style == "bow" else 0.0015) * np.sin(
            2 * np.pi * (4.75 + phase * 0.12) * a + phase
        )
        cents *= ramp(a, 0.075, 0.34)
        rate = 1.0 + detune + cents + 0.0011 * np.sin(7.9 * a + phase)
        if style == "reed":
            rate -= 0.023 * np.exp(-a / 0.058)
        idx = np.cumsum(rate)
        sound = 0.0
        for j, g in enumerate(profile, 1):
            d = length * (2.7 if j < 4 else 1.3)
            mode = vibrate(f * j, d, length * 1.44 + 0.13)
            sound += g * np.interp(idx + 1951 + phase * 51, np.arange(len(mode)), mode)
        env = ramp(a, 0, attack) * ramp(a, length, length - tail)
        return unit(sound * env * (0.96 + 0.04 * np.sin(7.2 * a + phase)))

    if style == "bow":
        for k, (ratio, pan, pg) in enumerate(
            [(-0.004, -0.38, 0.51), (0.0036, 0.39, 0.50), (0.0004, 0.04, 0.41)]
        ):
            cue(
                on + 0.011 * k,
                voice(ratio, k + 0.42),
                volume * pg,
                location + pan,
                target=score,
                space=1.25,
            )
    else:
        cue(on, voice(0.0004, 1.36), volume, location, target=score, space=1.35)


def chord(on, dur, notes, level, attack, tail):
    for k, midi in enumerate(notes):
        line_note(
            on + 0.063 * k,
            midi,
            dur - 0.073 * k,
            level * [1, 0.79, 0.65, 0.54][k],
            [-0.07, 0.18, -0.21, 0.21][k],
            attack=attack,
            tail=tail,
        )


# Daylight. The first two phrases share the rising fifth of the last view.
chord(2.48, 3.58, [43, 50, 59], 0.068, 1.04, 1.09)
chord(5.27, 3.01, [40, 47, 55], 0.053, 0.94, 1.0)
chord(7.49, 2.24, [38, 50, 57], 0.046, 0.7, 0.86)
line_note(4.89, 74, 1.10, 0.033, 0.21, "reed", 0.26, 0.46)
line_note(5.83, 71, 1.51, 0.044, 0.16, "reed", 0.33, 0.63)
# A soft, distant pair of pitches over the ferry.
line_note(9.76, 55, 1.57, 0.054, -0.26, "wind", 0.37, 0.73)
line_note(9.82, 62, 1.31, 0.034, -0.21, "wind", 0.43, 0.64)
chord(11.35, 1.72, [38, 45, 54], 0.044, 0.61, 0.62)
# An outline of the street in fifths, and the lift from E minor back to daylight.
chord(19.22, 3.77, [40, 47], 0.061, 1.17, 1.31)
chord(22.34, 2.61, [36, 48, 55], 0.046, 0.78, 0.84)
chord(24.3, 2.78, [35, 47, 54], 0.046, 1.12, 0.97)
chord(26.22, 2.95, [38, 45, 54, 62], 0.078, 0.57, 0.98)
chord(28.15, 3.15, [35, 47, 54, 59], 0.077, 0.84, 0.91)
chord(30.1, 2.99, [36, 43, 52, 60], 0.078, 0.9, 0.88)
chord(32.11, 3.17, [43, 50, 59, 67], 0.087, 0.94, 0.89)
line_note(31.56, 67, 1.41, 0.044, 0.21, "wind", 0.54, 0.52)
line_note(32.75, 71, 1.54, 0.049, 0.21, "wind", 0.41, 0.44)
line_note(33.88, 74, 1.46, 0.053, 0.16, "wind", 0.36, 0.62)
# Leave the bell a full space before the sail opens.
chord(41.49, 2.93, [40, 47, 55, 64], 0.071, 0.82, 0.82)
chord(43.47, 2.91, [36, 43, 52, 60], 0.084, 0.71, 0.78)
chord(45.53, 2.32, [38, 45, 54, 62], 0.089, 0.75, 0.61)
chord(46.99, 3.36, [43, 50, 59, 67], 0.082, 0.89, 1.1)
chord(49.38, 3.10, [40, 47, 55], 0.067, 0.78, 0.94)
chord(51.52, 2.44, [38, 45, 54], 0.056, 0.79, 0.87)
for when, mm, duration, g in [
    (42.14, 71, 1.71, 0.041),
    (43.61, 72, 1.37, 0.038),
    (44.72, 76, 1.32, 0.048),
    (45.84, 74, 1.43, 0.054),
    (47.05, 79, 2.13, 0.042),
]:
    line_note(when, mm, duration, g, -0.18, "reed", 0.39, 0.49)
chord(52.91, 2.97, [36, 48, 55], 0.048, 0.89, 0.94)
chord(55.42, 2.24, [38, 50, 57], 0.041, 0.67, 0.76)
chord(56.8, 2.6, [43, 50, 59], 0.046, 0.61, 1.41)
# Dynamics. Never fill the intervals between sounds with an ambience loop.
with np.load(BUILD / "tone.npz") as src:
    dry = src["dry"]
dry -= 0.19 * filt(dry, 224)
water = window(13.97, 14.91, 26.11, 27.06)
dry += water[:, None] * (0.96 * filt(dry, 571) - dry)
dry *= 1.42
# Restore the close drop articulation from the clean master at the two sync marks.
wet = 0.22 + 0.75 * (window(0, 0.12, 1.59, 2.87) + window(57.49, 57.97, 58.49, 59.73))
room = master * wet[:, None] + dry * (1 - wet[:, None])
duck = 1 - 0.285 * window(14.10, 14.51, 14.97, 15.62) - 0.095 * window(15.4, 16, 17.8, 18.45)
duck -= 0.301 * window(37.37, 37.60, 38, 38.59) + 0.18 * window(39.21, 39.34, 39.71, 40.22)
for a, b, c, d, depth in [
    (2.62, 3.74, 8.44, 9.45, 0.16),
    (4.04, 4.2, 5.04, 5.41, 0.155),
    (8.99, 9.71, 12.28, 13.0, 0.24),
    (19.03, 19.96, 20.68, 21.93, 0.34),
    (21.59, 22.54, 25.66, 26.58, 0.155),
    (25.65, 26.37, 26.78, 27.62, 0.31),
    (26.64, 27.37, 31.81, 32.95, 0.15),
    (32, 32.68, 34.47, 35.5, 0.18),
    (41.47, 42.09, 46.72, 47.96, 0.225),
    (43.92, 44.31, 44.99, 45.44, 0.08),
    (47.22, 48.13, 50.53, 52.8, 0.18),
    (52.43, 53.44, 56.63, 57.89, 0.13),
]:
    duck -= depth * window(a, b, c, d)
base = room * duck[:, None]
layers = filt(details, 59, "highpass")
orchestra = filt(score, 47, "highpass")


# Fine gain rides between the two reference passages, with no gate or makeup gain in pauses.
def gain_moves():
    at = np.array(
        [
            0,
            0.25,
            1.65,
            3.4,
            8.6,
            12.0,
            13.0,
            19.0,
            21.0,
            24.8,
            25.6,
            27.8,
            31.6,
            34.0,
            35.5,
            41.5,
            43.0,
            47.7,
            53.0,
            55.7,
            57.96,
            60,
        ]
    )
    db = np.array(
        [
            0,
            0,
            0,
            -0.48,
            -0.37,
            -0.26,
            1.55,
            1.55,
            0.57,
            0.72,
            0.33,
            -0.23,
            -0.19,
            -0.32,
            -1.49,
            -1.49,
            -0.78,
            -0.21,
            0.23,
            0.61,
            0.13,
            0.13,
        ]
    )
    blend = np.interp(t, at, np.arange(len(at)))
    j = np.floor(blend).astype(int)
    g = db[j] + (db[j + 1] - db[j]) * ramp(blend - j, 0, 1)
    return 10 ** (g / 20)


edit = (base + layers + orchestra) * gain_moves()[:, None]
edit *= ramp(t, 59.99, 58.98)[:, None]


def level(x):
    return 10 * np.log10(1.0e-15 + np.mean(x * x))


def loud(x):
    """Measure a complete stereo mix or one scene without modifying its level."""
    with TemporaryDirectory(dir=FOLEY) as temp:
        scratch = Path(temp) / "meter.wav"
        wavfile.write(scratch, R, x.astype("<f4"))
        run = sp.run(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "info",
                "-nostats",
                "-i",
                scratch,
                "-af",
                "ebur128=framelog=verbose",
                "-f",
                "null",
                "-",
            ],
            stderr=sp.PIPE,
            check=True,
        )
    return float(re.findall(r"I:\s+([-0-9.]+) LUFS", run.stderr.decode())[-1])


goal = -17.5
edit *= 10 ** ((goal - loud(edit)) / 20)
print(
    "full LUFS",
    loud(edit),
    "peak dB",
    20 * np.log10(abs(edit).max()),
    "max position",
    np.argmax(abs(edit)) // 2 / R,
)
print("Seconds     old    bed     cue     music    mix    LUFS")
for x1, x2 in zip(CUTS, CUTS[1:]):
    sel = slice(x1 * 2000, x2 * 2000)
    print(
        "%4.1f %4.1f " % (x1 / 24, x2 / 24),
        *[round(float(level(x[sel])), 1) for x in (master, base, layers, orchestra, edit)],
        loud(edit[sel]),
    )
assert abs(edit).max() < 0.94 and np.isfinite(edit).all()
assert np.count_nonzero(edit[:64000]) == 0
# Export dry submixes before final gain rides, then the deliverable master.
for name, stem in [
    ("fx", layers),
    ("arrangement", orchestra),
    ("bed", base),
    ("mix", edit),
]:
    wavfile.write(FOLEY / (name + ".wav"), R, stem.astype("float32"))
