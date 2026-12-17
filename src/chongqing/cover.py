"""Draw the profile and share covers with make chongqing-cover."""

import ctypes as ct
from math import sin
from random import Random

import skia as sk
from ink import dot, glow, move, oval, rect, vert
from render import surface
from locations import FONTS, OUTPUTS
import passage
import scenery as sc


def paint(portrait):
    if portrait:
        w, h, name = 1080, 1440, "3x4"
        cx, cy, magnify = 564, 708, 2.09
        bank, sx, sy, radius = 1548, 1260, 995, 171
        tx, ty, size = 765, 411, 281
        shipx, shipy, shipsize = 818, 1857, 1.38
    else:
        w, h, name = 1440, 1080, "4x3"
        cx, cy, magnify = 574, 423, 1.34
        bank, sx, sy, radius = 905, 1205, 628, 132
        tx, ty, size = 754, 243, 205
        shipx, shipy, shipsize = 725, 1087, 0.92
    t = 46.31
    unit = w / 1600
    height = h / unit
    pixels, surf = surface(w, h, unit, FONTS)
    sc.screen = pixels
    rect(
        -10,
        -10,
        1620,
        height + 20,
        vert(0, bank, "112947", "225270", "af7570", "f49860", "ffd289", "fff7cb"),
    )
    rng = Random(821)
    for _ in range(39):
        x, y = rng.uniform(0, 1600), rng.uniform(bank * 0.26, bank * 0.91)
        oval(x, y, rng.uniform(20, 240), rng.uniform(1, 5), "ffefc6", y / bank * 0.23)
    glow(sx, sy, 3.2 * radius, "ffbe5b", 0.67)
    glow(sx, sy, 1.64 * radius, "ffec86", 0.7)
    dot(sx, sy, radius, "fff6c8")
    glow(sx, sy, 7.2 * radius, "ffef9c", 0.27, 0.105)
    d = 0.39
    scale = 1.34 if portrait else 0.88
    with move(0, bank, 1, scale):
        sc.ridge(t, -94, 46, 0.14)
        sc.skyline(-85, -6, 1842, 213, 19, d, 0.84)
        sc.skyline(-340, -10, 1010, 316, 92, d, 0.36)
        sc.skyline(1332, -8, 430, 265, 53, d, 0.18)
    passage.bridge(1018 if portrait else 944, bank, scale * 0.94, t, 0.41)
    rect(0, bank - 20, 1600, 22, "352d3b")
    for j in range(78):
        x = j * 21
        rect(x, bank - 15, 11, 3.8, "ffca83", 0.92)
        if j % 3 == 1:
            glow(x, bank - 12, 20, "ff9f56", 0.56)
    rect(
        0,
        bank,
        1600,
        height - bank + 2,
        vert(bank, height, "fed693", "639296", "234960", "0a2643"),
    )
    surf.getCanvas().flush()
    sc.native.reflect(
        ct.c_void_p(pixels.ctypes.data),
        w,
        h,
        round(bank * unit),
        ct.c_float(t),
        ct.c_float(0.07),
        ct.c_float(sx),
    )
    sc.ship(shipx, shipy, shipsize, t, 0.6)
    # Draw the wheels, catenary, hanger and passengers with a single transform.
    x, y, _ = passage.cable_pose(t)
    with move(cx - magnify * x, cy - magnify * y, magnify):
        passage.cabin(t)
    for j, ch in enumerate("听见重庆"):
        a, b = tx + (j - 1.5) * size, ty + 0.028 * size * sin(j * 2)
        sc.letter(ch, a + 4, b + 6, size, "19304a", True)
        sc.letter(ch, a, b, size, "fff1c6", True)
    sc.seal("渝", tx + 2.19 * size, ty - 0.30 * size, size * 0.174)
    sc.finish(round(t * 48))
    dest = OUTPUTS / f"chongqing-channels-{name}.jpg"
    surf.makeImageSnapshot().save(str(dest), sk.EncodedImageFormat.kJPEG, 96)
    print(dest, f"{w} × {h}")


if __name__ == "__main__":
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    paint(portrait=True)
    paint(portrait=False)
