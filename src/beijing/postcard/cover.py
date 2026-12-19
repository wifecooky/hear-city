"""Two WeChat Channels compositions for the 80-second Beijing postcard."""

import sys
from pathlib import Path

from base import arrival, art, eve, f, filmsign, glow, imp, line, move, rect, vert, word


def cover(t, width, tall):
    # Keep the palace axis under the sunlit skyline in both compositions.
    axis = width * (0.46 if tall else 0.49)
    horizon = 572 if tall else 407
    sx, sy = (666, 405) if tall else (955, 234)
    scale = 0.646 if tall else 0.59
    rail = 1050 if tall else 772
    with move(axis - 800, 0):
        art.heaven(t, 3, sx - axis + 800, sy, 91 if tall else 81, horizon + 84)
        art.mountains(t, 3, horizon + 48)
    imp.citadel(x=axis - 1500 * scale, y=horizon, w=3000, h=1004, z=scale, scale=1.27)
    haze = vert(horizon - 84, horizon + 131, ("fed298", 0), ("ffe1a6", 0.54), ("fad096", 0))
    rect(0, horizon - 84, width, 215, haze)
    glow(sx, horizon - 41, 438, "ffcf69", 0.34)
    eve.timber(x=-114, y=rail, w=2457, h=361, z=0.94, scale=1.26)

    # Anchor the feet to the rail and turn the pigeon towards the title.
    pos, size = (609, 0.585) if tall else (862, 0.701)
    with move(pos + 976 * size, rail - 682 * size, -size, size):
        arrival.draw_landing(t - 1.5, fixed_camera=True)

    sky = vert(0, horizon, ("122745", 0.99), ("163957", 0.76), ("1a3952", 0.06), ("b47146", 0))
    rect(0, 0, width, horizon, sky)
    if not tall:
        glow(sx, sy - 36, 268, "ffe8b6", 0.39)
        glow(363, 94, 498, "16273c", 0.59, 0.43)
    art.sparkle(t, 96, 61)
    x, y, zoom = (438, 225, 0.988) if tall else (402, 184, 0.80)
    filmsign(x, y, zoom, 1)
    x -= 18
    y += 90 if tall else 70
    word("等一声鸽哨", x, y, 49 if tall else 42, "ffe6b3", 1, 1, 11, True, 0.96)
    gap = 170 if tall else 151
    for side in (-1, 1):
        line(x + side * gap, y - 16, x + side * (gap + 72), y - 16, "ffe3a3", 2, 0.86)


def render(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for aspect, width, height in (("3x4", 900, 1200), ("4x3", 1200, 900)):
        f.W, f.H, f.S = width, height, 1.2
        pixels = f.frame(lambda t: cover(t, width, height > width), 5.63)
        f.fx.printgrain(f.ptr(pixels), pixels.shape[1], pixels.shape[0], 77)
        path = directory / f"beijing-channels-{aspect}.jpg"
        f.jpeg(pixels, str(path))
        print(path)


if __name__ == "__main__":
    render(Path(sys.argv[1]))
