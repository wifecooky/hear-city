"""Match two local Suno renders to the finished Longjing cut. Personal listening only."""

from pathlib import Path
import subprocess as sp

import numpy as np
from scipy import signal, ndimage
from scipy.io import wavfile

from beijing.synth import arc
from beijing.mix import db, meter
from afterrain.edit import LENGTH, R, OUT
from .export import AUDIO, PICTURE, encode
from .mix import BLOCK, TARGET

ROOT = Path("silkcut/suno")
TITLE = "最忆是杭州-Suno"
N = R * LENGTH
SONGS = {"A": "0a293f08-bf89-4684-aedb-05d688975629", "B": "07941419-24e6-4e42-9912-195aa8446b9e"}


# Keep the recorded phrase lengths intact. Both tracks have over 72s of audio.
def read(song):
    raw = sp.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            ROOT / f"{song}.m4a",
            "-vn",
            "-ac",
            "2",
            "-ar",
            str(R),
            "-f",
            "f32le",
            "-",
        ]
    )
    x = np.frombuffer(raw, "<f4").reshape(-1, 2)
    assert N <= len(x) <= N + R
    return x[:N].astype("float64")


def soften(x, start, end, lo, hi, depth):
    # Recess the exposed, high bending notes in the introduction only.
    n, m = int(start * R), int(end * R)
    sos = signal.butter(2, [lo, hi], fs=R, btype="bandpass", output="sos")
    y = signal.sosfiltfilt(sos, x[n:m], axis=0)
    t = np.arange(m - n) / R
    shape = arc(t / 0.16) * arc(((end - start) - t) / 0.29)
    x[n:m] += y * ((db(-depth) - 1) * shape)[:, None]


def edit(song):
    music = read(song)
    if song == "A":
        soften(music, 0, 4.45, 542, 693, 6.6)
        soften(music, 1.86, 2.93, 843, 995, 7.5)
        soften(music, 8, 13.0, 575, 960, 2.1)
        gain = [
            (0, -1.2),
            (1.30, 0.2),
            (4, 0),
            (8, 1),
            (14, 1),
            (16.2, -0.85),
            (27, 0),
            (29.3, -1.0),
            (31.6, -2.3),
            (35, 0),
            (37, -0.4),
            (42.1, -0.3),
            (44, 0.6),
            (49, 1.1),
            (52.6, 0.8),
            (54.3, -0.15),
            (55.37, -4.8),
            (57, -3.5),
            (59, 1.1),
            (63.8, 1.7),
            (67, 0.7),
            (70, -1),
            (72, -3),
        ]
    else:
        soften(music, 0, 2.96, 548, 682, 4.9)
        soften(music, 0, 2.65, 1100, 1230, 2.3)
        gain = [
            (0, -1.25),
            (2.45, -0.9),
            (5, 0.2),
            (8.6, 0.85),
            (12, -0.4),
            (14.98, -0.4),
            (16.5, 0.58),
            (20, 0.2),
            (25, 0),
            (31, -0.4),
            (35.62, -0.65),
            (37.15, -1.6),
            (38.0, -3.88),
            (39.1, -2.85),
            (41.25, -2.13),
            (43.2, -0.67),
            (44.35, 1.28),
            (50, 1.05),
            (53.55, 0.66),
            (54.65, -0.61),
            (55.45, -5.0),
            (56.45, -4.5),
            (57.77, -1.0),
            (60, 0.62),
            (63.7, 0.58),
            (65, -0.39),
            (68.43, -1.63),
            (69.28, -5.4),
            (70.27, -6.82),
            (72, -11.4),
        ]
    t = np.arange(N) / R
    # Leave space for the umbrella catch, tea vessel, bell, tide, snow and last two strokes.
    ms = t[::BLOCK]
    ride = np.interp(ms, *zip(*gain))
    for a, b, v, attack, release in [
        (0.23, 0.63, 1.84, 0.15, 0.46),
        (1.11, 1.31, 0.93, 0.23, 0.41),
        (3.28, 3.69, 1.17, 0.26, 0.27),
        (5.61, 6.37, 3.25, 0.37, 0.56),
        (7.93, 11.53, 1.08, 0.32, 0.65),
        (12.43, 12.89, 1.48, 0.29, 0.32),
        (18.2, 19.8, 0.72, 0.51, 0.38),
        (21.46, 21.89, 3.64, 0.54, 0.34),
        (21.95, 23.94, 5.24, 0.48, 0.76),
        (24.24, 24.44, 1.52, 0.31, 0.51),
        (27.66, 28.14, 1.67, 0.31, 0.4),
        (33.05, 33.56, 0.84, 0.29, 0.4),
        (37.83, 38.82, 2.32, 0.6, 0.86),
        (40.04, 40.37, 1.02, 0.42, 0.42),
        (46.84, 47.93, 1.13, 0.63, 0.46),
        (52, 53.88, 1.04, 0.47, 0.52),
        (55.5, 56.64, 0.85, 0.37, 0.57),
        (66.02, 66.63, 1.52, 0.48, 0.51),
        (68.55, 69.30, 1.6, 0.47, 0.54),
    ]:
        ride -= v * arc((ms - a + attack) / attack) * arc((b + release - ms) / release)
    fade = arc((t - 0.14) / (0.79 if song == "A" else 0.54)) * arc(
        (LENGTH - 0.11 - t) / (1.83 if song == "A" else 1.65)
    )
    music *= (fade * db(np.interp(t, ms, ride)))[:, None]
    return music.astype("float32")


def print_mix(song):
    rate, fx = wavfile.read(AUDIO / "effects.wav")
    assert rate == R and fx.shape == (N, 2)
    x = edit(song)
    temp = ROOT / f"{song}-check.wav"
    trim = TARGET - meter(x + fx, temp)[0]
    for _ in range(4):
        music = x * db(trim)
        # Keep the effects stem sample-for-sample identical between auditions.
        pk = np.max(abs(music + fx).reshape(-1, 2 * BLOCK), axis=1)
        p = ndimage.maximum_filter1d(pk, 53)
        attenuation = ndimage.gaussian_filter1d(np.minimum(1, 0.76 / (p + 1e-9)), 6)
        music *= np.repeat(attenuation, BLOCK)[:, None]
        mix = music + fx
        loud, peak = meter(mix, temp)
        print(song, round(trim, 2), loud, "LUFS", peak, "dBTP", flush=True)
        if abs(TARGET - loud) < 0.11:
            break
        trim += TARGET - loud
    assert abs(TARGET - loud) < 0.28 and peak < -1 and np.isfinite(mix).all()
    temp.unlink()
    credit = f"Music made with Suno • https://suno.com/song/{SONGS[song]} • Private non-commercial audition"
    for name, data in [("纯配乐", music), ("混音", mix)]:
        src = ROOT / f"{song}-{name}.wav"
        wavfile.write(src, R, data.astype("float32"))
        encode(
            OUT / f"{TITLE}-{song}-{name}.m4a",
            "-i",
            src,
            "-c:a",
            "aac",
            "-b:a",
            "288k",
            "-metadata",
            f"title=最忆是杭州 · Suno {song} · {name}",
            "-metadata",
            f"comment={credit}",
        )
    for v, h in zip(PICTURE, (1080, 720)):
        dest = OUT / f"{TITLE}-{song}-{h}p48.mp4"
        encode(
            dest,
            "-i",
            v,
            "-i",
            OUT / f"{TITLE}-{song}-混音.m4a",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c",
            "copy",
            "-metadata",
            f"title=最忆是杭州 · Suno {song} · 试听",
            "-metadata",
            f"comment={credit}",
            "-metadata:s:a:0",
            "language=zxx",
            "-video_track_timescale",
            "24000",
        )
        print(dest, dest.stat().st_size, flush=True)


if __name__ == "__main__":
    for key in SONGS:
        path = ROOT / f"{key}.m4a"
        if not path.is_file():
            raise SystemExit(f"Missing {path}. See src/silkcut/README.md for required audio inputs.")
    for k in SONGS:
        print_mix(k)
