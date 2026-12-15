import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from functools import lru_cache

R = 48000
L = 44.0
N = round(L * R)
beat = 2 / 3
rng = np.random.default_rng(786)


def tm(d):
    return np.arange(round(R * d)) / R


def norm(a):
    return a / max(1e-6, abs(a).max())


def filt(a, hz, mode="lowpass", order=2):
    return sosfilt(butter(order, hz, btype=mode, fs=R, output="sos"), a, axis=0)


def save(name, a):
    wavfile.write(name + ".wav", R, np.int16(np.clip(a, -1, 1) * 32766))


t = tm(0.85)


# A lone falling water droplet, air cavity resonance followed by a thin, ringing tail
def pop(f1, f2, tau, st, dec, amp):
    u = np.maximum(t - st, 0)
    return (
        amp
        * (1 - np.exp(-u / 0.00165))
        * np.exp(-u / dec)
        * np.sin(2 * np.pi * (f2 * u + (f1 - f2) * tau * (1 - np.exp(-u / tau))))
    )


hiss = filt(rng.standard_normal(len(t)), [520, 8200], "bandpass")
drop = norm(
    pop(378, 205, 0.014, 0, 0.012, 0.58)
    + pop(768, 1236, 0.012, 0.009, 0.032, 0.72)
    + pop(970, 1174.66, 0.018, 0.013, 0.133, 0.35)
    + pop(1040, 2349, 0.008, 0.011, 0.056, 0.082)
    + pop(2000, 3320, 0.007, 0.048, 0.016, 0.075)
    + 0.13 * hiss * (1 - np.exp(-t / 0.001)) * (np.exp(-t / 0.009) + 0.12 * np.exp(-t / 0.092))
)
save("one", drop)
# from this point on everything is a transformation of the single sample
drop = wavfile.read("one.wav")[1] / 32768.0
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
        a = a * (1 - np.exp(-u / 0.003)) * np.exp(-u * 2.1)
        a = (
            norm(a) + 0.11 * res(drop, f / 587.33)[: len(a)]
            if len(res(drop, f / 587.33)) >= len(a)
            else norm(a)
        )
        return norm(filt(a, min(8500, f * 4.4)))
    if kind == "glass":
        u = np.arange(len(a)) / R
        return norm(a * (0.55 + 0.45 * (1 - np.exp(-u / 0.022))))
    if kind == "bass":
        return norm(filt(a, 125) * np.exp(-np.arange(len(a)) / R * 7))
    if kind == "hat":
        return norm(filt(res(drop, 1.5), 3400, "highpass")) * 0.8


def key(b, m, v, pan=0, kind="pluck", s=0.46):
    play(note(m, kind), b * beat, v, pan, s)


# granular sustain from the fading resonance of the same water drop
def bow(m, d, v, start, pan=0):
    f = freq(m)
    for off in (-1, 1):
        a = np.zeros(round(d * R))
        step = round(0.076 * R)
        for i in range(0, len(a), step):
            g = res(
                drop[round(R * rng.uniform(0.088, 0.187)) :], (f / 1174.66) * (1 + off * 0.003), 0.37
            )
            g = norm(g) * np.hanning(len(g)) ** 0.7
            n = min(len(g), len(a) - i)
            a[i : i + n] += g[:n]
        u = np.arange(len(a)) / R
        a = (
            filt(a, min(3300, f * 2.2))
            * np.minimum(1, u / 0.65) ** 1.4
            * np.minimum(1, (d - u) / 1.15) ** 1.2
        )
        play(norm(a), start * beat, v, pan + off * 0.22, 0.56)


play(drop, 4 / 3, 0.65, 0, 0.68)
for b, m, v, p in [
    (3.5, 81, 0.124, -0.45),
    (4, 74, 0.25, 0.23),
    (5.5, 69, 0.14, 0.17),
    (6, 71, 0.175, -0.24),
    (7, 76, 0.2, -0.24),
    (8.5, 74, 0.185, 0.38),
    (10, 69, 0.11, 0.38),
    (11, 66, 0.13, 0.27),
    (12, 69, 0.17, -0.25),
    (13.5, 71, 0.17, 0.13),
    (14, 74, 0.18, -0.13),
    (15, 78, 0.12, 0.26),
    (15.5, 76, 0.105, 0.18),
    (16, 74, 0.21, -0.06),
    (17, 69, 0.12, -0.2),
    (18, 66, 0.17, 0.21),
    (18.75, 69, 0.11, -0.33),
    (19, 71, 0.125, 0.15),
    (20, 74, 0.18, -0.13),
    (21.5, 78, 0.14, 0.12),
    (22, 81, 0.19, 0.26),
    (23.5, 78, 0.10, 0.18),
    (24, 76, 0.18, -0.22),
    (25, 74, 0.145, -0.36),
    (26, 71, 0.12, -0.32),
    (29, 81, 0.12, 0.2),
    (30, 76, 0.13, 0.03),
    (31, 74, 0.14, 0.27),
    (32, 69, 0.21, -0.19),
    (33.5, 66, 0.14, 0.3),
    (34, 62, 0.18, 0.27),
    (35, 66, 0.10, 0.08),
    (36, 69, 0.18, -0.14),
    (37.5, 71, 0.16, -0.33),
    (38, 74, 0.17, 0.04),
    (39, 76, 0.15, 0.22),
    (40, 78, 0.18, 0.14),
    (41, 81, 0.13, -0.23),
    (42, 83, 0.19, 0.25),
    (43.5, 81, 0.13, 0.12),
    (45, 76, 0.14, 0.26),
    (46, 81, 0.25, -0.22),
    (47, 78, 0.13, -0.16),
    (47.5, 76, 0.13, -0.08),
    (48, 74, 0.22, 0.26),
    (49, 71, 0.14, -0.03),
    (50, 74, 0.16, -0.31),
    (51, 76, 0.19, 0.12),
    (52, 69, 0.18, 0.2),
    (53, 66, 0.1, -0.23),
    (54, 62, 0.18, -0.08),
    (55.5, 69, 0.115, -0.26),
    (56, 71, 0.13, 0.21),
    (57.5, 76, 0.135, -0.16),
    (58, 74, 0.16, 0.25),
    (60, 69, 0.12, -0.2),
    (61.5, 66, 0.1, 0.14),
    (62, 62, 0.17, 0.12),
]:
    key(b, m, v, p)
for b, m, v, p in [
    (7.5, 86, 0.07, 0.46),
    (11.5, 81, 0.1, 0.32),
    (14.5, 86, 0.12, -0.41),
    (18, 81, 0.13, 0.31),
    (21.0, 86, 0.11, 0.34),
    (23, 93, 0.09, 0.34),
    (27.5, 86, 0.47, 0),
    (32, 81, 0.12, 0.19),
    (35, 86, 0.12, 0.43),
    (37, 83, 0.12, -0.32),
    (46, 86, 0.15, 0.3),
    (48.5, 81, 0.12, -0.32),
    (51.5, 88, 0.1, -0.2),
    (54, 86, 0.2, 0.2),
    (63, 86, 0.33, 0),
]:
    key(b, m, v, p, "glass", 0.75)
chords = [
    (4, 38, 57, 66),
    (8, 35, 54, 62),
    (12, 31, 59, 66),
    (16, 33, 57, 64),
    (18, 35, 54, 62),
    (22, 31, 59, 66),
    (26, 33, 57, 64),
    (28, 35, 54, 62),
    (32, 31, 59, 62),
    (36, 38, 57, 66),
    (40, 35, 54, 62),
    (42, 31, 55, 59),
    (44, 33, 57, 64),
    (46, 38, 57, 66),
    (50, 31, 59, 62),
    (52, 33, 57, 64),
    (54, 35, 54, 62),
    (58, 31, 59, 66),
    (60, 33, 57, 64),
    (62, 38, 57, 62),
]
for i, (b, lo, mi, hi) in enumerate(chords):
    d = ((chords[i + 1][0] if i + 1 < len(chords) else 65) - b) * beat
    loud = 1 if b < 40 else (1.22 if b < 54 else 0.78)
    key(b, lo, 0.208 * loud, -0.06, "pluck", 0.23)
    for k, m in enumerate((lo + 12, mi, hi)):
        bow(m, d + 1.1, 0.079 * loud * (1 - k * 0.17), b - 0.26, [-0.08, -0.28, 0.31][k])
    if b not in (26, 60, 62):
        for j in range(int(d / beat * 2) - 1):
            key(
                b + 0.5 + j * 0.5,
                [lo + 19, mi, hi, mi][j % 4],
                (0.072 if j % 2 == 0 else 0.036) * loud,
                (-1) ** j * 0.48,
            )
for b in range(18, 54):
    if 26 <= b < 32:
        continue
    if b % 2 == 0:
        key(b, 34, 0.125 if b < 40 else 0.21, 0, "bass", 0.14)
    key(b + 0.5, 88, 0.035, -0.36 if b % 2 else 0.4, "hat", 0.25)
for j in range(16):
    key(42 + j * 0.25, 35 + (j % 4), 0.04 + 0.007 * j, 0, "bass", 0.25)
# surf made of the sample's spray, stretched and layered
for b, d, vol, rev in [
    (3.91, 1.4, 0.045, True),
    (17.95, 1.48, 0.065, True),
    (32, 1.2, 0.05, True),
    (44, 3.6, 0.166, True),
    (44, 4.7, 0.146, False),
    (54, 2, 0.08, True),
    (54, 1.8, 0.072, False),
]:
    for side in [-1, 1]:
        arr = np.zeros(round(R * d))
        for k in range(int(d * 160)):
            ix = rng.integers(0, len(arr))
            a = res(drop[90:1250], rng.uniform(0.085, 0.55), 0.25)
            a = filt(a, 355 / (rng.uniform(1, 2)), "highpass") * np.hanning(len(a))
            a = np.diff(a, prepend=0)
            n = min(len(a), len(arr) - ix)
            arr[ix : ix + n] += norm(a[:n]) * rng.uniform(0.1, 1) * (1 if k % 2 else -1)
        u = np.arange(len(arr)) / len(arr)
        a = norm(filt(arr, 3300)) * np.exp(-4 * u) * (1 - np.exp(-u * 28))
        play(a[::-1] if rev else a, b * beat - d if rev else b * beat, vol, 0.8 * side, 0.58)
for side in range(2):
    u = tm(3.85)
    ir = filt(rng.normal(size=len(u)), 5300) * np.exp(-u * 1.9) * np.minimum(1, u / 0.045)
    ir = ir / np.linalg.norm(ir) * 0.47
    for sec, v in [(0.047, 0.23), (0.16, 0.20), (0.5, 0.24), (0.8333, 0.105)]:
        ir[round(R * (sec + 0.012 * side))] += v
    mix[:, side] += fftconvolve(sends[:, side], ir)[:N]
mix = filt(mix, 36, "highpass")
mix *= np.clip((L - tm(L)) / 0.94, 0, 1)[:, None]
save("score", 0.9 * norm(np.tanh(mix * 1.43)))
