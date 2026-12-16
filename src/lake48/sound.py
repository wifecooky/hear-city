"""Water & light, in D. Acoustic score for the crossing and the return at dusk."""

from pathlib import Path
from math import sin, pi
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
from silkcut.players import note, sound, R
from .render import LENGTH as D

from afterrain.quiet_lake import blade
from silkcut.effects import brush, hit
from beijing.mix import meter, db, space
from beijing.synth import time, arc, band, place, air

OUT = Path("lake48/audio")
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(4931)


def blank():
    return np.zeros((R * D, 2), np.float32)


def score():
    keys, strings, harp, pizz, drums = [blank() for _ in range(5)]

    def piano(t, m, v=0.078, d=1.07, bright=False):
        note(keys, "key", t, m, v, d, (m - 63) * 0.007 - 0.078, bright=bright)

    def theme(events, level=0.085, bright=False):
        for t, m, length, accent in events:
            piano(t, m, level * accent, length, bright and accent >= 0.9)

    def notes(t, ns, vel=0.032, d=1.05, stride=0.118):
        for j, m in enumerate(ns):
            note(
                harp,
                "harp",
                t + j * stride,
                m,
                vel * (1 - 0.037 * j),
                d,
                0.22 - 0.016 * j,
            )

    def rolled(t, ns, vel=0.034, d=1.67):
        for j, m in enumerate(ns):
            piano(t + j * 0.041, m, vel * (1 - 0.06 * j), d)

    def sustain(t, ns, d, vel):
        for j, (m, v, p, kind) in enumerate(
            zip(
                ns,
                [1, 0.76, 0.59, 0.48],
                [0.19, -0.13, -0.32, 0.08],
                ["cello", "viola", "ensemble", "ensemble"],
            )
        ):
            note(strings, kind, t + j * 0.043, m, vel * v, d - j * 0.039, p, 0.58)

    def stroke(t, i, v, speed=1, p=0):
        name = [
            "EthnicLargeHand_hit_pp_2",
            "EthnicLargeHand_hit_mp_1",
            "EthnicLargeSticks_hit_p_1",
            "bdrum_pp_1",
            "bdrum_mp_1",
            "susp_hit_softmall_p",
        ][i]
        sound(drums, name, t, v, 1.7, p, speed * rng.uniform(0.967, 1.03), tail=0.44)

    # The day starts in close-up. Six notes form a question and answer, ending on D.
    theme(
        [
            (0.22, 69, 1.2, 0.95),
            (0.75, 74, 1.49, 0.94),
            (1.48, 71, 0.79, 0.68),
            (1.87, 69, 1.23, 0.77),
            (2.64, 66, 0.97, 0.86),
            (3.19, 64, 0.86, 0.68),
            (3.66, 62, 1.77, 0.89),
            (4.69, 64, 0.53, 0.58),
        ]
    )
    rolled(0.73, [38, 50, 57], 0.036, 2.47)
    notes(1.61, [54, 57, 62, 66], 0.026, 1.02, 0.285)
    sustain(1.32, [50, 57], 1.36, 0.023)
    rolled(2.65, [43, 55, 59], 0.032, 1.9)
    notes(3.78, [55, 59, 62, 69], 0.031, 1.3, 0.307)
    sustain(3.32, [43, 59, 62], 1.61, 0.024)
    # A wide view on the first downbeat. Left hand anticipates the next island.
    for t, d, b, ch in [
        (5, 2.25, 38, [50, 57, 66, 69]),
        (7.25, 2.25, 35, [47, 54, 62, 66]),
        (9.50, 2.25, 43, [55, 59, 62, 69]),
        (11.75, 2.17, 45, [52, 57, 62, 64]),
    ]:
        piano(t, b, 0.044, 1.86)
        note(pizz, "bass", t, b, 0.051, 0.63, 0.19)
        sustain(t + 0.02, [ch[0], ch[1], ch[2]], d - 0.09, 0.029)
        for j in range(6):
            m = ch[[0, 1, 2, 3, 2, 1][j]]
            note(
                harp,
                "harp",
                t + j * d / 6,
                m,
                0.041 if j == 0 else 0.031,
                0.95,
                0.27 - j * 0.023,
            )
        note(pizz, "pizz", t + d * 0.49, ch[2], 0.029, 0.24, -0.28)
    theme(
        [
            (5, 66, 1.13, 1),
            (5.75, 69, 0.7, 0.74),
            (6.12, 74, 1.41, 0.94),
            (7.27, 71, 1.84, 0.89),
            (8.4, 69, 0.96, 0.72),
            (8.78, 66, 0.59, 0.64),
            (9.15, 69, 0.68, 0.71),
            (9.51, 71, 1.24, 0.98),
            (10.27, 74, 0.8, 0.76),
            (10.63, 76, 1.13, 0.84),
            (11.75, 74, 1.06, 1),
            (12.48, 69, 0.63, 0.69),
            (12.88, 64, 1.32, 0.67),
        ],
        0.088,
    )
    stroke(4.98, 5, 0.011, 0.85, -0.18)
    for j, t in enumerate([10.24, 11.74, 12.5, 13.22]):
        stroke(t, j % 2, 0.015 + (0.008 if j == 1 else 0), 1, 0.23)
    # Down through the light. Allow the space under the arch to ring on its own.
    for b, t in zip([62, 57, 54, 50], [13.50, 13.73, 13.96, 14.35]):
        note(harp, "harp", t, b, 0.029, 1.85, 0.19)
    sustain(14.38, [47, 54], 3.9, 0.022)
    theme(
        [
            (14.57, 59, 1.7, 0.95),
            (15.73, 66, 1.35, 0.69),
            (16.29, 69, 1.42, 0.66),
            (17.02, 66, 1.7, 0.56),
            (18.42, 62, 2.78, 0.88),
            (20.21, 59, 1.84, 0.62),
            (21.2, 57, 1.73, 0.59),
            (22.17, 62, 1.84, 0.72),
            (23.48, 64, 1.52, 0.67),
        ],
        0.062,
    )
    notes(15.41, [47, 54, 62], 0.027, 1.92, 0.36)
    rolled(18.46, [43, 50, 59], 0.029, 3.02)
    sustain(18.48, [43, 55, 62], 3.54, 0.021)
    notes(19.32, [67, 62, 59], 0.021, 1.84, 0.53)
    sustain(22.04, [45, 57], 2.28, 0.025)
    notes(22.37, [45, 52, 57, 62, 64, 69], 0.026, 1.49, 0.374)
    # The power station and the flooded valleys. A warm low drum enters, then bows.
    for j, (at, b, ch) in enumerate(
        [
            (24.52, 38, [50, 57, 66, 69]),
            (27.02, 42, [54, 57, 62, 69]),
            (29.52, 43, [43, 59, 62, 71]),
            (31.51, 45, [45, 57, 64, 69]),
        ]
    ):
        d = 2.5 if j < 2 else 2
        sustain(at, ch, d - 0.08, 0.033 + j * 0.003)
        rolled(at, [b, ch[1]], 0.045, 1.6)
        notes(
            at + 0.07, [ch[1], ch[2], ch[3], ch[2], ch[1]], 0.029 + j * 0.003, 1, d / 6
        )
        stroke(at, 4 if j in (0, 2) else 3, 0.048 if j == 0 else 0.041, 0.96)
        for off, y in [(0.493, 0.024), (0.66, 0.019), (0.835, 0.027)]:
            stroke(at + off * d, 2 if off < 0.52 else 0, y, 1.02, -0.17)
    stroke(29.49, 5, 0.023, 0.89, 0.19)
    theme(
        [
            (24.51, 62, 1.6, 0.85),
            (25.29, 66, 0.74, 0.71),
            (25.76, 69, 1.22, 1),
            (26.57, 71, 1.32, 0.8),
            (27.04, 74, 1.81, 0.9),
            (28.28, 69, 0.78, 0.63),
            (28.68, 71, 0.62, 0.71),
            (29.06, 74, 0.62, 0.8),
            (29.54, 78, 1.36, 0.94),
            (30.5, 76, 0.87, 0.79),
            (31.04, 74, 0.66, 0.74),
            (31.52, 76, 1.26, 0.91),
            (32.51, 69, 0.86, 0.79),
            (33.11, 64, 0.52, 0.66),
        ],
        0.078,
        True,
    )
    # A two-bar skipping figure follows the pedals. On beat three leave room for the bell.
    for j, (b, ns) in enumerate(
        [(38, [57, 62, 66]), (43, [55, 59, 62]), (47, [54, 59, 62]), (45, [57, 61, 64])]
    ):
        t = 33.51 + 1.25 * j
        note(pizz, "bass", t, b, 0.058, 0.5, 0.09)
        note(pizz, "bass", t + 0.644, b + 7, 0.033, 0.36, 0.13)
        for i, k in enumerate([0, 2, 1, 2]):
            if (i == 1 and j == 1) or (i == 2 and j == 0):
                continue
            note(
                pizz,
                "pizz" if i % 2 else "spic",
                t + i * 0.3125,
                ns[k],
                0.036 if i % 2 else 0.026,
                0.212,
                -0.21,
            )
        notes(t + 0.16, [ns[1], ns[2], ns[2] + 7], 0.022, 0.59, 0.31)
        stroke(t + 0.611, 0, 0.018, 1.03, 0.24)
    theme(
        [
            (33.53, 69, 0.51, 0.86),
            (33.99, 74, 0.72, 1),
            (34.44, 71, 0.64, 0.71),
            (35.69, 69, 0.54, 0.82),
            (36.03, 66, 0.77, 0.97),
            (36.63, 64, 0.52, 0.7),
            (36.92, 62, 0.63, 0.83),
            (37.29, 64, 0.74, 0.9),
            (37.9, 69, 0.69, 0.88),
        ],
        0.075,
    )
    # Wind in the sails. Let the same tune stretch over the moving water.
    for i, (t, b, ch) in enumerate(
        [(38.51, 38, [50, 57, 66, 74]), (41.22, 43, [43, 59, 62, 71])]
    ):
        sustain(t, ch, 2.48, 0.042)
        rolled(t, [b, ch[1], ch[2]], 0.045, 2.12)
        notes(t + 0.14, [ch[0] + 12, ch[1] + 12, ch[2] + 12], 0.03, 1.21, 0.295)
        notes(t + 1.41, [ch[1], ch[2], ch[3]], 0.029, 1.1, 0.31)
        for k, j, v in [
            (0, 4, 0.046),
            (0.675, 0, 0.019),
            (1.334, 1, 0.029),
            (1.77, 2, 0.016),
            (2.245, 0, 0.018),
        ]:
            stroke(t + k, j, v, 0.97 if i else 1.01, 0.09)
    theme(
        [
            (38.53, 69, 1.17, 0.89),
            (39.16, 74, 1.51, 1),
            (40.05, 76, 0.88, 0.81),
            (40.61, 78, 0.83, 0.76),
            (41.27, 76, 1.37, 0.83),
            (42.22, 74, 0.89, 0.69),
            (42.71, 71, 1.62, 0.76),
        ],
        0.086,
        True,
    )
    # A moment to drift while a boat passes, followed by the last widening of the view.
    rolled(44.39, [47, 54, 62], 0.033, 2.05)
    notes(44.58, [62, 66, 69, 71], 0.029, 1.27, 0.39)
    sustain(44.65, [47, 54], 1.73, 0.021)
    sustain(46.59, [45, 57, 62], 1.66, 0.026)
    notes(46.31, [52, 57, 62, 64, 69, 74, 76], 0.033, 1.37, 0.31)
    piano(46.48, 64, 0.056, 1.46)
    piano(47.51, 69, 0.059, 1.37)
    stroke(48.46, 5, 0.021, 0.79, -0.17)
    stroke(48.49, 3, 0.042, 1.02)
    for t, d, ns in [
        (48.48, 2.01, [43, 59, 62, 71]),
        (50.55, 1.7, [42, 57, 62, 69]),
        (52.33, 1.61, [45, 57, 61, 64]),
    ]:
        sustain(t, ns, d, 0.039)
        rolled(t, ns[:3], 0.038, d)
        notes(t + 0.4, ns[1:], 0.033, 1, 0.33)
    theme(
        [
            (48.51, 74, 1.11, 0.99),
            (49.13, 76, 0.94, 0.82),
            (49.69, 78, 1.19, 0.77),
            (50.56, 76, 0.76, 0.84),
            (51.13, 74, 1.1, 0.88),
            (51.8, 69, 0.75, 0.77),
            (52.34, 64, 1.24, 0.65),
            (53.02, 69, 1.22, 0.77),
        ],
        0.079,
    )
    # End in the same room as the first notes, the original figure slowed down.
    rolled(54.21, [38, 50, 57], 0.031, 2.67)
    sustain(54.15, [50, 57, 66], 2.52, 0.022)
    theme(
        [
            (54.21, 69, 1.67, 0.97),
            (55.03, 74, 2.39, 0.92),
            (56.38, 71, 1.71, 0.68),
            (57.17, 69, 1.89, 0.76),
            (58.55, 66, 1.88, 0.69),
            (59.58, 64, 1.39, 0.57),
            (60.97, 62, 3.58, 0.69),
        ],
        0.072,
    )
    notes(56.48, [43, 55, 59, 62], 0.026, 2.07, 0.322)
    sustain(56.47, [43, 59], 1.78, 0.018)
    sustain(58.47, [45, 57], 2.31, 0.017)
    rolled(60.85, [38, 50, 57], 0.026, 3.61)
    mix = blank()
    for bus, level, rt, send in [
        (keys, 1, 1.89, 0.45),
        (strings, 0.94, 2.16, 0.43),
        (harp, 0.9, 1.63, 0.4),
        (pizz, 0.84, 1.19, 0.32),
        (drums, 0.91, 1.54, 0.35),
    ]:
        mix += level * space(
            rng, band(bus, 32 if bus is drums else 39, 15700), rt, send, 0.027
        )
    return mix


def wake(x, at, pan, d, v):
    # A moving ridge with broken crests. The fine spray arrives after the wave.
    t = time(d)
    u = t / d
    y = np.zeros_like(t)
    for f0, f1, level, lag in [
        (70, 207, 0.47, 0),
        (197, 479, 0.39, 0.08),
        (465, 1292, 0.235, 0.11),
        (1024, 2760, 0.114, 0.18),
        (2310, 4940, 0.054, 0.21),
    ]:
        shape = (
            arc(u / 0.27)
            * arc((1 - u) / 0.48)
            * np.exp(-(((u - 0.34 - lag) / 0.31) ** 2))
        )
        env = np.interp(u, np.linspace(0, 1, 17), rng.uniform(0.36, 1.15, 17))
        y += air(rng, t, f0, f1) * shape * level * env
    # A quiet contact against the hull under the broadband crest.
    pos = at - 0.4 * d
    place(x, pos, y, v * 0.57, pan + 0.22 * (u - 0.5))
    place(x, pos + 0.042, band(y, 98, 845), v * 0.18, -pan)
    blade(x, at + 0.041, pan, d * 0.79, v * 0.275)


def wings(bus, at, pan, amp):
    brush(bus, at, 0.36, amp * 0.55, 144, 637, pan, 0.18, 0.47)
    brush(bus, at + 0.079, 0.25, amp * 0.24, 730, 2240, pan, 0.21, 0.36)
    brush(bus, at + 0.404, 0.23, amp * 0.23, 276, 1347, pan, 0.24, 0.47)


def foley():
    x = blank()
    # Short, localised events. No continuous wind or surf layer.
    for at, pan, sec, vol in [
        (0.78, -0.32, 0.61, 0.004),
        (2.39, 0.15, 1.31, 0.008),
        (6.52, 0.18, 1.49, 0.007),
        (7.65, -0.11, 1.58, 0.008),
        (10.51, -0.49, 1.17, 0.013),
        (11.83, -0.21, 2.33, 0.019),
        (12.73, 0.14, 1.71, 0.013),
        (13.75, 0.24, 1.25, 0.021),
        (25.61, -0.21, 2.34, 0.014),
        (27.14, 0.13, 2.85, 0.012),
        (39.95, -0.33, 1.89, 0.012),
        (41.46, -0.1, 1.75, 0.014),
        (43.54, 0.33, 1.41, 0.02),
        (44.19, 0.48, 1.18, 0.022),
        (45.14, -0.34, 1.48, 0.017),
        (46.61, 0.23, 1.24, 0.014),
        (48, -0.17, 1.29, 0.008),
        (55.17, -0.53, 1.48, 0.006),
        (58.39, -0.3, 1.63, 0.006),
    ]:
        wake(x, at, pan, sec, vol)
    for at, p, v in [
        (1.14, -0.53, 0.009),
        (2.74, -0.04, 0.013),
        (3.52, 0.34, 0.008),
        (12.53, 0.32, 0.008),
        (27, -0.18, 0.009),
        (40.18, 0.32, 0.009),
        (41.79, -0.12, 0.008),
        (46.76, -0.03, 0.012),
        (47.54, -0.41, 0.008),
    ]:
        wings(x, at, p, v)
    # The wash falls away below the waterline. The fish turns. Light bubbles
    # are tiny, irregular, low-passed water contacts rather than pitched chirps.
    brush(x, 13.48, 1.76, 0.019, 69, 307, -0.1, 0.53, 0.34)
    brush(x, 13.4, 1.17, 0.01, 221, 967, 0.26, -0.66, 0.36)
    for t, pan, g in [
        (14.02, -0.23, 0.029),
        (15.57, -0.41, 0.013),
        (17.71, -0.22, 0.012),
        (18.53, 0.37, 0.009),
        (20.45, 0.17, 0.008),
        (22.71, 0.26, 0.009),
        (23.69, 0.4, 0.012),
    ]:
        brush(x, t - 0.13, 0.97, g * 0.52, 64, 197, pan, 0.27, 0.52)
        for j in range(15):
            at = t + rng.uniform(0, 0.71)
            hit(
                x,
                at,
                g * rng.uniform(0.34, 1.06),
                pan + rng.uniform(-0.19, 0.19),
                rng.uniform(180, 737),
                rng.uniform(0.003, 0.016),
            )
    # Water at the dam, with the rumble gathering first at the left spillway.
    for at, d, v, p in [
        (23.99, 3.89, 0.033, -0.3),
        (24.47, 4.88, 0.026, 0.31),
        (26.54, 2.93, 0.02, -0.2),
    ]:
        brush(x, at, d, v * 0.76, 53, 244, p, 0.16, 0.42)
        brush(x, at + 0.135, d - 0.21, 0.49 * v, 210, 784, p, -0.23, 0.39)
        brush(x, at + 0.34, d - 0.59, 0.185 * v, 808, 2123, p, 0.09, 0.36)
    # Tyre crossings, a few freewheel teeth, two lightly damped brass rings.
    for j in range(9):
        at = 33.86 + j * 0.487
        p = -0.44 + j * 0.089
        hit(x, at, 0.018, p, 156, 0.031)
        hit(x, at + 0.092, 0.009, p, 263, 0.017)
        brush(x, at - 0.018, 0.195, 0.007, 230, 1230, p, 0.13)
    for k in range(22):
        hit(
            x,
            35.96 + 0.033 * k + 0.00052 * k * k,
            0.009 * sin((k + 0.5) * pi / 22),
            0.13,
            1060 + 80 * sin(k),
            0.005,
        )
    for at, v, s in [(34.86, 0.010, 1.143), (35.19, 0.007, 1.137)]:
        hit(x, at, 0.013, -0.16, 623, 0.014)
        sound(x, "fx202", at + 0.006, v, 0.97, -0.16, s, tail=0.58)
    for t, p in [(39.04, -0.37), (41.15, 0.16), (43.61, 0.3), (44.06, 0.49)]:
        brush(x, t, 0.58, 0.013, 105, 552, p, 0.21, 0.4)
        hit(x, t + 0.12, 0.019, p, 173, 0.032)
    wake(x, 61.93, -0.167, 1.91, 0.0019)
    return space(rng, band(x, 43, 9890), 1.08, 0.26, 0.022)


def master(a, b):
    t = time(D)
    t0 = t[::48]
    fade = arc((t - 0.125) / 0.123) * arc((D - t - 0.086) / 1.52)
    a *= fade[:, None]
    b *= fade[:, None] * 1.37
    for start, end, cut in [
        (2.21, 3.35, 1),
        (10.66, 12.76, 1.22),
        (13.53, 15.06, 2.24),
        (24.54, 26.22, 1.53),
        (34.79, 35.48, 2.32),
        (43.71, 45.54, 2.11),
        (56.95, 58.16, 0.76),
    ]:
        g = db(-cut * arc((t0 - start + 0.37) / 0.37) * arc((end + 0.37 - t0) / 0.37))
        a *= np.repeat(g, 48)[:, None]

    def levels(y):
        return np.round(10 * np.log10(1e-12 + (y.reshape(D, -1) ** 2).mean(1)), 1)

    print("FX", levels(b), flush=True)
    print("Music", levels(a), flush=True)
    y = a + b
    blocks = y.reshape(-1, 96)
    pk = maximum_filter1d(np.max(abs(blocks), axis=1), size=52)
    power = gaussian_filter1d(np.mean(blocks**2, axis=1), 127)
    ride = db(-0.305 * np.maximum(0, 10 * np.log10(power + 1.0e-10) + 24))
    scratch = OUT / "check.wav"
    boost = -16 - meter(y, scratch)[0]
    for _ in range(4):
        g = ride * db(boost)
        lim = gaussian_filter1d(np.minimum(1, 0.769 / (pk * g + 1.0e-10)), 5)
        env = np.repeat(lim * g, 48)[:, None].astype("float32")
        music, effects = a * env, b * env
        mix = music + effects
        level, peak = meter(mix, scratch)
        print(
            "Integrated, true peak, maximum limiting",
            level,
            peak,
            20 * np.log10(lim.min()),
        )
        if abs(-16 - level) < 0.13:
            break
        boost += -16 - level
    scratch.unlink(missing_ok=True)
    assert peak < -0.98 and abs(level + 16) < 0.28
    for name, audio in [("mix", mix), ("music", music), ("effects", effects)]:
        assert np.isfinite(audio).all() and abs(audio).max() < 1
        wavfile.write(OUT / f"{name}.wav", R, audio)
    print("Mix", levels(mix))


if __name__ == "__main__":
    bg, fx = score(), foley()
    wavfile.write(OUT / "dry-effects.wav", R, fx)
    master(bg, fx)
