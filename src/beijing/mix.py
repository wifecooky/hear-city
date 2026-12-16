"""Synthesize three dry stems, then render the stereo room and final master."""

import re
import subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from numpy import exp
from scipy import ndimage, signal
from scipy.io import wavfile

from .foley import Foley
from .orchestra import Orchestra
from .synth import arc, band, time
from .timeline import AUDIO, CUTS, FPS, NAMES, SECONDS
from .timeline import SAMPLE_RATE as R

T = time(SECONDS)


def stems():
    music = Orchestra().compose()
    whistles, foley = Foley().perform()
    for name, samples in [("music", music), ("whistles", whistles), ("foley", foley)]:
        wavfile.write(AUDIO / f"{name}.wav", R, samples)
    excerpt = whistles[: 3 * R]
    wavfile.write(AUDIO / "first-whistle.wav", R, np.int16(26000 * excerpt / np.max(abs(excerpt))))
    return music, whistles, foley


def db(n):
    return 10 ** (n / 20)


def eq(x, lo, hi):
    return band(x, lo, hi, 2)


def gain(knots):
    t, v = np.array(knots).T
    return db(np.interp(T, t, v))[:, None]


def space(rng, y, rt, mix, early):
    # Two independent impulse responses. Convolution only reverberates
    # the performed notes and cues; silence at the input stays silent.
    out = np.zeros_like(y)
    t = time(rt * 1.22)
    x = 0.19 * y[:, ::-1] + 0.81 * y
    for j in (0, 1):
        z = rng.normal(size=len(t))
        pre = early * (1 + 0.16 * j)
        e = arc((t - pre) / 0.045)
        first = eq(z, 119, 5560) * e * exp(-10.5 * t / rt)
        tail = eq(z, 173, 2470) * e * exp(-6.51 * t / rt)
        ir = first * 0.58 + tail
        # Energy calibration at 500 Hz using the early reflection field.
        ir = ir / np.linalg.norm(ir) * 0.354
        for dt, s in [
            (pre, 0.345),
            (pre + 0.022 + j * 0.013, 0.218),
            (pre + 0.061 - j * 0.008, -0.171),
            (pre + 0.085 + j * 0.019, 0.143),
        ]:
            ir[round(dt * R)] += s
        out[:, j] = signal.oaconvolve(x[:, j], ir, mode="full")[: len(y)]
    return y + out * mix


def meter(x, scratch):
    wavfile.write(scratch, R, x.astype("float32"))
    result = sp.run(
        [
            "ffmpeg",
            "-nostdin",
            "-nostats",
            "-hide_banner",
            "-i",
            scratch,
            "-af",
            "ebur128=framelog=verbose:peak=true",
            "-f",
            "null",
            "-",
        ],
        stderr=sp.PIPE,
        check=True,
    ).stderr.decode()
    return float(re.findall(r"I:\s+([-0-9.]+) LUFS", result)[-1]), float(
        re.findall(r"Peak:\s+([-0-9.]+) dBFS", result)[-1]
    )


def graphic(y):
    return np.sqrt(np.mean(y**2) + 1.0e-12)


def env(y):
    u = np.mean(y.reshape(-1, 480, 2) ** 2, axis=(1, 2))
    return 10 * np.log10(ndimage.gaussian_filter1d(u, 11) + 1e-9)


def automate(y, v):
    return y * db(np.interp(T, np.arange(len(v)) * 0.01 + 0.005, v))[:, None]


def mixdown(music, whistles, foley, scratch):
    rng = np.random.default_rng(22324)
    music = music * gain(
        [
            (0, 0),
            (6, 0),
            (9, 0),
            (11.45, -1.25),
            (12.1, -1.25),
            (13.25, 0.19),
            (16.6, 0.27),
            (17.8, -0.86),
            (18.6, -0.67),
            (20, -0.79),
            (23, -0.79),
            (25.46, -0.76),
            (28, 0.1),
            (31.7, -1.31),
            (33.2, -1.34),
            (35, -0.1),
            (37.7, -1.14),
            (39, -0.6),
            (40.3, -0.37),
            (41.1, 0.31),
            (42.7, -0.31),
            (43.12, -1.5),
            (44, -0.16),
            (46, -0.69),
            (49, -0.31),
            (51, 0),
            (53, 0.75),
            (55, 0.53),
            (58, 0),
        ]
    )
    score = space(rng, eq(music, 35, 7210), 2.27, 0.46, 0.031)
    call = whistles * gain(
        [
            (0, 1.55),
            (2, 1.55),
            (3, 0.55),
            (6, 0.6),
            (7, 1.4),
            (10, 1.65),
            (15, 0.12),
            (19, 0.1),
            (24, 1.68),
            (32, 2.03),
            (35, 1.7),
            (47, -0.54),
            (50.06, -0.09),
            (50.7, 1.29),
            (52, 1.18),
        ]
    )
    call = space(rng, eq(call, 165, 3960), 1.19, 0.39, 0.038)
    location = foley * gain(
        [
            (0, 3.1),
            (6, 3.1),
            (8, 3.8),
            (10, 2.16),
            (11, 1.48),
            (12.25, 1.09),
            (13.15, 2.74),
            (17, 2),
            (18, 1.62),
            (20, 1),
            (25, 4.4),
            (30, 4.6),
            (33, 4.25),
            (35.98, 2.19),
            (41, 2.27),
            (42.47, 3.23),
            (43.02, -0.9),
            (43.7, -0.78),
            (44.38, 3.5),
            (45.86, 1.27),
            (46, -0.93),
            (49, -0.93),
            (50.44, 1.32),
            (51.7, 2.03),
            (52.49, 2.03),
        ]
    )
    location = space(rng, eq(location, 35, 6350), 1.08, 0.324, 0.018)
    y = score + call + location
    # Modest linked compression on a 220 ms moving window, then a
    # short look-ahead safety limiter. No upward gain in the silent gaps.
    env_db = env(y)
    ride = ndimage.gaussian_filter1d(-np.maximum(0, env_db + 24) * 0.38, 15)
    y = automate(y, ride)
    y *= arc(T / 0.04)[:, None] * arc((59.975 - T) / 1.13)[:, None]
    y = eq(y, 32, 17900)
    goal = -17.35
    initial, _ = meter(y, scratch)
    y *= db(goal - initial)
    raw = np.max(abs(y), axis=1).reshape(-1, 48).max(1)
    peak = ndimage.maximum_filter1d(raw, 27)
    cut = np.minimum(0, -1.64 - 20 * np.log10(peak + 1e-10))
    y *= db(
        np.interp(T, np.arange(len(peak)) * 0.001 + 0.0005, ndimage.gaussian_filter1d(cut, 3.9))
    )[:, None]
    loud, true = meter(y, scratch)
    if true > -0.97:
        y *= db(-1.08 - true)
        loud, true = meter(y, scratch)
    print(
        "final", (loud, true), "limiter", round(cut.min(), 2), "correlation", np.corrcoef(y.T)[0, 1]
    )
    print("shot           score  call   cue    mix    peak")
    for key, a, b in zip(NAMES, CUTS, CUTS[1:]):
        s = slice(R * a // FPS, R * b // FPS)
        print(
            "%-14s" % key,
            *["%5.1f" % (20 * np.log10(graphic(k[s]))) for k in [score, call, location, y]],
            "%5.2f" % (20 * np.log10(abs(y[s]).max())),
        )
    print("one-second RMS", np.round(10 * np.log10(np.mean(y.reshape(60, -1) ** 2, axis=1)), 1))
    if true > -0.9 or not np.all(np.isfinite(y)):
        raise ValueError("Invalid audio levels in the master")


if __name__ == "__main__":
    AUDIO.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=AUDIO) as folder:
        scratch = Path(folder) / "mix.wav"
        mixdown(*stems(), scratch)
        scratch.replace(AUDIO / "mix.wav")
