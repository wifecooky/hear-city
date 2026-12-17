"""A timing study with landscape and portrait compositions."""

from math import sin, cos, pi, exp
from ink import line, oval, poly, move, glow, rect, smooth, text, vert, clip, path

MILK = "fffcf1"
BLUE = "184465"
SEA = "397a8b"
PALE = "daeae5"
INK = "103044"
RUST = "bf4c30"


def bowl(x, y, z, base=SEA, decoration=1, depth=1):
    with move(x, y, z):
        oval(1, 125, 235, 27, INK, 0.15)
        rect(-72, 94, 144, 25, base, rounding=8)
        form = [
            (-247, -61),
            (-220, 17, -138, 102, -54, 108),
            (54, 108),
            (145, 109, 219, 16, 247, -61),
        ]
        poly(form, vert(-64, 140, MILK, "d1e7e5", "94b9bc"))
        poly([(-244, -57), (-160, 3, 160, 3, 244, -57)], base, 0.9, 6)
        poly([(-233, -45), (-156, 16, 155, 16, 233, -45)], base, 0.94, 2)
        with clip(path(form)):
            for i in range(15):
                a = i / 14
                xx = 408 * a - 204
                yy = 52 - (a - 0.5) ** 2 * 146
                if decoration > a * 0.96:
                    with move(xx, yy, 1, rot=(0.5 - a) * 72):
                        poly(
                            [
                                (-13, 10),
                                (-16, -12, 4, -27, 16, -23),
                                (8, 1, -3, 11, -13, 10),
                            ],
                            base,
                            0.9,
                        )
                        line(-15, 13, 13, -18, MILK, 1.5, 0.73)
            poly([(-166, 44), (-78, 99, 78, 99, 166, 44)], base, 0.85, 4)
        oval(0, -61, 247, depth * 41, MILK)
        oval(0, -61, 247, depth * 41, base, 1, 4)
        oval(0, -61, 231, depth * 33, vert(-95, -33, "a6c3c7", "f9f5e5"))


def street(t, tall=False):
    top = -205 if tall else 0
    rect(0, top, 1600, 900 - top, vert(top, 700, "83b1bc", "f4e4c2"))
    oval(1002 if tall else 1096, 308, 120, 120, "ffedbb")
    for j in range(3):
        pts = [
            (
                i,
                401
                + j * 90
                + 39 * sin(i * 0.007 + 1.4 * j + 0.04 * t)
                + 10 * sin(0.022 * i),
            )
            for i in range(-20, 1650, 10)
        ]
        poly(pts + [(1640, 890), (-30, 890)], ("95b8b3", "729c9c", "426e7d")[j])
    for j in range(-2, 12):
        x = j * 157 - 15 * t
        y = 560 - 38 * cos(j * 2.3)
        with move(x, y, 0.95):
            rect(-85, 0, 170, 185, MILK)
            for p in [-44, 12]:
                rect(p, 37, 39, 70, BLUE)
                line(p + 19, 39, p + 19, 105, MILK, 2)
            poly(
                [(-119, 6), (-42, -18, 0, -87), (46, -15, 119, 6), (90, 19), (-90, 19)],
                INK,
            )
            line(61, 19, 61, 54, INK, 2)
            oval(61, 58, 14, 18, RUST)
            line(61, 73, 61, 88, RUST, 3)


def steam(t, x=800, y=507):
    for j in range(3):
        pts = [
            (x + (j - 1) * 72 + sin(0.044 * k + 2 * t + j) * (0.09 * k + 2), y - k)
            for k in range(0, 198, 4)
        ]
        poly(pts, MILK, 0.52 + 0.2 * cos(2.7 * t + j), 5)


def workshop(plan, row, u, t):
    key = row["id"]
    e = smooth(u)
    if key in ("rim", "wheel"):
        r = 225 + 63 * e if key == "rim" else 288 + 50 * e
        k = 0 if key == "rim" else smooth(u / 0.55)
        oval(814, 433, r + 3, r + 3, INK, 0.2)
        oval(800, 408, r, r, MILK)
        oval(800, 408, r - 6, r - 6, BLUE, 1, 6)
        oval(800, 408, r - 27, r - 27, SEA, 1, 2)
        oval(800, 408, r - 54, r - 54, PALE)
        oval(800, 408, r - 33, r - 33, "a45735", k)
        with move(800, 408, rot=t * 66):
            for j in range(36):
                with move(rot=j * 10):
                    oval(0, 15 - r, 11, 4, BLUE)
            for j in range(8):
                oval(j * 2, -j, 48 + 23 * j, 48 + 23 * j, MILK, k * 0.47, 3)
        if not k:
            for j in range(4):
                age = t - 0.48 - 0.34 * j
                if age > 0:
                    oval(
                        800,
                        408,
                        r + 76 * age,
                        r + 76 * age,
                        MILK,
                        0.94 * exp(-age * 1.8),
                        4,
                    )
            text(plan["title"], 800, 434, 68, INK, True, brush=True)
    elif key == "shape":
        oval(800, 629, 447, 66, INK)
        oval(800, 605, 447, 66, MILK)
        h = 540 - 230 * e
        r = 170 + 179 * e
        poly(
            [(646, 600), (573, 565, 800 - r, h), (800 + r, h), (1014, 600, 954, 606)],
            vert(h, 611, "edbe86", "9e563c"),
        )
        oval(800, h, r, 55, "8e4632")
        oval(800, h, r, 55, "ffd99e", 1, 11)
        for j in range(7):
            v = (j + 1) / 9
            yy = h + (605 - h) * v
            w = (r - 22) * (1 - v) + 136 * v
            poly(
                [(800 - w, yy), (800, yy + 53 + 4 * sin(j + t * 10), 800 + w, yy)],
                "783f32",
                0.52,
                2,
            )
    elif key == "brush":
        bowl(800, 465, 2.13, BLUE, u)
        x = 368 + e * 864
        y = 575 - (e - 0.5) ** 2 * 280 - 113 * smooth((u - 0.9) * 10)
        with move(x, y, 0.85, rot=38):
            rect(-14, -630, 28, 544, "936336")
            rect(-16, -135, 32, 54, INK)
            poly(
                [(-16, -88), (-25, -58, -6, -12, 0, 0), (6, -27, 31, -64, 16, -88)],
                BLUE,
            )
    elif key == "kiln":
        rect(401, 399, 798, 467, "923b2d")
        oval(800, 414, 399, 299, "923b2d")
        glow(800, 492, 441, "fca64c", 0.99)
        for j in range(85):
            v = (j * 0.131 + t * (0.24 + 0.09 * cos(j))) % 1
            x = 800 + (295 - 128 * v) * sin(j * 1.3) + 12 * cos(v * 8 + j)
            oval(x, 717 - 533 * v, 2 + 2 * v, 7 + 2 * sin(j), "ffde77", sin(pi * v))
        bowl(800, 546, 0.98, "643930")


def draw(plan, row, u, t):
    key = row["id"]
    e = smooth(u)
    rect(0, 0, 1600, 900, INK if key == "kiln" else vert(0, 900, "afced3", "fcebc9"))
    if key in ("rim", "wheel", "shape", "brush", "kiln"):
        workshop(plan, row, u, t)
    elif key in ("lane", "market"):
        street(t - 33)
        if key == "lane":
            with move(800, 0, 1 + e * 2.7, 1):
                for side in (-1, 1):
                    with move(0, 0, side, 1):
                        poly(
                            [
                                (0, -17),
                                (0, 113),
                                (264, 111, 403, 242, 403, 419),
                                (403, 901),
                                (1024, 901),
                                (1024, -17),
                            ],
                            INK,
                        )
        else:
            with move(800, 655, 1.17 - 0.59 * e):
                rect(-1700, -65, 3400, 230, "916644")
                for j in range(-5, 6):
                    bowl(j * 496, 0, 0.9, BLUE if j % 2 == 0 else SEA)
    elif key in ("breakfast", "return"):
        street(16)
        rect(0, 0, 1600, 900, BLUE, 0.52 if key == "return" else 0.52 * e)
        rect(0, 624, 1600, 300, vert(624, 900, "d9ad72", "ac6343"))
        bowl(800, 551, 1.06, BLUE)
        oval(800, 493, 217, 26, "cd863a")
        steam(t)
        if key == "breakfast":
            with move(866 + 127 * e, 502 - 38 * e, 1, rot=-37 - 9 * sin(u * pi)):
                line(0, 0, 323, 0, MILK, 18)
                oval(0, 0, 57, 19, MILK)
        else:
            text(plan["title"], 800, 315, 129, MILK, True, smooth(u * 5), True)
            rect(0, 0, 1600, 900, "0b2034", smooth((u - 0.76) / 0.24))
    else:
        raise ValueError(f"未绘制 {key}")


def cover(plan, w, h):
    rect(0, 0, w, h, vert(0, h, INK, BLUE, SEA))
    scale = w / 1080
    with move(w * 0.5, h * 0.63, scale if h > w else scale * 0.71):
        for i in range(4):
            oval(0, 97, 286 + i * 112, 72 + i * 35, MILK, 0.19, 2)
        bowl(0, 0, 1.57, BLUE)
    text(
        plan["title"],
        w / 2,
        0.26 * h,
        0.108 * w,
        MILK,
        True,
        brush=True,
        limit=0.82 * w,
    )
    line(w * 0.44, h * 0.32, w * 0.56, h * 0.32, "de8860", 6)


def draw_portrait(plan, row, u, t):
    """Reposition the artwork at native 900 × 1600 coordinates."""
    key = row["id"]
    e = smooth(u)
    if key in ("rim", "wheel", "shape", "brush", "kiln"):
        rect(0, 0, 900, 1600, vert(0, 1600, "659aa9", "c5dbd5", "ffe2b7"))
        for x in (-530, -230, 300):
            poly([(x, 0), (x + 210, 0), (x + 930, 1600), (x + 720, 1600)], MILK, 0.19)
        # Keep the rim round and the drawing hand's full travel in frame.
        scale = {"shape": 0.88, "brush": 0.75, "kiln": 1.02}.get(key, 1.12)
        if key == "kiln":
            rect(0, 0, 900, 1600, INK)
            rect(43, 760, 814, 840, vert(760, 1600, "923b2d", "291c24"))
        if key == "brush":
            oval(450, 1000, 362, 79, INK, 0.13)
            for x in (325, 569):
                oval(x, 1145, 100, 46, MILK)
                oval(x, 1145, 85, 34, BLUE if x < 450 else SEA)
        with move(450, 744, scale), move(-800, -408):
            workshop(plan, row, u, t)
        return

    # Stack sky, mountains, shopfront and table along the tall axis.
    with move(-430, 220, 1.1):
        street(min(t - 33, 16), tall=True)
    rect(0, 1090, 900, 510, vert(1090, 1600, "426e7d", "284f5a"))
    if key == "lane":
        with move(450, 0, 1 + 4 * e, 1):
            for side in (-1, 1):
                with move(0, 0, side, 1):
                    poly(
                        [
                            (0, -5),
                            (0, 439),
                            (171, 439, 260, 556, 260, 757),
                            (260, 1600),
                            (460, 1600),
                            (460, -5),
                        ],
                        INK,
                    )
        return
    if key == "market":
        with move(450, 908, 1.32 - 0.65 * e):
            for j in range(2):
                rect(
                    -900,
                    27 + j * 307,
                    1800,
                    720 if j else 312,
                    "b47b50" if j else "84513a",
                )
                for i in range(-2, 3):
                    bowl(i * 523 + j * 262, j * 307, 0.94, BLUE if (i + j) % 2 else SEA)
        return
    if key not in ("breakfast", "return"):
        raise ValueError(f"未绘制 {key}")
    rect(0, 0, 900, 1600, BLUE, 0.52 if key == "return" else 0.52 * e)
    rect(0, 1043, 900, 557, vert(1043, 1600, "e2b97b", "955235"))
    bowl(450, 960, 1.35, BLUE)
    oval(450, 886, 276, 33, "cd863a")
    with move(450, 891, 1.24):
        steam(t, 0, 0)
    if key == "breakfast":
        with move(525 + 114 * e, 898 - 56 * e, 0.94, rot=-46 - 9 * sin(u * pi)):
            line(0, 0, 323, 0, MILK, 18)
            oval(0, 0, 57, 19, MILK)
    else:
        text(plan["title"], 450, 450, 124, MILK, True, smooth(u * 5), True, limit=738)
        rect(0, 0, 900, 1600, "0b2034", smooth((u - 0.76) / 0.24))


def draw_animatic_portrait(plan, row, u, t):
    """Use the simplified vertical timing study for the portrait example."""
    draw_portrait(plan, row, u, t)


def draw_whitebox(plan, row, u, t):
    """Stage all nine beats with the delivery camera and timing, without painting detail."""
    w, h = plan["canvas"]
    tall = w < h
    key = row["id"]
    e = smooth(u)
    light, mid, dark = "f6f7f5", "afbabc", "475861"
    rect(0, 0, w, h, "d9dedd")

    def vessel(x, y, z):
        with move(x, y, z):
            poly([(-247, -61), (-155, 157, 157, 157, 247, -61)], light)
            rect(-75, 93, 150, 23, mid, rounding=6)
            oval(0, -61, 247, 41, mid)
            oval(0, -61, 247, 41, dark, 1, 4)

    if key in ("rim", "wheel", "shape", "brush", "kiln"):
        k = {"shape": 0.88, "brush": 0.75, "kiln": 1.02}.get(key, 1.12) if tall else 1
        with move(w / 2, 744 if tall else 408, k), move(-800, -408):
            if key in ("rim", "wheel"):
                r = 225 + 63 * e if key == "rim" else 288 + 50 * e
                oval(800, 408, r, r, light)
                oval(800, 408, r - 7, r - 7, dark, 1, 6)
                with move(800, 408, rot=t * 66):
                    line(0, 20 - r, 0, 50 - r, dark, 8)
                if key == "rim":
                    age = t - 0.48
                    if age > 0:
                        oval(
                            800,
                            408,
                            r + 76 * age,
                            r + 76 * age,
                            dark,
                            exp(-age * 1.8),
                            5,
                        )
                    text(plan["title"], 800, 434, 68, dark, True)
                else:
                    oval(800, 408, r - 55, r - 55, mid, smooth(u / 0.55))
            elif key == "shape":
                oval(800, 605, 447, 66, dark)
                y = 540 - 230 * e
                r = 170 + 179 * e
                poly(
                    [
                        (646, 600),
                        (573, 565, 800 - r, y),
                        (800 + r, y),
                        (1014, 600, 954, 606),
                    ],
                    light,
                )
                oval(800, y, r, 55, mid)
            elif key == "brush":
                vessel(800, 465, 2.13)
                x = 368 + e * 864
                y = 575 - (e - 0.5) ** 2 * 280 - 113 * smooth((u - 0.9) * 10)
                line(368, 505, x, y, dark, 8)
                with move(x, y, 0.85, rot=38):
                    line(0, -630, 0, 0, dark, 28)
            else:
                oval(800, 414, 399, 299, dark)
                rect(401, 399, 798, 467, dark)
                oval(800, 492, 310 + 6 * sin(t * 3), 280, mid)
                vessel(800, 546, 0.98)
        return
    yy = 1090 if tall else 620
    for j in range(-2, 15):
        x = j * 160 - 15 * min(t - 33, 16)
        rect(x, yy - 195, 148, 195, mid)
        poly([(x - 9, yy - 195), (x + 74, yy - 259), (x + 156, yy - 195)], dark)
    rect(0, yy, w, h - yy, mid)
    if key == "lane":
        span = (260 if tall else 403) * (1 + e * (4 if tall else 2.7))
        for side in (-1, 1):
            with move(w / 2, 0, side, 1):
                poly(
                    [
                        (0, 0),
                        (0, h * 0.2),
                        (span, h * 0.2, span, h * 0.48),
                        (span, h),
                        (w * 1.7, h),
                        (w * 1.7, 0),
                    ],
                    dark,
                )
    elif key == "market":
        with move(
            w / 2, 908 if tall else 655, 1.32 - 0.65 * e if tall else 1.17 - 0.59 * e
        ):
            for j in range(2 if tall else 1):
                for i in range(-5, 6):
                    vessel(
                        i * (523 if tall else 496) + j * 262,
                        j * 307,
                        0.94 if tall else 0.9,
                    )
    else:
        vessel(w / 2, 960 if tall else 551, 1.35 if tall else 1.06)
        if key == "breakfast":
            x, y, angle = (
                (525 + 114 * e, 898 - 56 * e, -46)
                if tall
                else (866 + 127 * e, 502 - 38 * e, -37)
            )
            with move(x, y, 0.94 if tall else 1, rot=angle - 9 * sin(u * pi)):
                line(0, 0, 323, 0, dark, 18)
                oval(0, 0, 57, 19, dark)
        elif key == "return":
            text(
                plan["title"],
                w / 2,
                450 if tall else 315,
                124,
                dark,
                True,
                smooth(u * 5),
                limit=w * 0.82,
            )
            rect(0, 0, w, h, dark, smooth((u - 0.76) / 0.24))
        else:
            raise ValueError(f"请为 {key} 设计白模")
