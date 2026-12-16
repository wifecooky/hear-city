"""Render individual 48 fps scenes on the final timeline, or just their stills."""

import argparse
import subprocess as sp
from functools import lru_cache
from importlib import import_module
from time import monotonic

import film as f
from film import fl, ptr, smooth

from .edit import BASE, BOUNDS, CUTS, KEYS, LENGTH, OUT, RATE, SHOTS
from .look import optics


@lru_cache(None)
def artist(i):
    s = SHOTS[i]
    return getattr(import_module("." + s.block, __package__), s.name)


def frame(n, i):
    t = n / RATE

    def draw(j):
        return f.frame(artist(j), t - CUTS[j])

    s = SHOTS[i]
    if s.mode == -1:
        a = draw(i - 1 if t < s.cut else i)
    elif t < s.cut + s.overlap and i > 0:
        a, b = draw(i - 1), draw(i)
        phase = (t - s.cut + s.overlap + 0.5 / RATE) / (s.overlap * 2)
        f.fx.join(ptr(a), ptr(b), a.shape[1], a.shape[0], fl(phase), s.mode)
    else:
        a = draw(i)
    fade = smooth((LENGTH - t - 1 / RATE) / 0.86)
    optics.tone(ptr(a), a.shape[1], a.shape[0], n, fl(0.24), fl(fade))
    return a


def print_frame(t, tag):
    n = round(t * RATE)
    i = max(i for i, b in enumerate(BOUNDS[:-1]) if n >= b)
    f.jpeg(frame(n, i), str(BASE / "check" / f"{tag}.jpg"))


def shot(i):
    s = SHOTS[i]
    dest = BASE / "clips" / (s.name + ".mp4")
    tmp = dest.with_suffix(".part.mp4")
    args = (
        "ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -r 48 -i - -an "
        "-vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p "
        "-color_trc bt709 -color_primaries bt709 -colorspace bt709 "
        "-threads 3 -c:v libx264 -crf 15.8 -preset fast -maxrate 32M -bufsize 54M "
        "-profile:v high -level 4.2 -g 96 -video_track_timescale 24000"
    ).split()
    a, b = BOUNDS[i : i + 2]
    start = monotonic()
    try:
        with sp.Popen([*args, tmp], stdin=sp.PIPE) as p:
            for n in range(a, b):
                p.stdin.write(frame(n, i).data)
        assert p.returncode == 0
        tmp.replace(dest)
    finally:
        tmp.unlink(missing_ok=True)
    print(s.name, b - a, "frames", round(monotonic() - start, 1), "s", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("shots", nargs="*")
    p.add_argument("--at", type=float, nargs="+")
    p.add_argument("--scale", type=float, default=1.2)
    p.add_argument("--movie", action="store_true")
    a = p.parse_args()
    f.S = 1.2 if a.movie else a.scale
    for folder in [BASE / "clips", BASE / "check", OUT]:
        folder.mkdir(exist_ok=True, parents=True)
    if a.at:
        for t in a.at:
            print_frame(t, f"{t:06.2f}")
    else:
        for key in a.shots or KEYS:
            i = KEYS.index(key)
            if a.movie:
                shot(i)
            else:
                print_frame(SHOTS[i].key, key)
