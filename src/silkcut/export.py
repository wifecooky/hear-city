"""Export editable stems and two final pictures. No audio in the intermediate clips."""

import subprocess as sp
import sys
from afterrain.edit import LENGTH, RATE, OUT
from afterrain.export import info
from .picture import BASE, starts, PLAN

NAME = "最忆是杭州-室内乐版"
FINAL = [OUT / (NAME + f"-采茶精修-{h}p48.mp4") for h in (1080, 720)]
PICTURE = [BASE / f"picture-{h}.mp4" for h in (1080, 720)]
AUDIO = BASE / "audio"


def encode(out, *args):
    tmp = out.with_suffix(".part" + out.suffix)
    sp.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y", *args, "-movflags", "+faststart", tmp],
        check=True,
    )
    tmp.replace(out)


def picture():
    lines = []
    for i in range(len(PLAN)):
        p = BASE / "clips" / f"{i:02}.mp4"
        n = starts[i + 1] - starts[i]
        (v,) = info(p)
        assert v["r_frame_rate"] == "48/1" and int(v["nb_frames"]) == n, (p, n)
        lines.extend([f"file '{p.name}'", f"duration {n / RATE:.9f}"])
    con = BASE / "clips" / "list.txt"
    con.write_text("\n".join(lines) + "\n")
    encode(
        PICTURE[0],
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        con,
        "-c",
        "copy",
        "-video_track_timescale",
        "24000",
    )
    encode(
        PICTURE[1],
        "-i",
        PICTURE[0],
        "-vf",
        "scale=1280:720:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709",
        *"-threads 7 -c:v libx264 -crf 17.5 -maxrate 5M -bufsize 8500k -g 96 -pix_fmt yuv420p -preset fast -colorspace bt709 -color_trc bt709 -color_primaries bt709 -video_track_timescale 24000".split(),
    )
    print("Picture only, HD and 720p")


def mux():
    OUT.mkdir(exist_ok=True)
    for stem, cn in [("music", "纯配乐"), ("effects", "纯效果音"), ("mix", "混音")]:
        encode(
            OUT / (NAME + f"-{cn}.m4a"),
            "-i",
            AUDIO / (stem + ".wav"),
            "-c:a",
            "aac",
            "-b:a",
            "288k",
            "-metadata",
            "title=最忆是杭州 · " + cn,
        )
    for p, o in zip(PICTURE, FINAL):
        encode(
            o,
            "-i",
            p,
            "-i",
            OUT / (NAME + "-混音.m4a"),
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c",
            "copy",
            "-metadata",
            "title=最忆是杭州 · 室内乐版",
            "-metadata:s:a:0",
            "language=zxx",
            "-video_track_timescale",
            "24000",
        )
        v, a = info(o)
        assert float(v["duration"]) == float(a["duration"]) == LENGTH
        print(o, v["nb_frames"], v["r_frame_rate"], a["duration"], o.stat().st_size, flush=True)


if __name__ == "__main__":
    if "picture" in sys.argv:
        picture()
    else:
        mux()
