"""West Lake water revision. Use make afterrain-water from the repository root."""

import argparse
import subprocess as sp
from pathlib import Path

import numpy as np
from numpy import exp, sin

from beijing.synth import air, arc, band, place, tau, time
from scipy.io import wavfile

from . import score
from .edit import BASE, OUT, R, RATE

STEMS = BASE / "quiet-lake"
NAME = "最忆是杭州-无笛版-水声精修"
HD = OUT / (NAME + "-1080p48.mp4")
SMALL = OUT / (NAME + "-720p48.mp4")
AUDIO = OUT / (NAME + ".m4a")
PREVIEW = OUT / "最忆是杭州-首尾水声试听.mp4"
gen = np.random.default_rng(7069)


def blade(bus, center, pan, width, gain):
    """A shallow wooden oar. The bow wave builds slowly and breaks into short eddies."""
    t = time(width)
    x = t / width
    u = x - 0.42
    wake = exp(-((u / 0.269) ** 2)) * arc(x / 0.245) * arc((1 - x) / 0.41)
    y = np.zeros_like(t)
    for lo, hi, amp in [(88, 223, 0.56), (215, 465, 0.48), (427, 862, 0.27), (900, 1940, 0.096)]:
        tint = air(gen, t, lo, hi)
        # Each band rolls past at a slightly different instant.
        k = gen.uniform(2.8, 4.2)
        y += amp * tint * (0.77 + 0.22 * sin(k * tau * x + gen.uniform(0, tau)))
    # Many small damped transients, with no oscillator gliding up to a high note.
    for _ in range(195):
        pos = gen.beta(2.9, 3.1)
        i = round(pos * len(t))
        pitch = gen.uniform(310, 3040)
        d = gen.uniform(0.0027, 0.0081) * (530 / pitch) ** 0.37
        q = t[: min(len(t) - i, round(7 * d * R))]
        z = sin(tau * pitch * q) * arc(q / 0.0011) * exp(-q / d)
        y[i : i + len(q)] += z * gen.uniform(0.23, 1.13)
    a = center - 0.42 * width
    place(bus, a, band(y * wake, 76, 3000) * gain, 1, pan + 0.16 * u)
    # A softer reflection from the hull returns on the inside of the boat.
    place(bus, a + 0.028, y * wake, 0.113 * gain, pan * 0.52)


def lake():
    # Preserve the random sequence of every other effect and all the instruments.
    # Before the umbrella and after the snow only the oarlocks use the beat bus.
    for bus in (score.water, score.beats):
        bus[: round(5.42 * R)] = 0
        bus[round(60.45 * R) :] = 0
    # Three Pagodas: keep the musical notes in the reflections farther away.
    score.objects[round(60.45 * R) : round(65 * R)] *= 0.53
    score.objects[round(65 * R) :] = 0
    dst = score.water
    # One soft curl of water at dawn. The very last moonlit ring is silent.
    blade(dst, 0.339, 0.035, 0.46, 0.009)
    # film.sculler: deepest point at cos(2.38 * scene_time) = -1.
    for start, speed, settings in [
        (0, 1.16, [(-0.60, 1.01, 0.015), (-0.42, 1.14, 0.018)]),
        (65, 1, [(-0.52, 1.24, 0.012), (-0.43, 1.22, 0.010)]),
    ]:
        for j, (p, d, v) in enumerate(settings):
            blade(dst, start + (2 * j + 1) * np.pi / (2.38 * speed), p, d, v)
    # The distant boat in the Three Pagodas shot is nearly inaudible.
    blade(dst, 60.5 + 3 * np.pi / 2.38 - 3, 0.18, 1.26, 0.004)


def render():
    score.score()
    score.foley()
    lake()
    score.master(STEMS)

    # Use the original master throughout the unaltered middle, including its gain.
    def read(path: Path):
        rate, y = wavfile.read(path)
        assert rate == R
        return y

    path = STEMS / "mix.wav"
    master, previous = read(path), read(BASE / "audio/mix.wav")
    t = np.arange(len(master)) / R
    keep = arc((t - 5.24) / 0.20) * arc((60.45 - t) / 0.38)
    y = previous * keep[:, None] + master * (1 - keep[:, None])
    wavfile.write(path, R, y.astype("float32"))
    assert np.array_equal(read(path)[6 * R : 60 * R], previous[6 * R : 60 * R])


def preview():
    """Keep the first 252 frames and the last 360. Fade only at the splice."""
    filters = (
        "[0:v]trim=end_frame=252,setpts=PTS-STARTPTS,fade=t=out:st=5.04:d=0.21[va];"
        "[0:a]atrim=end_sample=252000,asetpts=PTS-STARTPTS,afade=t=out:st=5.04:d=0.2[aa];"
        "[1:v]trim=end_frame=360,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.15[vb];"
        "[1:a]atrim=end_sample=360000,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.15[ab];"
        "[va][aa][vb][ab]concat=n=2:v=1:a=1[v][a]"
    )
    sp.run(
        [
            "ffmpeg",
            "-nostdin",
            "-y",
            "-v",
            "error",
            "-t",
            "5.25",
            "-i",
            SMALL,
            "-ss",
            "64.5",
            "-t",
            "7.5",
            "-i",
            SMALL,
            "-filter_complex",
            filters,
            "-map",
            "[v]",
            "-map",
            "[a]",
            "-pix_fmt",
            "yuv420p",
            "-c:v",
            "libx264",
            "-crf",
            "18",
            "-preset",
            "veryfast",
            "-threads",
            "6",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-ar",
            str(R),
            "-movflags",
            "+faststart",
            PREVIEW,
        ],
        check=True,
    )


def fingerprint(path, stream):
    return sp.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            path,
            "-map",
            f"0:{stream}:0",
            "-c",
            "copy",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ]
    )


def deliver(reuse=False):
    from .export import MASTER, LITE, run

    originals = (MASTER, LITE)
    if reuse:
        originals = tuple(OUT / f"hangzhou-seasons-48fps-{h}p.mp4" for h in (1080, 720))
    for src in originals:
        if not src.is_file():
            raise FileNotFoundError(
                f"Missing {src}. See src/afterrain/README.md for v1.4.0 inputs."
            )
    run(
        HD,
        "-i",
        originals[0],
        "-i",
        STEMS / "mix.wav",
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "288k",
    )
    run(SMALL, "-i", originals[1], "-i", HD, "-map", "0:v:0", "-map", "1:a:0", "-c", "copy")
    sp.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-i",
            HD,
            "-map",
            "0:a:0",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            AUDIO,
        ],
        check=True,
    )
    for src, dest in zip(originals, (HD, SMALL)):
        assert fingerprint(src, "v") == fingerprint(dest, "v"), dest
    preview()


def verify():
    from .export import info
    from .verify import check

    assert check(HD, 1920) == check(SMALL, 1280)
    assert fingerprint(HD, "a") == fingerprint(AUDIO, "a")
    v, a = info(PREVIEW)
    assert int(v["nb_frames"]) == round(12.75 * RATE)
    assert float(v["duration"]) == float(a["duration"]) == 12.75
    sp.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", PREVIEW, "-f", "null", "-"],
        check=True,
    )
    print("Both films, audio track and preview passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action", nargs="?", default="all", choices=["all", "sound", "export", "remux", "verify"]
    )
    action = parser.parse_args().action
    if action in ("all", "sound"):
        render()
    if action in ("all", "export", "remux"):
        deliver(reuse=action == "remux")
    if action in ("all", "verify"):
        verify()
