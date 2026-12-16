"""Master one 48 fps picture and a common audio stream at two resolutions."""

from pathlib import Path
import sys
from afterrain.export import info
from afterrain import verify
from silkcut.export import encode
from .render import BASE, FIRST, FPS, SHOTS

OUT = Path("../outputs/听见千岛湖-月夜精修")
NAME = "听见千岛湖-室内乐"
SIZES = [1080, 720]
SILENT = [BASE / f"picture-{size}.mp4" for size in SIZES]
FILM = [OUT / f"{NAME}-{size}p.mp4" for size in SIZES]
AUDIO = BASE / "audio"


def picture():
    lines = []
    for i in range(len(SHOTS)):
        path = BASE / "clips" / f"{i:02}.mp4"
        n = FIRST[i + 1] - FIRST[i]
        (v,) = info(path)
        assert v["r_frame_rate"] == "48/1" and int(v["nb_frames"]) == n, (path, n)
        lines.extend([f"file '{path.name}'", f"duration {n / FPS:.9f}"])
    concat = BASE / "clips/list.txt"
    concat.write_text("\n".join(lines) + "\n")
    encode(
        SILENT[0],
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        concat,
        "-c",
        "copy",
        "-video_track_timescale",
        "24000",
    )
    encode(
        SILENT[1],
        "-i",
        SILENT[0],
        "-vf",
        "scale=1280:720:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709",
        *"-threads 7 -c:v libx264 -crf 17 -maxrate 5M -bufsize 8500k -g 96 -pix_fmt yuv420p -preset fast -colorspace bt709 -color_trc bt709 -color_primaries bt709 -video_track_timescale 24000".split(),
    )
    for src in SILENT:
        (v,) = info(src)
        print(src, v["nb_frames"], v["duration"], v["avg_frame_rate"])


def mux():
    OUT.mkdir(exist_ok=True, parents=True)
    for stem, tag in [("music", "配乐"), ("effects", "效果音"), ("mix", "混音")]:
        encode(
            OUT / f"{NAME}-{tag}.m4a",
            "-i",
            AUDIO / f"{stem}.wav",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-metadata",
            f"title=听见千岛湖 · {tag}",
        )
    for video, out in zip(SILENT, FILM, strict=True):
        encode(
            out,
            "-i",
            video,
            "-i",
            OUT / f"{NAME}-混音.m4a",
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c",
            "copy",
            "-metadata",
            "title=听见千岛湖 · 山水之间",
            "-metadata:s:a:0",
            "language=zxx",
            "-video_track_timescale",
            "24000",
        )


def check():
    duration = verify.LENGTH
    try:
        verify.LENGTH = FIRST[-1] // FPS
        assert verify.check(FILM[0], 1920) == verify.check(FILM[1], 1280)
    finally:
        verify.LENGTH = duration
    print("Both editions verified.")


if __name__ == "__main__":
    for step in sys.argv[1:] or ["picture", "mux", "check"]:
        {"picture": picture, "mux": mux, "check": check}[step]()
