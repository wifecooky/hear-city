"""A continuous journey from morning mist to the lights on the shore."""

from pathlib import Path
from math import sin, pi
import sys
import subprocess as sp
from time import monotonic
import film as f
from film import fl, ptr, smooth
from afterrain.look import optics
from silkcut.picture import lib, blur
import scenes as q

FPS = 48
BASE = Path("lake48")
CUTS = [0, 5, 10, 14, 18.5, 24.5, 29.5, 33.5, 38.5, 44, 48.5, 55.25, 65]
WIDTH = [0, 0.78, 0.59, 0.89, 0.78, 0.86, 0.69, 0.74, 0.61, 0.76, 0.82, 0, 0]
LENGTH = CUTS[-1]
FIRST = [round((a - b) * FPS) for a, b in zip(CUTS, WIDTH)]
# Each shot runs its own physical clock on the revised timeline.
SHOTS = [
    ("sunrise", 0, 5),
    ("panorama", 80 / 24, 6),
    ("cruising", 224 / 24, 128 / 24),
    ("shoal", 352 / 24, 128 / 24),
    ("city", 20, 160 / 24),
    ("station", 640 / 24, 6),
    ("islands", 784 / 24, 80 / 24),
    ("cycling", 20, 128 / 24),
    ("sailing", 608 / 24, 6),
    ("sunset", 0, 4.5),
    ("twilight", 0, 6.75),
    ("moonlight", 6.75, 9.75),
]


def backing(t):
    q.sailing(t, hero=False)


def shot(i, t):
    name, start, d = SHOTS[i]
    if i >= 10:
        from . import evening

        return evening.frame(t)
    if i == 8 and t >= 41.05:
        painter = backing
    elif i in (0, 9):
        from . import crossing

        painter = getattr(crossing, name)
    else:
        painter = getattr(q, name)
    return f.frame(painter, start + d * (t - CUTS[i]) / (CUTS[i + 1] - CUTS[i]))


def foreground(img, t):
    surf = f.sk.Surface(img)
    f.A = img
    f.C = surf.getCanvas()
    f.C.scale(f.S, f.S)
    if 13.8 < t < 24.8:
        q.guide(352 / 24 + (t - 14) * 12 / 10.5)
    if 18.1 < t < 23.86:
        # The wake rises above the gate. The fish swims through the two focal planes.
        a = smooth((t - 18.1) / 0.79) * smooth((23.86 - t) / 0.92)
        for i in range(18):
            p = ((t - 18.1) * 0.32 + i * 0.137) % 1
            x = 1268 + 47 * sin(13 * i) + 104 * p + 9 * sin(9 * p + i)
            y = 1004 - p * 1136 + 46 * sin(5 * i)
            r = (2.4 + 4.5 * (i % 4)) * (0.42 + p * 0.61)
            alpha = a * sin(p * pi) * 0.49
            f.oval(x, y, r, r * 0.91, "dffced", alpha, 1.22)
            f.dot(x - r * 0.41, y - r * 0.49, r * 0.21, "eaffd8", alpha)
    if t < 6.1 or 41.05 <= t < 49.6:
        from .crossing import birds

        if t < 6.1 or t > 43.4:
            birds(t)
        if 41.05 <= t < 45.21:
            from .crossing import pass_boat

            pass_boat(t)
    f.C.flush()


def frame(n, i):
    t = n / FPS
    if i and WIDTH[i] and t < CUTS[i] + WIDTH[i]:
        u = f.clamp(0.5 + (t - CUTS[i]) / (2 * WIDTH[i]))
        a, b = shot(i - 1, t), shot(i, t)
        if i in (3, 5):
            q.fx.change(ptr(a), ptr(b), 1920, 1080, fl(u), i)
        else:
            # Lose sharpness before crossing through fog, then refocus on the far shore.
            r = [0, 8, 8, 0, 4, 0, 6, 6, 4, 7, 5, 4][i]
            blur(a, r * smooth((u - 0.16) / 0.55))
            blur(b, r * smooth((0.84 - u) / 0.55))
            lib.match(
                ptr(a),
                ptr(b),
                1920,
                1080,
                fl(u),
                [0, 2, 5, 0, 1, 0, 6, 7, 9, 11, 10, 14][i],
            )
    else:
        a = shot(i, t)
    if t < 6.1 or 13.8 < t < 24.8 or 41.05 <= t < 49.6:
        foreground(a, t)
    optics.tone(
        ptr(a), 1920, 1080, n, fl(0.29), fl(smooth((CUTS[-1] - t - 1 / FPS) / 2.0))
    )
    return a


def clip(i):
    path = BASE / "clips" / f"{i:02}.mp4"
    tmp = path.with_suffix(".part.mp4")
    path.parent.mkdir(exist_ok=True, parents=True)
    cmd = (
        "ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -r 48 -i - -an "
        "-vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p "
        "-color_trc bt709 -color_primaries bt709 -colorspace bt709 -threads 3 -c:v libx264 "
        "-crf 16.5 -preset fast -maxrate 29M -bufsize 52M -profile:v high -level 4.2 "
        "-g 96 -video_track_timescale 24000"
    ).split()
    st = monotonic()
    with sp.Popen([*cmd, tmp], stdin=sp.PIPE) as proc:
        for n in range(FIRST[i], FIRST[i + 1]):
            proc.stdin.write(frame(n, i).data)
    assert proc.returncode == 0
    tmp.replace(path)
    print(
        i, SHOTS[i][0], FIRST[i + 1] - FIRST[i], round(monotonic() - st, 1), flush=True
    )


if __name__ == "__main__":
    f.S = 1.2
    for i in [int(x) for x in sys.argv[1:]] or range(len(SHOTS)):
        clip(i)
