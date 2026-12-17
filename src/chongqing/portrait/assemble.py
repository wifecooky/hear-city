"""Join the native portrait reels. Take the original mix without re-encoding."""

import argparse
from pathlib import Path
import subprocess as sp

from media import FF, streams
from locations import BUILD as CITY_BUILD, PROJECT
from story import load

BUILD = CITY_BUILD / "portrait"


def movies(source, dest):
    """Separate the local Foley render from the edition with a supplied mix."""
    dry = source.resolve() == (BUILD / "foley.m4a").resolve()
    base = "chongqing-river-portrait" + ("-foley" if dry else "") + "-48fps"
    return (dest / f"{base}-1080x1920.mp4", dest / f"{base}-720x1280.mp4")


def validate_mix(source):
    audio = next((s for s in streams(source) if s["codec_type"] == "audio"), None)
    if not audio or (
        audio["codec_name"] != "aac"
        or audio["channels"] != 2
        or audio["sample_rate"] != "48000"
        or float(audio.get("duration", -1)) != 75
        or float(audio.get("start_time", -1)) != 0
    ):
        raise ValueError(
            "需要从零开始的 75 秒 AAC 立体声音轨（48 kHz）。请使用完整成片。"
        )


def join(source, dest):
    dest.mkdir(exist_ok=True, parents=True)
    validate_mix(source)
    target, mini = movies(source, dest)
    _, rows = load(PROJECT)
    paths = []
    for j, row in enumerate(rows):
        p = BUILD / f"reel{j:02d}.mp4"
        v = streams(p)[0]
        assert (v["width"], v["height"], v["avg_frame_rate"], int(v["nb_frames"])) == (
            1080,
            1920,
            "48/1",
            row["end"] - row["first"],
        )
        paths.append(f"file '{p.name}'\n")
    playlist = BUILD / "portrait.txt"
    playlist.write_text("".join(paths))
    tmp = BUILD / "portrait.part.mp4"
    sp.run(
        [
            *FF,
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            playlist,
            "-i",
            source,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c",
            "copy",
            "-bsf:v",
            "h264_metadata=sample_aspect_ratio=1/1",
            "-aspect",
            "9:16",
            "-map_metadata",
            "-1",
            "-metadata",
            "title=听见重庆 · 过江",
            "-movflags",
            "+faststart",
            tmp,
        ],
        check=True,
    )
    tmp.replace(target)
    print(target, flush=True)
    sp.run(
        [
            *FF,
            "-y",
            "-i",
            target,
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-c:a",
            "copy",
            "-vf",
            "scale=720:1280:flags=lanczos,setsar=1",
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-threads",
            "6",
            "-pix_fmt",
            "yuv420p",
            "-color_primaries",
            "bt709",
            "-colorspace",
            "bt709",
            "-color_trc",
            "bt709",
            "-crf",
            "19",
            "-maxrate",
            "4900k",
            "-bufsize",
            "8000k",
            "-g",
            "96",
            "-movflags",
            "+faststart",
            tmp,
        ],
        check=True,
    )
    tmp.replace(mini)
    print(mini, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("dest", type=Path)
    a = parser.parse_args()
    join(a.source, a.dest)
