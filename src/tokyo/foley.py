"""Tokyo master. Motion-synchronised 48 kHz stereo effects, no music or narration."""

from pathlib import Path
from sequence import screen
import json
from functools import lru_cache
import subprocess as sp
from math import cos, pi
import numpy as np
from scipy import signal
from scipy.io import wavfile
from media import meter
from sparks import events
from hashlib import sha256

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BUILD = ROOT / "build/tokyo"
H = ROOT / "assets"
S = Q = BUILD / "audio"
for entry in json.loads((HERE / "sources/foley.json").read_text()).values():
    path = ROOT / entry["file"]
    if sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
        raise ValueError(f"录音校验未通过 {path}")
R = 48000
N = R * 72


def load(p, start=0, duration=180, c=1):
    raw = sp.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-loglevel",
            "error",
            "-ss",
            str(start),
            "-i",
            str(p),
            "-t",
            str(duration),
            "-ac",
            str(c),
            "-ar",
            str(R),
            "-f",
            "f32le",
            "-",
        ]
    )
    z = np.frombuffer(raw, "<f4").copy()
    return z.reshape(-1, c) if c > 1 else z


def fade(z, left, right):
    for rr, xx in ((left, z), (right, z[::-1])):
        n = min(len(z), round(R * rr))
        if n:
            a = np.sin(np.linspace(0, np.pi / 2, n)) ** 2
            xx[:n] *= a if xx.ndim == 1 else a[:, None]
    return z


def norm(z):
    return z / (np.max(np.abs(z)) + 1e-7)


def bp(z, lo, hi):
    return signal.sosfilt(
        signal.butter(2, [lo, hi], btype="bandpass", fs=R, output="sos"), z
    )


def save(name, v):
    wavfile.write(BUILD / (name + ".wav"), R, (32766 * np.clip(v, -1, 1)).astype("<i2"))


fx = np.zeros((N, 2), np.float32)
log = []


def mix(z, t, v, p, note, source="oscillator"):
    i = int(t * R)
    z = norm(z)
    m = min(N - i, len(z))
    if isinstance(p, tuple):
        p = np.linspace(*p, m)
        where = "移动"
    else:
        where = round(p, 2)
    fx[i : i + m, 0] += z[:m] * v * np.sqrt(1 - p)
    fx[i : i + m, 1] += z[:m] * v * np.sqrt(1 + p)
    log.append([round(t, 3), round(m / R, 3), note, where, source])


@lru_cache(45)
def sample_clip(src, st, d):
    return load(src, st, d)


def sound(
    src, t, v, p=0, st=0, d=1.5, rate=1, lo=110, hi=7000, fi=0.009, fo=0.095, note=""
):
    z = sample_clip(src, st, d)
    if rate != 1:
        z = np.interp(np.arange(0, len(z) - 1, rate), np.arange(len(z)), z)
    z = bp(z, lo, hi)
    mix(fade(z, fi, fo), t, v, p, note or src.stem, src.name)


waves = H / "nanjing/field/352356.mp3"
shell = H / "tokyo/field/501168.mp3"
temple = H / "tokyo/field/840740.mp3"
paper = H / "beijing/field/840192.mp3"
shutter = H / "beijing/field/516486.mp3"
foot = H / "nanjing/field/636833.mp3"
fire = H / "harbin/field/774236.mp3"
street = H / "tokyo/field/31791.mp3"
# A continuous phrase spans four separate dates. Leave the close-ups to breathe.
for j in range(2):
    sound(
        S / f"scull{j}.wav",
        0.011 + j * 1.668,
        0.105 + 0.009 * j,
        -0.34 + 0.28 * j,
        0.027,
        1.35,
        1.16,
        128,
        3468,
        0.022,
        0.54,
        "船桨划水",
    )
sound(
    waves,
    0.03,
    0.075,
    (-0.42, 0.13),
    3.24,
    6.89,
    0.91,
    137,
    2950,
    0.46,
    1.47,
    "春日水面拟音",
)
sound(
    H / "nanjing/field/435054.mp3",
    0.36,
    0.038,
    (0.6, -0.22),
    1.55,
    4.31,
    1.02,
    1173,
    5120,
    0.51,
    1.02,
    "春鸟",
)
sound(S / "silk.wav", 6.32, 0.041, -0.18, 0, 0.84, 1.07, 175, 3713, 0.08, 0.22, "抬手")
sound(shutter, 7.61, 0.045, -0.15, 0.97, 0.299, 1.08, 363, 6836, 0.14, 0.09, "相机拨轮")
sound(paper, 10.355, 0.039, 0.28, 0.28, 0.48, 1.05, 481, 4063, 0.05, 0.21, "花瓣拂过")
sound(
    temple,
    13.32,
    0.163,
    (-0.36, 0.36),
    8,
    6.58,
    1,
    112,
    3728,
    0.54,
    1.11,
    "浅草寺环境声",
)
for j in range(5):
    sound(
        Q / f"07-Stone{j:02d}.wav",
        13.54 + 0.4201 * j,
        0.116,
        -0.56 + 0.105 * j,
        0,
        0.24,
        1.16 + 0.05 * cos(j),
        108,
        3762,
        0.008,
        0.06,
        "木屐",
    )
sound(
    Q / "13-Latch.wav",
    15.63,
    0.123,
    -0.34,
    0,
    1.18,
    0.96,
    134,
    4221,
    0.02,
    0.18,
    "铜模开合",
)
sound(
    H / "harbin/field/351277.mp3",
    15.78,
    0.076,
    0.11,
    0.29,
    1.78,
    0.84,
    193,
    3800,
    0.34,
    0.79,
    "炉火",
)
for t, v, p, r in [
    (18.59, 0.101, -0.3, 0.90),
    (19.56, 0.119, -0.36, 1.03),
    (58.66, 0.039, 0.05, 0.9),
]:
    sound(shell, t, v, p, 0.26, 1.62, r, 653, 6290, 0.04, 0.98, "日式风铃")
sound(
    waves,
    20.12,
    0.059,
    (0.39, -0.27),
    5,
    9.65,
    0.95,
    108,
    2320,
    0.92,
    1.18,
    "隅田川水声拟音",
)
# Position bursts according to the firework in the drawing. Audible lag at the riverbank.

# All bursts, tails and sparks use the same location recording. Retain
# the field attack for the large blooms and soften distant ones.
src = sample_clip(fire, 0, 2.71)
photo = screen("second", 32.875)


def fireworks_part(z, t, level, pan, note):
    # Let the shutter come through. Fade the reverb before the cut to autumn.
    clock = t + np.arange(len(z)) / R
    gain = 1 - 0.80 * np.exp(-0.5 * ((clock - photo) / 0.125) ** 2)
    gain *= np.cos(np.clip((clock - 30.1) / 0.91, 0, 1) * np.pi * 0.5) ** 2
    # mix() normalizes its input, so account for the peak removed by the envelope.
    gated = norm(z) * gain
    peak = np.max(np.abs(gated))
    mix(gated, t, level * peak, pan, note, fire.name)


for i, (at, x, y, r, c, k) in enumerate(events):
    p = (x - 800) / 1280
    t = screen("fireworks" if at < 29.5 else "second", at) + (0.315 + 0.026 * (i % 3))
    level, rate, ceiling, attack = [
        (0.274, 0.72, 4310, 0.002),
        (0.121, 0.96, 2280, 0.008),
        (0.155, 0.81, 3520, 0.004),
        (0.269, 0.61, 3940, 0.003),
        (0.098, 1.03, 2010, 0.012),
        (0.151, 0.87, 3110, 0.005),
        (0.108, 0.76, 2240, 0.009),
        (0.091, 0.69, 2750, 0.004),
    ][i]
    if i in (0, 3):
        sec = np.arange(int(R * 0.76)) / R
        a = (330 + 17 * i) * sec + (215 - 10 * i) * sec**2
        z = fade(np.sin(2 * pi * a), 0.39, 0.19)
        mix(z, t - 0.83, 0.009, p * 0.8, "升空")
    direct = bp(
        np.interp(np.arange(0, len(src) - 1, rate), np.arange(len(src)), src),
        42,
        ceiling,
    )
    body = np.tanh(2.55 * norm(direct))
    fireworks_part(fade(body, attack, 0.77), t, level, p, "花火")
    # Distinct early reflections from the two banks.
    pos = x / 1600
    for delay, ratio, pan, low, high in [
        (0.108 + 0.071 * pos, 0.236, -0.42 - 0.21 * p, 59, 1240),
        (0.269 + 0.096 * (1 - pos), 0.137, 0.51 - 0.20 * p, 68, 802),
    ]:
        echo = fade(bp(body, low, high), 0.028, 0.84)
        fireworks_part(echo, t + delay, ratio * level, pan, "对岸回声")
    # Branching sparks widen outwards after the initial report.
    rng = np.random.default_rng(1301 + i)
    for side in (-1, 1):
        samples = np.zeros(round(R * 1.52))
        for j in range([24, 6, 14, 32, 4, 19, 9, 8][i]):
            v = rng.uniform(0.07, 1.24 if i != 7 else 0.69)
            start = round(v * R)
            length = rng.uniform(0.029, 0.082)
            z = src[: round(length * R)]
            part = np.interp(
                np.arange(0, len(z) - 1, rng.uniform(0.88, 1.93)), np.arange(len(z)), z
            )
            grain = bp(part, rng.uniform(890, 1600), rng.uniform(4100, 8220))
            samples[start : start + len(part)] += (
                fade(norm(grain), 0.001, 0.025)
                * rng.uniform(0.17, 1)
                * (1.24 - v * 0.68)
            )
        pan = (p + side * 0.06, p * 0.63 + side * 0.46)
        fireworks_part(
            samples,
            t + 0.058,
            level * (0.123 if i in (0, 3, 5) else 0.084),
            pan,
            "花火余星",
        )
sound(
    street,
    31.05,
    0.158,
    (-0.43, 0.63),
    4.45,
    2.92,
    1,
    134,
    4990,
    0.35,
    0.43,
    "涩谷路口实录",
)
for j in range(7):
    sound(
        Q / f"07-Stone{5 + j:02d}.wav",
        31.3 + 0.322 * j,
        0.054,
        0.48 - 0.143 * j,
        0,
        0.24,
        1.14 - 0.06 * cos(j),
        126,
        3897,
        0.007,
        0.07,
        "过街脚步",
    )
sound(
    Q / "05-Train.wav",
    33.32,
    0.168,
    (-0.59, 0.62),
    2.22,
    2.42,
    1.1,
    76,
    2032,
    0.44,
    0.59,
    "银座线行车拟音",
)
for j in range(3):
    sound(
        Q / "03-Tread1.wav",
        33.78 + j * 0.395,
        0.055,
        -0.39 + 0.31 * j,
        0,
        0.24,
        0.97 + 0.067 * j,
        95,
        2380,
        0.01,
        0.08,
        "轨缝",
    )
sound(
    foot, 35.26, 0.236, (-0.54, 0.29), 1.21, 3.97, 1, 104, 4556, 0.18, 0.69, "踩过落叶"
)
sound(
    Q / "08-China.wav", 38.87, 0.172, 0.3, 0, 0.82, 0.94, 420, 4911, 0.009, 0.23, "杯碟"
)
sound(
    foot, 40.22, 0.046, 0.12, 1.59, 0.48, 0.89, 352, 4152, 0.038, 0.126, "叶片落在桌上"
)
sound(
    foot,
    40.89,
    0.068,
    (0.41, -0.57),
    2.45,
    1.28,
    1.03,
    318,
    4007,
    0.31,
    0.41,
    "风过银杏",
)
for j in range(6):
    sound(
        Q / f"07-Stone{j * 2:02d}.wav",
        44.54 + 0.491 * j,
        0.046,
        -0.55 + 0.173 * j,
        0,
        0.31,
        0.97 + 0.06 * cos(j),
        96,
        3290,
        0.01,
        0.13,
        "站前广场足音",
    )
for t, st, d, v, p in [
    (44.2, 36.37, 3.27, 0.073, (0.33, -0.21)),
    (47.32, 36.25, 5.39, 0.086, (-0.37, 0.28)),
    (52.13, 66.71, 4.09, 0.05, (0.41, -0.21)),
    (61.39, 36.4, 4.32, 0.037, -0.19),
    (67.28, 36.39, 2.98, 0.024, (0.21, -0.23)),
]:
    sound(street, t, v, p, st, d, 1, 111, 3372, 0.52, 0.83, "冬夜街声拟音")
sound(
    shell,
    69.06,
    0.029,
    0.11,
    0.26,
    2.24,
    0.811,
    732,
    5012,
    0.042,
    1.43,
    "余音 · 江户风铃",
)
sound(
    S / "silk.wav", 53.73, 0.081, 0.32, 0, 0.83, 1.13, 166, 3616, 0.09, 0.17, "手机举起"
)
for t, p in [(56.73, -0.54), (57.96, -0.23), (58.71, 0.07), (59.5, 0.32)]:
    sound(paper, t, 0.09, p, 0.14, 0.54, 1.07 + 0.11 * p, 243, 5377, 0.04, 0.16, "相片")
sound(foot, 59.86, 0.049, 0.11, 1.54, 0.57, 1.08, 254, 5145, 0.038, 0.126, "叶片回忆")
for i in range(3):
    sec = np.arange(int(R * 0.175)) / R
    mix(
        fade(np.exp(-sec * 17) * np.sin(2 * pi * sec * 880), 0.007, 0.048),
        63 + i,
        0.108,
        0,
        "定时自拍",
    )
for i, t in enumerate(
    [
        screen("first", 13.375),
        screen("second", 32.875),
        screen("third", 46.125),
        screen("both", 66),
    ]
):
    if i % 2:
        st, hit = 8.43, 8.545
    else:
        st, hit = 3.744, 3.86
    sound(
        shutter,
        t - (hit - st),
        [0.157, 0.169, 0.151, 0.19][i],
        0,
        st,
        0.352,
        1,
        264,
        7946,
        0.019,
        0.119,
        "快门",
    )
    sound(
        paper, t + 0.116, 0.036, 0.28, 0.31, 0.51, 1.03, 321, 5174, 0.04, 0.18, "相纸"
    )
for sec, db in [(0.058, 0.112), (0.093, 0.081), (0.14, 0.063), (0.213, 0.042)]:
    n = round(sec * R)
    fx[n:] += db * fx[:-n, ::-1].copy()
fade(fx, 0.12, 1.36)
print("FX", meter(fx), "events", len(log))
save("foley48", fx)
(BUILD / "sound48.json").write_text(
    json.dumps(sorted(log), ensure_ascii=False, indent=1) + "\n"
)
