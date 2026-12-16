"""Decode both movies, verify timestamps/continuity, and compare their audio."""

import hashlib
import json
import subprocess as sp
from fractions import Fraction

import numpy as np

from .edit import LENGTH, RATE, R
from .export import LITE, MASTER, info


def check(src, w):
    v, a = info(src)
    assert (v["width"], v["height"]) == (w, w * 9 // 16)
    assert v["codec_name"] == "h264" and a["codec_name"] == "aac"
    assert float(v["duration"]) == float(a["duration"]) == LENGTH
    assert float(v["start_time"]) == float(a["start_time"]) == 0
    assert int(a["sample_rate"]) == R and a["channels"] == 2
    assert Fraction(v["avg_frame_rate"]) == RATE
    pts = sp.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "packet=pts",
            "-of",
            "json",
            src,
        ]
    )
    unit = Fraction(v["time_base"]) * RATE
    stamps = sorted(int(x["pts"]) for x in json.loads(pts)["packets"])
    assert len(stamps) == RATE * LENGTH and all(p * unit == i for i, p in enumerate(stamps))
    decoder = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", src]
    raw = sp.check_output(
        [*decoder, "-an", "-vf", "scale=160:90", "-pix_fmt", "gray", "-f", "rawvideo", "-"]
    )
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160)
    lum = frames.mean(axis=(1, 2))
    delta = np.abs(np.diff(frames.astype(np.int16), axis=0)).mean(axis=(1, 2))
    assert len(lum) == RATE * LENGTH and lum[-1] < 2 and lum[:-RATE].min() > 20
    assert delta[:-RATE].min() > 0.01
    print(src, len(lum), "frames", "min step", round(delta[:-RATE].min(), 3), flush=True)
    print(
        "Strongest cuts",
        [(round((i + 1) / RATE, 3), round(float(delta[i]), 2)) for i in np.argsort(-delta)[:11]],
        flush=True,
    )
    pcm = sp.check_output([*decoder, "-vn", "-f", "f32le", "-"])
    y = np.frombuffer(pcm, dtype="<f4").reshape(-1, 2)
    assert 0 <= len(y) - LENGTH * R < 1024
    assert abs(y[:4800]).max() < 1e-4 and abs(y[-1500:]).max() < 1e-4
    assert np.max(abs(y)) < 0.96 and np.isfinite(y).all()
    return hashlib.sha256(pcm).hexdigest()


if __name__ == "__main__":
    assert check(MASTER, 1920) == check(LITE, 1280)
    print("Both exports passed, common soundtrack.")
