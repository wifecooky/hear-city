"""Draw the WeChat Channels profile and sharing covers from the evening river scene."""

from math import sin

import skia as sk

import art
from ink import move, text
from locations import OUTPUTS, REPO
from render import surface
import water


def render(portrait):
    if portrait:
        name, w, h = "3x4", 1080, 1440
        t, width, x, top = 60.38, 944, 822, -246
        center, baseline, size = 765, 47, 149
    else:
        name, w, h = "4x3", 1440, 1080
        t, width, x, top = 60.94, 1310, 800, -42
        center, baseline, size = 747, 147, 141

    buf, surf = surface(w, h, w / 1600, REPO / "assets/fonts")
    water.screen = buf
    with art.lens(x, top, 1600 / width, 800, 0):
        art.river(t, 1)
        if portrait:
            art.willow(257, top - 6, 0.69, t, 1, 11)
            with move(1644, 0, -1, 1):
                art.willow(245, top - 5, 0.55, t + 1, 1, 10)
        for side in (0, 1):
            with move(x * 2 * side, 0, 1 - 2 * side, 1):
                for k in range(4):
                    art.foliage(
                        x - width * 0.5 + k * 45 - 56,
                        top + width * h / w - 35 + 38 * sin(k * 2 + side),
                        73,
                        "13283b",
                        "426070",
                        15 + k + side,
                    )
        for i, ch in enumerate("听见苏州"):
            xx = center + (i - 1.5) * size
            yy = baseline + sin(i * 1.63) * 5
            text(ch, xx + 3, yy + 4, size, "532e38", True, 0.62, True)
            text(ch, xx, yy, size, "fff6cb", True, 1, True)
        art.motif(center + 2.18 * size, baseline - 22, 22, art.SEAL, "夏")

    water.lib.tone(*water.ptr(), round(t * 48), water.fl(0.22), water.fl(1))
    dest = OUTPUTS / f"suzhou-channels-{name}.jpg"
    surf.makeImageSnapshot().save(str(dest), sk.EncodedImageFormat.kJPEG, 95)
    print(dest, f"{w} × {h}")


if __name__ == "__main__":
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    render(portrait=True)
    render(portrait=False)
