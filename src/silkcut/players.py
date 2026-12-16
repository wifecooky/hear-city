"""Play stereo one-shot samples; no oscillators or MIDI synthesizer in the music bus."""

from functools import lru_cache
from pathlib import Path
import re
import warnings
import numpy as np
from scipy import signal
from scipy.io import wavfile
from beijing.synth import arc
from afterrain.edit import R, LENGTH
from .samples import DEST

OUT = Path("silkcut/audio")
OUT.mkdir(parents=True, exist_ok=True)


def blank():
    return np.zeros((R * LENGTH, 2), np.float32)


def load(path):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", wavfile.WavFileWarning)
        rate, x = wavfile.read(path)
    x = x.astype("float64")
    if x.ndim == 1:
        x = np.column_stack((x, x))
    return rate, x


@lru_cache(130)
def wave(name):
    sr, x = load(DEST / (name + ".wav"))
    x = x / np.max(abs(x))
    lo = 31 if name.startswith(("key", "bdrum", "bass", "cello")) else 60
    if name.startswith(("harp", "ensemble", "fx")):
        lo = 97
    x = signal.sosfilt(signal.butter(2, lo, btype="highpass", fs=sr, output="sos"), x, axis=0)
    step = int(0.025 * sr)
    ev = np.mean(x[: len(x) // step * step].reshape(-1, step * 2) ** 2, axis=1)
    max_rms = np.sqrt(np.max(np.convolve(ev, [0.25] * 4)))
    # Keep natural bow fronts but remove silence before key and mallet attacks.
    idx = np.argmax(np.max(abs(x), axis=1) > max_rms * 0.077)
    pos = max(0, idx - int(0.006 * sr))
    return sr, (x[pos:] / max_rms).astype("float32")


def root(k):
    m = re.fullmatch(r"([A-G]s?)([0-9])", k)
    return int(m[2]) * 12 + dict(C=0, D=2, E=4, F=5, Fs=6, G=7, A=9, B=11)[m[1]]


# Sample sets label middle C differently.
instruments = {}
for p in sorted(DEST.glob("*.wav")):
    parts = p.stem.split("_")
    k = parts[0]
    if k not in ["key", "harp", "bass", "cello", "viola", "pizz", "spic", "ensemble"]:
        continue
    midi = root(parts[1]) + (12 if k in ("key", "harp") else 24)
    kind = k + ("_" + parts[2] if k == "key" else "")
    instruments.setdefault(kind, []).append((midi, p.stem))


def sound(bus, name, at, level, duration, pan=0, speed=1, attack=0.001, tail=0.25, width=0.64):
    rate, st = wave(name)
    start = round(at * R)
    if start >= len(bus):
        return
    speed *= rate / R
    n = min(round(duration * R), int((len(st) - 1) / speed), len(bus) - start)
    t = np.arange(n) / R
    # The pitch changes are small and the source has already been band-limited.
    pos = np.arange(n) * speed
    u = pos.astype("int32")
    y = st[u] + (st[u + 1] - st[u]) * (pos - u)[:, None]
    left, right = y.T
    mid = (left + right) * 0.5
    side = (left - right) * (0.5 * width)
    env = arc(t / attack) * arc((n / R - t) / min(tail, n / R * 0.64))
    x = (
        level
        * env[:, None]
        * np.stack(((mid + side) * np.sqrt(1 - pan), (mid - side) * np.sqrt(1 + pan)), axis=1)
    )
    a = max(start, 0)
    bus[a : start + n] += x[a - start :]


rng = np.random.default_rng(1182)


def note(bus, kind, at, m, vel, d, pan=0, tail=None, bright=False):
    bowed = kind in ("ensemble", "viola", "cello")
    key = kind + (("_mf" if bright else "_pp") if kind == "key" else "")
    n, name = min(instruments[key], key=lambda pair: abs(pair[0] - m))
    shift = (m - n) + (0.049 if kind == "harp" else 0)
    v = vel * rng.uniform(0.953, 1.04)
    ts = at + rng.uniform(-0.009, 0.011)
    if bowed:
        ts -= 0.126
    if tail is None:
        tail = 0.55 if bowed else (0.39 if kind in ("key", "harp") else 0.125)
    sound(
        bus,
        name,
        ts,
        v,
        d + tail,
        pan,
        2 ** (shift / 12),
        min(0.25, d * 0.33) if bowed else 0.00135,
        tail,
        0.82 if kind == "key" else 0.66,
    )
