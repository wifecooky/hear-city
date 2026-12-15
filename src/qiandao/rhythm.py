"""Extract timing and relative loudness from five optional local recordings."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks


def extract(path):
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-xerror",
            "-i",
            path,
            "-ac",
            "1",
            "-ar",
            "24000",
            "-f",
            "f32le",
            "-",
        ]
    )
    samples = np.frombuffer(raw, "<f4")
    # Each window covers 5 ms. Smooth over 20 ms to ignore the carrier pitch.
    blocks = samples[: samples.size // 120 * 120].reshape(-1, 120)
    envelope = gaussian_filter1d(np.sqrt(np.mean(blocks**2, axis=1)), 4)
    if not envelope.size or not np.max(envelope) > 0:
        raise ValueError(f"No sound in {path}")
    envelope /= envelope.max()
    peaks, _ = find_peaks(envelope, prominence=0.055, height=0.068, distance=18)
    if not peaks.size:
        raise ValueError(f"No distinct peaks in {path}")
    return [[round(float(k - peaks[0]) * 0.005, 3), round(float(envelope[k]), 3)] for k in peaks]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory", type=Path, help="Folder with wave, bubble, bird, wing and bell AAC files"
    )
    source = parser.parse_args().directory
    names = ("wave", "bubble", "bird", "wing", "bell")
    print(json.dumps({key: extract(source / f"{key}.aac") for key in names}, indent=2))
