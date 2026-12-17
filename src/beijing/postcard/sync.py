"""Spot effects and mix. No voice, continuous noise bed or music generator."""

import sys
import numpy as np, json
from pathlib import Path
from scipy.io import wavfile
from scipy import signal
import field
from beijing.synth import R, air, time, arc, place, band
from walkabout import backtime, walk
from numpy import sin, cos

log = []


def cue(name, t):
    log.append([round(t, 4), name])


f = field.FieldFoley()
if "--effects-only" in sys.argv:
    score = np.zeros((80 * R, 2), np.float32)
else:
    score = wavfile.read("audio/score.wav")[1]
f.calls = np.zeros_like(score)
f.cues = np.zeros_like(score)
rng = f.rng


def touch(at, length, lo, hi, v, p=0.0):
    t = time(length)
    y = air(rng, t, lo, hi)
    place(
        f.cues,
        at,
        y
        * (sin(np.pi * t / length) ** 1.46)
        * (0.71 + 0.15 * sin(87 * t) + 0.14 * cos(253 * t)),
        v,
        p,
    )


step_index = 0


def step(at, p, gain=1):
    global step_index
    cue("倒退踏地" if at < 17 else "踏上石阶", at)
    field.shoes(f.cues, at, step_index, gain, p)
    step_index += 1


def whistle(t, d, num, v, p, q, shape=0, stop=False):
    cue("鸽哨", t)
    f.whistle(t, d, 440 * 2 ** ((num - 69) / 12), v, p, q, shape, stop)


rate, water = wavfile.read("audio/water.wav")
assert rate == R


def oar(at, offset, duration, volume, pan):
    t = time(duration)
    y = band(water[round(offset * R) : round(offset * R) + len(t)], 134, 6420)
    y = y * arc(t / 0.125) * arc((duration - t) / 0.31)
    place(
        f.cues,
        at,
        0.7 * np.tanh(0.33 * y / (np.std(y) + 1e-10)),
        volume,
        pan + 0.13 * (t / duration - 0.5),
    )


fps = 48


def focus(at, volume=1):
    cue("手动调焦", at)
    field.lens(f.cues, at, volume)


def coat(at, v):
    field.fabric(f.cues, at, v / 0.021)


field.street(f.cues, cue)
coat(6.63, 0.012)
focus(8.46, 0.74)
focus(11.37, 0.43)

# Find footfalls on the direction-reversed path, not on a metronome.
for side in [0, 1]:
    last = 0
    for i in range(4 * fps):
        ft = walk.pose(0.029 - backtime(i / fps), 21)[0][side][2]
        if ft.lift <= 0.001 and last > 0.001:
            step(13 + i / fps, 0.34 - 0.17 * backtime(i / fps), 0.77)
        last = ft.lift
focus(18.49)
whistle(19.42, 2.53, 69, 0.070, -0.78, 0.86, 1)
f.passby(21, 20.94, 1.08, 1.72, 1.56, 1, 0.081)
# She keeps watching as the bird crosses to the right beyond the viewfinder.
field.camera(f.cues, 21, False, cue)
f.flap(21.47, 0.021, 0.72)
f.flap(21.78, 0.012, 0.81)
coat(23.39, 0.012)


whistle(24.59, 2.88, 69, 0.043, 0.65, -0.35, 1)
f.passby(26, 28.19, 1.89, 0.137, 1.56, 1, 0.102)
whistle(26.79, 2.73, 69, 0.076, -0.71, 0.86, 1)
oar(30.05, 5.2, 1.82, 0.047, -0.43)
oar(31.98, 1.52, 1.79, 0.032, 0.33)
f.passby(30, 31.98, 1.72, 4, 1.56, 1, 0.055)
whistle(34.16, 3.35, 69, 0.041, -0.78, 0.84, 1)
touch(36.19, 1.91, 250, 1175, 0.013, -0.62)
for i in range(11):
    at = 39 + (i + 0.83) / 1.84
    step(at, -0.32 + 0.057 * i, 0.61 + 0.18 * (i / 10))


focus(54.18, 0.91)
coat(57.43, 0.021)
touch(59.64, 1.28, 296, 1074, 0.009, -0.22)
whistle(61.26, 2.84, 69, 0.044, 0.58, 0.82, 1)
coat(62.77, 0.014)
focus(64.14, 0.87)
whistle(64.78, 1.945, 69, 0.056, 0.87, 0.47, 1, True)
for j, on in enumerate([65.65, 65.98, 66.31, 66.64, 66.969]):
    f.flap(
        on,
        [0.022, 0.047, 0.063, 0.075, 0.033][j],
        [0.82, 0.8, 0.68, 0.52, 0.48][j],
        1.17,
    )
cue("近爪落栏", 66.75)
cue("远爪落栏", 66.75 + 2 / 48)
for at, h, v, d in [(66.75, 437, 0.021, 0.015), (66.75 + 2 / 48, 331, 0.013, 0.014)]:
    f.knock(at, h, v, 0.46, d)
field.feather(f.cues, 67.16, 0.014, 0.43, 2, 1.14)
field.camera(f.cues, 70, True, cue)
cue("主照片落进手记", 72.38)
field.paper(f.cues, 72.14, 0.45, -0.14)
cue("小照片归位", 74.19)
field.paper(f.cues, 74.02, 0.35, 0.34)

fx = band(1.05 * f.calls + f.cues, 62, 13140)
for ch, delay in [(0, 0.056), (1, 0.079)]:
    length = round(R * delay)
    fx[length:, ch] += fx[:-length, 1 - ch] * 0.044
fx *= 1.104
n = len(fx)
t = np.arange(n) / R


def window(a, b, ramp=0.36):
    return arc((t - a) / ramp) * arc((b - t) / ramp)


ducks = (
    1
    - 0.19 * window(13.1, 17.0)
    - 0.17 * window(26.44, 29.4)
    - 0.13 * window(38.76, 44.76)
    - 0.29 * window(54, 57)
    - 0.41 * window(59.69, 67.39, 1.14)
    - 0.2 * window(69.64, 70.43, 0.15)
)
music = score * ducks[:, None]
z = music + fx
peak = np.max(abs(z), axis=1)
env = (
    signal.sosfiltfilt(
        signal.butter(1, 11, btype="low", output="sos", fs=R), np.square(peak)
    )
    ** 0.5
)
z = z * np.minimum(1, (0.137 / np.maximum(env, 0.0001)) ** 0.53)[:, None]
out = np.tanh(z * 1.72) * 1.082
print(
    "rms/peak",
    [
        (round(float(np.std(x)), 4), round(float(np.max(abs(x))), 3))
        for x in (score, fx, out)
    ],
)
wavfile.write("audio/foley.wav", R, fx.astype("float32"))
wavfile.write("audio/mix.wav", R, out.astype("float32"))
Path("sources/foley.json").write_text(
    json.dumps(sorted(log), ensure_ascii=False, indent=1)
)
