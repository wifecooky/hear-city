"""The returning ink swallow in coordinates of the right-hand page."""

from swift import swallow
from light import *

# The missing type has x = 102 + 6 * 73, baseline 26 on the same page transform.
LAST_X = 540
LAST_Y = -2
ALIGHT = 1.69


def course(t):
    # Traverse the blank lower margin, easing to a stop over the missing word.
    q = clamp((t - 0.046) / (ALIGHT - 0.046))
    coast = 0.558
    u = (q - 0.5 * max(q - coast, 0) ** 2 / (1 - coast)) / (0.5 + 0.5 * coast)
    x = lerp(-1038, LAST_X, u)

    # A low arc beneath the cutout, then a short climb up the outer margin.
    def level(v):
        dist = (1 - v) / 0.134
        bow = 57 * (
            exp(-(((v - 0.399) / 0.194) ** 2)) - exp(-(((1 - 0.399) / 0.194) ** 2))
        )
        rise = 123 * dist * exp(1 - dist)
        return LAST_Y + (1 - v) * (117 + 589 * v) + 18 * sin(2 * pi * v) + bow + rise

    y = level(u)
    dy = (level(u + 0.0001) - level(u - 0.0001)) / 0.0002
    pitch = degrees(atan2(dy, 1578)) + 3 * sin(pi * u) + 13 * e(u, 0.944, 1)
    scale = 1.18 - 0.42 * e(t, 0.13, 1.25) - 0.38 * e(t, 1.12, 1.71)
    roll = 0.37 + 0.26 * sin(6 * u - 0.42)
    bank_to_glide = e(t, 0.51, 0.69) * (1 - e(t, 0.94, 1.09))
    fold = e(t, 1.396, 1.69)
    effort = (0.71 - 0.46 * bank_to_glide + 0.14 * e(t, 1, 1.4)) * (
        1 - e(t, 1.42, 1.72)
    )
    return x, y, scale, pitch, roll, effort, fold, bank_to_glide


def stamp(t):
    return e(t, 1.64, 1.88)


def return_to_word(t):
    if t < 0.01:
        return
    x, y, s, pitch, roll, power, fold, glide = course(t)
    settle = e(t, 1.614, 1.772)
    if settle < 1:
        # The airborne shape and the printed character occupy the same anchor
        # during the last wingbeat. No duplicate bird on the facing page.
        with fog(1 - settle):
            swallow(
                x,
                y,
                s,
                t,
                pitch,
                roll,
                power,
                fold,
                look=-7 * fold,
                glide=0.086 + 0.46 * glide,
                seed=0.36,
            )
    if t > 1.64:
        # Wet ink spreads from the chest to the outer strokes, rather than
        # crossfading a grey second image over the approaching bird.
        if t < 1.88:
            radius = 47 * stamp(t)
            with clip(sk.Path.Circle(LAST_X, LAST_Y, radius)):
                text("燕", LAST_X, 26, 72, "162535", True, 1, True)
        else:
            text("燕", LAST_X, 26, 72, "162535", True, 1, True)
    if 1.53 < t < 1.91:
        # Return the indigo to the paper. Small droplets soak into the four dots.
        with move(LAST_X, LAST_Y):
            pulse = e(t, 1.53, 1.704) * (1 - e(t, 1.704, 1.895))
            oval(-3, 0, 13, 9, "142537", 0.85 * pulse, blur=3)
            for i, (x2, y2) in enumerate([(-21, 19), (-8, 20), (5, 20), (20, 18)]):
                u = e(t, 1.625 + 0.017 * i, 1.796 + 0.017 * i)
                v = sin(pi * u)
                if v > 0.002:
                    oval(lerp(-9, x2, u), lerp(2, y2, u), 2.7 * v, 3.7 * v, "142537", v)
            if pulse > 0.001:
                for j in range(6):
                    a = j * 2.39 + 0.61
                    r = 9 + 28 * e(t, 1.59, 1.86)
                    dot(
                        r * cos(a),
                        r * 0.83 * sin(a),
                        pulse * (1.4 + 0.5 * (j % 3)),
                        "233446",
                        pulse * 0.67,
                    )


def write_in(t):
    # Letter by letter, then a hold on the complete last line before the river.
    return e(t, 1.80, 2.70)
