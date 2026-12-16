"""Lay two Suno cues against the same film and the same locked effects track."""

import subprocess as sp
import sys
import numpy as np
from scipy import ndimage, signal
from scipy.io import wavfile
from beijing.mix import db, meter, space
from beijing.synth import arc, time
from silkcut.audition import soften
from silkcut import players
from silkcut.export import encode
from silkcut.verify import digest
from afterrain import verify
from .master import AUDIO, SILENT, OUT, BASE
from .render import FPS, FIRST

R = 48000
D = FIRST[-1] // FPS
N = D * R
BLOCK = R // 1000
ROOT = BASE / "suno"
TITLE = "听见千岛湖-月夜精修-Suno"
SONGS = {
    "A": "ade2e19a-f7c3-4742-94d9-f3f76c2787f8",
    "B": "970f88bb-f31d-4eaa-a9fe-087e51217c7a",
}
TARGET = -16.0


def decode(k):
    src = ROOT / (k + ".m4a")
    raw = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-i",
            src,
            "-vn",
            "-ar",
            str(R),
            "-ac",
            "2",
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(raw, "<f4").reshape(-1, 2).astype("float64")


def answer(k, source):
    """A quiet echo of each recording's opening in D, with a played final cadence."""
    start = 56.0
    u = time(D - start)
    seed = int(start * R)
    piano = np.zeros((N - seed, 2), "float32")
    pluck = np.zeros_like(piano)
    # Keep A's two upper partials, or the A-D pickup in B. Fade before
    # the next harmony. This reprise sits under the real bow's release.
    pick, gain, end = (58.31, 0.78, 2.36) if k == "A" else (58.06, 0.61, 2.07)
    offset = round((pick - start) * R)
    n = round(end * R)
    win = arc(u[:n] / 0.062) * arc((end - u[:n]) / 0.86)
    pluck[offset : offset + n] = source[:n] * gain * win[:, None]
    players.rng = np.random.default_rng(905)

    def play(inst, at, pitch, level, length, pan, release):
        players.note(piano, inst, at - start, pitch, level, length, pan, tail=release)

    # Slacken the beat under the violin and let the last hammer ring.
    play("cello", 57.62, 50, 0.025, 2.1, 0.16, 1.38)
    play("viola", 58.17, 57, 0.016, 1.9, -0.22, 1.29)
    play("key", 58.37, 50, 0.048, 1.87, -0.14, 1.0)
    play("key", 58.49, 57, 0.042, 1.52, -0.10, 0.86)
    for at, m, v, hold in (
        [(59.35, 66, 0.089, 1.37), (60.06, 64, 0.075, 1.42), (61.14, 62, 0.069, 2.52)]
        if k == "A"
        else [
            (59.43, 66, 0.094, 1.41),
            (60.20, 64, 0.077, 1.4),
            (61.31, 62, 0.068, 2.44),
        ]
    ):
        play("key", at, m, v, hold, 0.045, 1.14)
    final = 61.14 if k == "A" else 61.31
    play("key", final - 0.121, 38, 0.034, 2.47, -0.124, 1.32)
    play("key", final - 0.047, 57, 0.023, 2.26, 0.13, 1.25)
    play("harp", final + 0.041, 50, 0.023, 2.33, 0.18, 1.21)
    dry = piano + pluck
    return space(np.random.default_rng(608), dry, 2.74, 0.56, 0.031)


def edit(k):
    source = decode(k)
    t = time(D)
    # Keep the live phrasing and pitch. Let the last note under the ferry
    # hang in the water before the strings return under the fish.
    off = 1.045 if k == "A" else 1.725
    n = round(off * R)
    if len(source) + n < round(58.94 * R):
        raise ValueError(f"{k}.m4a is too short for this edit ({len(source) / R:.2f}s)")
    shift = round(0.115 * R)
    music = np.zeros((N, 2), np.float64)
    old_end = round(14.74 * R)
    music[shift:old_end] = source[: old_end - shift]
    music *= arc((14.73 - t) / 1.52)[:, None]
    last = min(N, n + len(source))
    music[n:last] += source[: last - n] * arc((t[n:last] - 13.88) / 1.72)[:, None]
    # Remove a little of the very high portamento over the sunlit water.
    if k == "A":
        soften(music, 3.75, 7.82, 504, 890, 3.65)
        soften(music, 8.9, 13.88, 660, 1131, 1.93)
        curve = [
            (0, 0.72),
            (3, 1.45),
            (8, 0.36),
            (9.9, -0.85),
            (12, 0.02),
            (13, -0.38),
            (15, -1.34),
            (18, -1.81),
            (19.44, -1.1),
            (20.61, -2.2),
            (23.31, -0.59),
            (25.4, -0.13),
            (27.4, 0.47),
            (30.72, -0.66),
            (33.34, 0.65),
            (36.6, 0.08),
            (38.69, 0.53),
            (41, 0.82),
            (43.1, 0.52),
            (44.3, -0.57),
            (46, 0.36),
            (49.41, 0.58),
            (52.43, 0.22),
            (54.63, -0.46),
            (56.6, -1.25),
            (57.88, -2.72),
            (59, -4.5),
        ]
        gate = arc((58.43 - t) / 0.79)
    else:
        soften(music, 3.48, 7.14, 526, 783, 2.28)
        curve = [
            (0, 1.05),
            (4, 0.93),
            (7.6, 0.33),
            (9.74, -0.45),
            (12, -0.64),
            (13.49, -0.32),
            (15, -1.46),
            (18, -1.28),
            (19.85, -1.86),
            (21.13, -2.5),
            (23.63, -1.31),
            (25, 0.15),
            (28, -0.57),
            (31, 0.16),
            (33.28, 0.03),
            (36, 0.42),
            (38.56, 0.84),
            (41, 0.62),
            (43.3, 0.63),
            (44.8, -0.8),
            (46, 0.08),
            (49, 0.81),
            (51, 0.61),
            (53.6, 0.39),
            (54.5, 0.11),
            (55.7, -0.53),
            (56.56, -2.12),
            (57.29, -3.79),
            (58.53, -7.98),
            (60, -11),
        ]
        gate = arc((59.45 - t) / 2.42)
    # The loss of high harmonics is limited to the dive. Release before the dam.
    dark = arc((t - 13.28) / 1.54) * arc((24.91 - t) / 1.36)
    high = signal.sosfiltfilt(
        signal.butter(2, 1356, fs=R, btype="highpass", output="sos"), music, axis=0
    )
    music -= high * (dark * 0.39)[:, None]
    # Preserve breaths around the freewheel, roiling water, and final paddle.
    ride = np.interp(t, *zip(*curve))
    for a, b, v, edge in [
        (0.54, 0.95, 0.86, 0.27),
        (2.6, 3.12, 1, 0.34),
        (11.5, 12.35, 1.07, 0.35),
        (13.54, 14.5, 1.27, 0.45),
        (24.67, 26.91, 2.07, 0.64),
        (34.78, 35.49, 2.42, 0.34),
        (43.44, 44.71, 2.66, 0.52),
        (46.45, 46.99, 1.36, 0.43),
        (55.61, 56.17, 0.91, 0.36),
    ]:
        ride -= v * arc((t - a + edge) / edge) * arc((b + edge - t) / edge)
    music *= (db(ride) * gate * arc((t - 0.151) / 0.228))[:, None]
    # Both originals start a new phrase in G before being cut off. Stop on D;
    # let its own resonances ring into the black, without stretching the recording.
    for start, stop, rt, wet in [(12.14, 15.45, 2.67, 0.56), (55.31, 60, 3.12, 0.81)]:
        i, j = int(start * R), int(stop * R)
        seg = music[i:j] * arc((t[i:j] - start) / 0.55)[:, None]
        tail = space(np.random.default_rng(823), seg, rt, wet, 0.035) - seg
        music[i:j] += tail * arc((stop - t[i:j]) / 0.54)[:, None]
    response = answer(k, source)
    music[-len(response) :] += response
    return (music * arc((D - 0.12 - t) / 1.38)[:, None]).astype("float32")


def print_mix(song):
    OUT.mkdir(exist_ok=True, parents=True)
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
            f"title=听见千岛湖 · 山水之间 · Suno {song} · {name}",
            "-metadata",
            f"comment={credit}",
        )
    for v, h in zip(SILENT, (1080, 720)):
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
            f"title=听见千岛湖 · 山水之间 · Suno {song} · 试听",
            "-metadata",
            f"comment={credit}",
            "-metadata:s:a:0",
            "language=zxx",
            "-video_track_timescale",
            "24000",
        )
        print(dest, dest.stat().st_size, flush=True)


def check():
    old = verify.LENGTH
    try:
        verify.LENGTH = D
        expected = [digest(s, video=True) for s in SILENT]
        audio = set()
        for k in SONGS:
            a = digest(OUT / f"{TITLE}-{k}-混音.m4a", video=False)
            audio.add(a)
            for j, h in enumerate([1080, 720]):
                p = OUT / f"{TITLE}-{k}-{h}p48.mp4"
                assert digest(p, video=True) == expected[j]
                assert verify.check(p, h * 16 // 9) == a
        assert len(audio) == 2
    finally:
        verify.LENGTH = old
    print(f"Same {FIRST[-1]} frames. Two different, verified scores.")


if __name__ == "__main__":
    if "check" in sys.argv:
        check()
    else:
        missing = [
            f"build/{ROOT}/{k}.m4a" for k in SONGS if not (ROOT / f"{k}.m4a").is_file()
        ]
        if missing:
            sys.exit(
                "Missing Suno inputs: "
                + ", ".join(missing)
                + ". See src/lake48/README.md or run 'make lake48-chamber' without Suno."
            )
        for k in SONGS:
            print_mix(k)
