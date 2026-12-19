"""Replay the released 17-shot edit with the in-repo hear-city drawing tools."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import os
import subprocess as sp
import sys

import skia as sk
import art
import ink
import motion
import pier_check
import flight_check
from media import FF, picture
from render import surface
from story import load
from continuity import inspect_file

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BUILD = ROOT / "build/nanjing"
FONTS = ROOT / "assets/fonts"
PLAN, SHOTS = load(HERE)
FPS = PLAN["fps"]
W, H = 1920, 1080


def frame(canvas, row, n):
    ink.rect(0, 0, 1600, 900, "e9e8df")
    with ink.move():
        phase = (n - row["first"]) / max(1, row["end"] - row["first"] - 1)
        art.draw(PLAN, row, phase, n / FPS)
    canvas.flush()


def check():
    BUILD.mkdir(exist_ok=True, parents=True)
    pier_check.measure()
    flight_check.check(FONTS, FPS)
    tracks = BUILD / "tracks.json"
    tracks.write_text(
        json.dumps(motion.sample(FPS), ensure_ascii=False), encoding="utf-8"
    )
    report = inspect_file(tracks, FPS, SHOTS[-1]["end"])
    (BUILD / "motion.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(len(report["tracks"]), "tracks,", report["issues"], "issues", flush=True)
    if report["issues"]:
        raise ValueError("动作检查未通过，请查看 build/nanjing/motion.json")
    buf, surf = surface(W, H, W / 1600, FONTS)
    for row in SHOTS:
        n = (row["first"] + row["end"]) // 2
        frame(surf.getCanvas(), row, n)
        snap = BUILD / f"frame-{row['id']}.jpg"
        surf.makeImageSnapshot().save(str(snap), sk.EncodedImageFormat.kJPEG, 92)


def segment(row):
    # Preserve the same absolute times, colour transform and GOP boundaries as the release.
    name = row["id"]
    tmp = BUILD / f"{name}.part.mp4"
    path = BUILD / f"{name}.mp4"
    cmd = [
        *FF,
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        f"{W}x{H}",
        "-r",
        str(FPS),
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
        "fast",
        "-crf",
        "16",
        "-movflags",
        "+faststart",
        tmp,
    ]
    buf, surf = surface(W, H, W / 1600, FONTS)
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        for n in range(row["first"], row["end"]):
            frame(surf.getCanvas(), row, n)
            proc.stdin.write(buf.data)
    if proc.returncode:
        raise sp.CalledProcessError(proc.returncode, cmd)
    picture(tmp, audio=False, fps=FPS, seconds=row["seconds"], aspect="16:9")
    tmp.replace(path)
    print("✓", name, flush=True)
    return path.name


def master():
    BUILD.mkdir(exist_ok=True, parents=True)
    jobs = max(1, min(len(SHOTS), int(os.environ.get("NANJING_JOBS", 3))))
    with ProcessPoolExecutor(jobs) as pool:
        clips = list(pool.map(segment, SHOTS))
    manifest = BUILD / "sequence.txt"
    manifest.write_text("".join(f"file '{name}'\n" for name in clips), encoding="utf-8")
    tmp = BUILD / "master.part.mp4"
    sp.run(
        [
            *FF,
            "-y",
            "-f",
            "concat",
            "-safe",
            "1",
            "-i",
            manifest,
            "-c",
            "copy",
            "-movflags",
            "+faststart",
            tmp,
        ],
        check=True,
    )
    picture(tmp, audio=False, fps=FPS, seconds=PLAN["duration"], aspect="16:9")
    tmp.replace(BUILD / "master.mp4")


if __name__ == "__main__":
    {"check": check, "master": master}[sys.argv[1]]()
