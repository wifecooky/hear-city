"""Shared oscillator, spatial placement and drum resonances, at 48 kHz."""

import numpy as np
from numpy import exp, sin
from scipy import signal

from .timeline import SAMPLE_RATE as R
from .timeline import SECONDS

tau = np.pi * 2


def time(d):
    return np.arange(round(d * R)) / R


def track():
    return np.zeros((SECONDS * R, 2), np.float32)


def arc(x):
    v = np.clip(x, 0, 1)
    return v * v * (3 - 2 * v)


def freq(n):
    return 440 * 2 ** ((n - 69) / 12)


def tone(hz):
    return tau / R * np.cumsum(hz)


def place(dst, start, y, level, p=0.0):
    ix = round(start * R)
    end = min(len(dst), ix + len(y))
    if end <= 0 or ix >= len(dst):
        return
    p = np.clip(p, -1, 1)
    q = np.pi * 0.25 * (p + 1)
    sl = slice(max(0, -ix), end - ix)
    s = np.s_[max(ix, 0) : end]
    dst[s, 0] += (np.cos(q) * y)[sl] * level
    dst[s, 1] += (sin(q) * y)[sl] * level


def band(y, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo, hi], "bandpass", fs=R, output="sos"), y, axis=0)


def air(rng, t, a, b):
    y = band(rng.normal(0, 1, len(t)), a, b, 3)
    return y / np.std(y)


def drum(rng, dst, at, f, v, p=0, life=1):
    t = time(2 * life)
    phase = tau * f * (t + 0.012 * (1 - exp(-33 * t)) + 0.0027 * (1 - exp(-188 * t)))
    y = sum(
        a * sin(phase * h) * exp(-t / (k * life))
        for h, a, k in [
            (1, 1, 0.409),
            (1.452, 0.54, 0.255),
            (1.723, 0.24, 0.237),
            (2.16, 0.29, 0.183),
            (2.86, 0.27, 0.102),
            (3.24, 0.134, 0.078),
            (4.04, 0.16, 0.072),
            (5.89, 0.102, 0.05),
        ]
    )
    y += 0.083 * air(rng, t, 125, 926) * exp(-t / 0.041) + 0.054 * air(rng, t, 1020, 2410) * exp(
        -t / 0.014
    )
    place(dst, at, y * arc(t / 0.004) * arc((2 * life - t) / 0.24), v, p)
