"""Block the cuts with three values before painting. No links to final art."""

import subprocess as sp
from math import sin

import film as f
from film import dot, line, move, oval, poly, rect, smooth
from finish import label

from .edit import CUTS, SHOTS

A, B, C, D, E = "e8e7de", "a1acae", "5b7479", "233541", "b23d2d"


def panel(i, t):
    n = SHOTS[i].name
    T = CUTS[i]
    d = CUTS[i + 1] - T
    u = (t - T) / d
    rect(0, 0, 1600, 900, A)
    if n in ("silk", "carp", "tea"):
        if n == "silk":
            rect(0, 0, 1600, 900, B)
            dot(800, 480, 70 + 350 * smooth(u * 2.3), E)
        elif n == "carp":
            rect(0, 0, 1600, 900, C)
            for j in range(3):
                with move(
                    -180 + u * 1700 + j * 298, 210 + j * 178 + sin(t) * 60, 1, rot=8 * sin(t + j)
                ):
                    oval(0, 0, 145, 48, E if j == 0 else A)
                    poly([(-110, 0), (-210, -36), (-197, 42)], A)
        else:
            rect(0, 0, 1600, 900, D)
            dot(753, 460, 323, A)
            dot(753, 460, 230, B)
            line(1270, 0, 758, 470, A, 15)
    elif n == "lane":
        for j in (-1, 1):
            poly([(800, 500), (800 + j * 820, 944), (800 + j * 820, -149), (800, 314)], C)
            for k in range(4):
                x = 800 + j * (151 * (k + 1) + 56 * u)
                rect(x, 302 - k * 85, 18 + k * 6, 278 + 134 * k, D)
        x = 744 + 115 * u
        rect(x - 64, 451, 128, 336, D)
        oval(x, 431 + 6 * sin(t * 14), 226, 83, E)
    else:
        y = 534
        if n in ("returning", "pools", "skyline", "belfry"):
            rect(0, 0, 1600, 900, D)
        for j in range(6):
            oval(173 + j * 302 - u * 91, 604, 480, 238 + 87 * sin(j + 1.1), B)
        rect(0, y, 1600, 400, C)
        x = 1125 if n != "dawn" else 564
        dot(x, 206, 93, A if n != "dawn" else B)
        if n in ("dawn", "returning", "belfry"):
            a = 1141 - 80 * u if n == "dawn" else 733 - 50 * u
            for j in range(5):
                rect(a - 56, y - 341 + j * 66, 112, 80, D)
                poly(
                    [(a - 94, y - 303 + j * 66), (a, y - 367 + j * 66), (a + 94, y - 303 + j * 66)],
                    D,
                )
        if n in ("bridge", "lotus", "snow"):
            oval(760, 593, 896, 286, D)
            oval(760, 598, 237, 191, A)
            rect(0, 571, 1600, 380, C)
            dot(664 + 194 * u, 261, 39, E)
        if n == "reed" or n == "ridge":
            for j in range(9):
                oval(37 + 213 * j - 210 * u, 752 - 119 * sin(j), 355, 164, D if j % 2 else C)
        if n == "tide":
            for j in range(4):
                line(0, 589 + j * 118 - 184 * u, 1700, 548 + j * 118 - 213 * u, A, 19)
        if n == "skyline":
            for j in range(25):
                r = 216 + 144 * sin(j * 1.3)
                rect(j * 70 - 61 * u, y - r, 62, r, D)
            dot(914, 441, 113, E)
        if n in ("dawn", "bridge", "returning", "pools"):
            with move(96 + 556 * u, 694, 0.82):
                oval(0, 0, 237, 28, D)
                rect(-107, -107, 212, 106, E)
        if n == "pools":
            for j in range(3):
                rect(685 + j * 288, 462 + 61 * j, 48, 213, D)
    if i in (0, 9, 10, 14):
        phrase = {
            0: "江南忆，最忆是杭州。",
            9: "山寺月中寻桂子",
            10: "郡亭枕上看潮头",
            14: "何日更重游？",
        }[i]
        label(phrase, 390, 201, 0, 68, A if i in (9, 14) else D, smooth(u * 4), 3, True)
    label(f"{t:04.1f}    {n}", 53, 867, 1, 39, "ffffff", 1, 1, False, 1)


if __name__ == "__main__":
    f.S = 0.3
    with sp.Popen(
        "ffmpeg -nostdin -loglevel error -y -f rawvideo -pix_fmt rgba -s 480x270 -r 8 -i - -an -c:v libx264 -pix_fmt yuv420p -preset fast afterrain/check/timing.mp4".split(),
        stdin=sp.PIPE,
    ) as p:
        for i, shot in enumerate(SHOTS):
            for j in range(round(shot.cut * 8), round(CUTS[i + 1] * 8)):
                a = f.frame(lambda t: panel(i, t), j / 8)
                p.stdin.write(a.data)
    assert p.returncode == 0
