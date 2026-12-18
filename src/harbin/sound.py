"""Render the effects stem and, when supplied, the four musical excerpts."""

from pathlib import Path
import sys
import numpy as np
from scipy.io import wavfile
from media import meter
from foley import foley, R, n, ROOT
from score import edit

BUILD = ROOT / "build/harbin"


def save(name, data):
    samples = data.astype("<f4")
    if samples.shape != (n, 2) or not np.all(np.isfinite(samples)) or np.max(abs(samples)) >= 1:
        raise ValueError(f"请检查声轨 {name} 的时长和电平")
    wavfile.write(BUILD / name, R, samples)
    print(name, meter(samples), flush=True)


def render(song):
    BUILD.mkdir(parents=True, exist_ok=True)
    updated = foley(revised=True)
    save("effects.wav", updated)
    if song is None:
        return
    score = edit(Path(song))
    save("score.wav", score)
    # The graded mix had +0.36 dB of music. Change only the part of the
    # effects that followed the guests' gaze from the gate to the slide.
    original = foley(revised=False)
    base = (original.astype(float) + score.astype(float) * 10 ** (0.36 / 20)).astype("<f4")
    envelope = np.interp(np.arange(n) / R, [42.78, 43.08, 49.32, 49.65], [0, 1, 1, 0])
    save("mix.wav", base + envelope[:, None] * (updated - original))


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else None)
