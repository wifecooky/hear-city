"""Measured sound edits. All offsets are in decoded sample time, before varispeed."""

from functools import lru_cache
import subprocess
from pathlib import Path
import numpy as np
from scipy import signal
from beijing.synth import R, band, arc, place
from beijing.foley import Foley


@lru_cache
def read(n):
    p = Path("audio/field") / f"{n}.mp3"
    data = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(p),
            "-ac",
            "1",
            "-ar",
            str(R),
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(data, np.float32)


def region(n, start, end, hp, lp, attack, release, speed=1):
    raw = read(n)[round(start * R) : round(end * R)]
    if speed != 1:
        raw = signal.resample_poly(raw, 1000, round(speed * 1000))
    y = signal.sosfiltfilt(
        signal.butter(3, [hp, lp], btype="bandpass", fs=R, output="sos"), raw
    )
    t = np.arange(len(y)) / R
    y *= arc(t / attack) * arc((len(y) / R - t) / release)
    return y / max(1e-7, np.max(abs(y)))


def pan_tram(t):
    u = t / 5
    k = 0.354 + 0.61 * (0.6 * u + 0.4 * u * u)
    return np.clip(0.87 * ((555 + 925 * k) / 800 - 1), -0.85, 0.8)


def street(dst, cue):
    # Use only the two unaccompanied strikes and the later roll, avoiding the slate and the horn.
    car = region(437592, 6.461, 11.792, 100, 2990, 0.27, 0.35, 1.015)
    t = np.arange(len(car)) / R
    y = car * (0.45 + 0.55 * arc(t / 4.1)) * arc(t / 0.17) * arc((5.17 - t) / 0.85)
    y *= 1 - 0.366 * arc((t - 1.62) / 1.47)
    place(dst, 0, y, 0.156, pan_tram(t) * 0.78)
    # The rail texture sits behind the car. Delay the street reflections, never the direct hit.
    place(dst, 0.047, band(y, 154, 1300), 0.021, -pan_tram(t) * 0.38)
    start = 0.68
    speed = 0.927
    chime = region(437592, 2.407, 3.616, 365, 9120, 0.095, 0.21, speed)
    t = np.arange(len(chime)) / R
    at = start - (2.539 - 2.407) / speed
    place(dst, at, chime, 0.174, pan_tram(t + at))
    place(dst, at + 0.081, band(chime, 420, 3900), 0.018, -0.23)
    cue("前门车轮沿右侧靠近", 0.0)
    cue("铛铛车铜铃第一击", start)
    cue("铛铛车铜铃第二击", start + 0.355 / speed)


def camera(dst, at, second, cue):
    # Same analogue SLR, two exposures. The first movement anticipates the image by 1 frame.
    first, hit, reset = (8.48, 8.545, 8.7) if second else (3.795, 3.86, 4.01)
    start = first - 0.051
    y = region(516486, start, reset + 0.085, 235, 11800, 0.019, 0.067)
    t = np.arange(len(y)) / R + start
    # Keep the mechanical closure. Suppress the metallic after-ring and the separate release click.
    y *= 1 - 0.87 * arc((t - hit - 0.024) / 0.103)
    y *= 1 + 0.27 * arc((hit - t - 0.008) / 0.031)
    onset = at - (hit - start) + 0.036
    place(dst, onset, y, 0.249 if second else 0.297, 0.018 if second else -0.025)
    place(dst, onset + 0.034, band(y, 480, 5360), 0.015, -0.21)
    cue("胶片单反快门", at)
    cue("帘幕闭合主峰", at + 0.036)


def lens(dst, at, v):
    y = region(516486, 3.216, 3.688, 530, 5340, 0.033, 0.042)
    place(dst, at, y, 0.019 * v, -0.11)


def paper(dst, at, v, p):
    y = region(840192, 0.434, 1.165, 320, 9530, 0.105, 0.116)
    place(dst, at, y, 0.053 * v, p)


def fabric(dst, at, v):
    y = region(389633, 0.023, 0.541, 170, 4290, 0.057, 0.141)
    place(dst, at, y, 0.032 * v, -0.13)


def shoes(dst, at, index, v, p):
    points = [0.040, 1.055, 2.215, 3.465, 4.805, 6.125]
    i = index % 6
    hit = points[i]
    start = max(0, hit - 0.046)
    rate = [1.014, 0.967, 1.09, 1.04, 0.992, 1.08][i]
    y = region(813622, start, hit + 0.389, 139, 6630, 0.009, 0.112, rate)
    place(dst, at - (hit - start) / rate, y, 0.156 * v, p)


def feather(dst, at, v, p, variant, wide=1):
    # Four short, isolated strokes cut from an indoor pigeon recording.
    src = [(1.06, 1.237), (1.214, 1.397), (1.384, 1.618), (0.271, 0.521)]
    l, r = src[variant % len(src)]
    y = region(701283, l, r, 133, 7100, 0.022, 0.059, 1 / wide)
    place(dst, at, y, v, p)


class FieldFoley(Foley):
    stroke = 0

    def flap(self, at, v, p, d=1):
        # Preserve the existing trajectory phase. Mix the wing tip with the lower air impulse.
        feather(self.cues, at, v * 0.76, p, self.stroke, d)
        if v > 0.02:
            body = region(389633, 0.087, 0.326, 108, 1300, 0.022, 0.075, 0.98 / d)
            place(self.cues, at - 0.023, body, v * 0.47, p)
        self.stroke += 1
