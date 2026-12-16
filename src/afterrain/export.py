"""Mux the continuous soundtrack without re-encoding the individual shots."""

import json
import subprocess as sp

from film import jpeg

from .edit import BASE, BOUNDS, KEYS, LENGTH, OUT, RATE, R
from .render import frame

NAME = "最忆是杭州"
MASTER = OUT / (NAME + "-无笛版-1080p48.mp4")
LITE = OUT / (NAME + "-无笛版-720p48.mp4")
SOUND = OUT / (NAME + "-无笛版-配乐与拟音.m4a")
COVER = OUT / (NAME + "-封面.jpg")


def info(p):
    return json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", p])
    )["streams"]


def run(path, *args):
    tmp = path.with_suffix(".part" + path.suffix)
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-nostdin",
            "-y",
            *args,
            "-movflags",
            "+faststart",
            "-metadata",
            "title=最忆是杭州 · 四季篇（无笛版）",
            "-metadata:s:a:0",
            "language=zxx",
            "-video_track_timescale",
            "24000",
            tmp,
        ],
        check=True,
    )
    tmp.replace(path)
    v, a = info(path)
    print(
        path,
        v["width"],
        v["avg_frame_rate"],
        v["nb_frames"],
        a["duration"],
        path.stat().st_size,
        flush=True,
    )
    assert float(v["duration"]) == float(a["duration"]) == LENGTH
    assert int(a["sample_rate"]) == R


def assemble():
    lines = []
    for k, name in enumerate(KEYS):
        p = BASE / "clips" / (name + ".mp4")
        (v,) = info(p)
        count = BOUNDS[k + 1] - BOUNDS[k]
        assert v["r_frame_rate"] == f"{RATE}/1" and int(v["nb_frames"]) == count, (name, count)
        lines.extend([f"file '{p.name}'", f"duration {count / RATE:.9f}"])
    con = BASE / "clips" / "list.txt"
    con.write_text("\n".join(lines) + "\n")
    OUT.mkdir(exist_ok=True)
    run(
        MASTER,
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        con,
        "-i",
        BASE / "audio/mix.wav",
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
    )
    jpeg(frame(round(3.36 * RATE), 0), str(COVER))
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-nostdin",
            "-y",
            "-i",
            MASTER,
            "-vn",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            SOUND,
        ],
        check=True,
    )
    run(
        LITE,
        "-i",
        MASTER,
        "-vf",
        "scale=1280:720:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709",
        *"-map 0:v:0 -map 0:a:0 -c:a copy -threads 7 -c:v libx264 -crf 17.5 -maxrate 5M -bufsize 8500k -g 96 -pix_fmt yuv420p -preset fast -colorspace bt709 -color_trc bt709 -color_primaries bt709".split(),
    )


if __name__ == "__main__":
    assemble()
