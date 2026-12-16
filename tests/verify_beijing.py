"""Verify the current three masters and both detail reels, without past releases."""

import hashlib
import json
import subprocess as sp
from fractions import Fraction

import numpy as np

from beijing.export import probe
from beijing.timeline import (
    FADE,
    FLIGHT,
    FPS,
    HD,
    MOBILE,
    SAMPLE_RATE,
    SECONDS,
    SMOOTH,
    WALK,
)


def verify(path, fps, width, duration=SECONDS):
    count = duration * fps
    video, audio = probe(path)
    assert video["codec_name"] == "h264" and audio["codec_name"] == "aac"
    assert (video["width"], video["height"]) == (width, width * 9 // 16)
    assert int(video["nb_frames"]) == count and Fraction(video["avg_frame_rate"]) == fps
    assert audio["channels"] == 2 and int(audio["sample_rate"]) == SAMPLE_RATE
    for stream in (video, audio):
        assert float(stream["start_time"]) == 0 and float(stream["duration"]) == duration

    packets = sp.check_output(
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
            path,
        ]
    )
    pts = sorted(int(p["pts"]) for p in json.loads(packets)["packets"])
    unit = Fraction(video["time_base"]) * fps
    assert len(pts) == count and all(p * unit == n for n, p in enumerate(pts)), path

    decode = ["ffmpeg", "-v", "error", "-nostdin", "-xerror", "-i", path]
    raw = sp.check_output(
        [*decode, "-an", "-vf", "scale=192:108", "-pix_fmt", "gray", "-f", "rawvideo", "-"]
    )
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 108, 192)
    assert len(frames) == count
    # The intentional fade to black only occurs in the full-length films.
    end = FADE * fps // FPS if duration == SECONDS else count
    assert frames[:end].mean(axis=(1, 2)).min() > 20, path
    delta = np.diff(frames[:end].astype(np.int16), axis=0)
    assert np.abs(delta).mean(axis=(1, 2)).min() > 0.01, path

    pcm = sp.check_output([*decode, "-vn", "-f", "f32le", "-"])
    samples = np.frombuffer(pcm, dtype="<f4").reshape(-1, 2)
    # Decoders may expose padding from the last AAC packet.
    assert 0 <= len(samples) - duration * SAMPLE_RATE < 1024
    samples = samples[: duration * SAMPLE_RATE]
    peak = np.max(abs(samples), axis=0)
    assert np.all((peak > 0.01) & (peak < 1.0)), (path, peak)
    if duration == SECONDS:
        assert frames[-1].mean() < 3
        assert np.max(abs(samples[:7200])) < 1e-4 and np.max(abs(samples[-600:])) < 1e-4
    print(f"{path.name}  {fps} fps  {count} frames  {duration} s", flush=True)
    return hashlib.sha256(samples).hexdigest()


if __name__ == "__main__":
    hashes = [verify(HD, FPS, 1920), verify(MOBILE, FPS, 1280), verify(SMOOTH, 48, 1920)]
    assert len(set(hashes)) == 1, "Full-length films should share the same soundtrack"
    print("Identical decoded audio in all three masters")
    verify(WALK, FPS, 1280, 14)
    verify(FLIGHT, 48, 1280, 12)
