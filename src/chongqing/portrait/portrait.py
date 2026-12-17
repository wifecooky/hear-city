"""Render the eleven portrait shots with the original 48 fps clock."""

import time
import sys
import subprocess as sp
import skia as sk
import numpy as np
import ink
import scenery as sc
from render import surface
from locations import BUILD, FONTS, PROJECT
from story import load
from media import FF
from day9 import day

DEST = BUILD / "portrait"
_, ROWS = load(PROJECT)


def setup(w):
    global pixels, surf, large, extra
    h = w * 16 // 9
    extra, large = surface(w, 2 * h, w / 900, FONTS)
    pixels, surf = surface(w, h, w / 900, FONTS)
    sc.screen = pixels


def expose(t):
    ink.C.clear(sk.ColorMAGENTA)
    with ink.move():
        if t < 23.18:
            day(t)
        elif t < 36.5:
            from supper import supper

            supper(t)
        else:
            from river9 import travel

            travel(t, extra, large)


def frame(n):
    t = n / 48
    if 42.11 < t < 44.68:
        # Sample moving glass, balconies and handrails through a half-frame shutter.
        span = 0.5 * sc.E(42.11, 42.45, t) * (1 - sc.E(44.04, 44.68, t))
        total = np.zeros(pixels.shape, dtype=np.uint16)
        for f in (-0.375, -0.125, 0.125, 0.375):
            expose((n + span * f) / 48)
            ink.C.flush()
            total += pixels
        pixels[:] = (total + 2) >> 2
    else:
        expose(t)
    sc.finish(n)
    return pixels


def proof(name, times, w=216, cols=5):
    setup(w)
    h = w * 16 // 9
    sheet = np.zeros((h * ((len(times) + cols - 1) // cols), w * cols, 4), np.uint8)
    for j, t in enumerate(times):
        i, k = divmod(j, cols)
        sheet[i * h : i * h + h, k * w : k * w + w] = frame(round(t * 48))
    sk.Image.fromarray(sheet, colorType=sk.ColorType.kRGBA_8888_ColorType).save(
        str(DEST / name), sk.EncodedImageFormat.kJPEG, 94
    )


def render(j):
    w = 1080
    setup(w)
    lo, hi = ROWS[j]["first"], ROWS[j]["end"]
    dest = DEST / f"reel{j:02}.mp4"
    tmp = dest.with_suffix(".part.mp4")
    cmd = [
        *FF,
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        "1080x1920",
        "-r",
        "48",
        "-i",
        "-",
        "-an",
        "-vf",
        "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-color_primaries",
        "bt709",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-preset",
        "fast",
        "-crf",
        "17",
        "-g",
        "96",
        "-maxrate",
        "23M",
        "-bufsize",
        "46M",
        "-video_track_timescale",
        "12288",
        tmp,
    ]
    start = time.monotonic()
    with sp.Popen(cmd, stdin=sp.PIPE) as p:
        for n in range(lo, hi):
            p.stdin.write(frame(n).data)
    if p.returncode:
        raise RuntimeError("render failed")
    tmp.replace(dest)
    print(j, hi - lo, round(time.monotonic() - start, 2), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "proof":
        proof(sys.argv[2], list(map(float, sys.argv[3:])))
    else:
        render(int(sys.argv[1]))
