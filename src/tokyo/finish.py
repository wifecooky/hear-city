"""Export the reviewed 48 fps master and a lighter copy with the same AAC track."""

from pathlib import Path
import json
import subprocess as sp
from media import FF, picture, video_hash
from verify import inspect

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build/tokyo"
OUT = ROOT / "outputs/tokyo"


def main():
    master = BUILD / "master.mp4"
    with_music = (BUILD / "Tokyo-B.m4a").is_file()
    # Never reuse a previous music mix after the local song has been removed.
    track = BUILD / ("mix.wav" if with_music else "foley48.wav")
    stem = "tokyo-four-seasons" + ("" if with_music else "-foley")
    picture(master, audio=False, fps=48, seconds=72, aspect="16:9")
    OUT.mkdir(exist_ok=True, parents=True)
    full = OUT / (stem + "-1080p48.mp4")
    small = OUT / (stem + "-720p48.mp4")
    tmp = full.with_suffix(".part.mp4")
    sp.run(
        [
            *FF,
            "-y",
            "-i",
            master,
            "-i",
            track,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map_metadata",
            "-1",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-ar",
            "48000",
            "-movflags",
            "+faststart",
            tmp,
        ],
        check=True,
    )
    if video_hash(tmp) != video_hash(master):
        raise ValueError("封装后的画面和无声母片不一致")
    tmp.replace(full)
    tmp = small.with_suffix(".part.mp4")
    sp.run(
        [
            *FF,
            "-y",
            "-i",
            full,
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-map_metadata",
            "-1",
            "-vf",
            "scale=1280:720:flags=lanczos,setsar=1",
            "-c:v",
            "libx264",
            "-crf",
            "17",
            "-threads",
            "6",
            "-preset",
            "fast",
            "-maxrate",
            "5M",
            "-bufsize",
            "8500k",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            tmp,
        ],
        check=True,
    )
    picture(tmp, audio=True, fps=48, seconds=72, aspect="16:9")
    tmp.replace(small)
    assets = [inspect(p, 48, 72, aspect="16:9") for p in (full, small)]
    if assets[0]["pcm_sha256"] != assets[1]["pcm_sha256"]:
        raise ValueError("两种分辨率的声音不同")
    (BUILD / (stem + "-verification.json")).write_text(
        json.dumps(assets, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for asset in assets:
        print(OUT / asset["file"], asset["lufs"], "LUFS", asset["frames"], "frames")
        for note in asset["review"]:
            if not with_music and "LUFS" in note:
                continue  # Isolated effects retain their levels relative to the absent score.
            print("请复查", note)


if __name__ == "__main__":
    main()
