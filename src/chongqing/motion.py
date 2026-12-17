"""48 fps final animation. Use the same drawing functions at half resolution for proof strips."""

import subprocess as sp
import sys
import time

import ink
import numpy as np
import skia as sk
from ink import move, rect
from media import FF
from render import surface
from story import load

import art
import scenery
from locations import BUILD, FONTS, PROJECT
from scenery import E

plan, rows = load(PROJECT)


def setup(w):
    global pixels, surf, extra, offscreen
    extra, offscreen = surface(w, w * 9 // 8, w / 1600, FONTS)
    pixels, surf = surface(w, w * 9 // 16, w / 1600, FONTS)
    scenery.screen = pixels


def descend(t):
    # Render a deeper camera frustum while tilting across the water. Shore
    # geometry has moved fully out of the view before the second bank comes in.
    from evening import oldtown
    from passage import river_pan

    mix = E(54.002, 54.53, t)
    sky = ink.C
    ink.C = offscreen.getCanvas()
    scenery.screen = extra
    h, w = pixels.shape[:2]
    for fn, dy, opacity in [
        (river_pan, 778 * E(52.18, 54.2, t), 1 - mix),
        (oldtown, 854 * (1 - E(54.25, 56.47, t)), mix),
    ]:
        if opacity <= 0:
            continue
        with move():
            fn(t)
        ink.C.flush()
        y = dy * w / 1600
        top = int(y)
        sub = y - top
        # A single fractional scanline offset keeps the camera smooth at 48 fps.
        a = sk.Image.fromarray(
            extra[top : top + h], colorType=sk.ColorType.kRGBA_8888_ColorType
        )
        b = sk.Image.fromarray(
            extra[top + 1 : top + h + 1], colorType=sk.ColorType.kRGBA_8888_ColorType
        )
        if fn == oldtown and mix < 1:
            on = mix
        else:
            on = 1.0
        sky.save()
        sky.resetMatrix()
        if on < 1:
            sky.saveLayerAlpha(None, round(on * 255))
        sky.drawImage(a, 0, 0)
        sky.drawImage(b, 0, 0, paint=sk.Paint(Alphaf=sub))
        if on < 1:
            sky.restore()
        sky.restore()
    scenery.screen = pixels
    ink.C = sky


def frame(n):
    t = n / 48
    row = next(k for k in rows if k["first"] <= n < k["end"])
    rect(0, 0, 1600, 900, "fbd49e")
    if 52.18 < t < 56.47:
        descend(t)
    else:
        with move():
            art.draw(plan, row, (n - row["first"]) / (row["end"] - row["first"]), t)
    scenery.finish(n)
    return pixels


def proof(name, times, w=544, cols=2):
    setup(w)
    h = w * 9 // 16
    sheet = np.zeros((h * ((len(times) + cols - 1) // cols), w * cols, 4), np.uint8)
    for j, t in enumerate(times):
        i, k = divmod(j, cols)
        sheet[i * h : i * h + h, k * w : k * w + w] = frame(round(t * 48))
    sk.Image.fromarray(sheet, colorType=sk.ColorType.kRGBA_8888_ColorType).save(
        str(BUILD / name), sk.EncodedImageFormat.kJPEG, 93
    )


def render(j):
    w = 1920
    setup(w)
    lo, hi = rows[j]["first"], rows[j]["end"]
    dest = BUILD / f"reel{j:02}.mp4"
    tmp = dest.with_suffix(".part.mp4")
    cmd = [
        *FF,
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        "1920x1080",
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
