"""Assemble the eleven scenes and mux the same AAC track into both resolutions."""

import json
import subprocess as sp

from timeline import BUILD, HD, MOBILE, NAMES, STARTS


def ff(*args):
    sp.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-xerror", *args], check=True)


def assemble():
    entries = []
    for i, name in enumerate(NAMES):
        clip = BUILD / (name + ".mp4")
        streams = json.loads(
            sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", clip])
        )["streams"]
        (video,) = streams
        if (
            video["avg_frame_rate"] != "24/1"
            or int(video["nb_frames"]) != STARTS[i + 1] - STARTS[i]
        ):
            raise ValueError(f"Unexpected frame rate or length in {clip}")
        entries.append(f"file '{clip.name}'")
    manifest = BUILD / "segments.txt"
    manifest.write_text("\n".join(entries) + "\n", encoding="utf-8")
    sound = BUILD / "stereo.m4a"
    ff(
        "-i",
        BUILD / "mix.wav",
        "-map",
        "0:a",
        "-c:a",
        "aac",
        "-b:a",
        "288k",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-movflags",
        "+faststart",
        sound,
    )
    tags = [
        "-metadata",
        "title=听见千岛湖 · 水下狮城（清音版）",
        "-metadata",
        "comment=杭州 · 淳安 · 建德 | 水下有故城，湖上有千山",
        "-metadata:s:a:0",
        "language=zxx",
        "-movflags",
        "+faststart",
    ]
    temp = BUILD / "master.mp4"
    ff(
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        manifest,
        "-i",
        sound,
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c",
        "copy",
        *tags,
        temp,
    )
    temp.replace(HD)
    ff(
        "-i",
        HD,
        "-map",
        "0:v:0",
        "-map",
        "0:a:0",
        "-vf",
        "scale=1280:720:flags=lanczos",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "19",
        "-maxrate",
        "3500k",
        "-bufsize",
        "6500k",
        "-pix_fmt",
        "yuv420p",
        "-threads",
        "8",
        "-c:a",
        "copy",
        *tags,
        temp,
    )
    temp.replace(MOBILE)
    print(HD, MOBILE, sep="\n")


if __name__ == "__main__":
    assemble()
