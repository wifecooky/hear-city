"""Picture-locked original Suno instrumental. All times in seconds, no tempo shifts."""

from pathlib import Path
import numpy as np
import subprocess as sp, json
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from media import meter, pcm
from mix import balance

out = Path(__file__).resolve().parents[2] / "build/tokyo"
r = 48000
n = 72 * r
track = out / "Tokyo-B.m4a"
if not track.is_file():
    print("未提供 Tokyo-B.m4a，使用独立拟音版。")
    raise SystemExit(0)
meta = json.loads(
    sp.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-of",
            "json",
            "-show_entries",
            "format_tags=comment",
            track,
        ]
    )
)
song_id = "095879d2-e74a-4671-b440-a27d2f940a69"
if song_id not in meta.get("format", {}).get("tags", {}).get("comment", ""):
    raise ValueError("请使用保留原曲编号的《四季合影》B 版 M4A")
song = np.frombuffer(
    sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            track,
            "-ar",
            str(r),
            "-ac",
            "2",
            "-f",
            "f32le",
            "-",
        ]
    ),
    dtype="<f4",
).reshape(-1, 2)
if len(song) < round(171.89 * r):
    raise ValueError("原曲长度不足 171.89 秒")
music = np.zeros((n, 2), dtype=np.float32)
parts = []


def part(at, start, end, fadein, fadeout, db):
    pos = round(at * r)
    c = song[round(start * r) : round(end * r)].copy()[: n - pos]
    for sec, s in ((fadein, c), (fadeout, c[::-1])):
        k = round(sec * r)
        s[:k] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k)))[:, None]
    music[pos : pos + len(c)] += c * 10 ** (db / 20)
    parts.append(
        dict(
            screen_start=at,
            original_in=start,
            original_out=end,
            head=fadein,
            tail=fadeout,
            db=db,
        )
    )


# Let the oar precede the first guitar attack. The first phrase ends in air.
part(0.43, 0, 31.91, 0.068, 1.64, 0.1)
# D bass pulse at the crossing, the next phrase up to the A pickup.
part(30.90, 85.35, 101.82, 0.34, 0.86, -1.4)
# String resolution and its quiet afterglow above Keyakizaka.
part(46.78, 136.93, 146.74, 0.91, 1.39, -2.35)
# Answer on guitar, final chord after the shutter, retain its natural decay.
part(55.64, 155.53, 171.89, 0.54, 0.52, -0.45)
dips = [
    (0.95, 4.7, 1.09),
    (7.62, 2.2, 0.54),
    (12.25, 4.1, 0.48),
    (13.9, 2.6, 0.75),
    (15.74, 3.2, 0.46),
    (19.33, 6.55, 0.83),
    (22.12, 5.3, 0.93),
    (25.55, 4.2, 1.04),
    (29.875, 3.85, 0.28),
    (31.48, 2.2, 0.5),
    (34.37, 3.7, 0.68),
    (36.56, 2.5, 0.65),
    (39.05, 3.5, 0.59),
    (43.125, 4.7, 0.36),
    (45.62, 1.38, 0.91),
    (53.89, 2.5, 0.72),
    (56.67, 3.19, 0.69),
    (58.64, 2.32, 0.66),
    (63.87, 3.7, 1.1),
    (65.98, 4.6, 0.24),
]
for p, db, width in dips:
    a = max(0, int((p - 3.5 * width) * r))
    b = min(n, int((p + 3.5 * width) * r))
    music[a:b] *= (
        10 ** (-db / 20 * np.exp(-0.5 * ((np.arange(a, b) / r - p) / width) ** 2))
    )[:, None]
l, pk = meter(music)
music *= 10 ** ((-17 - l) / 20)
# Stereo-linked peak protection for the musical stem only.
peaks = maximum_filter1d(np.max(abs(music), axis=1), 3611)
music *= uniform_filter1d(np.minimum(1, 0.706 / np.maximum(0.00001, peaks)), 1537)[
    :, None
]

wavfile.write(out / "Tokyo-Suno-B.wav", r, music.astype("<f4"))
fx = pcm(out / "foley48.wav", 72, wide=True)
mix, stats = balance(fx, music, -16)
print("original", l, pk, "mix", stats)
wavfile.write(out / "mix.wav", r, mix.astype("<f4"))
(out / "music-edit.json").write_text(
    json.dumps(
        dict(
            source=meta["format"]["tags"]["comment"],
            parts=parts,
            dips=dips,
            stats=stats,
        ),
        indent=2,
    )
)
