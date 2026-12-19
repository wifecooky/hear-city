"""Draw the profile and sharing covers for the Chengdu film in WeChat Channels."""

from math import sin
from pathlib import Path

import skia as sk

from birds import perched, twig
from city import spot, willow
from ink import move, rect, text, vert
from life import walkclock, wardrobe
from night import cruise, river
from render import surface
from tourist import girl_pos

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs/chengdu"
NIGHT = 74.8
SUGAR = 34.45


def title(x, y, scale):
    with move(x, y, scale):
        for i, char in enumerate("听见成都"):
            cx, cy = (i - 1.5) * 158, 8 * sin(i * 5)
            text(char, cx + 3, cy + 5, 173, "112938", True, 0.86, True)
            text(char, cx, cy, 173, "fff5cc", True, 1, True)
        rect(326, -79, 51, 57, "c3351a", 1, 5)
        text("蓉", 352, -32, 43, "fff5d4", True, 1, True)


def pair():
    twig(0, NIGHT, 1, 0, 1, True)
    perched(295, -7, 1.54, NIGHT, head=-7)
    perched(589, -8, 1.53, NIGHT, -1, True, head=9)


def profile():
    with move(0, -112, 1, 0.953):
        river(NIGHT, 1640)
        cruise(NIGHT)
        willow(-153, -275, NIGHT, 1.28, -5, 0.86)
        willow(808, -263, NIGHT, 1.3, 9, 0.88)
        with move(0, 1254):
            pair()
        spot(NIGHT, 0.93)
        title(423, 487, 1.085)


def share():
    with move(0, -280):
        river(NIGHT, 1120)
    shade = vert(0, 466, ("092239", 0.93), ("154055", 0.49), ("133234", 0))
    rect(-1, -1, 902, 488, shade)
    willow(-169, -411, NIGHT, 1.06, 0, 0.73)
    willow(759, -397, NIGHT, 1.1, 1, 0.8)
    title(428, 188, 1.03)
    with move(395, 612, 0.652):
        pair()
    # Place the sugar bird opposite the pair using the original grip and wrist pose.
    x, y, *_ = girl_pos(walkclock(SUGAR))
    scale = 1.93
    wardrobe(SUGAR, 133 - x * scale, 367 - (y - 389) * scale, scale, "candy")


def draw(aspect, width, height, compose):
    pixels, canvas = surface(width, height, width / 900, ROOT / "assets/fonts")
    compose()
    path = OUT / f"chengdu-channels-{aspect}.jpg"
    canvas.makeImageSnapshot().save(str(path), sk.EncodedImageFormat.kJPEG, 97)
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    draw("3x4", 1080, 1440, profile)
    draw("4x3", 1440, 1080, share)
