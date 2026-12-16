"""Render the West Lake profile and sharing covers for the rain-alley edit."""

import film as f
from afterrain import lake
from afterrain.edit import OUT
from afterrain.look import optics, sky, ridges, script, shimmer, specks
from finish import label, seal
from film import glow, vert, line, rect


def card(tall):
    t = 3.22
    left, right = (462.5, 1137.5) if tall else (200, 1400)
    y = 558 if tall else 536
    x, sun, r = (658, 363, 73) if tall else (535, 345, 78)
    sky(t, ("4293aa", "b3d7c7", "fff1c3", "ffd88b"), x, sun, r)
    shift = 61 if tall else 11
    ridges(
        t,
        [
            (317 + shift, 94, "acc6b3", "ffeecb"),
            (392 + shift * 0.68, 106, "79a69c", "f6eac4"),
            (439 + shift * 0.53, 104, "4b827a", "c7d8be"),
            (496 + shift * 0.38, 62, "2c686b", "87ab88"),
        ],
    )
    if tall:
        f.birds(1.49, 611, 293, 0.63, 5, "244648", 0.86)
    else:
        f.birds(1.64, 693, 279, 0.65, 7, "2b504e", 0.87)
    cx, z = (955, 0.636) if tall else (1105, 0.873)
    f.leifeng(False, x=cx - 505 * z, y=y - 499 * z, w=1040, h=560, z=z, scale=1.8)
    f.isle(
        14,
        "1a5452",
        "326650",
        "c8bd54",
        x=-49,
        y=y - 87,
        w=2100,
        h=112,
        z=0.826,
        scale=1.72,
    )
    px, pz = (560, 0.59) if tall else (372, 0.72)
    lake.causeway(
        False, x=px - 843 * pz, y=y - 203 * pz, w=1240, h=210, z=pz, scale=1.7
    )
    glow(x + 17, y - 93, 446, "fff3bd", 0.47, 0.24)
    glow(cx + 75, y - 150, 410, "fff6c1", 0.23, 0.39)
    glow(x, sun, 340, "fff0bd", 0.30)
    rect(0, y, 1600, 921 - y, vert(y, 911, "b9d5ad", "68ae9d", "228980", "075060"))
    f.water(y, t * 0.76, x, 0.97, 0.82, 0, 1)
    shimmer(t, y, x, 411, 267)
    if tall:
        lake.boat(1051, 596, 0.32, t + 4)
        lake.boat(779, 696, 1.015, t * 1.16)
        f.ripple(858, 787, 0.56, 221, 0.113, "ffffde", 0.84, 0.58)
        lake.bloompatch(24, x=914, y=602, w=1116, h=371, z=0.78)
        f.pad(1067, 861, 1.1, 7, 65, False)
        f.pad(1009, 917, 1.4, 1, 61, False)
        f.lotus(1052, 799, 0.70, 1.8)
        f.lotus(938, 855, 0.55, t, True)
        f.pad(525, 890, 1.12, -3, 84, True)
        f.pad(474, 912, 1.31, -5, 89, False)
        f.lotus(503, 860, 0.65, 2.7)
        f.willow(left - 83, -66, 0.60, 0.87, 146, 12)
        f.willow(right + 127, -45, -0.63, t * 0.85, 614, 13)
    else:
        lake.boat(1173, 586, 0.366, t + 4)
        lake.boat(654, 695, 1.216, t * 1.16)
        f.ripple(917, 824, 0.47, 338, 0.128, "ffffde", 0.84, 0.74)
        lake.bloompatch(24, x=1007, y=560, w=1116, h=371, z=0.78)
        lake.bloompatch(25, x=1164, y=685, w=1116, h=371, z=1.25)
        f.pad(1306, 895, 1.39, 4, 61, False)
        f.lotus(1220, 809, 0.92, t, True)
        f.pad(191, 836, 1.29, 2, 882, True)
        f.pad(257, 872, 1.22, -8, 82, True)
        f.pad(202, 935, 1.5, 8, 22, True)
        f.lotus(259, 846, 0.78, 1.52)
        f.willow(left - 186, -104, 0.924, 1.8, 146, 11)
        f.willow(right + 122, -100, -1.03, t * 0.70, 614, 11)
    specks(t, 183, 60)
    if tall:
        glow(795, 190, 481, "fff1c8", 0.36, 0.44)
        label("江南忆", 800, 98, 1, 25, "173837", 1, 8, True, 0, 0.36)
        for sign in [-1, 1]:
            line(800 + sign * 65, 89, 800 + sign * 131, 89, "20413b", 1.29, 0.69)
        script("最忆是杭州", 536, 216, 97, 1, "102e30", False, 2)
        seal(1062, 177, 0.89, 1, "乐天")
    else:
        glow(607, 198, 512, "fff0c8", 0.26, 0.41)
        label("江南忆", 338, 107, 1, 27, "173837", 1, 9, False, 0, 0.36)
        line(468, 97, 568, 97, "234541", 1.25, 0.73)
        script("最忆是杭州", 319, 221, 101, 1, "102e30", False, 2)
        seal(874, 178, 0.97, 1, "乐天")


def make(tall):
    # Draw the full water surface before taking the intended view of each composition.
    scale = f.S
    try:
        f.S = 1.6 if tall else 1.2
        data = f.frame(card, tall)
    finally:
        f.S = scale
    h, w = data.shape[:2]
    optics.tone(f.ptr(data), w, h, 154, f.fl(0.38), f.fl(1))
    width = 1080 if tall else 1440
    left = (w - width) // 2
    im = f.sk.Image.fromarray(
        data[:, left : left + width].copy(),
        colorType=f.sk.ColorType.kRGBA_8888_ColorType,
    )
    ratio = "3x4" if tall else "4x3"
    dest = OUT / f"hangzhou-channels-{ratio}.jpg"
    im.save(str(dest), f.sk.EncodedImageFormat.kJPEG, 95)
    print(dest, f"{im.width()} × {im.height()}")


if __name__ == "__main__":
    make(tall=True)
    make(tall=False)
