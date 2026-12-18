"""Four phrases of the original Chengdu A recording, in release order."""

import subprocess as sp
import numpy as np
from media import meter
from foley import R, n, ramp


def edit(track):
    x = np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-i",
                str(track),
                "-ac",
                "2",
                "-ar",
                str(R),
                "-f",
                "f32le",
                "-",
            ]
        ),
        "<f4",
    ).reshape(-1, 2)
    score = np.zeros((n, 2))

    def part(start, src, end, gains):
        k, b, j = map(lambda z: round(z * R), (start, src, end))
        u = x[b : b + j - k]
        if len(u) != j - k:
            raise ValueError("原曲长度不足，最后一段需要读到第 168.43 秒")
        t = np.arange(len(u)) / R + start
        times, decibels = zip(*gains)
        a = 10 ** (np.interp(t, times, decibels) / 20)
        score[k : k + len(u)] += u * (a * ramp(len(u) / R, 0.023, 0.062))[:, None]

    # Pizzicato and the solo on the balcony.
    part(
        1.82,
        0,
        31.54,
        [
            (1.82, -14),
            (2.12, -5),
            (3.41, -1),
            (5.6, 1.7),
            (8.45, 1.1),
            (11.2, -0.6),
            (12.85, -2.4),
            (15.2, -2.4),
            (16.76, -7.8),
            (17.31, -10.2),
            (17.89, -5),
            (18.7, 1.5),
            (20.15, -3.2),
            (21.56, -3.6),
            (23.78, -1.6),
            (25.57, -0.2),
            (28.93, -0.9),
            (30.5, -2.2),
            (30.89, -6),
            (31.26, -13),
            (31.53, -59),
        ],
    )
    # On the clink of two ice lollies, a pickup to the first wide view.
    part(
        30.87,
        54.52,
        43.97,
        [
            (30.87, -50),
            (31.39, -12.7),
            (31.55, -10.9),
            (32.24, -3),
            (33.35, -0.5),
            (34.33, -2.1),
            (35.3, -2.3),
            (38.53, 0),
            (40.53, -1),
            (41.97, -4),
            (42.7, -8.5),
            (43.38, -17),
            (43.97, -64),
        ],
    )
    # A pause for the first distant sled before the strings return.
    part(
        45.05,
        100.51,
        67.51,
        [
            (45.05, -45),
            (45.43, -6.5),
            (45.97, -3.3),
            (47.34, 0),
            (49.75, 0),
            (50.54, -3.2),
            (52.25, -2.9),
            (54.29, -1.3),
            (57.1, -1),
            (58.9, -1.7),
            (60.42, 0.4),
            (62.09, 0.7),
            (63.14, -1.7),
            (64.5, -1.45),
            (65.53, -0.72),
            (66.33, -1.67),
            (66.95, -8.6),
            (67.34, -22),
            (67.51, -55),
        ],
    )
    part(
        66.38,
        162.81,
        72,
        [
            (66.38, -48),
            (66.75, -7.9),
            (67.08, -2),
            (67.74, 2.5),
            (68.44, 1.64),
            (70.38, 1.7),
            (71.2, -1),
            (71.73, -10),
            (72, -72),
        ],
    )
    level, pk = meter(score)
    print("raw", level, pk, flush=True)
    score *= 10 ** ((-16.5 - level) / 20)
    v = 0.815 * np.tanh(score / 0.815)
    level, pk = meter(v)
    v *= 10 ** (min(-16.55 - level, -2.04 - pk) / 20)
    return v.astype("<f4")
