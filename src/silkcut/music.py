"""Original acoustic chamber cue for 72 seconds of Hangzhou. Notes are MIDI pitches."""

import numpy as np
from scipy.io import wavfile
from beijing.mix import space
from beijing.synth import band, arc, time
from .players import R, OUT, blank, note, sound, rng

piano, harp, strings, plucks, skins = [blank() for _ in range(5)]


def key(at, m, v=0.085, hold=0.94, bright=False):
    note(piano, "key", at, m, v, hold, np.clip((m - 60) * 0.008 - 0.03, -0.25, 0.25), bright=bright)


def roll(at, notes, v=0.05, hold=1.48, step=0.035, strong=False):
    for j, m in enumerate(notes):
        key(at + j * step, m, v * (1 - 0.08 * j), hold - j * step * 0.62, strong)


def sweep(at, notes, v=0.05, hold=1.12, step=0.13):
    for j, m in enumerate(notes):
        note(harp, "harp", at + j * step, m, v * (1 - 0.033 * j), hold, 0.25 - 0.014 * j)


def melody(events, v=0.09, bright=False):
    for at, m, hold, accent in events:
        key(at, m, v * accent, hold, bright and accent > 0.85)


def line(at, kind, ns, level, pan):
    for m, d, g in ns:
        if m:
            note(strings, kind, at, m, level * g, d, pan, tail=0.44)
        at += d


def strings_at(at, ns, d, v):
    for j, m in enumerate(ns):
        kind = ["cello", "viola", "ensemble", "ensemble"][j]
        note(
            strings,
            kind,
            at + 0.043 * j,
            m,
            v * [1, 0.74, 0.51, 0.38][j],
            d - 0.051 * j,
            [0.21, -0.1, -0.28, 0.03][j],
            tail=0.66,
        )


def knock(at, k, v, pan=0, s=1, length=1.42):
    snd = [
        "EthnicLargeHand_hit_pp_2",
        "EthnicLargeHand_hit_mp_1",
        "EthnicLargeSticks_hit_p_1",
        "EthnicLargeSticks_hit_mf_1",
        "bdrum_muted_mf_1",
        "bdrum_mp_1",
        "bdrum_f_1",
        "bdrum_pp_1",
        "susp_hit_softmall_p",
    ][k]
    sound(skins, snd, at, v, length, pan, s * rng.uniform(0.968, 1.023), tail=0.35)


def dawn():
    # D-G-A-B, the upward pickup. Give the first two bars a little extra time.
    melody(
        [
            (0.43, 62, 1.03, 0.79),
            (0.88, 67, 0.96, 0.89),
            (1.3, 69, 0.75, 0.69),
            (1.92, 71, 1.36, 1),
            (3.08, 74, 0.94, 0.72),
            (3.59, 76, 0.88, 0.8),
            (4.19, 74, 1.06, 0.78),
        ],
        0.099,
    )
    roll(0.88, [43, 55, 59], 0.043, 2.03, 0.082)
    sweep(1.96, [50, 55, 59, 62], 0.031, 1.38, 0.238)
    roll(3.07, [48, 55, 64], 0.04, 1.67, 0.06)
    line(1.4, "cello", [(43, 1.53, 0.58), (48, 2.34, 0.64)], 0.033, 0.23)
    sweep(4.38, [55, 59, 64, 67, 69], 0.026, 0.83, 0.187)


def street():
    # Three plucked beats answer a pair of footsteps. Leave space for the snap.
    for j, (b, root, ch) in enumerate(
        [
            (5.52, 43, [55, 59, 62, 67]),
            (7.7, 48, [55, 60, 64, 67]),
            (9.88, 47, [55, 59, 62, 67]),
            (12.06, 38, [54, 57, 62, 69]),
            (14.28, 36, [55, 60, 64, 69]),
        ]
    ):
        note(plucks, "bass", b, root, 0.061 if j else 0.047, 0.68, 0.21)
        note(plucks, "bass", b + 1.104, ch[0] - 12, 0.037, 0.38, 0.2)
        key(b, root, 0.036, 1.41)
        for k, x in enumerate([0.364, 0.719, 1.095, 1.461, 1.848]):
            m = ch[[1, 2, 0, 2, 1][k]]
            if j == 0 and k == 1:
                continue
            if k in [0, 3]:
                note(plucks, "pizz", b + x, m, 0.040 if k == 0 else 0.032, 0.265, -0.24)
            else:
                note(harp, "harp", b + x, m, 0.025, 0.524, 0.22)
        if j > 1:
            strings_at(b - 0.06, [root, ch[0], ch[2]], 2.07, 0.022 + 0.002 * j)
        if j in (2, 3, 4):
            knock(b + 0.018, 0, 0.023, 0.18, 1.19)
            knock(b + 1.105, 0, 0.016, -0.14, 1.36)
    melody(
        [
            (5.55, 71, 0.69, 0.71),
            (6.59, 67, 0.31, 0.63),
            (6.96, 69, 0.49, 0.57),
            (7.34, 71, 0.31, 0.62),
            (7.71, 72, 0.84, 1.03),
            (8.79, 71, 0.48, 0.8),
            (9.17, 69, 0.44, 0.64),
            (9.9, 67, 0.91, 0.95),
            (10.99, 62, 0.53, 0.75),
            (11.54, 64, 0.22, 0.56),
            (11.74, 67, 0.28, 0.64),
            (12.09, 69, 1.04, 0.95),
            (13.15, 74, 0.72, 0.81),
            (13.90, 69, 0.29, 0.52),
            (14.28, 67, 0.53, 0.72),
            (14.84, 69, 0.34, 0.59),
            (15.43, 72, 0.66, 0.86),
            (16.13, 74, 0.34, 0.68),
        ],
        0.083,
    )
    sweep(15.57, [48, 55, 60, 64, 67, 72, 74, 79], 0.036, 1.44, 0.118)


def ridge():
    knock(16.5, 7, 0.074, -0.06, 0.92, 2.75)
    roll(16.51, [43, 50, 59, 62], 0.062, 2.05, 0.034, True)
    roll(18.9, [48, 55, 60, 64], 0.056, 2.01, 0.05)
    strings_at(16.41, [43, 55, 62], 2.27, 0.042)
    strings_at(18.83, [48, 55, 64], 2.16, 0.039)
    line(
        16.54,
        "ensemble",
        [
            (71, 1.05, 0.9),
            (74, 0.62, 0.86),
            (76, 1.24, 1),
            (74, 0.65, 0.84),
            (72, 0.72, 0.69),
            (67, 0.72, 0.52),
        ],
        0.044,
        -0.25,
    )
    melody(
        [
            (16.53, 71, 0.86, 1),
            (17.61, 74, 0.66, 0.84),
            (18.25, 76, 1.02, 1),
            (19.39, 74, 0.63, 0.70),
            (20.10, 72, 0.81, 0.72),
            (20.83, 67, 0.61, 0.48),
        ],
        0.081,
        True,
    )
    sweep(16.92, [55, 59, 62, 67], 0.031, 1.25, 0.331)
    sweep(19.12, [55, 60, 64], 0.033, 1, 0.38)
    # Let the teacup answer the pickup.
    key(22.32, 62, 0.035, 1.01)
    key(23.12, 67, 0.045, 1.32)
    key(23.75, 69, 0.038, 0.7)


def summer():
    # Broken chords rise from left to right under the koi. Six uneven measures.
    accents = [0.87, 0.9, 0.94, 0.94, 1.06, 0.98]
    bars = [
        (24.8, 43, [50, 55, 59, 62, 67, 71]),
        (26.76, 47, [50, 55, 59, 62, 64, 67]),
        (28.55, 48, [55, 60, 64, 67, 72, 76]),
        (30.76, 38, [50, 57, 62, 66, 69, 74]),
        (32.99, 43, [50, 55, 59, 62, 67, 71]),
        (35.24, 48, [55, 60, 64, 67, 71, 76]),
        (37.05, 43, [50, 55, 59, 62, 67, 71]),
    ]
    for j, (b, root, ch) in enumerate(bars):
        span = bars[j + 1][0] - b if j < 6 else 1.08
        v = accents[min(j, 5)]
        key(b, root, 0.048 * v, span * 0.8)
        if j in (0, 2, 3, 4, 5):
            strings_at(b, [root, ch[1], ch[3]], span * 0.94, 0.024 if j < 2 else 0.033)
        for i, k in enumerate([0, 2, 3, 4, 3, 2]):
            if j == 6 and i > 2:
                break
            note(
                harp,
                "harp",
                b + 0.036 + span * i / 6,
                ch[k],
                (0.038 if i in (0, 3) else 0.029) * v,
                0.845,
                0.24,
            )
        if j > 1 and j < 6:
            note(plucks, "bass", b, root, 0.039, 0.7, 0.21)
            for part, n in enumerate((ch[3], ch[2])):
                note(plucks, "pizz", b + span * (0.167 + 0.50 * part), n, 0.024, 0.31, -0.22)
    melody(
        [
            (24.83, 71, 1.29, 0.86),
            (26.12, 74, 0.49, 0.67),
            (26.77, 76, 1.08, 0.83),
            (27.92, 74, 0.48, 0.76),
            (28.55, 72, 1.17, 0.94),
            (29.66, 67, 0.56, 0.72),
            (30.39, 64, 0.3, 0.52),
            (30.77, 62, 0.62, 0.81),
            (31.51, 66, 0.51, 0.61),
            (32.15, 69, 0.79, 0.86),
            (33.01, 71, 1.1, 0.92),
            (34.13, 74, 0.68, 0.73),
            (34.84, 79, 0.46, 0.75),
            (35.26, 76, 1.0, 0.91),
            (36.41, 74, 0.59, 0.67),
            (37.10, 71, 0.81, 0.61),
        ],
        0.087,
    )
    line(
        28.5,
        "viola",
        [
            (64, 1.32, 0.81),
            (67, 0.91, 0.77),
            (66, 1.15, 0.92),
            (69, 1.06, 0.87),
            (67, 2.16, 1),
            (64, 1.9, 0.79),
            (62, 1.03, 0.46),
        ],
        0.027,
        -0.14,
    )
    line(
        32.96,
        "ensemble",
        [(71, 1.13, 0.84), (74, 1.15, 0.92), (76, 1.78, 1), (74, 0.94, 0.48)],
        0.034,
        -0.19,
    )
    sweep(32.16, [50, 57, 62, 66, 69, 74, 78], 0.028, 1.14, 0.114)
    knock(32.98, 7, 0.035, 0.08, 1.19, 1.9)


def tide():
    # A bell, a gap, then let real drum skins pick up the rain pattern.
    roll(38.05, [35, 47, 54, 59], 0.038, 2.5, 0.074)
    sweep(39.78, [55, 59, 64, 67], 0.030, 1.73, 0.351)
    strings_at(40.57, [38, 57, 62], 2.48, 0.022)
    line(41.75, "viola", [(57, 0.78, 0.72), (62, 0.92, 0.76)], 0.027, 0.16)
    for j in range(8):
        knock(
            41.98 + 1.67 * (1 - (1 - j / 8) ** 1.42),
            0 if j < 4 else 1,
            0.015 + j * 0.0034,
            0.19 * (-1) ** j,
            0.88 + 0.036 * j,
            0.56,
        )
    sweep(43.2, [50, 54, 57, 62, 66, 69, 74], 0.036, 0.78, 0.075)
    bases = [
        (44, 43, [55, 59, 62, 67], 1.0),
        (46, 36, [55, 60, 64, 67], 0.9),
        (48, 38, [54, 57, 62, 69], 0.91),
        (50, 43, [55, 59, 62, 67], 1.02),
        (52, 36, [55, 60, 64, 67], 0.98),
        (54, 43, [55, 59, 62, 67], 1.06),
    ]
    for j, (b, root, ch, v) in enumerate(bases):
        dur = 1.89 if j < 5 else 0.65
        strings_at(b - 0.06, [root, ch[0], ch[2]], dur, 0.051 * v)
        roll(b, [root, root + 12, ch[1], ch[2]], 0.047 * v, min(1.41, dur), 0.022, True)
        knock(b, 6 if j in (0, 3, 5) else 5, 0.086 * v, -0.05, 1.015, 2.17 if j < 5 else 1.22)
        if j in [0, 3]:
            knock(b + 0.04, 8, 0.016, 0.34, 0.85, 2.08)
        for i, x in enumerate([0, 0.754, 1.50]):
            if i and j == 5:
                break
            note(plucks, "spic", b + x, ch[i], 0.048 * v, 0.36, -0.16)
            note(plucks, "bass", b + x, root if not i else root + 12, 0.049 * v, 0.47, 0.19)
            knock(
                b + x + 0.018,
                [3, 1, 2][i],
                (0.047 if i == 0 else 0.035) * v,
                [-0.15, 0.04, 0.16][i],
                (0.86, 1, 1.18)[i],
            )
            if j < 5:
                note(plucks, "pizz", b + x + 0.248, ch[(i + 1) % 4], 0.032 * v, 0.29, -0.27)
        for k, m in enumerate([1, 2, 3, 2, 1, 3, 2, 1][: 3 if j == 5 else 8]):
            note(harp, "harp", b + k * 0.25, ch[m], 0.029 * v, 0.79, 0.23)
        if j in [1, 2, 4]:
            knock(b + 1.78, 2, 0.026, -0.27, 1.23, 0.57)
            knock(b + 1.91, 2, 0.025, -0.16, 1.04, 0.49)
    # Spread the phrase between the violins and a right hand, then stop with the snow.
    phrase = [
        (67, 0.75, 0.80),
        (69, 0.75, 0.86),
        (71, 0.50, 0.89),
        (76, 1.44, 1),
        (74, 0.56, 0.80),
        (69, 0.75, 0.81),
        (71, 0.72, 0.87),
        (74, 0.53, 0.93),
        (79, 1.08, 1),
        (76, 0.43, 0.86),
        (74, 0.49, 0.84),
        (72, 0.76, 0.9),
        (76, 0.74, 0.96),
        (74, 0.50, 0.82),
        (71, 0.92, 0.77),
    ]
    line(44, "ensemble", phrase, 0.061, -0.17)
    t = 44
    for j, (m, d, v) in enumerate(phrase):
        key(t + 0.014, m, v * 0.068, d * 0.93, True)
        if j in (3, 8, 12):
            key(t + 0.021, m - 12, v * 0.041, d * 0.79, True)
        t += d
    sweep(53.33, [48, 55, 60, 64, 67, 72, 76], 0.031, 0.83, 0.092)


def snow():
    # The initial call in half time, now just the hand on the keys.
    melody(
        [
            (55.99, 62, 1.27, 0.62),
            (56.71, 67, 1.31, 0.82),
            (57.49, 69, 0.97, 0.72),
            (58.51, 71, 1.92, 0.88),
            (59.69, 74, 1.04, 0.61),
            (60.62, 76, 1.27, 0.76),
            (61.75, 74, 1.22, 0.62),
            (62.9, 69, 0.76, 0.67),
            (63.72, 66, 0.72, 0.61),
            (64.47, 62, 0.91, 0.52),
            (65.23, 67, 1.21, 0.88),
            (66.11, 71, 1.13, 0.6),
            (66.89, 74, 0.96, 0.65),
            (67.78, 71, 1.28, 0.49),
            (68.8, 67, 2.81, 0.60),
        ],
        0.085,
    )
    for at, ns, g in [
        (56.69, [43, 55], 0.022),
        (58.49, [47, 55, 62], 0.035),
        (60.61, [48, 55, 60, 64], 0.043),
        (62.91, [38, 50, 57, 62], 0.042),
        (65.16, [43, 50, 55, 59], 0.047),
        (68.71, [43, 55, 59, 62], 0.029),
    ]:
        roll(at, ns, g, 2.38, 0.069)
    sweep(61.14, [55, 60, 64], 0.024, 1.7, 0.567)
    sweep(63.36, [54, 57, 62], 0.022, 1.51, 0.455)
    line(59.92, "cello", [(48, 2.73, 0.75), (50, 2.42, 0.87), (43, 3.49, 1)], 0.032, 0.18)
    strings_at(65.08, [55, 59, 62], 3.7, 0.025)
    sweep(65.46, [50, 55, 59, 62, 67], 0.022, 1.97, 0.469)


def compose():
    dawn()
    street()
    ridge()
    summer()
    tide()
    snow()
    mix = blank()
    for bus, g, rt, send in [
        (piano, 1, 1.68, 0.45),
        (strings, 0.91, 2.07, 0.43),
        (plucks, 0.86, 1.13, 0.36),
        (harp, 0.9, 1.42, 0.41),
        (skins, 0.88, 1.81, 0.34),
    ]:
        mix += space(rng, band(bus, 30 if bus is skins else 40, 16000), rt, send, 0.023) * g
    t = time(72)
    mix *= (1 - 0.50 * arc((t - 43.54) / 0.26) * arc((44 - t) / 0.055))[:, None]
    mix *= (arc((72 - t - 0.1) / 2.35) * arc(t / 0.18))[:, None]
    wavfile.write(OUT / "dry-music.wav", R, mix)
    print(
        "music peak",
        abs(mix).max(),
        "sec levels:",
        np.round(10 * np.log10((mix.reshape(72, -1) ** 2).mean(1) + 1e-10), 1),
    )


if __name__ == "__main__":
    compose()
