"""Check both exports against the offline mix and the frame-accurate droplet cues."""

import argparse
import json
import subprocess as sp

import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate
from timeline import BUILD, CUTS, FOLEY, FOLEY_HD, FOLEY_MOBILE, HD, MOBILE


def read(*args):
    return sp.check_output(["ffmpeg", "-v", "error", "-xerror", "-i", *args])


def rms_db(x):
    return 10 * np.log10(np.mean(np.square(x)) + 1e-16)


def verify(path, width, height, reference, drop):
    streams = json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path])
    )["streams"]
    video, audio = streams
    assert (video["codec_name"], video["width"], video["height"]) == ("h264", width, height)
    assert video["avg_frame_rate"] == "24/1" and int(video["nb_frames"]) == CUTS[-1] == 1440
    assert (audio["codec_name"], audio["sample_rate"], audio["channels"]) == ("aac", "48000", 2)
    assert all(
        abs(float(s["duration"]) - 60) < 1e-4 and float(s["start_time"]) == 0 for s in streams
    )
    decoded = read(path, "-map", "0:a:0", "-f", "f32le", "-")
    samples = np.frombuffer(decoded, "<f4").reshape(-1, 2)[: len(reference)]
    assert samples.shape == reference.shape
    assert (
        np.max(abs(samples)) < 1 and np.corrcoef(samples.ravel(), reference.ravel())[0, 1] > 0.999
    )
    # AAC can leak a few milliseconds of the first attack into the previous block.
    quiet = rms_db(samples[:64000])
    assert quiet < -85, f"Unexpected sound before frame 32: {quiet:.1f} dBFS"
    for n in (32, 58 * 24):
        center = n * 2000
        local = samples[center - 1000 : center + 13000, 0]
        shift = correlate(local, drop[:7000].astype(float), "valid").argmax() - 1000
        assert abs(shift) < 48, (n, shift)
    gray = read(path, "-an", "-vf", "scale=248:140", "-pix_fmt", "gray", "-f", "rawvideo", "-")
    frames = np.frombuffer(gray, "uint8").reshape(-1, 140, 248)
    assert len(frames) == CUTS[-1]
    change = abs(np.diff(frames.astype("float32"), axis=0)).mean(axis=(1, 2))
    assert frames[:-12].mean(axis=(1, 2)).min() > 15 and change[:1421].min() > 0.025
    print(f"{path.name}  {width}×{height}  {len(frames)} frames  {quiet:.1f} dBFS before drop")
    return samples


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--foley", action="store_true", help="Check the water-drop Foley edition")
foley = parser.parse_args().foley
folder, full, small = (FOLEY, FOLEY_HD, FOLEY_MOBILE) if foley else (BUILD, HD, MOBILE)
rate, mix = wavfile.read(folder / "mix.wav")
assert rate == 48000 and mix.shape == (rate * 60, 2)
assert np.count_nonzero(mix[:64000]) == 0
_, original = wavfile.read("../assets/drop.wav")
hd = verify(full, 1920, 1080, mix, original)
mobile = verify(small, 1280, 720, mix, original)
assert np.array_equal(hd, mobile), "The two editions should share the same audio"


if foley:
    # After the waterline the guide fish travels across frame. The near
    # and far bells each sound twice on opposite sides of the greenway.
    fx_rate, fx = wavfile.read(FOLEY / "fx.wav")
    assert fx_rate == rate and fx.shape == mix.shape and np.isfinite(fx).all()
    for start, channel in [(15.49, 0), (24.28, 1), (37.63, 0), (37.863, 0), (39.38, 1), (39.57, 1)]:
        hit = fx[round(rate * start) : round(rate * (start + 0.065))]
        assert rms_db(hit) > -42, f"Missing Foley at {start} s"
        assert rms_db(hit[:, channel]) > rms_db(hit[:, 1 - channel]), f"Reversed pan at {start} s"
    print("Foley cues checked on the fish path and both bicycles")
