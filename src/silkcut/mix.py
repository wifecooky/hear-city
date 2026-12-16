"""Scene automation and one shared master gain. The delivered stems sum to the print."""

from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
from beijing.mix import meter, db
from beijing.synth import arc
from .players import R, LENGTH, OUT

TARGET = -16.0
BLOCK = R // 1000


def read(stem):
    rate, y = wavfile.read(OUT / ("dry-" + stem + ".wav"))
    assert rate == R and y.shape == (R * LENGTH, 2) and np.isfinite(y).all()
    return y


def automate():
    music, effects = read("music"), read("effects")
    t = np.arange(0, R * LENGTH, BLOCK) / R
    under = np.zeros_like(t)
    for a, b, depth, ease in [
        (0.13, 1.64, 1.9, 0.31),
        (3.12, 3.88, 1.2, 0.33),
        (5.44, 6.50, 2.8, 0.25),
        (7.86, 11.43, 1.4, 0.28),
        (12.48, 12.94, 1.5, 0.28),
        (21.44, 24.27, 2.2, 0.34),
        (27.65, 28.11, 1.6, 0.33),
        (37.85, 39.24, 2.5, 0.43),
        (46.48, 48.16, 1.8, 0.55),
        (51.6, 53.90, 1.2, 0.55),
        (55.61, 56.44, 1.7, 0.38),
        (66.03, 66.65, 1.6, 0.49),
        (68.59, 69.32, 1.4, 0.48),
    ]:
        under -= depth * arc((t - a + ease) / ease) * arc((b + ease - t) / ease)
    levels = [
        (0, 5),
        (3.8, 5),
        (5.4, 4),
        (6.8, 3),
        (8, 2.9),
        (12, 3.2),
        (15, 3.7),
        (16.25, 5.9),
        (20.8, 5.9),
        (21.40, 2),
        (24.34, 1.8),
        (25.13, 2),
        (29, 3),
        (32.77, 7),
        (36.75, 7),
        (37.75, 4.4),
        (41.7, 4),
        (44, 2),
        (48.5, 2),
        (49.63, 7),
        (50.94, 3),
        (54.5, 3),
        (55, -0.4),
        (59.6, 2),
        (60.42, 2),
        (65, 5),
        (72, 5),
    ]
    for y, g in [(music, under), (effects, np.interp(t, *zip(*levels)))]:
        y *= np.repeat(db(g), BLOCK)[:, None]
    return music, effects


def print_stems():
    a, b = automate()
    y = a + b
    # Slow, gentle compression follows phrases. One peak envelope preserves phase and stereo.
    blocks = y.reshape(-1, BLOCK * 2)
    pk = maximum_filter1d(np.max(abs(blocks), axis=1), size=45)
    power = gaussian_filter1d(np.mean(blocks**2, axis=1), 124)
    ride = db(-0.32 * np.maximum(10 * np.log10(power + 1e-10) + 24, 0))
    with TemporaryDirectory() as tmp:
        target = TARGET - meter(y, Path(tmp) / "lufs.wav")[0]
        for _ in range(4):
            g = ride * db(target)
            limit = gaussian_filter1d(np.minimum(1, 0.774 / (pk * g + 1e-10)), 5)
            gain = np.repeat(limit * g, BLOCK).astype("float32")[:, None]
            m, e = a * gain, b * gain
            mix = m + e
            level, peak = meter(mix, Path(tmp) / "lufs.wav")
            print(
                "Master",
                level,
                "LUFS",
                peak,
                "dBTP. Peak reduction",
                round(float(-20 * np.log10(limit.min())), 1),
                "dB",
            )
            if abs(TARGET - level) <= 0.1:
                break
            target += TARGET - level
    assert abs(TARGET - level) < 0.3 and peak < -0.9
    for x, name in [(m, "music"), (e, "effects"), (mix, "mix")]:
        assert np.isfinite(x).all() and np.max(abs(x)) < 1
        wavfile.write(OUT / (name + ".wav"), R, x)


if __name__ == "__main__":
    print_stems()
