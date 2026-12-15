"""Isolate the tonal part of the original synthesized water drop, before any layering."""

from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

R, original = wavfile.read(Path("../assets/drop.wav"))
assert R == 48000 and original.shape == (40800,)
t = np.arange(len(original)) / R


def pop(f1, f2, tau, st, dec, amp):
    u = np.maximum(t - st, 0)
    return (
        amp
        * (1 - np.exp(-u / 0.00165))
        * np.exp(-u / dec)
        * np.sin(2 * np.pi * (f2 * u + (f1 - f2) * tau * (1 - np.exp(-u / tau))))
    )


# music.py created this WAV. Verify its exact decomposition before removing spray.
ring = (
    pop(378, 205, 0.014, 0, 0.012, 0.58)
    + pop(768, 1236, 0.012, 0.009, 0.032, 0.72)
    + pop(970, 1174.66, 0.018, 0.013, 0.133, 0.35)
    + pop(1040, 2349, 0.008, 0.011, 0.056, 0.082)
    + pop(2000, 3320, 0.007, 0.048, 0.016, 0.075)
)
hiss = sosfilt(
    butter(2, [520, 8200], btype="bandpass", fs=R, output="sos"),
    np.random.default_rng(786).standard_normal(len(t)),
)
spray = 0.13 * hiss * (1 - np.exp(-t / 0.001)) * (np.exp(-t / 0.009) + 0.12 * np.exp(-t / 0.092))
scale = np.max(abs(ring + spray))
assert np.array_equal(np.int16((ring + spray) / scale * 32766), original)
drop = ring / scale
drop[-1200:] *= np.cos(np.linspace(0, np.pi * 0.5, 1200)) ** 2
