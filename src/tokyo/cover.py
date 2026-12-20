"""Two independent WeChat Channels compositions drawn from the Tokyo film."""

from math import cos, sin
from pathlib import Path
from random import Random

import skia as sk
from album import exposure, label, mark
from blossom import petal, river, sakura
from friends import rig, uchiwa
from keyaki import winter
from light import (
    blit,
    crop,
    dot,
    fibre,
    glow,
    line,
    mirror_water,
    move,
    oval,
    plate,
    rad,
    rect,
    text,
    vert,
)
from ochre import fanleaf, gold
from render import surface
from sparks import sparks
from summer import glint
from sumida import citylights, fireworks, nightsky, nightwater, skytree, tower_colour

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs/tokyo"


def title(x, y, scale, seal):
    """Scale the brush title, vermilion seal and subtitle together."""
    with move(x, y, scale):
        glow(0, -40, 455, "0b1431", 0.57, 0.43)
        text("听见东京", 2, 5, 150, "191126", True, 0.81, True)
        text("听见东京", 0, 0, 150, "fff3cc", True, 1, True)
        rect(315, -110, 52, 86, "bd3027", 1, 4)
        rect(319, -106, 44, 78, "ffcc8b", 0.92, 3)
        rect(321, -104, 40, 74, "bb3526", 1, 2)
        for i, ch in enumerate(seal):
            text(ch, 341, -73 + 34 * i, 34, "fff6d3", True, 1, True)
        for side in (-1, 1):
            line(side * 122, 54, side * 227, 54, "ffce87", 1.9)
            dot(side * 113, 54, 2.7, "ffe598")
        text("四季漫游", 0, 71, 46, "ffedb6", True)


def snapshot(season, x, y, angle):
    # Surround three separate location drawings with the album's cream stock.
    scene, t = {"p": (river, 5.1), "f": (fireworks, 28.46), "g": (gold, 39.35)}[season]
    with move(x, y, 0.96 if season == "f" else 0.93, rot=angle):
        rect(-137, -90, 288, 202, "120f28", 0.47, 6)
        rect(-144, -100, 288, 202, "fff3dc", 1, 5)
        with crop(-133, -89, 266, 149.625), move(-133, -89, 266 / 1600):
            scene(t)
        with move(-(31 + 23 * len(label[season])) / 2, 0):
            rect(0, 69, 24, 24, "b83629", 1, 2)
            text(mark[season], 12, 88, 20, "fffae0", True, 1, True)
            text(label[season], 31, 90, 23, "4d3438", False, 1, True)


def profile():
    # Continue the sky upward so the title never covers the Tokyo Tower beacon.
    night = exposure["w"]
    rect(0, 0, 900, 1200, "091937")
    with move(450 - 800 * 1.1, 244, 1.1):
        winter(night, "close")
    rect(
        0,
        0,
        900,
        340,
        vert(
            0, 340, "0c1535", "162c5b", "142750", ("142750", 0), pos=[0, 0.51, 0.72, 1]
        ),
    )
    stars = Random(416)
    for _ in range(87):
        x, y = stars.uniform(0, 900), stars.uniform(0, 325)
        dot(x, y, stars.uniform(0.68, 1.91), "fff2c2", stars.uniform(0.2, 0.7))
    glint(450, 293, 1.04, 0.96)
    title(421, 177, 1.035, "合影")
    for x, y, s in [
        (61, 223, 0.86),
        (791, 262, 0.76),
        (126, 401, 0.6),
        (845, 47, 0.46),
    ]:
        glint(x, y, s, 0.73)
    for j, (x, y, k, lean) in enumerate([(251, 751, 2.08, 12), (649, 770, 2.08, -12)]):
        with move(x, y, k):
            rig(night, j, "w", 0.985, lean)
    rect(0, 866, 900, 334, vert(866, 1180, ("0f1533", 0), ("101639", 0.86)))
    snapshot("p", 184, 1050, -6)
    snapshot("g", 716, 1050, 6)
    snapshot("f", 451, 1062, -1.4)
    sakura(93, 953, 1.16, 12)
    petal(118, 911, 1.1, 137)
    fanleaf(795, 952, 1.18, 28)


def waterfront(t):
    # Keep the bridge and the Skytree on the same plate as the bursts. The
    # reflection is sampled from this very layout, before placing the sitter.
    bursts = [(312, 416, 209, "ffcc69", 1, 0.77), (892, 136, 119, "ff62ab", 2, 0.67)]
    extra_sky = 41
    waterline = 655 + extra_sky

    def skyline():
        blit(nightsky(), 0, 0, 1600, 900 * waterline / 655)
        with move(0, extra_sky):
            for x, y, r, c, kind, age in bursts:
                sparks(t, t - age, x, y, r, c, kind)
            skytree(t)
            blit(citylights(1), 0, 0)

    photo = plate(1600, 900, skyline)
    with move(0, extra_sky):
        nightwater(t)
    with crop(0, 0, 1600, waterline):
        blit(photo, 0, 0)
    mirror_water(photo, t, waterline, 900 - waterline, 0.85, 0.43, 1.31)
    for x, c in [(b[0], b[3]) for b in bursts] + [(1139, tower_colour(t))]:
        glow(x, waterline + 68, 128, c, 0.28, 0.83)
        for j in range(53):
            dx = (6 + j * 0.72) * sin(4.54 * j + x)
            oval(
                x + dx,
                waterline + 1 + j * 4.36,
                9 + 7 * cos(3 * j),
                1.45,
                c,
                0.75 - j * 0.009,
            )


def share():
    night = exposure["f"]
    with move(-65, 0):
        waterfront(27.01)
    title(357, 168, 0.945, "花火")
    for x, y, s in [
        (74, 252, 0.88),
        (686, 67, 0.58),
        (1111, 361, 0.55),
        (927, 287, 0.48),
    ]:
        glint(x, y, s, 0.7)
    with move(646, 514, 2.09):
        rig(night, 1, "f", 0.78, -8, -0.87, yaw=-0.93, pitch=1)
        with move(8, -1):
            uchiwa(night)


def render(aspect, w, h, draw):
    pixels, surf = surface(round(w * 1.2), round(h * 1.2), 1.2, ROOT / "assets/fonts")
    draw()
    rect(
        0,
        0,
        w,
        h,
        rad(
            w / 2,
            h / 2,
            788,
            ("191328", 0),
            ("191328", 0),
            ("14142e", 0.29),
            pos=[0, 0.57, 1],
        ),
    )
    blit(fibre(), 0, 0, w, h, 0.62)
    target = OUT / f"tokyo-channels-{aspect}.jpg"
    if pixels[:, :, 3].min() != 255:
        raise ValueError(f"{aspect} 有未覆盖的背景像素")
    surf.makeImageSnapshot().save(str(target), sk.EncodedImageFormat.kJPEG, 96)
    print(target.relative_to(ROOT))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    render("3x4", 900, 1200, profile)
    render("4x3", 1200, 900, share)
