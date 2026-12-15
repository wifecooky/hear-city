"""Batch rendering and preview for the Qiandao master."""

import os
import subprocess as sp
import sys
import time

import scenes as q
from timeline import BUILD, OUTPUT, STARTS
from timeline import CUTS as T
from timeline import NAMES as names
from timeline import PADS as pads


def frame(n, i):
    # Four later scenes use the original time base, before the 16-second history sequence.
    def get(j):
        return q.f.frame(getattr(q, names[j]), n / 24 - (16 if j >= 7 else 0))

    if n < T[i] + pads[i]:
        a = get(i - 1)
        b = get(i)
        k = (n + 0.5 - T[i] + pads[i]) / (2 * pads[i])
        q.fx.change(q.ptr(a), q.ptr(b), 1920, 1080, q.fl(k), i)
        if i == 8:
            q.foreground(a, k)
    else:
        a = get(i)
    if 343 <= n < 642:
        surf = q.sk.Surface(a)
        q.f.C = surf.getCanvas()
        q.f.C.scale(1.2, 1.2)
        q.guide(n / 24)
        q.f.C.flush()
    q.f.fx.printgrain(q.ptr(a), 1920, 1080, n)
    if n >= 1421:
        a[:, :, :3] = (a[:, :, :3] * (1 - q.smooth((n - 1421) / 18))).astype("uint8")
    return a


def render(i):
    name = names[i]
    start, end = STARTS[i : i + 2]
    params = "ffmpeg -y -nostdin -v error -f rawvideo -pix_fmt rgba -s 1920x1080 -r 24 -i - -an -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p -color_trc bt709 -color_primaries bt709 -colorspace bt709 -threads 4 -c:v libx264 -crf 16.8 -preset fast -maxrate 24M -bufsize 42M -profile:v high -level 4.1 -g 48 -video_track_timescale 24000".split()
    p = sp.Popen(params + [BUILD / (name + "-part.mp4")], stdin=sp.PIPE)
    a = time.monotonic()
    for n in range(start, end):
        out = frame(n, i)
        p.stdin.write(out.data)
        if (n - start) % 36 == 0:
            print(name, n, end, round(time.monotonic() - a, 2), flush=True)
    p.stdin.close()
    if p.wait():
        raise RuntimeError("Encoding failed")
    os.replace(BUILD / (name + "-part.mp4"), BUILD / (name + ".mp4"))
    print("OK", name, end - start, round(time.monotonic() - a, 2), flush=True)


def preview():
    out = OUTPUT / "qiandao"
    out.mkdir(exist_ok=True)
    for i, n in enumerate((19, 139, 271, 411, 555, 689, 822, 932, 1057, 1198, 1377)):
        q.f.jpeg(frame(n, i), str(out / (names[i] + ".jpg")))


if __name__ == "__main__":
    if sys.argv[1:] == ["--preview"]:
        preview()
    else:
        for s in sys.argv[1:]:
            render(names.index(s))
