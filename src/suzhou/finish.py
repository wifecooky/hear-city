"""Mux, preview and check the 66-second Suzhou film with repository-local tools."""

import json
import os
from pathlib import Path
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

from continuity import inspect_file, excerpts
from locations import BUILD, OUTPUTS, PROJECT, SKILL
from media import FF, guard, picture, video_hash
from story import load
from verify import inspect

MASTER = BUILD / "master.mp4"
FX = BUILD / "course.wav"
TRACKS = BUILD / "continuity.json"
TITLE = "suzhou-fan-suno-48fps"
DRY = "suzhou-fan-foley-48fps-1080p"
CUSTOM = "suzhou-fan-custom-48fps"


def check(file):
    plan, _ = load(PROJECT)
    meta = inspect(file, plan["fps"], plan["duration"])
    data = inspect_file(TRACKS, meta["fps"], meta["frames"])
    result = {"movies": [meta], "continuity": data}
    print(
        file.name,
        meta["frames"],
        "frames",
        meta["lufs"],
        "LUFS",
        meta["dbtp"],
        "dBTP",
        meta["review"],
    )
    file.with_suffix(".json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
    )
    if data["issues"]:
        raise ValueError("请复核动作轨迹")


def preview(movie, dst):
    sp.run(
        [
            *FF,
            "-i",
            movie,
            "-t",
            "22",
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-c:v",
            "libx264",
            "-threads",
            "4",
            "-preset",
            "fast",
            "-crf",
            "17",
            "-pix_fmt",
            "yuv420p",
            "-af",
            "afade=t=out:st=21.4:d=0.6",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-map_metadata",
            "-1",
            "-movflags",
            "+faststart",
            dst,
        ],
        check=True,
    )
    picture(dst, True, 48, 22)


def produce(tmp, foley):
    custom = os.environ.get("SUZHOU_SCORE")
    song = BUILD / "Suno-B.m4a"
    if foley or (not custom and not song.exists()):
        print("输出独立拟音版。可另用 SUZHOU_SCORE 指定已对齐的 66 秒配乐。")
        movie = tmp / f"{DRY}.mp4"
        sp.run(
            [
                *FF,
                "-i",
                MASTER,
                "-i",
                FX,
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "288k",
                "-map_metadata",
                "-1",
                "-movflags",
                "+faststart",
                movie,
            ],
            check=True,
        )
        if video_hash(movie) != video_hash(MASTER):
            raise ValueError("拟音版的图像码流与母片不同")
        check(movie)
        return
    if custom:
        music = Path(custom).expanduser().resolve(strict=True)
        title = CUSTOM
    else:
        sp.run([sys.executable, PROJECT / "arrange.py"], check=True)
        music = BUILD / "score.wav"
        title = TITLE
    mix = tmp / "mix"
    sp.run(
        [
            sys.executable,
            SKILL / "mix.py",
            "--picture",
            MASTER,
            "--fx",
            FX,
            "--a",
            music,
            "--out",
            mix,
            "--lite",
        ],
        check=True,
    )
    for h in (1080, 720):
        dst = tmp / f"{title}-{h}p.mp4"
        (mix / f"A-{h}p48.mp4").replace(dst)
        check(dst)
    preview(tmp / f"{title}-720p.mp4", tmp / f"{title}-preview.mp4")


def main():
    mode = sys.argv[1]
    if mode == "verify":
        films = sorted(OUTPUTS.glob("suzhou-fan-*-*p.mp4"))
        if not films:
            raise ValueError("请先运行 make suzhou 或将完整 MP4 放到输出目录")
        for film in films:
            check(film)
    elif mode == "review":
        from datetime import datetime

        plan, rows = load(PROJECT)
        data = inspect_file(TRACKS, plan["fps"], rows[-1]["end"])
        dest = BUILD / datetime.now().strftime("review-%Y%m%d-%H%M%S-%f")
        excerpts(MASTER, data, dest)
        print(dest)
    elif mode in ("mix", "foley"):
        OUTPUTS.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=BUILD) as stage:
            tmp = Path(stage)
            produce(tmp, mode == "foley")
            for artifact in tmp.iterdir():
                if artifact.is_file():
                    artifact.replace(OUTPUTS / artifact.name)
                    print(OUTPUTS / artifact.name)
    else:
        raise ValueError("请选择 mix, foley, verify 或 review")


if __name__ == "__main__":
    guard(main)
