"""48 kHz production foley. All timings remain attached to the approved shot clock."""

from pathlib import Path
import json
import hashlib
from functools import lru_cache
import subprocess as sp
from math import cos
import numpy as np
from scipy import signal
from scipy.io import wavfile
from paper import walkdist, stroll, fairwalk, STEP

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BUILD = ROOT / "build/nanjing"
Q = BUILD / "audio"
R = 48000
N = R * 76


def field_recordings():
    files = {}
    for label, item in json.loads(
        (HERE / "sources/foley.json").read_text(encoding="utf8")
    ).items():
        file = ROOT / item["file"]
        if hashlib.sha256(file.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"素材与发行版不符 {file}")
        files[label] = file
    return files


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


def render():
    fx = np.zeros((N, 2), np.float32)
    log = []
    files = field_recordings()

    def mix(z, t, v, p, note, source):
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
        src,
        t,
        v,
        p=0,
        st=0,
        d=1.5,
        rate=1,
        lo=110,
        hi=7000,
        fi=0.009,
        fo=0.095,
        note="",
    ):
        z = sample_clip(src, st, d)
        if rate != 1:
            z = np.interp(np.arange(0, len(z) - 1, rate), np.arange(len(z)), z)
        z = bp(z, lo, hi)
        mix(fade(z, fi, fo), t, v, p, note or src.stem, src.name)

    market = files["347020"]
    paper = files["840192"]
    cloth = files["389633"]

    def nr(name, t, vol, pan, st, d, k, lo, hi, attack, release, note):
        sound(
            files[Path(name).stem], t, vol, pan, st, d, k, lo, hi, attack, release, note
        )

    waves = files["352356"]
    nr(
        "682496.mp3",
        0.024,
        0.204,
        (-0.27, 0.19),
        14.17,
        3.68,
        1.005,
        115,
        2290,
        0.18,
        0.89,
        "轮渡汽笛",
    )
    for st, t, d, v, pan in [
        (1, 0.03, 6.16, 0.143, (-0.5, 0.37)),
        (9.49, 4.76, 4.61, 0.055, 0.17),
        (14, 32.64, 6.13, 0.053, 0.4),
        (1.23, 40.67, 5.35, 0.119, (-0.45, 0.43)),
        (11.01, 69.67, 6.24, 0.13, (-0.39, 0.63)),
    ]:
        sound(
            waves, t, v, pan, st, d, 0.95, 124, 3379, 0.55, 0.81, "江浪、湖水与船尾波"
        )
    for t in (0.02, 41.1, 70.1):
        sound(
            Q / "17-Boat.wav",
            t,
            0.097,
            (-0.47, 0.44),
            0,
            5.9,
            0.99,
            53,
            836,
            0.37,
            0.85,
            "船行",
        )
    sound(
        Q / "05-Train.wav",
        0.1,
        0.124,
        (0.6, -0.55),
        0.56,
        4.54,
        1.013,
        53,
        2200,
        0.34,
        0.59,
        "长江大桥行车",
    )
    for i in range(9):
        for dt in (0, 0.104):
            sound(
                Q / "03-Tread1.wav",
                0.47 + 0.448 * i + dt,
                0.028 + 0.04 * dt,
                0.48 - 0.112 * i,
                0,
                0.21,
                1.096,
                116,
                975,
                0.021,
                0.081,
                "远处车轮",
            )
    sound(
        Q / "04-Cab.wav",
        12.06,
        0.063,
        (-0.56, 0.57),
        0.55,
        3.53,
        1.06,
        48,
        1225,
        0.26,
        0.36,
        "经过新街口",
    )
    sound(
        Q / "05-Train.wav",
        14.67,
        0.105,
        (0.63, -0.7),
        0.49,
        2.08,
        1.23,
        97,
        1164,
        0.44,
        0.67,
        "迎面公交",
    )
    for t, st, m, v in [
        (8.81, 2.23, 6.8, 0.051),
        (12.21, 0.2, 3.95, 0.048),
        (23.15, 6.6, 3.04, 0.027),
        (27.59, 0.44, 4.86, 0.031),
        (40.67, 2.2, 5.84, 0.052),
        (46.34, 0.24, 4.41, 0.028),
        (55.02, 0.47, 5.91, 0.042),
        (59.64, 6.7, 4.25, 0.011),
        (63.29, 6.07, 4.13, 0.026),
        (70, 0.25, 3.68, 0.031),
    ]:
        sound(market, t, v, 0.1, st, m, 1.03, 153, 2329, 0.62, 0.64, "旅人和市声")
    for t, pan, n, v in [
        (6.63, 0.34, 5, 0.082),
        (9.51, 0.06, 2, 0.061),
        (33.38, -0.28, 3, 0.045),
        (43.16, 0.18, 3, 0.041),
        (47.22, -0.49, 3, 0.061),
        (51.91, -0.33, 3, 0.054),
    ]:
        for j in range(n):
            sound(
                cloth,
                t + 0.218 * j,
                v * (1 - 0.08 * j),
                pan + 0.074 * j,
                0,
                0.27,
                1.32 + 0.09 * cos(j),
                232,
                5687,
                0.022,
                0.076,
                "振翅",
            )
    sound(
        files["435054"],
        6.57,
        0.064,
        0.21,
        0.42,
        0.81,
        1.04,
        1423,
        7414,
        0.053,
        0.183,
        "墨燕出书",
    )
    for t, v, p in [
        (4.38, 0.133, -0.19),
        (6.29, 0.059, 0.25),
        (9.7, 0.073, -0.32),
        (21.67, 0.092, 0.23),
        (38.43, 0.14, -0.24),
        (40.74, 0.077, 0.27),
        (59.29, 0.139, 0.04),
        (63.36, 0.097, -0.22),
        (64.24, 0.103, 0.18),
        (66.77, 0.112, -0.1),
        (67.49, 0.065, 0.14),
    ]:
        sound(
            paper, t, v, p, 0.08, 0.89, 0.98, 150, 4877, 0.018, 0.13, "翻书或展开红纸"
        )
    # The peak of each recorded wing stroke is 142 ms into the sped-up sample.
    # Two downstrokes frame the glide. Let wet ink meet the word at 68.19.
    for stroke, v, pan in [
        (0.353, 0.055, (-0.69, -0.39)),
        (1.246, 0.044, (0.26, 0.53)),
    ]:
        sound(
            cloth,
            66.5 + stroke - 0.142,
            v,
            pan,
            0,
            0.27,
            1.32,
            232,
            5687,
            0.022,
            0.076,
            "归燕振翅",
        )
    sound(
        Q / "ink.wav",
        68.19 - 0.28,
        0.058,
        0.36,
        0,
        1.21,
        1.06,
        150,
        3800,
        0.07,
        0.17,
        "归燕落墨",
    )
    for t in (5.8, 52.13, 53.36):
        sound(
            Q / "ink.wav", t, 0.069, 0.03, 0, 1.21, 1.06, 150, 3800, 0.07, 0.17, "墨痕"
        )
    for t in (
        16.19,
        17.13,
        18.19,
        18.79,
        19.51,
        20.36,
        21.51,
        22.02,
        25.67,
        28.71,
        31.74,
        36.78,
    ):
        nr(
            "636833.mp3",
            t,
            0.047 if t < 21 else 0.038,
            (0.45, -0.31),
            7.6 + 3.2 * cos(t),
            1.06,
            0.92,
            271,
            5086,
            0.21,
            0.34,
            "树叶拂过",
        )
    for when, duration, scale, dist in [
        (22, 4.59, 0.589, stroll),
        (46, 4.5, 0.685, lambda v: walkdist(v * 1.2)),
        (55.5, 3.05, 0.656, fairwalk),
    ]:
        prev = 0
        for i in range(round(240 * duration)):
            k = int(
                dist(i / 240)
                / (STEP[{22: "stone", 46: "lane", 55.5: "bazaar"}[when]] * scale)
                + 1e-8
            )
            if k != prev:
                onset = when + i / 240
                if when == 22:
                    nr(
                        "636833.mp3",
                        onset,
                        0.084,
                        -0.1,
                        6.05 + (k % 5) * 0.53,
                        0.46,
                        1.143,
                        89,
                        4320,
                        0.021,
                        0.1,
                        "石象路踏叶",
                    )
                else:
                    sound(
                        Q / f"07-Stone{k % 12:02d}.wav",
                        onset,
                        0.058,
                        -0.31 + 0.6 * i / (duration * 240),
                        0,
                        0.29,
                        1.076,
                        104,
                        2864,
                        0.003,
                        0.074,
                        "走过青石板",
                    )
            prev = k
    for j in range(5):
        sound(
            Q / f"07-Stone{j:02d}.wav",
            27.81 + j * 0.642,
            0.063,
            -0.22 + 0.06 * j,
            0,
            0.33,
            1.02,
            120,
            1699,
            0.009,
            0.07,
            "石阶脚步",
        )
    sound(
        Q / "08-Bowl.wav",
        55.55,
        0.075,
        -0.4,
        0,
        1.03,
        0.99,
        140,
        4460,
        0.012,
        0.26,
        "街角瓷碗",
    )
    for hit, k, vol in [
        (55.1, 1.15, 0.068),
        (56.12, 1.13, 0.074),
        (58.43, 1.06, 0.091),
        (60.38, 1.00, 0.14),
        (61.39, 0.95, 0.157),
        (62.37, 1.064, 0.153),
    ]:
        nr(
            "426823.mp3",
            hit - (0.8763 - 0.553) / k,
            vol,
            0.16,
            0.553,
            0.49,
            k,
            278,
            6740,
            0.176,
            0.081,
            "剪刀合刃",
        )

    # A last small step in as the weight settles, followed by the bridge and falling paper cues.
    nr(
        "636833.mp3",
        27.033,
        0.044,
        -0.18,
        7.61,
        0.33,
        1.03,
        171,
        3159,
        0.012,
        0.12,
        "石象前收脚",
    )
    for at in (50.79, 59.001):
        sound(
            Q / "07-Stone07.wav",
            at,
            0.032,
            -0.16,
            0,
            0.22,
            0.98,
            101,
            2480,
            0.009,
            0.096,
            "收步",
        )
    for j in range(13):
        sound(
            Q / f"07-Stone{(j + 1) % 12:02d}.wav",
            41 + (j + 1) * STEP["cross"] * 0.305 / (1.2 * 141),
            0.019,
            -0.38 + j * 0.024,
            0,
            0.188,
            1.23,
            120,
            2098,
            0.005,
            0.076,
            "文德桥脚步",
        )
    for t in (60.53, 61.586, 62.679):
        sound(
            paper, t, 0.031, 0.15, 0.45, 0.252, 1.27, 542, 6123, 0.031, 0.11, "纸屑翻落"
        )
    for sec, db in [(0.058, 0.087), (0.093, 0.066), (0.14, 0.054), (0.213, 0.033)]:
        n = round(sec * R)
        fx[n:] += db * fx[:-n, ::-1].copy()
    fade(fx, 0.09, 0.68)

    if len(log) != 141:
        raise ValueError(f"Expected 141 cues, found {len(log)}")
    (BUILD / "events.json").write_text(
        json.dumps(sorted(log), ensure_ascii=False, indent=1) + "\n", encoding="utf8"
    )
    # Keep both intermediate PCM16 steps from the original edit.
    fx = (32766 * np.clip(fx, -1, 1)).astype("<i2").astype(np.float32) / 32768.0
    points = [
        (0, 1.03),
        (3, 1.12),
        (4.1, 1.16),
        (9.8, 1.13),
        (16, 1.30),
        (22, 1.18),
        (26.75, 1.23),
        (32, 1.24),
        (39, 1.06),
        (41, 1.28),
        (51, 1.15),
        (59.8, 1.14),
        (62.66, 1.15),
        (63.49, 1.19),
        (68.84, 1.03),
        (71, 1.20),
        (73.66, 0.98),
        (75.42, 1.26),
        (76, 0.65),
    ]
    fx = (fx * np.interp(np.arange(N) / R, *zip(*points))[:, None]).astype(np.float32)

    if np.max(abs(fx)) >= 1:
        raise ValueError("Foley would clip")
    pcm = np.rint(32767 * fx).astype("<i2")
    wavfile.write(BUILD / "effects.wav", R, pcm)
    return pcm.astype(np.float32) / 32768.0
