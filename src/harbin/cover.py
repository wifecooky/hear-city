"""Two WeChat Channels stills drawn with the Harbin episode's scenery and figures."""

from pathlib import Path

import skia as sk

from design import R, flake, plate, snow, title
from icecity import giantwheel, palace
from ink import dot, glow, line, move, oval, rect, text, vert
from lookout import observer
from places import distant, little
from pyro import sparks
from render import surface

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs/harbin"
SCALE = 1.2


def cover(tall):
    w, h, aspect = (900, 1200, "3x4") if tall else (1200, 900, "4x3")
    buf, surf = surface(round(w * SCALE), round(h * SCALE), SCALE, ROOT / "assets/fonts")
    t = 68.81
    horizon = 818 if tall else 643
    rect(0, 0, w, h, vert(0, horizon, "070f30", "123477", "4266bd", "b978ae", "ffaa81"))
    rng = R(240)
    for _ in range(240):
        dot(
            rng.uniform(0, w),
            rng.uniform(0, horizon),
            rng.uniform(0.5, 2.1),
            "ffffec",
            rng.uniform(0.3, 1),
        )
    for x, c in [(91, "ed9b91"), (w * 0.53, "7365f5"), (w * 0.916, "27fffd")]:
        glow(x, horizon - 85, 544, c, 0.55)
    with move(0, horizon - 168, 1, 0.3):
        distant(1600, 518, 39, True)
    wx, wy, wr = (735, 598, 135) if tall else (984, 467, 155)
    sparks(
        t,
        t - 0.66,
        140 if tall else 165,
        486 if tall else 277,
        158 if tall else 123,
        "ffd175",
        0,
    )
    sparks(
        t,
        t - 0.55,
        751 if tall else 1033,
        362 if tall else 220,
        118 if tall else 163,
        "99fff4",
        3,
    )
    rect(0, horizon, w, h - horizon, vert(horizon, h, "829dd7", "5682c1", "3558a6", "101841"))
    giantwheel(wx, wy, wr, 66.3)
    z = 0.92 if tall else 0.74
    tx = 358 if tall else 451
    with move(tx - 923 * z, horizon - 551 * z, z):
        with move(0, 551, 1, -0.72):
            plate(palace, y=-551, w=2200, h=570, k=1.6, alpha=0.31)
        plate(palace, w=2200, h=570, k=1.7)
    for _ in range(61):
        x, y = rng.uniform(0, w), rng.uniform(horizon + 7, h)
        oval(x, y, rng.uniform(14, 94), rng.uniform(1, 3), "faffff", 0.31)
    for k in range(-6, 8):
        line(tx + 98 * k, horizon + 8, tx + 402 * k, h, "ceeaff", 1.6, 0.56)
    for k in range(17):
        x = (77 * k + 45) % w
        if abs(x - tx) < 82:
            continue
        little(
            x,
            horizon + 33 + 8 * (k % 4),
            0.74 + (k % 3) * 0.065,
            3 + k * 0.28,
            k,
            -1 if k % 3 else 1,
        )
    # The mitten leads from the travel companions to the illuminated ice towers.
    girl_pos, companion_pos = (
        ((178, 1010, 1.125), (694, 981, 1.29)) if tall else ((303, 817, 1.0), (849, 791, 1.0))
    )
    pose = 45.18 if tall else 46.12
    with move(*girl_pos), move(-402, -648):
        observer(pose, True, 0)
    with move(*companion_pos), move(-1156, -609):
        observer(pose, False, 0)
    for j in range(99):
        x = rng.uniform(0, w)
        y = rng.uniform(0, h)
        if j % 14 == 0:
            flake(x, y, 10, "fffcde", 0.7, 17 * j)
        else:
            dot(x, y, rng.uniform(0.65, 3), "f8fbff", 0.7)
    x, y, s = (431, 226, 0.928) if tall else (528, 168, 0.992)
    glow(x, y - 24, 535, "0a153a", 0.9, 0.49)
    with move(x, y, s):
        title("听见哈尔滨", 0, 0, 139, 1, True, 6, "fff2c4")
        rect(381, -104, 46, 86, "c83216", 1, 5)
        for n, c in enumerate("冰城"):
            text(c, 404, -70 + n * 35, 33, snow, True, 1, True)
        title("一江冰，一座城", 0, 85, 44, 1, False, 6, "fff6dd")
        for j in (-1, 1):
            line(j * 189, 70, j * 273, 70, "ffd588", 2, 0.95)
    path = OUT / f"harbin-channels-{aspect}.jpg"
    surf.makeImageSnapshot().save(str(path), sk.EncodedImageFormat.kJPEG, 95)
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    cover(tall=True)
    cover(tall=False)
