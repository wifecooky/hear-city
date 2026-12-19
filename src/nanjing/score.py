"""Cut the supplied Suno A recording. Times below are in seconds at 48 kHz."""

from fractions import Fraction
import hashlib
import numpy as np
from scipy import ndimage, interpolate, signal
from media import meter
from foley import R, N, load

# Used to distinguish another export of the same track from the source of this edit.
SOURCE_SHA256 = "455c6d4d3e76980e2d5d5f5caefaa09080dd6625fc30a59a4302335894d092f0"


def arrange(src):
    if hashlib.sha256(src.read_bytes()).hexdigest() != SOURCE_SHA256:
        print("输入文件与发行版原曲不同，请核对乐句和切点。")
    raw = load(src, duration=196, c=2)
    if len(raw) < round(194.67 * R):
        raise ValueError("需要至少 194.67 秒的《一城入书》A 版原曲")
    out = np.zeros((N, 2), dtype=np.float64)

    def part(source, end, picture, fadein, fadeout, db):
        lo, hi, pos = [round(x * R) for x in [source, end, picture]]
        y = raw[lo:hi].astype(float)
        count = min(len(y), N - pos)
        y = y[:count]
        # Equal-power ramps for the internal overlap, cosine-squared elsewhere.
        for d, a in ((fadein, y), (fadeout, y[::-1])):
            n = round(d * R)
            a[:n] *= (
                np.sin(np.linspace(0, np.pi * 0.5, n))
                ** (1 if 18 < picture < 21 else 2)
            )[:, None]
        out[pos : pos + count] += y * 10 ** (db / 20.0)

    # 16 s bowed melody / 22 s high note / 38.5 s page break
    part(0, 19.88, 1.60, 0.011, 1.17, 0.0)
    part(39.18, 60.32, 18.15, 2.32, 0.94, -0.66)
    # Change of key at the turn of the page. Leave space for the three scissor strokes.
    part(149.02, 167.746, 39.16, 1.83, 0.33, -0.2)
    # Plucked strings into the final cadence. Keep the acoustic tail, no pitch or tempo change.
    part(180.36, 194.67, 62.57, 0.8, 0.65, -0.7)

    def ride(y, keys):
        t, v = zip(*keys)
        return y * 10 ** (
            interpolate.PchipInterpolator(t, v)(np.arange(N) / R)[:, None] / 20.0
        )

    out = ride(
        out,
        [
            (0, -3),
            (1.72, -1.3),
            (3.84, 1.43),
            (4.45, -0.8),
            (5.43, 1.2),
            (6.72, -0.3),
            (7.56, 1.1),
            (10, 0.8),
            (13.9, 0.1),
            (16, 0.5),
            (19.4, -0.65),
            (21.82, -1.88),
            (23.9, -1.05),
            (26.45, 0),
            (28.92, 1.25),
            (31.83, 0.3),
            (34.89, 0.5),
            (37.42, 0),
            (38.58, -2.04),
            (40.63, -1.57),
            (42.4, -1.9),
            (45.85, -0.9),
            (47, 0.8),
            (49, 2.38),
            (53.07, 1.92),
            (55.57, 0.4),
            (57.49, -1),
            (61, 0),
            (63.49, 0),
            (64.72, -0.4),
            (66.45, -1.64),
            (67.93, -0.45),
            (69.34, -1.2),
            (70.2, 0.43),
            (72.75, 0.05),
            (74.26, -0.8),
            (76, -3),
        ],
    )

    def limit(y):
        p = np.max(np.abs(y.reshape(-1, 240, 2)), axis=(1, 2))
        peak = ndimage.maximum_filter1d(p, 13)
        gain = ndimage.gaussian_filter1d(
            np.minimum(1.0, 0.759 / (peak + 0.00001)), 2.15
        )
        return (
            y
            * np.interp(np.arange(N) / R, np.arange(len(gain)) * 0.005 + 0.0025, gain)[
                :, None
            ]
        ).astype(np.float32)

    out = limit(out * 10 ** ((-16.7 - meter(out)[0]) / 20.0))

    # Match the intermediate signed 16 bit stem used during picture editing.
    return np.rint(32767 * out).astype("<i2").astype(np.float32) / 32768.0, raw


def page_turn(base, raw):
    # Carry bowed strings across the move from Taicheng to the sketchbook.
    t = np.arange(len(base)) / R

    def ease(x, a, b):
        u = np.clip((x - a) / (b - a), 0, 1)
        return u * u * (3 - 2 * u)

    def at(source, anchor, a, b, semitone=0):
        # A polyphase rate converter keeps left and right in lockstep, with no artificial sustain.
        ratio = Fraction(2 ** (-semitone / 12)).limit_denominator(2048)
        back = round(anchor * R)
        start = round(source * R)
        lo = start - round((anchor - a) * R / float(ratio)) - 512
        hi = start + round((b - anchor) * R / float(ratio)) + 512
        part = raw[lo:hi]
        data = (
            signal.resample_poly(
                part, ratio.numerator, ratio.denominator, axis=0, window=("kaiser", 10)
            )
            if semitone
            else part
        )
        marker = int(round((start - lo) * float(ratio)))
        out = np.zeros_like(base)
        left = round(a * R)
        right = round(b * R)
        out[left:right] = data[marker + left - back : marker + right - back]
        return out

    def ride(y, keys):
        x, v = zip(*keys)
        u = np.clip(t, x[0], x[-1])
        y *= 10 ** (interpolate.PchipInterpolator(x, v)(u)[:, None] / 20.0)
        return y

    def trim(y, a, b):
        y *= ease(t, a, b)[:, None]
        return y

    def combine(x, y, a, b):
        k = ease(t, a, b)[:, None]
        return x * np.cos(k * np.pi / 2) + y * np.sin(k * np.pi / 2)

    def splice(x, y, a, b):
        return x + (y - x) * ease(t, a, b)[:, None]

    def foundation():
        a = at(59.77, 38.74, 36.6, 42.3)
        return ride(
            a,
            [
                (36.8, -1.6),
                (37.42, -2),
                (38.5, -3.2),
                (38.86, -3.35),
                (39.42, -1.4),
                (40.3, -1.6),
                (41.6, -3),
            ],
        )

    def bridge(landing):
        b = at(149.0, landing, 36.4, 59.5, -1)
        ride(
            b,
            [
                (37.0, -5.5),
                (38.74, -6.15),
                (39.7, -6.45),
                (40.6, -4.55),
                (41.35, -3.65),
                (42.4, -3.23),
                (46, -2.14),
                (47.64, -0.56),
                (49.62, 1.05),
                (53.77, 0.64),
                (56.37, -0.94),
                (58.12, -2.06),
                (59.5, -4.63),
            ],
        )
        end = landing + (167.756 - 149) * 2 ** (1 / 12)
        return trim(b, end, end - 0.4)

    def rebuild(landing, a, b):
        y = combine(foundation(), bridge(landing), a, b)
        y = splice(base, y, 36.78, 37.36)
        return splice(y, base, 59.63, 60.25)

    region = slice(round(36.78 * R), round(58.62 * R))
    song = rebuild(38.74, 38.53, 39.86).astype("<f4")
    chosen = base.copy()
    chosen[region] = song[region]
    return chosen


def music(src):
    return page_turn(*arrange(src))
