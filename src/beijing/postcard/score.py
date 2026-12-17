"""An 80-second offline cut from two local instrumental Suno A takes."""

import subprocess, sys
import numpy as np
from scipy.io import wavfile
from beijing.synth import R, arc

out = np.zeros((80 * R, 2), np.float32)


def source(name):
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            name,
            "-ac",
            "2",
            "-ar",
            str(R),
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


lake = source(sys.argv[1])
coda = source(sys.argv[2])
if len(lake) < round(56.09 * R) or len(coda) < round(72.32 * R):
    raise ValueError("请提供足够长的千岛湖 A 与杭州 A 原曲")


def lay(song, src, dst, d, a, b, gain):
    n = round(d * R)
    xx = song[round(src * R) : round(src * R) + n]
    t = np.arange(len(xx)) / R
    env = gain * arc(t / a) * arc((len(xx) / R - t) / b)
    out[round(R * dst) : round(R * dst) + len(xx)] += xx * env[:, None]


# Bell, then the first pizzicato. Withdraw before the wind-whistle enters.
lay(lake, 0, 1.91, 18.93, 0.047, 1.76, 0.455)
# A second downbeat as we see the roof figurines. The strings bloom at 45.87s.
lay(lake, 17.23, 25.89, 38.86, 1.46, 2.11, 0.47)
# D resolves to G after the two feet settle onto the timber.
lay(coda, 56.41, 63.83, 16.01, 1.45, 1.29, 0.694)
wavfile.write("audio/score.wav", R, out)
