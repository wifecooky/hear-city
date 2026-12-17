"""Offline guide for the fixed 65-second porcelain story. No voices or music."""

from pathlib import Path
from math import pi
import wave
import json
import numpy as np

HZ = 48000


def guide(folder):
    plan = json.loads((folder / "film.json").read_text())
    if [row["seconds"] for row in plan["shots"]] != [4, 7, 7, 7, 8, 8, 8, 8, 8]:
        raise ValueError("本临时声轨只适用于燕子碗的原九镜时长，改片后需重新对齐")
    rng = np.random.default_rng(709)
    with wave.open(str(folder / "audio/porcelain.wav"), "rb") as f:
        tap = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(float) / 32768
    out = np.zeros((65 * HZ, 2))

    def add(at, sound, gain, pan=0):
        start = round(at * HZ)
        sound = sound[: len(out) - start]
        out[start : start + len(sound)] += (
            sound[:, None] * gain * np.sqrt([1 - pan, 1 + pan])
        )

    def ring(at, ratio, level, pan):
        add(
            at,
            np.interp(np.arange(0, len(tap), ratio), np.arange(len(tap)), tap),
            level,
            pan,
        )

    def noise(at, duration, msec, gain, pan=0):
        n = int(HZ * duration)
        width = int(msec * 48)
        acc = np.cumsum(rng.standard_normal(n + width))
        filtered = (acc[width:] - acc[:-width]) / width**0.5
        t = np.arange(n) / n
        add(at, filtered * np.sin(np.pi * t) ** 1.8, gain, pan)

    def click(at, hz, decay, level, pan=0, sweep=0):
        t = np.arange(int(HZ * decay * 8)) / HZ
        env = np.minimum(1, t * 950) * np.exp(-t / decay)
        tone = np.sin(2 * pi * (hz * t + sweep * t * t))
        add(at, tone * env, level, pan)

    ring(0.48, 1, 0.76, 0.14)
    for at in (1.81, 2.26, 33.21, 39.37, 57.4, 57.83, 60.8):
        t = np.arange(11000) / HZ
        add(
            at,
            np.sin(2 * pi * (2230 * t + 63 * t * np.sin(21 * t)))
            * np.sin(pi * t / 0.2292) ** 2,
            0.015,
            -0.32,
        )
    for i in range(29):
        t = 4.09 + i * 0.427 + i * i * 0.0011
        noise(t, 0.32, 2, 0.014)
        click(t, 112, 0.089, 0.032)
    for at in (6.03, 7.31, 11.23, 12.32, 15.46):
        click(at, 655, 0.043, 0.04, -0.2, 4200)
    for t, d in (
        (18.31, 0.28),
        (19.24, 0.78),
        (20.3, 0.52),
        (21.28, 0.87),
        (22.7, 0.65),
        (23.34, 0.33),
    ):
        noise(t, d, 0.31, 0.0085, 0.25 * (t - 21))
    ring(24.28, 0.91, 0.18, 0.62)
    noise(25.13, 7.86, 6, 0.017)
    for at in rng.uniform(25.4, 32.86, 79):
        noise(
            at,
            rng.uniform(0.024, 0.1),
            0.29,
            rng.uniform(0.003, 0.021),
            rng.uniform(-0.6, 0.6),
        )
    for i in range(12):
        at = 33.27 + i * 0.59
        pan = -0.65 + i * 0.11
        click(at, 109 + 12 * (i % 2), 0.056, 0.094, pan)
        noise(at + 0.012, 0.089, 1.2, 0.025, pan)
        click(at + 0.217, 325, 0.024, 0.029, pan)
        if i in (2, 5, 6, 9):
            ring(at + 0.19, 1.22, 0.11, pan)
    for t, r, g, p in (
        (41.64, 1.16, 0.22, -0.26),
        (42.12, 1.36, 0.16, -0.57),
        (44.75, 0.92, 0.48, 0.26),
        (46.11, 1.22, 0.09, 0.54),
        (54.33, 1, 0.65, 0.14),
        (57.02, 1.02, 0.22, -0.15),
        (61.36, 1, 0.64, 0.04),
    ):
        ring(t, r, g, p)
    noise(49.18, 2.64, 0.72, 0.017)
    for at in rng.uniform(49.4, 51.78, 184):
        click(
            at,
            rng.uniform(360, 1230),
            0.015,
            rng.uniform(0.002, 0.019),
            rng.uniform(-0.4, 0.25),
            2900,
        )
    if abs(out).max() >= 1:
        raise ValueError("临时声轨超过满刻度")
    target = folder / "build/guide.wav"
    target.parent.mkdir(exist_ok=True)
    with wave.open(str(target), "wb") as w:
        w.setparams((2, 2, HZ, 0, "NONE", "not compressed"))
        w.writeframes((out * 32767).astype("<i2").tobytes())
    print(target)


if __name__ == "__main__":
    guide(Path(__file__).resolve().parent)
