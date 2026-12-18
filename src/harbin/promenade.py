"""The ice palaces, promenades and their occupants share a single depth order."""

from design import *
from icecity import tower, palette
from extras import streetfig

# shoe-line, spread, group count, scale, travel direction, speed
LANES = ((746, 6, 11, 0.34, 1, 14.5), (821, 6, 10, 0.402, -1, 17.4), (889, 4, 8, 0.457, 1, 19.1))
ROWS = ((787, 0.853, 278), (857, 0.995, -4))


def sculpture_y(h):
    return 672 + 0.32 * (h - 640)


def tower_row(row):
    y, z, x = ROWS[row]
    for j in range(4):
        with move(x + 537 * j, y, z):
            for side in [-1, 1]:
                for k in [1, 2, 3]:
                    tower(48 * side * k, 0, 39, 59 - k * 11, palette[(j + 1 + k) % 6], 1)
            tower(0, 2, 60, 65, palette[j], 2)
            rect(-170, 1, 340, 9, "3164a2")
            rect(-170, 1, 340, 3, "b8f6ff")
            line(-167, 9, 167, 9, "9ed4fe", 2)
            glow(0, 0, 132, "96edff", 0.49, 0.66)


def passers(t, lane):
    y, jitter, groups, z, d, v = LANES[lane]
    result = []
    for j in range(groups):
        n = j + lane * 27
        cx = (j + 0.41) * 2010 / groups + 47 * sin(3.455 * n)
        for k in range(1 + (n % 4 != 1) + (n % 3 == 0)):
            i = 3 * n + k
            x = (cx + k * 23 + d * v * (t - 60)) % 2010 - 57
            ground = y + jitter * sin(5.32 * i + 0.731)
            result.append((x, ground, z * (1 + 0.124 * cos(3.49 * i)), t + 0.68 * i, i, d))
    return sorted(result, key=lambda p: p[1])


def promenade(t, u):
    # Opaque towers cover every part of the visitor in the more distant lane.
    # The next path is beyond the plinth, so we can draw the whole shoe and shadow.
    shift = -156 * u
    for lane in range(len(LANES)):
        for x, y, z, clock, j, d in passers(t, lane):
            x += shift
            if -34 < x < 1634:
                oval(x, y + 0.83, 29 * z, 3.7, "0d1947", 0.34)
                streetfig(x, y, z, clock, j, d)
        if lane < len(ROWS):
            plate(tower_row, lane, w=2200, h=900, x=shift)
