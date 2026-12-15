"""Rendering the music and reverberation sends separately lets water carry the edit."""

import math
from functools import lru_cache

import numpy as np
from drop import R, drop
from scipy.signal import butter, sosfilt
from timeline import BUILD

L = 60
N = R * L
beat = 2 / 3


def norm(x):
    return x / max(1e-10, np.max(abs(x)))


def filt(a, hz, mode="lowpass", order=2):
    return sosfilt(butter(order, hz, fs=R, output="sos", btype=mode), a, axis=0)


rng = np.random.default_rng(3478)
mix = np.zeros((N, 2))
sends = np.zeros_like(mix)


def play(a, pos, vol, pan=0, snd=0.35):
    i = round(pos * R)
    n = min(len(a), N - i)
    if n <= 0:
        return
    aa = vol * a[:n, None] * np.sqrt([1 - pan, 1 + pan])
    mix[i : i + n] += aa
    sends[i : i + n] += aa * snd


def freq(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def res(a, ratio, dur=8):
    x = np.arange(0, min(len(a) - 1, int(dur * R * ratio)), ratio)
    return np.interp(x, np.arange(len(a)), a)


@lru_cache(None)
def note(m, kind):
    f = freq(m)
    a = res(drop, f / 1174.66)
    if kind == "pluck":
        tail = drop[round(0.085 * R) :]
        a = res(tail, f / 1174.66)
        u = np.arange(len(a)) / R
        a = a * (1 - np.exp(-u / 0.009)) * np.exp(-u * 2.1)
        a = (
            norm(a) + 0.064 * res(drop, f / 587.33)[: len(a)]
            if len(res(drop, f / 587.33)) >= len(a)
            else norm(a)
        )
        return norm(filt(a, min(8500, f * 4.4)))
    if kind == "glass":
        u = np.arange(len(a)) / R
        return 0.74 * norm(filt(a * (0.31 + 0.69 * (1 - np.exp(-u / 0.032))), 3450))
    if kind == "bass":
        return norm(filt(a, 125) * np.exp(-np.arange(len(a)) / R * 7))


def event(b):
    # Leave 24 beats for the submerged city, power station and rising lake.
    return b + (24 if b >= 29.61 else 0)


def absolute_key(b, m, v, pan=0, kind="pluck", s=0.46):
    play(note(m, kind), b * beat, v, pan, s)


def key(b, m, v, pan=0, kind="pluck", s=0.46):
    play(note(m, kind), event(b) * beat, v, pan, s)


# granular sustain from the fading resonance of the same water drop
def bow(m, d, v, start, pan=0):
    f = freq(m)
    for off in (-1, 1):
        a = np.zeros(round(d * R))
        step = round(0.066 * R)
        for i in range(0, len(a), step):
            g = res(
                drop[round(R * rng.uniform(0.088, 0.187)) :],
                (f / 1174.66) * (1 + off * 0.003),
                0.37,
            )
            g = norm(g) * np.hanning(len(g)) ** 0.7
            n = min(len(g), len(a) - i)
            a[i : i + n] += g[:n]
        u = np.arange(len(a)) / R
        a = (
            filt(a, min(3300, f * 2.2))
            * np.minimum(1, u / 0.72) ** 1.4
            * np.minimum(1, (d - u) / 1.15) ** 1.2
        )
        play(norm(a), start * beat, v, pan + off * 0.22, 0.56)


phrases = [
    (5, [67, 71, 74, 76, 0, 79, 78, 74, 71, 69, 0, 67, 64, 0, 62, 0, 67, 71]),
    (14, [74, 0, 76, 79, 81, 79, 76, 74, 71, 74, 69, 71, 67, 64, 62, 0]),
    (22, [59, 0, 0, 0, 66, 0, 71, 0, 69, 0, 0, 0, 74, 0, 0, 0]),
    (30, [67, 69, 71, 74, 76, 74, 71, 67, 69, 71, 74, 76, 79, 78, 74, 71]),
    (38, [76, 79, 83, 0, 81, 79, 76, 74, 79, 78, 74, 0, 71, 69, 67, 0, 69, 74]),
    (47, [76, 0, 74, 0, 71, 67, 64, 0, 67, 0, 71, 74, 76, 74, 71, 69, 67, 0]),
    (56, [62, 0, 0, 64, 67, 0, 0, 69, 71, 0, 74, 71, 67, 0, 0, 0, 0]),
]
chords = [
    (5, 43, 59, 62),
    (9, 40, 55, 64),
    (12, 38, 57, 66),
    (14, 36, 55, 64),
    (18, 38, 57, 62),
    (22, 40, 55, 59),
    (26, 36, 55, 64),
    (30, 43, 59, 62),
    (34, 38, 57, 66),
    (38, 40, 55, 64),
    (42, 36, 55, 64),
    (45, 38, 57, 66),
    (47, 43, 59, 62),
    (51, 40, 55, 59),
    (54, 38, 57, 62),
    (56, 36, 55, 64),
    (60, 38, 57, 62),
    (62, 43, 55, 59),
]
# Keep the melodic recognition of each scene. Let the hand-off breathe.
cuts = [5, 14, 22, 30, 38, 47, 56]
for idx, (st, mel) in enumerate(phrases):
    for j, m in enumerate(mel):
        if m == 0:
            continue
        # For each first note there used to be a pluck, bass, doubled octave and bell on the same sample.
        att = st + j * 0.5 + (0.033 if j % 2 else 0) + rng.uniform(-0.009, 0.009)
        if j == 0:
            att = st + [0.068, 0.093, 0.325, 0.178, 0.10, 0.133, 0.32][idx]
        if st == 56 and j >= 11:
            continue
        level = [0.204, 0.123, 0.149, 0.135][j % 4] * [0.94, 0.89, 0.73, 0.89, 0.95, 0.83, 0.73][
            idx
        ]
        if j == 0:
            level *= 0.64 if st != 5 else 0.655
        if j == len(mel) - 1:
            level *= 0.79
        key(att, m, level, 0.195 * math.sin(0.68 * j + st), "pluck", 0.43)
        if j % 4 == 0 and j > 0 and st not in (22, 56):
            key(att + 0.073, m + 12, level * 0.315, -0.31, "glass", 0.55)
        if st in (5, 38, 47) and j % 3 == 1:
            key(att + 0.78, m + 12, level * 0.22, 0.49, "pluck", 0.68)
for i, (b, lo, mi, hi) in enumerate(chords):
    end = chords[i + 1][0] if i + 1 < len(chords) else 65
    v = 0.82 if b < 22 else (0.60 if b < 30 else 0.84 if b < 47 else 0.72 if b < 56 else 0.60)
    cut = b in cuts
    if b == 62:
        key(b - 0.24, lo, 0.086, 0, "pluck", 0.42)
        key(b - 0.07, 55, 0.086, -0.21, "pluck", 0.59)
        key(b + 0.08, 59, 0.068, 0.27, "pluck", 0.7)
        continue
    key(b - (0.34 if cut else 0.045), lo, 0.169 * v * (0.64 if cut else 0.88), -0.04, "pluck", 0.35)
    for k, m in enumerate((lo + 12, mi, hi)):
        # Gentle crossfade through a common upper note.
        bow(
            m,
            beat * (end - b) + 1.43,
            0.097 * v * (1 - k * 0.16),
            event(b) - 0.85 + 0.04 * k,
            [-0.09, -0.28, 0.34][k],
        )
    if b < 22 or 30 <= b < 56:
        for j in range(int(2 * (end - b)) - 1):
            if (j == 0 and cut) or ((j + 2) % 4 == 0 and b >= 47):
                continue
            key(
                b + 0.49 + j * 0.5 + rng.uniform(-0.02, 0.016),
                [lo + 19, mi, hi, mi][j % 4],
                (0.065 if j % 2 == 0 else 0.03) * v,
                (-1) ** j * 0.36,
            )
for st, end in [(14, 22), (30, 47)]:
    for b in range(st + 1, end):
        if (b - st) % 2 == 0:
            key(b + 0.055, 38, 0.088, 0, "bass", 0.115)

for b, m, v, p in [
    (3.49, 86, 0.092, 0.22),
    (4.37, 76, 0.082, -0.29),
    (5.74, 91, 0.07, 0.31),
    (8.14, 86, 0.084, -0.3),
    (13.66, 86, 0.073, 0.3),
    (21.63, 74, 0.074, 0.14),
    (29.42, 86, 0.081, -0.37),
    (38.58, 88, 0.083, -0.26),
    (42.4, 91, 0.084, 0.31),
    (46.62, 86, 0.113, 0.12),
    (56.84, 79, 0.098, 0.15),
    (60.56, 74, 0.078, -0.27),
]:
    key(b, m, v, p, "glass", 0.67)
# Low string resonances leading into the first view, from the isolated tail of the drop.
bow(55, 2.82, 0.043, 2.40, -0.05)
bow(62, 3.17, 0.031, 2.86, 0.07)
# The old streets: a stretched, lower echo of the opening five notes.
for b, m, v, pan in [
    (30.26, 52, 0.137, -0.24),
    (31.53, 59, 0.098, 0.08),
    (32.88, 62, 0.13, 0.22),
    (34, 64, 0.107, 0.023),
    (35.56, 62, 0.087, -0.25),
    (37, 57, 0.088, 0.22),
    (38.5, 55, 0.13, 0.16),
    (39.37, 57, 0.082, -0.08),
    (40.22, 50, 0.123, 0.06),
    (41, 57, 0.117, 0.15),
    (41.52, 62, 0.094, 0.02),
    (42, 64, 0.123, -0.16),
    (43, 66, 0.161, -0.13),
    (44.1, 62, 0.114, 0.2),
    (45.22, 59, 0.125, 0.14),
    (46.12, 67, 0.138, -0.22),
    (47, 69, 0.129, -0.08),
    (48, 71, 0.108, 0.24),
    (49.06, 74, 0.148, 0.11),
    (50.46, 71, 0.114, -0.27),
    (51.51, 67, 0.14, 0.22),
    (52.67, 62, 0.117, 0.24),
    (53.42, 64, 0.092, -0.29),
]:
    absolute_key(b, m, v, pan, "pluck", 0.7)
    if b in [31.53, 34, 38.5, 42, 45.22, 49.06, 52.67]:
        absolute_key(b + 0.16, m + 12, 0.05, -pan, "glass", 0.86)
for b, d, lo, mi, hi in [
    (30, 4, 40, 55, 59),
    (34, 3, 36, 55, 64),
    (37, 3, 35, 54, 62),
    (40, 3, 38, 57, 62),
    (43, 3, 35, 54, 62),
    (46, 3, 36, 55, 64),
    (49, 3, 43, 55, 59),
    (52, 2, 38, 57, 62),
]:
    amp = 0.068 if b < 40 else 0.087
    absolute_key(b - 0.22, lo, amp * 1.42, 0.06, "pluck", 0.53)
    for n, k in enumerate([lo + 12, mi, hi]):
        bow(
            k, d * beat + 1.46, amp * (1 - n * 0.156), b - 0.79 + 0.033 * n, [-0.067, -0.4, 0.38][n]
        )
    if b >= 40:
        for i in range(d * 2 - 1):
            absolute_key(
                b + 0.537 + 0.5 * i,
                [mi, lo + 19, hi, lo + 19][i % 4],
                (0.037 if i % 2 else 0.056),
                0.33 * (-1) ** i,
            )
np.savez(BUILD / "tone.npz", dry=mix, send=sends)
