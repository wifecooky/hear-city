"""The first ice is on a solid, deep plinth. Project the crowd behind its far edge."""

from design import *
from extras import streetfig

SIDE_BASE = 245
FRONT_BASE = 297


def display_base():
    # The front slab follows the front of the red fascia (-399..343), including
    # both corners. The right return runs back to x=410.
    rect(-399, 198, 742, FRONT_BASE - 198, vert(198, 297, "132353", "28539d", "4e9eda", "bcecfb"))
    for j in range(10):
        x = -398 + j * 74
        rect(x, 204, 4.5, 87, "caeeff", 0.53)
        rect(x + 5, 206, 3, 78, "1d4b99", 0.62)
        poly([(x + 8, 284), (x + 24, 211), (x + 33, 211), (x + 18, 286)], "c4faff", 0.13)
    poly(
        [(342, 203), (410, 133), (410, SIDE_BASE), (342, FRONT_BASE)],
        lin(342, 215, 410, 259, "1b427a", "2961a7", "408abc"),
    )
    for j in (0, 0.5, 1):
        x = 343 + j * 66
        line(x, 204 - j * 64, x, 287 - 50 * j, "91d5ef", 3, 0.61)
    poly([(342, 282), (410, SIDE_BASE - 14), (410, SIDE_BASE), (342, FRONT_BASE)], "79c6ea")
    rect(-400, 282, 744, 15, "bdffff", 1, 1.9)
    rect(-398, 283, 740, 3, "f2ffff")
    line(-397, 298, 340, 298, "214a84", 3, 0.75)


def back_walk(t, close):
    out = []
    for j in range(24):
        d = -1 if j % 4 in (1, 2) else 1
        speed = 28 if close else 34
        x = (j * 321 + d * speed * t) % 2121 - 217
        y = (573 + 2 * (j % 6)) if close else (578 + 8 * (j % 6))
        out.append((x, y, 0.48 + 0.14 * (j % 6), t + j * 2.14, j, d))
        if j % 2:
            if close:
                # The side paths have space for closer figures. The crossing
                # behind the exhibit stays in the far lane even at max zoom.
                side = 1 if j % 4 == 1 else -1
                # No wrap in frame: walk from a side entrance toward the river.
                xx = 800 + side * (416 + (j // 4) * 106 - 28 * (t - 43.5))
                out.append(
                    (xx, 613 + 8 * ((j // 4) % 3), 1.3 + 0.14 * sin(j), t + 0.43 * j, j, -side)
                )
            else:
                out.append((x + 88, y + 51, 1.42, t + 0.43 * j, j, d))
    return sorted(out, key=lambda r: r[1])


def people_behind(t, close):
    for p in back_walk(t, close):
        streetfig(*p)
