"""Cut the two ends of the 97.8-second Suno performance to a 66-second film."""

import subprocess as sp

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
from beijing.synth import R, arc
from beijing.mix import space
from media import FF, PCM, meter

from locations import BUILD

raw = sp.check_output([*FF, "-i", BUILD / "Suno-B.m4a", "-vn", *PCM, "-"])
take = np.frombuffer(raw, dtype="<f4").reshape(-1, 2)
if abs(len(take) / R - 97.8) >= 0.04:
    raise ValueError(
        "剪辑表对应 97.8 秒原曲。自选音乐请导出 66 秒的配乐并设置 SUZHOU_SCORE。"
    )
bed = np.zeros((66 * R, 2))


def place(at, start, end, inside, outside, level, ring=False):
    a = round(at * R)
    b = round(start * R)
    y = take[b : round(end * R)].copy()
    t = np.arange(len(y)) / R
    y *= (arc(t / inside) * arc((t[-1] - t) / outside) * 10 ** (level / 20))[:, None]
    if ring:
        tail = y[-R * 2 :].copy()
        padded = np.zeros((R * 4, 2))
        padded[: R * 2] = tail * arc(t[: R * 2, None] / 0.94)
        echo = space(np.random.default_rng(754), padded, 2.72, 0.88, 0.06) - padded
        bed[a + len(y) - 2 * R : a + len(y) + 2 * R] += echo
    bed[a : a + len(y)] += y


place(2.49, 0, 30.18, 0.073, 1.73, -1.7, True)
place(35.68, 68.56, 97.8, 1.12, 0.25, -1.7)
t = np.arange(len(bed)) / R
adjust = np.interp(
    t,
    [0, 6, 10, 15, 19, 23, 26, 30, 35, 42, 46, 49, 51, 54, 58, 61, 66],
    [0, 0, -0.2, -0.3, -1.8, -1.3, -0.2, 0.5, 0, 0, -0.2, -0.8, -0.8, 0, 0.3, 1.1, 0.7],
)
bed *= 10 ** (adjust[:, None] / 20)
# Leave transient headroom for the impacts using a short smoothed gain envelope.
peaks = abs(bed).max(axis=1).reshape(-1, 48).max(axis=1)
env = maximum_filter1d(peaks, 73)
gain = gaussian_filter1d(np.minimum(0.58 / (env + 1e-6), 1), 10)
bed *= np.repeat(gain, 48)[:, None]
wavfile.write(BUILD / "score.wav", R, bed.astype("float32"))
print("Score", meter(bed))
