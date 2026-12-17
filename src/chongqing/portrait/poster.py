"""A 9:16 cover with the title clear of the tram cables."""

from pathlib import Path
from math import sin
import skia as sk
import sys
from ink import move, rect, vert
from locations import FONTS
from render import surface
import scenery as sc
import passage as pa
import river9


def poster(path):
    w, h = 1080, 1920
    pixels, surf = surface(w, h, w / 900, FONTS)
    sc.screen = pixels
    t = 45.03
    bank = 1110
    sx = 707
    river9.sky(t, sx, 693, 121, 0.035, 50)
    rect(0, 0, 900, 551, vert(0, 535, "0f203b", ("143a53", 0)), 0.66)
    with move(0, 51):
        sc.skyline(-133, 1035, 1390, 235, 9, 0.24, 0.71)
        sc.skyline(-585, 1054, 912, 317, 340, 0.17, 0.31)
        sc.skyline(783, 1053, 659, 252, 73, 0.22, 0.24)
    pa.bridge(564, bank, 0.86, t, 0.39)
    rect(-1, bank - 20, 906, 24, "46343b")
    for j in range(49):
        rect(19 * j, bank - 13, 10, 3.5, "ffbd68")
    river9.water(t, sx, bank, 0.085)
    sc.ship(407, 1320, 1.15, t, 0.54)
    x, y, s = pa.cable_pose(t)
    with move(301, 441, 1.23), move(-x, -y):
        pa.cabin(t)
    for j, ch in enumerate("听见重庆"):
        x = 418 + (j - 1.5) * 165
        y = 293 + 5 * sin(j * 1.8)
        sc.letter(ch, x + 3, y + 4, 174, "142437", True)
        sc.letter(ch, x, y, 174, "fff1c4", True)
    sc.seal("渝", 779, 236, 29)
    sc.finish(round(t * 48))
    surf.makeImageSnapshot().save(str(path), sk.EncodedImageFormat.kJPEG, 96)


if __name__ == "__main__":
    poster(Path(sys.argv[1]))
