from scipy.io import wavfile
from scipy.signal import fftconvolve
import numpy as np
import subprocess as sp

sr, score = wavfile.read("score.wav")
score = score / 32768.0
T = np.arange(len(score)) / sr


def wave(f):
    return wavfile.read(f + ".wav")[1] / 32768


def out(f, q):
    wavfile.write(f + ".wav", sr, np.int16(np.clip(q, -1, 1) * 32766))


print("score RMS", np.mean(score**2) ** 0.5)
# reversed breath cut from the very same first drop and its decay
score[:61000] += score[65400:126400][::-1] * np.linspace(0, 0.154, 61000)[:, None] ** 1.1
score[:61000] *= np.minimum(1, (61000 - np.arange(61000))[:, None] / 2700)
# leave room for the original drop
score *= 0.83
out("film_audio", score)
subs = []
v = np.zeros(len(T))
ducks = np.ones_like(v)
starts = [1.89, 4.05, 8.42, 12.98, 17.47, 22.05, 26.7, 31.69, 36.58, 38.5]
lines = open("../assets/voice/lines.txt", encoding="utf-8").read().splitlines()
for i, st in enumerate(starts):
    name = f"voice-{i + 1}"
    sp.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-i",
            f"../assets/voice/{i + 1}.wav",
            "-af",
            "highpass=f=92,atempo=0.952,equalizer=f=2550:t=q:w=1.1:g=1.45",
            name + "m.wav",
        ],
        check=True,
    )
    a = wave(name + "m")
    if i == 6:
        cut = int(sr * 1.64)
        a = np.r_[a[:cut], np.zeros(int(sr * 0.24)), a[cut:]]
    ii = np.flatnonzero(abs(a) > 0.004)
    a = a[max(ii[0] - 1350, 0) : ii[-1] + 3300]
    a *= 0.146 / np.mean(a**2) ** 0.5
    a = np.tanh(1.15 * a)
    a[:190] *= np.linspace(0, 1, 190)
    a[-290:] *= np.linspace(1, 0, 290)
    ix = round(st * sr)
    end = st + len(a) / sr
    v[ix : ix + len(a)] += a
    sub = lines[i].strip("。").replace("，", "  ")
    subs.append((round(st - 0.145, 3), round(end + 0.14, 3), sub))
    ducks = np.minimum(ducks, np.clip(np.maximum(st - T - 0.062, T - end - 0.15) / 0.44, 0, 1))
print(subs)
open("cues.txt", "w", encoding="utf-8").write(repr(subs))
rr = np.random.default_rng(16)
mix = score * (0.275 + 0.55 * (ducks * ducks * (3 - 2 * ducks)))[:, None]
for j in range(2):
    t = T[:sr]
    ir = rr.normal(size=sr) * np.exp(-t * 8) * np.minimum(t / 0.04, 1)
    ir = ir / np.linalg.norm(ir)
    mix[:, j] += v * 0.99 + 0.087 * fftconvolve(v, ir)[: len(v)]
print(abs(mix).max())
out("voice_audio", 0.97 * mix)
