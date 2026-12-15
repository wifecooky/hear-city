import film as f
import sys
import os
import subprocess as sp
import time

names = "opener lake lilies tea teacup canal tide city night".split()
T = [0, 64, 192, 288, 416, 512, 640, 736, 864, 1056]
pads = [0, 10, 6, 7, 8, 10, 6, 9, 10, 0]


def bounds(i):
    return T[i] - pads[i], T[i + 1] + pads[i + 1]


def make(i):
    name = names[i]
    start, end = bounds(i)
    draw = getattr(f, name)
    beg = time.monotonic()
    out = sp.Popen(
        "ffmpeg -nostdin -hide_banner -loglevel error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -r 24 -i - -an -c:v libx264rgb -crf 0 -preset ultrafast -threads 3 -pix_fmt rgb24".split()
        + [name + "_tmp.mkv"],
        stdin=sp.PIPE,
    )
    for n in range(start, end):
        a = f.frame(draw, n / 24)
        out.stdin.write(a.data)
        if (n - start) % 40 == 0:
            print(name, n, end, round(time.monotonic() - beg, 2), flush=True)
    out.stdin.close()
    if out.wait():
        raise RuntimeError("encode failed")
    os.replace(name + "_tmp.mkv", name + ".mkv")
    print("done", name, round(time.monotonic() - beg, 2), flush=True)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        make(names.index(n))
