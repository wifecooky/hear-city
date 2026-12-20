"""Render the project's timed workprint, silent master or independent covers."""

import argparse
from pathlib import Path
import runpy
import sys
import json
from layercache import Layers
import subprocess as sp

import numpy as np
import skia as sk

import ink
import review
import travel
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
        if buf[:, :, 3].min() != 255:
            raise ValueError(f"{name} 封面有透明像素，请补全底色再编码")
        file = folder / f"{name}.jpg"
        image = sk.Image.fromarray(buf, colorType=sk.ColorType.kRGBA_8888_ColorType)
        image.save(str(file), sk.EncodedImageFormat.kJPEG, 95)
        print(file)


def render(args):
    plan, rows = load(args.folder)
    plan, out = layout(args.folder, plan, args.aspect)
    if args.mode in ("style", "master"):
        review.require(plan, out)
    full_preview = args.mode == "animatic" and args.shot is None
    if full_preview:
        travel.audit(plan, rows, out, compat=args.legacy)
    if full_preview and args.audio is None:
        args.audio = next(
            (
                out / name
                for name in ("guide.wav", "effects.wav")
                if (out / name).is_file()
            ),
            None,
        )
        if not args.audio:
            raise ValueError(
                "整片分镜需要声音。请传 --audio，或准备本画幅的 guide.wav / cues.py 生成的 effects.wav。"
            )
        print(f"分镜音轨 {args.audio}")
    aspect = plan["aspect"]
    cw, ch = plan["canvas"]
    art = {}
    if args.art:
        sys.path.insert(0, str(args.art.resolve().parent))
        try:
            art = runpy.run_path(str(args.art))
        finally:
            sys.path.pop(0)
    if args.mode == "covers":
        return covers(out, plan, art, args.fonts)
    board = args.mode == "board"
    white = args.mode == "whitebox"
    keyframes = args.mode == "style"
    animatic = args.mode == "animatic"
    preview = white or board or animatic
    hook = {
        "whitebox": "draw_whitebox",
        "rig": "draw_rig",
        "animatic": "draw_animatic",
    }.get(args.mode, "draw")
    draw = art.get(hook + "_portrait") if aspect == PORTRAIT else None
    draw = draw or art.get(hook)
    if args.cache and "draw_layers" not in art:
        raise ValueError("--cache 需要分层函数 draw_layers")
    if not board and draw is None and not args.cache:
        raise ValueError(f"{args.mode} 需要 --art 中的 {hook} 函数")
    if args.audio and not preview:
        raise ValueError("--audio 用于白模或分镜，正片请用 mix.py")
    fps = plan["fps"]
    stride = (
        next(
            i
            for i in range(max(1, fps // (24 if animatic else 12)), 0, -1)
            if fps % i == 0 and (not full_preview or rows[-1]["end"] % i == 0)
        )
        if preview
        else 1
    )
    w, h = size(
        aspect,
        360
        if white
        else 540
        if board
        else 720
        if animatic or args.mode == "rig"
        else 1080,
    )
    indices = [
        i for i, r in enumerate(rows) if args.shot is None or r["id"] == args.shot
    ]
    if not indices:
        raise ValueError("未找到指定的镜头 id")
    if keyframes:
        for i in indices:
            row = rows[i]
            for u in row.get("style_at", [0.5]):
                if not 0 <= u <= 1:
                    raise ValueError("style_at 取 0 到 1 的镜头内位置")
    dst = out / (args.mode + ("-" + args.shot if args.shot else "") + ".mp4")
    tmp = dst.with_suffix(".part.mp4")
    audio = []
    if args.audio:
        start = rows[indices[0]]["first"] / fps
        length = (rows[indices[-1]]["end"] / fps) - start
        audio = [
            "-ss",
            str(start),
            "-i",
            str(args.audio.resolve(strict=True)),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-af",
            f"apad,atrim=duration={length}",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-b:a",
            "192k",
        ]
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
        *(audio or ["-an"]),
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
        "veryfast" if preview else "fast",
        "-crf",
        "18" if preview else "16",
        "-movflags",
        "+faststart",
        tmp,
    ]
    buf, surf = surface(w, h, w / cw, args.fonts)
    cache = None
    if args.cache:
        fonts = (
            sorted(
                f
                for f in args.fonts.iterdir()
                if f.suffix.lower() in (".otf", ".ttf", ".ttc")
            )
            if args.fonts
            else []
        )
        cache = Layers(
            args.cache,
            w,
            h,
            cw,
            fps,
            args.mode,
            fonts=fonts,
            sources=[args.art, __file__],
        )
    from contextlib import nullcontext

    try:
        with nullcontext(None) if keyframes else sp.Popen(cmd, stdin=sp.PIPE) as enc:
            for i in indices:
                row = rows[i]
                first = row["first"]
                n0 = first if args.shot else first + (-first) % stride
                frames = range(n0, row["end"], stride)
                if keyframes:
                    frames = sorted(
                        {
                            first + round(pos * (row["end"] - first - 1))
                            for pos in row.get("style_at", [0.5])
                        }
                    )
                for n in frames:
                    u = (n - first) / max(1, row["end"] - first - 1)
                    t = n / fps
                    rect(0, 0, cw, ch, "e9e8df")
                    with move():
                        if cache:
                            art["draw_layers"](cache, args.mode, plan, row, u, t, n)
                        elif draw:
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
                    if keyframes:
                        file = out / f"style-{row['id']}-{n:06}.png"
                        surf.makeImageSnapshot().save(
                            str(file), sk.EncodedImageFormat.kPNG, 100
                        )
                        print(file)
                    else:
                        enc.stdin.write(buf.data)
        if cache:
            print(json.dumps(dict(cache.stats), sort_keys=True))
        if keyframes:
            return
        if enc.returncode:
            raise ValueError(f"FFmpeg 编码失败 {enc.returncode}")
        if full_preview:
            review.submit(plan, out, tmp, compat=args.legacy)
            return
        tmp.replace(dst)
    finally:
        tmp.unlink(missing_ok=True)
    print(dst)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "mode",
        choices=["board", "whitebox", "animatic", "rig", "style", "master", "covers"],
    )
    parser.add_argument("folder", type=Path)
    parser.add_argument(
        "--art", type=Path, help="明确指定、已审阅的本地 Python 绘图源码"
    )
    parser.add_argument("--fonts", type=Path)
    parser.add_argument("--shot")
    parser.add_argument(
        "--audio",
        type=Path,
        help="整片临时音轨。完整 animatic 默认查找本画幅的 guide.wav 或 effects.wav",
    )
    parser.add_argument("--cache", type=Path, help="分层缓存目录，需实现 draw_layers")
    add_aspect(parser)
    travel.add_legacy(parser)
    try:
        render(parser.parse_args())
    except (ValueError, OSError, sp.CalledProcessError) as e:
        raise SystemExit(str(e)) from None
