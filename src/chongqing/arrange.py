"""Keep the original Suno recording at native speed. Give the elevator bell one second alone."""

import subprocess as sp

import numpy as np
from media import FF, PCM, guard
from media import RATE as R
from scipy.io import wavfile as wav
from scipy.ndimage import gaussian_filter1d, maximum_filter1d

from locations import BUILD
from sound import axis, env


def score():
    song = BUILD / "Suno-B.m4a"
    pcm = sp.check_output([*FF, "-i", song, "-map", "0:a:0", "-t", "76", *PCM, "-"])
    data = np.frombuffer(pcm, dtype="<f4").reshape(-1, 2)
    if abs(len(data) / R - 74.77) > 0.12:
        raise ValueError(
            "这条剪辑曲线对应约 74.77 秒的 Suno B 原曲。其他配乐请先对齐到 75 秒，再用 CHONGQING_SCORE 指定文件。"
        )
    t = axis(75)
    x = np.zeros((len(t), 2))
    x[R:] = data[: len(t) - R]
    points = np.array(
        [
            (0, 0),
            (1, 1),
            (3, 1),
            (6, 0),
            (7.5, -1),
            (11, 0),
            (15, -0.75),
            (17, -2.8),
            (22, -2),
            (24, -0.6),
            (25.58, -2.6),
            (26.8, -3.1),
            (29.6, -3.1),
            (32, -1.6),
            (34.28, -4.74),
            (35.3, -4.8),
            (37, 0.23),
            (40, 0.99),
            (42, -1),
            (42.81, -2.14),
            (43.24, -0.34),
            (47, 0),
            (49, -0.63),
            (53, 0),
            (54.5, 0.31),
            (58, 1.18),
            (61, 0.16),
            (63.3, 0.3),
            (64.41, -3.8),
            (66.1, -3.5),
            (67.7, 0),
            (70, 1),
            (73, 1),
            (74.29, 0.2),
            (74.95, -48),
            (75, -80),
        ]
    )
    g = np.interp(t, *points.T)
    x *= (env(t, 0.04, 0.73) * 10 ** (g / 20))[:, None]
    # Local transient restraint, common gain for the stereo pair
    peaks = np.max(abs(x).reshape(-1, 48, 2), axis=(1, 2))
    g = np.minimum(1, 0.621 / np.maximum(0.000001, maximum_filter1d(peaks, 109)))
    x *= np.repeat(gaussian_filter1d(g, 15), 48)[:, None]
    wav.write(BUILD / "score.wav", R, x.astype("float32"))


if __name__ == "__main__":
    guard(score)
