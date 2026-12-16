"""A continuous 48 fps edit. The performers on both sides of a cut keep moving."""

import argparse
import ctypes as ct
import subprocess as sp
from time import monotonic
from pathlib import Path

import film as f
from film import fl, ptr, smooth
from afterrain import canal, garden, lake, river
from afterrain.look import optics
from afterrain.edit import RATE, LENGTH
from .harvest import picker
from . import parasol

BASE = Path("silkcut")
lib = ct.CDLL(str(BASE / "flow.so"))


def longjing(t):
    garden.ridge(t, picker)


def riverbank(t):
    river.tide(t, False, True)


def stadium(t):
    river.tide(t + 3.75, True, True)


def evening(t):
    river.skyline(t)
    if t < 1.12:
        river.flight(t + 6.0)
    # Snow takes up the trajectory of the descending embers before the cut.
    if t > 4.01:
        f.C.saveLayer(None, f.sk.Paint(Alphaf=0.83 * smooth((t - 4.01) / 1.05)))
        lake.flakes(t - 5)
        f.C.restore()


def pools(t):
    lake.pools(t, True)


# Time, pre-roll, post-roll, maximum defocus in 1600x900 units.
PLAN = [
    (lake.dawn, 0, 0, 0, 0),
    (parasol.paving, 5.5, 0.46, 0.21, 4),
    (parasol.street, 7.75, 1.14, 0.39, 4),
    (canal.bridge, 12, 0.49, 0.48, 5),
    (longjing, 16.5, 0.23, 0.25, 6),
    (garden.tea, 21.5, 0.41, 0.27, 12),
    (garden.carp, 24.75, 0.48, 0.46, 4),
    (garden.lotus, 28.5, 0.31, 0.34, 7),
    (garden.reed, 33, 0.45, 0.45, 4),
    (canal.belfry, 38, 0.55, 0.48, 5),
    (riverbank, 44, 0.32, 0.29, 0),
    (stadium, 47.75, 0.38, 0.4, 0),
    (evening, 50, 0.48, 0.58, 3),
    (lake.snow, 55, 0.57, 0.69, 6),
    (pools, 60.5, 0.59, 0.64, 2),
    (lake.returning, 65, 0.48, 0.57, 0),
]
starts = [round((x - pre) * RATE) for _, x, pre, _, _ in PLAN] + [RATE * LENGTH]


def blur(img, r):
    if r * f.S > 1.4:
        optics.blur(ptr(img), img.shape[1], img.shape[0], fl(r * f.S))


def overlay(img, t, alpha, draw):
    f.A = img
    surface = f.sk.Surface(img)
    f.C = surface.getCanvas()
    f.C.scale(f.S, f.S)
    f.C.saveLayer(None, f.sk.Paint(Alphaf=alpha))
    draw(t)
    f.C.restore()
    f.C.flush()


def frame(n, i):
    t = n / RATE
    artist, cut, before, after, radius = PLAN[i]
    if i and t < cut + after:
        jartist, jstart, *_ = PLAN[i - 1]
        k = max(0, min(1, (t - cut + before + 0.5 / RATE) / (before + after)))
        old = f.frame(jartist, t - jstart)
        if i == 3:
            parasol.render(old, t - PLAN[1][1], lib)
        new = f.frame(artist, t - cut)
        if radius:
            blur(old, radius * smooth((k - 0.10) / 0.61))
            blur(new, radius * smooth((0.90 - k) / 0.56))
        phase = smooth((k - 0.07) / 0.64) if i == 2 else k
        lib.match(ptr(old), ptr(new), old.shape[1], old.shape[0], fl(phase), i)
        if i == 3:
            # Nearest fronds travel fastest as the view opens over the canal.
            def fronds(phase):
                f.willow(1746 - 2560 * phase, -179, 2.40, phase + 0.16, 134, 13)

            overlay(old, k, 0.74 * smooth(k / 0.2) * smooth((1 - k) / 0.23), fronds)
        a = old
    else:
        a = f.frame(artist, t - cut)
    if i in (1, 2):
        parasol.render(a, t - PLAN[1][1], lib)
    fade = smooth((LENGTH - t - 1 / RATE) / 0.86)
    optics.tone(ptr(a), a.shape[1], a.shape[0], n, fl(0.24), fl(fade))
    return a


def clip(i, proof):
    a, b = starts[i : i + 2]
    if proof:
        b = min(b, a + round(RATE * (PLAN[i][2] + PLAN[i][3] + 0.06)))
        for j in range(5):
            n = a + round((b - a - 1) * (0.15 + j * 0.175))
            f.jpeg(frame(n, i), str(BASE / "review" / f"arc-{i:02}-{j}.jpg"))
        return
    tmp = BASE / "clips" / f"{i:02}.part.mp4"
    cmd = (
        "ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -r 48 -i - -an "
        "-vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p "
        "-color_trc bt709 -color_primaries bt709 -colorspace bt709 -threads 3 -c:v libx264 "
        "-crf 15.8 -preset fast -maxrate 32M -bufsize 54M -profile:v high -level 4.2 "
        "-g 96 -video_track_timescale 24000"
    ).split()
    start = monotonic()
    with sp.Popen([*cmd, tmp], stdin=sp.PIPE) as proc:
        for n in range(a, b):
            proc.stdin.write(frame(n, i).data)
    assert proc.returncode == 0
    tmp.replace(BASE / "clips" / f"{i:02}.mp4")
    print(i, b - a, "frames", round(monotonic() - start, 1), "s", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("scenes", nargs="*", type=int)
    p.add_argument("--proof", action="store_true")
    args = p.parse_args()
    f.S = 0.3 if args.proof else 1.2
    (BASE / "clips").mkdir(exist_ok=True, parents=True)
    (BASE / "review").mkdir(exist_ok=True, parents=True)
    for i in args.scenes or range(1 if args.proof else 0, len(PLAN)):
        clip(i, args.proof)
