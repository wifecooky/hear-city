from build import names, T, pads, bounds
import film as f
import subprocess as sp
import os
import skia as sk
import numpy as np
import sys
import time
import ast
from film import move, dot, poly, oval, rect, line, vert, rad, smooth, paint, fl, ptr
from pathlib import Path

font_dir = Path(__file__).resolve().parents[1] / "assets" / "fonts"
serif = font_dir / "NotoSerifSC-Medium.otf"
didot = Path("/System/Library/Fonts/Supplemental/Didot.ttc")
FONT = {
    i: sk.Typeface.MakeFromFile(str(path))
    for i, path in {
        0: font_dir / "MaShanZheng-Regular.ttf",
        1: serif,
        3: didot if didot.is_file() else serif,
    }.items()
}
if not all(FONT.values()):
    raise RuntimeError("Could not load title fonts. Check assets/fonts.")


@f.lru_cache(80)
def font(i, sz):
    ft = sk.Font(FONT[i], sz)
    ft.setSubpixel(True)
    ft.setEdging(sk.Font.Edging.kAntiAlias)
    ft.setHinting(sk.FontHinting.kNone)
    return ft


def label(s, x, y, i, sz, c, op=1, track=0, center=False, shadow=0, stroke=0):
    if op < 0.002:
        return
    ft = font(i, sz)
    w = sum(ft.measureText(a) for a in s) + (len(s) - 1) * track
    if center:
        x -= w / 2
    for char in s:
        if shadow:
            f.C.drawString(char, x, y + 2.45, ft, paint("001021", 0.78 * shadow * op, 1.45, 2.9))
        if stroke:
            f.C.drawString(char, x, y, ft, paint(c, op, stroke))
        f.C.drawString(char, x, y, ft, paint(c, op))
        x += ft.measureText(char) + track


def seal(x, y, z, a, txt="杭州"):
    with move(x, y, z, z, -3.6):
        rect(-18, -32, 36, 65, "c13621", a, 4)
        poly([(-15, -28), (-14, 29), (14, 28), (14, -28), (-15, -28)], "ffeab6", a * 0.86, 1.26)
        for k, ch in enumerate(txt):
            label(ch, 0, -3 + 26 * k, 0, 25, "fff0c1", a, 0, True)


def fade(t, a, b, r=0.42):
    return smooth((t - a) / r) * smooth((b - t) / r)


places = [
    (3.02, 7.47, "西湖", "WEST LAKE"),
    (8.25, 11.68, "曲院风荷", "LOTUS IN THE BREEZE"),
    (12.27, 16.94, "龙井村", "LONGJING VILLAGE"),
    (17.65, 20.94, "西湖龙井", "LONGJING TEA"),
    (21.7, 26.35, "拱宸桥", "GONGCHEN BRIDGE"),
    (26.95, 30.4, "钱塘江", "QIANTANG RIVER"),
    (30.98, 35.58, "钱江新城", "QIANJIANG NEW CITY"),
    (36.26, 39.12, "三潭印月", "THREE POOLS MIRRORING THE MOON"),
]


def typ(t):
    if t < 2.6:
        a = fade(t, 0.04, 2.51, 0.39)
        with move(1152, 365 + (1 - a) * 18):
            label("一滴水，能有多响？", 0, 0, 1, 46, "133d3b", a, 4.5, True)
            line(-71, 52, -24, 52, "123831", 1.2, 0.68 * a)
            line(24, 52, 71, 52, "123831", 1.2, 0.68 * a)
            oval(0, 54, 13, 4, "205148", a, 1.3)
            dot(0, 46, 3.2, "143934", a)
    for q, (start, end, cn, en) in enumerate(places):
        if not start < t < end:
            continue
        a = fade(t, start, end, 0.43)
        with move(88 - 12 * (1 - a), 799):
            with move(0, 0, 1, 0.58):
                rect(
                    -160,
                    -450,
                    724,
                    740,
                    rad(42, 33, 418, ("00152a", 0.73), ("002133", 0.38), ("002433", 0)),
                    0.95 * a,
                )
            seal(12, -20, 0.86, a)
            label(cn, 50, 0, 1, 49, "fff8de", a, 5, False, 0.9)
            label(
                en, 1, 34, 3, 16 if q != 7 else 14, "ffe7a9", a, 2.55 if q != 7 else 1.64, False, 1, 0.44
            )
    if t > 37.82:
        with move(570, 253, 1, 1, -3):
            for i, ch in enumerate("听见杭州"):
                a = smooth((t - 37.89 - i * 0.189) / 0.58)
                x = [-316, -160, -8, 155][i]
                y = [-8, 12, -3, -5][i]
                label(ch, x, y + 19 * (1 - a), 0, [171, 161, 182, 183][i], "fff1cd", a, 0, False, 0.38)
            a = smooth((t - 38.95) / 0.55)
            seal(357, -46, 1.09, a, "江南")
            label("HANGZHOU", 0, 58, 3, 24, "ffdd8a", a, 10, True, 0.96, 0.37)
            line(-196, 50, -139, 50, "ffe3a9", 1.22, 0.91 * a)
            line(139, 50, 196, 50, "ffe3a9", 1.22, 0.91 * a)
            a = smooth((t - 39.55) / 0.82)
            label("来西湖，听月亮落水的声音", 8, 117 + (1 - a) * 9, 1, 31, "fff7de", a, 4.4, True, 0.96)


@f.lru_cache(1)
def narration_cues():
    """Title drawing is shared with the silent opening of the Qiandao film."""
    return ast.literal_eval(Path("cues.txt").read_text(encoding="utf-8"))


def captions(t):
    for start, end, s in narration_cues():
        if start < t < end:
            a = fade(t, start, end, 0.134)
            rect(0, 697, 1600, 210, vert(697, 912, ("031525", 0), ("031525", 0.16), ("001021", 0.54)), a)
            label(s, 801.5, 840, 1, 34, "061425", a * 0.95, 1.65, True, 0.83, 2.9)
            label(s, 800, 838.5, 1, 34, "fffced", a, 1.65, True, 0.83, 0.43)


def overlay(frame, n, sub=False):
    s = sk.Surface(frame)
    f.C = s.getCanvas()
    f.C.scale(1.2, 1.2)
    if sub:
        captions(n / 24)
    else:
        typ(n / 24)
        if n >= 1042:
            rect(0, 0, 1600, 900, "020e1a", smooth((n - 1042) / 13))
    f.C.flush()


def decode(i):
    s, e = bounds(i)
    p = sp.Popen(
        [
            "ffmpeg",
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "error",
            "-threads",
            "3",
            "-i",
            names[i] + ".mkv",
            "-pix_fmt",
            "rgba",
            "-threads",
            "2",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=sp.PIPE,
    )
    for n in range(s, e):
        a = np.empty((1080, 1920, 4), dtype=np.uint8)
        if p.stdout.readinto(a) != a.nbytes:
            raise IOError((n, i))
        yield n, a
    if p.stdout.read(1) or p.wait() != 0:
        raise RuntimeError(i)


def stream():
    left = {}
    for i in range(9):
        for n, a in decode(i):
            if n in left:
                k = (n - (T[i] - pads[i]) + 0.5) / (2 * pads[i])
                b = left.pop(n)
                f.fx.join(ptr(b), ptr(a), 1920, 1080, fl(k), [0, 1, 0, 3, 0, 2, 0, 4, 0][i])
                a = b
            if n >= T[i + 1] - pads[i + 1]:
                left[n] = a
            else:
                yield n, a


def encode(arg):
    filename = ["听见杭州-一滴水版-精修", "听见杭州-单人旁白版-精修"][arg]
    sound = ["film_audio", "voice_audio"][arg] + ".wav"
    params = (
        "ffmpeg -y -nostdin -hide_banner -loglevel error -f rawvideo -pix_fmt rgba -s 1920x1080 -r 24 -i - -i".split()
        + [sound]
    )
    params += (
        "-map 0:v:0 -map 1:a:0 -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p -color_trc bt709 -color_primaries bt709 -colorspace bt709 -threads 5 -c:v libx264 -crf 17.5 -preset fast -maxrate 22M -bufsize 38M -profile:v high -level 4.1 -g 48 -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart -metadata".split()
        + [
            "title=" + filename,
            "-metadata",
            "comment=听见杭州 | 原创青绿动画短片",
            "-metadata:s:a:0",
            "language=" + ["zxx", "zho"][arg],
            filename + ".mp4",
        ]
    )
    return sp.Popen(params, stdin=sp.PIPE), filename + ".mp4"


def finish():
    a1, b1 = encode(0)
    a2, b2 = encode(1)
    t = time.monotonic()
    for idx, (j, a) in enumerate(stream()):
        assert idx == j
        f.fx.printgrain(ptr(a), 1920, 1080, j)
        overlay(a, j)
        a1.stdin.write(a.data)
        overlay(a, j, True)
        a2.stdin.write(a.data)
        if j % 60 == 0:
            print("frame", j, round(time.monotonic() - t, 1), flush=True)
    assert idx == 1055
    a1.stdin.close()
    a2.stdin.close()
    if (a1.wait(), a2.wait()) != (0, 0):
        raise RuntimeError("Failed to encode the final films")
    os.replace(b1, "../outputs/" + b1)
    os.replace(b2, "../outputs/" + b2)
    print("done", round(time.monotonic() - t, 2))


if __name__ == "__main__" and len(sys.argv) == 1:
    finish()
