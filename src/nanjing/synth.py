"""Rebuild the 18 original synthetic samples used in this particular cut.

The Chongqing workprint and Suzhou synthesisers consume a common random stream
within each film. Restore the actual PCG64 state at the start of each used group
so that unrelated scenes (e.g. a simmering hotpot) need not be rendered.
"""

from pathlib import Path
import json
import numpy as np
from scipy.io import wavfile as wav
from scipy.signal import butter, sosfilt
from beijing.mix import space
from beijing.synth import arc, place, air as brush_noise

HERE = Path(__file__).resolve().parent
AUDIO = HERE.parents[1] / "build/nanjing/audio"
states = json.loads((HERE / "sources/cue-states.json").read_text())
r = np.random.Generator(np.random.PCG64(1222))


def resume(name):
    r.bit_generator.state = states[name]


R = 48000
tau = 2 * np.pi


def axis(s):
    return np.arange(round(R * s)) / R


def env(t, a=0.01, b=0.01):
    z = np.minimum(np.minimum(t / a, (t[-1] - t) / b), 1)
    return z * z * (3 - 2 * z)


def unit(x):
    return x / (np.max(abs(x)) + 1e-10)


def air(t, lo, hi):
    y = sosfilt(
        butter(3, [lo, hi], fs=R, btype="bandpass", output="sos"),
        r.normal(size=t.shape),
    )
    return y / (np.std(y) + 1e-8)


def tone(f, t):
    return np.sin(f * t * tau) if np.isscalar(f) else np.sin(np.cumsum(f) * tau / R)


def add(x, a, sound, gain=1):
    i = round(a * R)
    n = min(len(sound), len(x) - i)
    if n <= 0:
        return
    x[i : i + n] += gain * sound[:n]


def cue(name, x, peak=0.3, pan=0, room=0.15, move=0):
    x = unit(x)
    y = np.stack([x, x], axis=1)
    for c in [0, 1]:
        for j in range(21):
            d = int(R * (0.014 + j * 0.010 + r.uniform(-0.003, 0.003)))
            if d < len(y):
                y[d:, c] += room * 0.52 * r.uniform(-1, 1) * np.exp(-j * 0.174) * x[:-d]
    y *= env(axis(len(x) / R), 0.001, 0.016)[:, None]
    p = np.linspace(pan - move, pan + move, len(x))
    y *= np.sqrt(np.maximum(0.01, 1 + np.stack([-p, p], axis=1)))
    file = name + ".wav"
    wav.write(AUDIO / file, R, (unit(y) * peak).astype("float32"))


def tap(freq=320, decay=0.08, wood=0.6):
    t = axis(min(1.5, 6 * decay))
    b = 0.42 * air(t, 89, 362) * np.exp(-t / (decay * 0.71))
    for j in [1, 1.63, 2.55, 4.82]:
        b += (
            tone(freq * j * (1 + 0.1 * np.exp(-t / 0.006)), t)
            * np.exp(-t / (decay / j**0.31))
            / j
        )
    b += wood * air(t, 860, 3120) * np.exp(-t / 0.009)
    return unit(b * env(t, 0.0013, 0.018))


def ping(freq=600, decay=0.43):
    t = axis(min(3.5, decay * 6))
    z = t * 0
    for i, (k, g) in enumerate(
        [
            (1, 1),
            (1.003, 0.31),
            (2.003, 0.26),
            (2.67, 0.078),
            (3.972, 0.15),
            (5.34, 0.05),
        ]
    ):
        z += tone(freq * k, t) * g * np.exp(-t / decay * (1 + i * 0.37))
    z += 0.27 * air(t, 450, 4200) * np.exp(-t / 0.008)
    return unit(z * env(t, 0.003, 0.04))


def soles(n):
    t = axis(0.38)
    x = 0 * t
    add(x, 0.006, tap(r.uniform(98, 149), 0.041, 0.66), 0.9)
    add(x, 0.049, tap(r.uniform(199, 267), 0.023, 0.64), 0.34)
    x += 0.15 * air(t, 811, 2860) * env(t, 0.034, 0.1) * np.exp(-t / 0.059)
    x += 0.15 * air(t, 326, 705) * env(t, 0.006, 0.11) * np.exp(-t / 0.087)
    if n % 3 == 1:
        add(
            x,
            0.048,
            0.034 * unit(air(t, 560, 1900) * np.exp(-t / 0.036) * env(t, 0.02, 0.26)),
        )
    return x


def motor(name, dur, freq, peak, sweep=0.18):
    t = axis(dur)
    vel = 0.6 + 0.4 * np.sin(t * np.pi / dur)
    f = freq * (1 + 0.081 * np.cos(t * np.pi / dur) + 0.009 * np.cos(t * 7))
    x = air(t, 75, 203) * 0.51 + 0.24 * air(t, 206, 461) + air(t, 663, 1033) * 0.056
    x += tone(f, t) * 0.48 + tone(f * 2.013, t) * 0.39 + tone(3.005 * f, t) * 0.17
    cue(name, x * vel * env(t, 0.41 * dur, 0.43 * dur), peak, 0, 0.35, sweep)


def wood(y, at, v, f=302, p=0, life=0.053):
    t = axis(life * 9)
    z = 0 * t
    for a, k, d in [
        (1, 1, 0.87),
        (0.74, 1.37, 0.54),
        (0.51, 2.57, 0.48),
        (0.39, 4.53, 0.31),
        (0.11, 6.33, 0.24),
    ]:
        z += a * np.exp(-t / (d * life)) * np.sin(tau * f * k * t)
    z += 0.58 * np.exp(-t / 0.014) * brush_noise(r, t, 173, 1653)
    place(y, at, z * arc(t / 0.0018), v, p)


def brush(y, at, v, d, f, g, p=0.0):
    t = axis(d)
    u = t / d
    noise = brush_noise(r, t, f, g)
    z = noise * arc(u / 0.27) * arc((1 - u) / 0.49)
    z *= np.interp(u, np.linspace(0, 1, 16), r.uniform(0.48, 1.13, 16))
    place(y, at, z, v, p)


def generate():
    AUDIO.mkdir(parents=True, exist_ok=True)
    resume("tread")
    cue("03-Tread1", soles(1), 0.125 - 0.011, -0.18)
    resume("traffic")
    motor("04-Cab", 3.27, 94, 0.139, 0.8)
    motor("05-Train", 8.89, 81, 0.259, 0.39)
    resume("stone")
    for j in range(12):
        cue(
            f"07-Stone{j:02d}",
            soles(j),
            0.211 if j % 2 == 0 else 0.159,
            -0.22 + 0.04 * (j % 2),
            0.47,
        )
    resume("bowl")
    cue("08-Bowl", ping(982, 0.18), 0.117, 0.47, 0.41)
    resume("boat")
    motor("17-Boat", 9.1, 73.5, 0.129, 0.61)

    # Suzhou's paper brush with a short wooden tap.
    resume("ink")
    s = np.zeros((round(R * 1.26), 2))
    brush(s, 0.02, 0.12, 0.81, 312, 1362)
    brush(s, 0.11, 0.09, 0.62, 1123, 3074)
    wood(s, 0.037, 0.10, 316, life=0.016)
    s = space(r, s, 0.49, 0.19, 0.019)
    s *= 10 ** (-25 / 20) / np.max(np.abs(s))
    s[-2304:] *= arc(np.arange(2304)[::-1] / 2303)[:, None]
    wav.write(AUDIO / "ink.wav", R, s.astype("float32"))


if __name__ == "__main__":
    generate()
