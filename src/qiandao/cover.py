"""Render the cover in two aspect ratios using the film's own scene geometry."""

from math import cos, sin

import scenes as q
from timeline import OUTPUT

import film as f
from film import RNG, clip, dot, glow, line, move, oval, path, poly, rect, vert
from finish import label, seal


def above(y):
    sky = y - 165
    f.horizon(3, ("3286a1", "c6e5cf", "ffdfa4", "ffe2ad"), 1006, sky - 86, 53)
    with move(0, sky * 0.23, 1, 0.77):
        q.ridges(3, sky, 3)
    rect(0, sky, 1600, 900 - sky, vert(sky, y, "c4dbb9", "6ac8bd", "1d94a0", "075770"))
    f.water(sky, 5.2, 1006, 1.25, 0.25, 0, 0.49)
    q.shine(3, sky, 1006, 1830, False, 1.23, 337)
    q.armada(0.7, sky - 6)
    # A path of sunlit water through the islands.
    for x, v, r, d, h, seed, grade in [
        (45, -126, 217, 20, 74, 65, "blue"),
        (612, -119, 138, 18, 54, 197, "blue"),
        (840, -144, 101, 11, 28, 35, "far"),
        (1437, -133, 195, 21, 57, 28, "blue"),
        (404, -90, 119, 19, 48, 72, ""),
        (285, -109, 65, 10, 21, 99, ""),
        (116, -71, 227, 33, 116, 146, ""),
        (712, -75, 148, 19, 54, 109, ""),
        (895, -67, 38, 10, 17, 85, ""),
        (1604, -82, 238, 26, 97, 144, ""),
        (524, -46, 58, 13, 23, 134, ""),
        (37, -24, 271, 34, 94, 52, ""),
        (1510, -31, 161, 31, 77, 84, ""),
    ]:
        q.isle(x, y + v, r, d, h, seed, grade)
    q.skiff(1176, y - 43, 0.477, 1.9, 0)
    f.birds(1.52, 693, sky - 95, 0.61, 7, "154353", 0.86)
    for x, v, z, p in [(371, -194, 0.91, 0.85), (493, -222, 0.70, 3.65), (595, -244, 0.56, 1.8)]:
        with move(x, y + v, z, rot=-7):
            f.egret(p, 0.83, 0.1)
    q.pinebough(-34, -12, 0.96, 0.8)
    q.pinebough(1646, -12, -0.94, 2.2, 144)


def under(y, h):
    rr = RNG(140)
    rect(
        0,
        y - 40,
        1600,
        h - y + 44,
        vert(y - 40, h, "67cca9", "0f8183", "074867", "04233a", "021c32"),
    )
    glow(1103, y + 12, 555, "acffcf", 0.68, 0.86)
    for j in range(38):
        x = rr.uniform(300, 1577)
        width = rr.uniform(12, 79)
        end = x + (x - 1420) * 0.58 + rr.uniform(-94, 101)
        poly(
            [(x, y - 33), (x + width, y - 33), (end + width * 1.77, h), (end, h)],
            vert(y, h, ("faffbc", 0.77), ("3cbe97", 0)),
            rr.uniform(0.038, 0.111),
        )
    z = (h - y) / 462
    with move(1192, h - 68 * z, z):
        for x in [-560, -285, 0, 285, 560]:
            q.stonegate(x=x - 169, y=-254, h=466, w=789, z=0.42, opacity=0.58)
        with move(-524, -431, 0.6):
            q.court(2)
        rect(
            -810,
            -401,
            1480,
            496,
            vert(-401, 95, ("158181", 0), ("158181", 0.59), ("083448", 0.36), ("083448", 0)),
            0.77,
        )
        q.arch(x=-283, y=-418, w=1014, h=843, z=0.56)
        glow(0, -220, 344, "5cd7bd", 0.17)
        for j in range(131):
            x = rr.uniform(-439, 461)
            v = rr.uniform(-31, 120)
            r = rr.uniform(4, 61)
            oval(x, v, r, rr.uniform(0.5, 2.5), "b4edbc", rr.uniform(0.06, 0.36))
    rect(
        0,
        y - 31,
        1600,
        h - y + 40,
        f.lin(
            0,
            0,
            1600,
            0,
            "031f32",
            ("04273c", 0.84),
            ("042e42", 0),
            ("031e2e", 0.12),
            pos=[0, 0.36, 0.68, 1],
        ),
        0.92,
    )
    rect(
        0,
        y,
        1600,
        h - y,
        vert(y, h, ("072639", 0), ("02152c", 0), ("021120", 0.56), pos=[0, 0.76, 1]),
    )
    for j in range(510):
        x, v = rr.uniform(0, 1600), rr.uniform(y, h)
        r = rr.uniform(0.56, 2.3)
        dot(x, v, r, "fffbca", rr.uniform(0.07, 0.56))
        if j % 19 == 0:
            glow(x, v, r * 11, "baffa5", 0.25)
    for j in range(13):
        x = 864 + j * 61
        if 1090 < x < 1298:
            continue
        q.carp(
            x,
            y + 91 + 31 * sin(j * 1.3) + 10 * cos(j * 3.5),
            0.14 + 0.07 * sin(j),
            j * 2,
            -13,
            False,
            True,
        )
    for side in (0, 1):
        for j in range(21):
            x = rr.uniform(-34, 153) if not side else rr.uniform(1430, 1659)
            v = h - rr.uniform(28, 187) * (1 - 0.55 * sin(x / 60))
            w = rr.uniform(11, 54)
            poly(
                [
                    (x - w, h),
                    (x - 50, v + 99, x + 50, v + 66, x, v),
                    (x - 4, v + 95, x + 33, h - 81, x + 19, h),
                ],
                rr.choice(["031e32", "05303b", "093f4b", "02192b"]),
                0.87,
            )
    q.carp(899, h - 122 * z, 0.55, 1.44, -11)
    q.carp(775, h - 61 * z, 0.31, 3.75, -16, True)
    q.carp(1462, h - 147 * z, -0.31, 1.44, 12)


def lettering(y, h):
    with move(457, y + 0.514 * (h - y), 0.94, rot=-3.7):
        for i, ch in enumerate("听见千岛湖"):
            label(
                ch,
                [-404, -250, -99, 59, 216][i],
                [-8, 12, -11, 7, -1][i],
                0,
                [167, 155, 168, 173, 169][i],
                "fff1ce",
                1,
                shadow=0.73,
            )
        seal(415, -62, 1.13, 1, "淳安")
        label("QIANDAO LAKE", 0, 65, 3, 24, "ffdda2", 1, 8.1, True, 0.76, 0.45)
        for sign in [-1, 1]:
            line(171 * sign, 56, 241 * sign, 56, "ffdc97", 1.75)
        label("水下有故城，湖上有千山", 1, 130, 1, 35, "fff7e1", 1, 6.47, True, 0.93)


def landscape(height):
    y = round(height * 0.423)
    above(y)

    def tide(x):
        return (
            y
            - 13 * sin(0.0068 * x - 0.36)
            + 5.7 * sin(0.0191 * x + 0.24)
            + 1.97 * cos(0.037 * x)
            + sin(0.113 * x)
        )

    ridge = [(x, tide(x)) for x in range(-8, 1611, 3)]
    with clip(path([*ridge, (1610, 904), (-8, 904)])):
        under(y, height)
    poly(ridge, "8cfadb", 0.29, 18, 12)
    poly(ridge, "fff9bf", 0.75, 2.5)
    rr = RNG(709)
    for i in range(265):
        x = rr.uniform(-16, 1599)
        r = rr.uniform(5, 59)
        deep = rr.uniform(-10, 18)
        poly(
            [(x + k, tide(x + k) + deep + 1.5 * sin(k * 0.18)) for k in range(0, int(r), 4)],
            "fffdc8",
            rr.uniform(0.12, 0.66),
            rr.uniform(0.5, 2.21),
        )
    lettering(y, height)


if __name__ == "__main__":
    for h, name in [(760, "banner"), (900, "cover")]:
        pixels = f.frame(landscape, h)
        f.fx.printgrain(f.ptr(pixels), 1920, 1080, 32)
        image = f.sk.Image.fromarray(
            pixels[: round(h * f.S)], colorType=f.sk.ColorType.kRGBA_8888_ColorType
        )
        image.save(
            str(OUTPUT / ("qiandao-" + name + ".jpg")),
            f.sk.EncodedImageFormat.kJPEG,
            87 if name == "banner" else 95,
        )
