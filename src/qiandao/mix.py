"""Rebuild the 60 second soundtrack from the score and distinct, frame-timed sounds."""

import numpy as np
from drop import R, drop
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter, sosfilt
from timeline import BUILD

n = 60 * R
t = np.arange(n) / R


def ramp(x, a, b):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def win(a, b, c, d):
    return ramp(t, a, b) * ramp(t, d, c)


def filt(x, f, mode="lowpass", order=2):
    return sosfilt(butter(order, f, fs=R, btype=mode, output="sos"), x, axis=0)


def stereo(x):
    return x[:, None]


with np.load(BUILD / "tone.npz") as tone:
    music, send = tone["dry"], tone["send"]
immersed = win(13.83, 15.19, 25.96, 27.54)
music -= 0.19 * filt(music, 224)
music += stereo(immersed) * (0.95 * filt(music, 714) - music)
music *= stereo(1 - 0.066 * win(9.67, 11.88, 13.86, 14.76) - 0.082 * win(41.1, 42.4, 46.11, 47.65))
details = np.zeros_like(music)


def sound(start, rate, gain, pan, span=0.36, wet=0.33, offset=0.0, rise=0.0, cutoff=3200):
    i = round(R * start)
    u = np.arange(round(span * R)) / R
    pos = (offset + rate * (u + rise * (u + 0.038 * np.expm1(-u / 0.038)))) * R
    y = np.interp(pos, np.arange(len(drop)), drop, right=0)
    # Each cue ends at zero. The very first and last impacts keep the original onset.
    if offset:
        y *= ramp(u, 0, 0.009)
        y /= np.max(abs(y))
    y *= ramp(u, span, span * (0.16 if offset else 0.57))
    if cutoff:
        y = filt(y, cutoff)
    part = stereo(y * gain) * np.sqrt([1 - pan, 1 + pan])
    details[i : i + len(part)] += part
    send[i : i + len(part)] += wet * part


# Quiet until frame 32. Separate the impact and the two returning drops.
sound(32 / 24, 1, 0.193, -0.09, 0.85, 0.51, cutoff=0)
sound(1.607, 0.70, 0.037, 0.22, 0.33, 0.4)
sound(1.942, 0.83, 0.052, -0.26, 0.41, 0.48)
# A few distinct ripples follow the boat. No continuous spray, wheel or wind beds.
for s, r, p in [
    (7.37, 0.87, 0.35),
    (8.18, 1.23, 0.44),
    (9.19, 0.72, -0.57),
    (10.59, 0.82, -0.27),
    (11.42, 0.72, -0.13),
    (12.65, 1.08, 0.24),
    (13.6, 0.89, 0.3),
]:
    sound(s, r, 0.032, p, 0.245)
# Short pitch sweeps as the camera crosses the surface, followed by spaced bubbles.
for s, r, p in [
    (14.42, 0.31, 0.42),
    (14.58, 0.45, 0.44),
    (14.91, 0.33, 0.32),
    (15.3, 0.56, -0.33),
    (15.45, 0.46, -0.36),
    (16.46, 0.29, 0.08),
    (17.64, 0.42, 0.43),
    (17.8, 0.31, 0.46),
    (18.68, 0.33, -0.6),
    (19.48, 0.41, -0.22),
    (19.65, 0.46, -0.25),
]:
    sound(s, r, 0.048, p, 0.184, 0.40, rise=0.48, cutoff=1650)
for s, r, p in [
    (20.3, 0.52, -0.3),
    (21.18, 0.75, 0.39),
    (22.08, 0.375, 0.14),
    (23.41, 0.50, -0.2),
    (25.06, 0.66, 0.32),
    (25.83, 0.78, -0.08),
]:
    sound(s, r, 0.043, p, 0.34, 0.84, cutoff=1450)
    sound(s + 0.175, r * 0.997, 0.012, -p, 0.31, 0.55, cutoff=1250)
for s, r, p in [
    (26.7, 0.84, -0.24),
    (27.08, 1, 0.15),
    (33.11, 1, 0.31),
    (34.18, 0.75, -0.29),
    (34.78, 0.66, -0.17),
    (35.6, 1.17, 0.17),
    (42.18, 0.66, -0.42),
    (43.55, 0.78, -0.24),
    (44.67, 0.93, 0.09),
    (46.11, 0.8, 0.3),
    (49.61, 1.14, -0.42),
    (50.36, 0.84, 0.23),
    (52.68, 0.69, 0.39),
    (53.84, 1.14, 0.36),
    (54.68, 0.91, -0.22),
    (56.58, 0.83, -0.51),
]:
    sound(s, r, 0.029, p, 0.30, 0.53)
# Two small bells made of the droplet's tonal decay, without the wheel's ticks.
for s, v in [(37.63, 0.05), (53.842, 0.038)]:
    for ratio, amp in [(1, 1), (1.5, 0.29), (2, 0.11)]:
        sound(s, ratio, amp * v, -0.28, 0.68, 0.52, offset=0.087)
sound(58, 1, 0.184, 0.075, 0.85, 0.52, cutoff=0)
sound(58.26, 0.74, 0.032, -0.32, 0.36, 0.45)
sound(58.53, 0.89, 0.014, 0.24, 0.31, 0.44)

# A handful of discrete, damped reflections replace the previous noise impulse.
# The same loop sends music and cues into the room without carrying old ambience.
space = np.zeros_like(music)
for under in [False, True]:
    x = filt(send * stereo(immersed if under else 1 - immersed), 1090 if under else 2640)
    for k, (dt, gain) in enumerate(
        [
            (0.057, 0.225),
            (0.104, 0.18),
            (0.17, 0.149),
            (0.246, 0.114),
            (0.341, 0.092),
            (0.484, 0.076),
            (0.629, 0.055),
            (0.764, 0.044),
            (0.907, 0.031),
            (1.19, 0.021),
        ]
    ):
        for ch in (0, 1):
            lag = round(R * (dt + (0.009 if (ch + k) % 2 else 0)) * (1.42 if under else 1.0))
            space[lag:, ch] += (gain * (1.28 if under else 1.0)) * (
                0.76 * x[:-lag, ch] + 0.24 * x[:-lag, 1 - ch]
            )

mix = filt(music + details + space, 37, "highpass")
mix *= stereo(ramp(t, 59.99, 58.89))
# Gentle phrase dynamics. No noise gate or makeup gain during silence.
level = np.sqrt(np.mean(mix.reshape(-1, 480, 2) ** 2, axis=(1, 2)))
db = np.maximum(0, 20 * np.log10(np.maximum(gaussian_filter1d(level, 12), 0.0001) / 0.076))
g = np.interp(t, np.arange(len(level)) * 0.01 + 0.005, 10 ** (-db * 0.37 / 20))
mix *= stereo(
    g
    * (
        1
        - 0.17 * win(14.77, 18.61, 24.44, 26.71)
        - 0.038 * win(27.18, 28.5, 31.62, 33.04)
        - 0.046 * win(0.2, 1.15, 55.8, 57.81)
    )
)
mix = mix * 1.65
assert abs(mix).max() < 0.95
assert np.count_nonzero(mix[:64000]) == 0
print(
    "peak",
    abs(mix).max(),
    "rms by second",
    np.round(10 * np.log10(1e-12 + np.mean(mix.reshape(60, -1) ** 2, axis=1)), 1),
)
wavfile.write(BUILD / "mix.wav", R, mix.astype("float32"))
