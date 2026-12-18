"""The two 48 kHz effects passes behind the released 72-second mix."""

from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess as sp
import numpy as np
from scipy import signal
from media import meter
from pyro import events
from runner import gliding
from walk import walker

R = 48000
n = R * 72
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
recordings = json.loads((HERE / "sources/foley.json").read_text(encoding="utf-8"))


def ramp(seconds, attack, release):
    N = int(round(seconds * R))
    x = np.ones(N)
    for r, f in [(attack, 1), (release, -1)]:
        k = min(int(R * r), N)
        if k:
            x[::f][:k] *= np.sin(np.arange(k) / k * np.pi / 2) ** 2
    return x


def norm(x):
    return x / (abs(x).max() + 1e-9)


def add(stem, x, t, v, p=0):
    a = int(t * R)
    b = min(n, a + len(x))
    if b <= a:
        return
    stem[a:b, 0] += x[: b - a] * v * np.sqrt(1 - p)
    stem[a:b, 1] += x[: b - a] * v * np.sqrt(1 + p)


@lru_cache(None)
def fieldclip(key):
    meta = recordings[str(key)]
    source = ROOT / meta["file"]
    if hashlib.sha256(source.read_bytes()).hexdigest() != meta["sha256"]:
        raise ValueError(f"录音校验值不符 {source}")
    data = sp.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            source,
            "-ac",
            "1",
            "-ar",
            str(R),
            "-t",
            "10",
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(data, np.float32)


def room(stem, wet, tail, rng):
    for channel in (0, 1):
        u = np.arange(int(tail * R)) / R
        impulse = rng.normal(size=len(u)) * np.exp(-6.2 * u / tail)
        impulse[: int(0.023 * R)] = 0
        impulse = signal.sosfilt(signal.butter(2, 5300, fs=R, output="sos"), impulse)
        impulse /= np.linalg.norm(impulse)
        stem[:, channel] += wet * signal.oaconvolve(stem[:, channel], impulse)[:n]


def foley(revised):
    fx = np.zeros((n, 2))
    # Keep the original ambience seed. The first pass used 58 random step
    # offsets and 2 instrument offsets before constructing the room impulse.
    ambience = np.random.default_rng(671)
    ambience.random(60)
    used = set()

    def play(key, start, end, t, gain, p=0, speed=1, cut=8200, fade=0.05, attack=0.007):
        used.add(str(key))
        x = fieldclip(key)[int(R * start) : int(R * end)].astype(float)
        x = np.interp(np.arange(0, len(x) - 1, speed), np.arange(len(x)), x)
        x = signal.sosfilt(signal.butter(2, [88, cut], btype="band", fs=R, output="sos"), x)
        x = norm(x * ramp(len(x) / R, attack, fade))
        add(fx, x, t, gain, p)

    # The earlier mix supplies the reference gain for the entrance crossfade.
    for when, vol in [(0.48, 1)] + ([] if revised else [(44.1, 0.31)]):
        for t, g, b in [(when, 0.178, 0.81), (when + 0.76, 0.193, 0.72)]:
            play(
                177222,
                0,
                0.329,
                t - 0.046,
                vol * g * (0.72 if when > 43 else 1),
                -0.07,
                b,
                8050,
                0.06,
                0.002,
            )
            play(
                624163,
                0.018,
                0.406,
                t - 0.019,
                vol * g * 0.83 * (0.24 if when > 43 else 1),
                0.12,
                b,
                8400,
                0.13,
                0.002,
            )
    play(209818, 0.954, 2.092, 1.21, 0.109, 0.13, 0.79, 3900, 0.34, 0.021)
    play(390005, 0.465, 2.39, 1.86, 0.079, -0.1, 0.75, 6600, 0.58, 0.043)
    play(524524, 0.51, 2.51, 2.91, 0.048, 0.29, 0.7, 6170, 0.7, 0.18)
    play(347020, 6.8, 9.88, 1.96, 0.028, 0.06, 0.89, 2700, 0.76, 0.69)
    play(718116, 1.24, 4.25, 2.51, 0.048, -0.16, 0.95, 3800, 0.45, 0.56)
    for t in [5.93, 8.81, 12.35] + ([] if revised else [43.83, 46.24]):
        play(840192, 0.119, 1.066, t, 0.049 * 0.7, 0.11, 0.94, 5900, 0.12, 0.035)
    play(347020, 0.13, 6, 10.67, 0.052, -0.19, 0.93, 3560, 0.67, 1.04)
    play(351277, 0.16, 5.2, 12.41, 0.036, 0.19, 0.94, 6440, 0.67, 0.88)
    play(547519, 0.17, 1.99, 15.04, 0.033, 0.29, 0.82, 6910, 0.49, 0.52)
    play(624163, 0.07, 0.341, 17.083, 0.078, -0.13, 1.41, 6820, 0.044, 0.015)
    play(721936, 1.32, 1.64, 17.14, 0.059, 0.13, 0.93, 5500, 0.104, 0.017)
    play(701283, 0.78, 2.23, 20.07, 0.058, -0.2, 0.89, 6800, 0.19, 0.037)
    play(701283, 0.05, 2.26, 20.94, 0.094, 0.12, 0.95, 7100, 0.28, 0.058)
    for t, p in [(21.94, -0.21), (22.37, 0.02), (22.89, 0.23), (23.77, 0.36)]:
        play(389633, 0.047, 0.477, t, 0.054, p, 0.86, 5180, 0.084, 0.053)
    play(347020, 1.37, 7.16, 25.13, 0.028, 0.16, 1.03, 2250, 0.73, 0.88)
    play(177222, 0.029, 0.169, 31.48, 0.094, 0.13, 1.39, 3010, 0.059, 0.003)
    play(721936, 0.922, 1.27, 31.46, 0.033, -0.17, 1.2, 5280, 0.071, 0.013)
    play(701274, 0.082, 5.77, 32.9, 0.037, -0.13, 0.91, 1934, 0.96, 0.54)
    play(232136, 0.136, 3.122, 34.35, 0.038, 0.19, 0.76, 1370, 0.92, 0.68)
    play(347020, 6.11, 9.97, 40.33, 0.048, 0.12, 0.95, 3100, 0.71, 0.52)
    play(347020, 0.18, 3.52, 45.85, 0.034 * 0.58, -0.18, 0.91, 2800, 0.57, 0.69)
    for t, pan in [(2.32, -0.17), (3.82, 0.23)]:
        play(840192, 0.32, 0.649, t, 0.034, pan, 0.68, 2600, 0.147, 0.055)
        play(718116, 0.97, 1.32, t + 0.11, 0.025, pan, 0.83, 1550, 0.15, 0.042)
    steps = [(0.025, 0.48), (0.9, 1.22), (1.32, 1.69), (2.74, 3.05), (3.24, 3.76)]
    rng = np.random.default_rng(774)
    for girl in (True, False):
        j = 0 if girl else 2
        for t1, t2 in [(13.5, 16.5), (19.5, 25.5), (25.5, 30), (40.5, 43.5)]:
            phase = walker(t1, girl)[3] * 2
            for i in range(round(t1 * 48) + 1, round(t2 * 48)):
                t = i / 48
                nxt = walker(t, girl)[3] * 2
                if int(nxt) > int(phase):
                    gain = (0.033 if t > 40 else (0.024 if t < 25.5 else 0.033)) * (
                        1 if girl else 0.74
                    )
                    play(
                        721936,
                        *steps[j % 5],
                        t - 0.021,
                        gain,
                        (-0.15 if girl else 0.18),
                        rng.uniform(1.03, 1.13) if girl else rng.uniform(0.92, 1.01),
                        5320,
                        0.081,
                        0.024,
                    )
                    j += 1
                phase = nxt
    if revised:
        # Sliding sound leads the reverse angle. No repeated impacts or card foley.
        play(347020, 6.08, 9.22, 42.80, 0.029, -0.06, 0.95, 2330, 0.91, 0.55)
        for t0, v in [(43.23, 0.85), (45.51, 0.72), (47.38, 0.73)]:
            play(718116, 1.37, 2.87, t0, 0.033 * v, -0.48, 1.18, 2740, 0.62, 0.47)
            play(593623, 0.035, 0.715, t0 + 0.97, 0.026 * v, 0.03, 0.87, 4190, 0.225, 0.18)
            play(718116, 2.14, 3.24, t0 + 1.24, 0.028 * v, 0.49, 1.15, 3070, 0.39, 0.21)
    # Let the start of the run sound like an advancing sled, not a hard brake.
    play(718116, 1.19, 2.82, 49.84, 0.041, 0.1, 1.12, 3370, 0.45, 0.32)
    play(593623, 0.05, 0.71, 51.83, 0.033, -0.24, 0.87, 5200, 0.247, 0.17)
    play(718116, 1.47, 8.55, 51.32, 0.049, -0.06, 0.916, 3570, 0.94, 0.48)
    play(420392, 1.94, 2.87, 59.05, 0.035, 0.08, 0.91, 3210, 0.287, 0.203)
    for k, (t, x, y, rad, col, kind) in enumerate(events):
        p = (x - 800) / 1600
        play(
            774236,
            0.01,
            2.96,
            t + 0.143,
            [0.138, 0.121, 0.093, 0.076][k],
            p,
            [0.64, 0.75, 0.81, 0.71][k],
            4710,
            0.67,
            0.002,
        )
        play(
            774236,
            0.013,
            2.18,
            t + 0.348 + 0.023 * k,
            0.024,
            -p * 0.8,
            0.57 + 0.027 * k,
            1324,
            0.51,
            0.024,
        )
    tm = np.arange(52.5, 60, 1 / 480)
    mark = np.array([gliding(t) for t in tm])
    for j in range(1, 16, 2):
        if j * 7.5 + 2.44 > mark[-1]:
            break
        t = np.interp(j * 7.5 + 2.44, mark, tm)
        play(
            389633,
            0.105,
            0.46,
            t - 0.18,
            0.018,
            (-1) ** (j // 2) * 0.34,
            0.97 - 0.017 * j,
            2930,
            0.128,
            0.113,
        )

    if used != set(recordings):
        raise ValueError(f"素材清单与采样不一致 {used ^ set(recordings)}")
    room(fx, 0.094, 0.675, ambience)
    f = fx * ramp(72, 0.03, 1.54)[:, None]
    lv, _ = meter(f)
    x = 0.66 * np.tanh(f * 10 ** ((-23.7 - lv) / 20) / 0.66)
    level, peak = meter(x)
    x *= 10 ** (min(-23.7 - level, -4.55 - peak) / 20)
    return x.astype("<f4")
