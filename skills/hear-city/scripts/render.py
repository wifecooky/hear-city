"""Render the project's timed workprint, silent master or independent covers."""

import argparse
from pathlib import Path
import runpy
import subprocess as sp

import numpy as np
import skia as sk

import ink
from framing import PORTRAIT, add_aspect, layout, size
from ink import rect, text, line, oval, move
from story import load


def surface(w, h, scale, fonts):
    buf = np.zeros((h, w, 4), np.uint8)
    surf = sk.Surface(buf)
    ink.prepare(surf.getCanvas(), fonts)
    ink.C.scale(scale, scale)
    return buf, surf


def slate(plan, row, pos, total, index, count):
    blue = "183c51"
    if plan["aspect"] == PORTRAIT:
        rect(0, 0, 900, 110, "f8f6f0")
        rect(0, 1280, 900, 320, "f8f6f0")
        text(f"{plan['title']}  /  分镜", 40, 70, 38, blue, limit=480)
        text(f"{index + 1:02d} / {count:02d}", 550, 69, 30, blue, limit=140)
        text(f"{pos:05.2f} s", 713, 69, 30, "a04127", limit=155)
        view = row["view"].strip()
        split = len(view)
        if split > 21:
            mid = (len(view) + 1) // 2
            breaks = [
                i + 1
                for i, c in enumerate(view)
                if c in "，。！？、" and abs(i + 1 - mid) <= 5
            ]
            split = min(breaks, key=lambda i: abs(i - mid), default=mid)
        text(view[:split], 40, 1351, 38, blue, limit=820)
        text(view[split:], 40, 1404, 38, blue, limit=820)
        line(40, 1441, 860, 1441, blue, 1, 0.3)
        text("听  ·  " + row["sound"], 40, 1497, 32, "9a422c", limit=820)
        text("接  ·  " + row["cut"], 40, 1551, 32, blue, limit=820)
        rect(0, 1589, 900, 11, "dfddd6")
        rect(0, 1589, 900 * pos / total, 11, "a04127")
        return
    rect(0, 0, 1600, 87, "f8f6f0")
    rect(0, 732, 1600, 168, "f8f6f0")
    text(f"{plan['title']}     /     分镜预演", 56, 58, 33, blue, limit=995)
    text(f"{index + 1:02d}  /  {count:02d}", 1140, 57, 28, blue)
    text(f"{pos:05.2f} s", 1400, 57, 27, "a04127")
    line(0, 87, 1600, 87, blue, 1, 0.3)
    line(0, 732, 1600, 732, blue, 1, 0.3)
    text(row["view"], 54, 794, 37, blue, limit=1485)
    text("听  ·  " + row["sound"], 56, 852, 28, "9a422c", limit=715)
    text("接  ·  " + row["cut"], 818, 852, 28, blue, limit=719)
    rect(0, 890, 1600, 10, "dfddd6")
    rect(0, 890, 1600 * pos / total, 10, "a04127")


def covers(folder, plan, art, fonts):
    if "cover" not in art:
        raise ValueError("请给 --art 提供独立的 cover(plan, w, h) 构图函数")
    layouts = [(1080, 1440, "profile"), (1440, 1080, "share")]
    if plan["aspect"] == PORTRAIT:
        layouts.append((*size(PORTRAIT, 1080), "portrait"))
    for w, h, name in layouts:
        buf, surf = surface(w, h, 1, fonts)
        rect(0, 0, w, h, "f8f5ed")
        art["cover"](plan, w, h)
        surf.getCanvas().flush()
        file = folder / f"{name}.jpg"
        image = sk.Image.fromarray(buf, colorType=sk.ColorType.kRGBA_8888_ColorType)
        image.save(str(file), sk.EncodedImageFormat.kJPEG, 95)
        print(file)


def render(args):
    plan, rows = load(args.folder)
    plan, out = layout(args.folder, plan, args.aspect)
    aspect = plan["aspect"]
    cw, ch = plan["canvas"]
    art = runpy.run_path(str(args.art)) if args.art else {}
    if args.mode == "covers":
        return covers(out, plan, art, args.fonts)
    board = args.mode == "board"
    draw = art.get("draw_portrait") if aspect == PORTRAIT else None
    draw = draw or art.get("draw")
    if not board and draw is None:
        raise ValueError("母片需要 --art 自绘场景。没有绘图代码时只做 board。")
    fps = plan["fps"]
    stride = (
        next(i for i in range(max(1, fps // 12), 0, -1) if fps % i == 0) if board else 1
    )
    w, h = size(aspect, 540 if board else 1080)
    indices = [
        i for i, r in enumerate(rows) if args.shot is None or r["id"] == args.shot
    ]
    if not indices:
        raise ValueError("未找到指定的镜头 id")
    dst = out / (args.mode + ("-" + args.shot if args.shot else "") + ".mp4")
    tmp = dst.with_suffix(".part.mp4")
    cmd = [
        "ffmpeg",
        "-nostdin",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        f"{w}x{h}",
        "-r",
        str(fps // stride),
        "-i",
        "-",
        "-an",
        "-vf",
        "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_primaries",
        "bt709",
        "-c:v",
        "libx264",
        "-threads",
        "4",
        "-preset",
        "veryfast" if board else "fast",
        "-crf",
        "18" if board else "16",
        "-movflags",
        "+faststart",
        tmp,
    ]
    buf, surf = surface(w, h, w / cw, args.fonts)
    try:
        with sp.Popen(cmd, stdin=sp.PIPE) as enc:
            for i in indices:
                row = rows[i]
                first = row["first"]
                n0 = first if args.shot else first + (-first) % stride
                for n in range(n0, row["end"], stride):
                    u = (n - first) / max(1, row["end"] - first - 1)
                    t = n / fps
                    rect(0, 0, cw, ch, "e9e8df")
                    with move():
                        if draw:
                            draw(plan, row, u, t)
                        else:
                            center = ch / 2 - (100 if aspect == PORTRAIT else 0)
                            text(
                                row.get("beat") or row["id"],
                                cw / 2,
                                center - 100,
                                105,
                                "213f50",
                                True,
                                limit=cw * 0.81,
                            )
                            text(
                                plan["motif"],
                                cw / 2,
                                center + 30,
                                46,
                                "9b4734",
                                True,
                                limit=cw * 0.82,
                            )
                            x = cw / 2 - 340
                            line(x, center + 128, x + 680, center + 128, "224859", 3)
                            oval(x + 680 * u, center + 128, 13, 13, "a3402d")
                    if board:
                        slate(plan, row, t, rows[-1]["end"] / fps, i, len(rows))
                    surf.getCanvas().flush()
                    enc.stdin.write(buf.data)
        if enc.returncode:
            raise ValueError(f"FFmpeg 编码失败 {enc.returncode}")
        tmp.replace(dst)
    finally:
        tmp.unlink(missing_ok=True)
    print(dst)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["board", "master", "covers"])
    parser.add_argument("folder", type=Path)
    parser.add_argument(
        "--art", type=Path, help="明确指定、已审阅的本地 Python 绘图源码"
    )
    parser.add_argument("--fonts", type=Path)
    parser.add_argument("--shot")
    add_aspect(parser)
    try:
        render(parser.parse_args())
    except (ValueError, OSError) as e:
        raise SystemExit(str(e)) from None
