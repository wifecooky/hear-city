"""Compose both WeChat Channels covers from the final Qinhuai and book scenes."""

from pathlib import Path
from random import Random

import skia as sk

from canopy import leaf
from home import wood
from light import (
    blit,
    dot,
    fibre,
    glow,
    lantern,
    line,
    move,
    oval,
    rad,
    rect,
    text,
    vert,
)
from paper import seal
from read import page
from render import surface
from river import clouds, riverside
from swift import swallow

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs/nanjing"
NIGHT = 3.46


def title(x, y, size):
    # The brush lettering, subtitle and red Jinling seal follow the closing title.
    with move(x, y, size):
        glow(0, -43, 448, "0a142e", 0.52, 0.37)
        text("听见南京", 3, 5, 150, "24182c", True, 0.72, True)
        text("听见南京", 0, 0, 150, "fff3c7", True, 1, True)
        rect(324, -106, 52, 84, "bf3422", 1, 5)
        rect(328, -102, 44, 76, "ffce79", 0.93, 3)
        rect(329.5, -100.5, 41, 73, "b73322", 1, 2)
        for i, char in enumerate("金陵"):
            text(char, 350, -69 + 34 * i, 34, "fff5cd", True, 1, True)
        for side in (-1, 1):
            line(side * 132, 53, side * 234, 53, "f3c37f", 1.9, 0.95)
            dot(side * 123, 53, 2.8, "ffe59d")
        text("一城入书", 0, 69, 46, "ffeba9", True)


def horizon(width, top, scale):
    # Leave the shoreline and the boat together so that both cast the right reflections.
    # Blend into the skyline below the film moon, leaving room for the new lunar disc.
    edge = top + 220 * scale
    rect(
        0,
        0,
        width,
        edge,
        vert(
            0,
            edge,
            "0c1733",
            "17305a",
            "384779",
            ("414373", 0),
            pos=[0, 0.56, (top + 180 * scale) / edge, 1],
        ),
    )
    stars = Random(315)
    for i in range(round(width * edge / 3900)):
        x, y = stars.uniform(0, width), stars.uniform(0, edge * 0.95)
        alpha = stars.uniform(0.18, 0.83)
        dot(x, y, stars.uniform(0.6, 1.9), "fff6d7", alpha)
        if i % 17 == 0:
            line(x - 4, y, x + 4, y, "ffedac", 1.1, alpha)
            line(x, y - 7, x, y + 7, "ffedac", 1.1, alpha)


def moon(x, y, radius):
    with move(x, y, radius / 100):
        glow(0, 0, 295, "ffd187", 0.35)
        glow(0, 0, 138, "ffeabb", 0.72)
        dot(0, 0, 100, vert(-100, 100, "fffce0", "ffe6a1"))
        dot(-32, 38, 24, "efa458", 0.1)
        dot(43, -34, 18, "e7b476", 0.12)
        dot(66, -7, 9, "e7b476", 0.1)


def lamp(x, y, size):
    line(x, 0, x, y, "481928", 3.4 * size)
    line(x - 1, 0, x - 1, y, "ea863c", 1.2, 0.75)
    for dy, r in ((87, 2.3), (79, 4.8), (71, 2.3)):
        dot(x, y - dy * size, r * size, "ffd074")
    lantern(x, y, size, NIGHT, 1, 1)


def journal():
    # Use the final, complete poem and the same red papercut as the 66.5 s shot.
    with move(0, 1016, 0.65):
        wood(NIGHT)
    line(0, 1017, 900, 1017, "ffb657", 4)
    glow(96, 1041, 240, "ff8f40", 0.41)
    oval(450, 1119, 334, 80, "1b1425", 0.86, blur=16)
    with move(450, 1050, 0.51, 0.373, rot=-1.9):
        page(
            2.9,
            word=1,
            answer=1,
            grip=False,
            illustration=lambda: seal(0, 12, 0.856, -3),
        )
    leaf(89, 1096, 1.10, -29, 0)
    leaf(837, 1114, 0.88, 35, 1)


def profile():
    with move(450 - 800 * 0.845, 295, 0.845):
        riverside(NIGHT, "wall", (785, 709, 1.01))
    horizon(900, 295, 0.845)
    moon(502, 380, 104)
    with move(-189, 243, 0.85, 0.56):
        clouds(1)
    lamp(77, 338, 1.23)
    lamp(823, 338, 1.23)
    swallow(475, 405, 1.60, 0.478, pitch=-8, bank=0.4, flap=0.68, glide=0.18)
    title(417, 169, 1.015)
    journal()


def share():
    with move(-64, 153, 0.83):
        riverside(NIGHT, "wall", (707, 722, 1.14))
    horizon(1200, 153, 0.83)
    moon(986, 174, 118)
    with move(-118, 141, 0.93, 0.48):
        clouds(1)
    swallow(969, 202, 1.77, 0.475, pitch=-10, bank=0.39, flap=0.70, glide=0.18)
    title(392, 191, 1.055)


def render(aspect, w, h, draw):
    pixels, canvas = surface(round(w * 1.2), round(h * 1.2), 1.2, ROOT / "assets/fonts")
    draw()
    rect(
        0,
        0,
        w,
        h,
        rad(
            w / 2,
            h / 2,
            794,
            ("271629", 0),
            ("271629", 0),
            ("19162a", 0.34),
            pos=[0, 0.55, 1],
        ),
    )
    blit(fibre(), 0, 0, w, h, 0.58)
    path = OUT / f"nanjing-channels-{aspect}.jpg"
    canvas.makeImageSnapshot().save(str(path), sk.EncodedImageFormat.kJPEG, 96)
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    render("3x4", 900, 1200, profile)
    render("4x3", 1200, 900, share)
