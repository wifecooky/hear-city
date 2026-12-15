"""Assemble the eleven scenes and mux the same AAC track into both resolutions."""

import argparse
import json
import subprocess as sp

from timeline import BUILD, FOLEY, FOLEY_HD, FOLEY_MOBILE, HD, MOBILE, NAMES, OUTPUT, STARTS


def ff(*args):
    sp.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-xerror", *args], check=True)


def scenes(foley):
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
    manifest = BUILD / ("segments-foley.txt" if foley else "segments.txt")
    manifest.write_text("\n".join(entries) + "\n", encoding="utf-8")
    return manifest


def encode_sound(folder, bitrate):
    sound = folder / "stereo.m4a"
    ff(
        "-i",
        folder / "mix.wav",
        "-map",
        "0:a",
        "-c:a",
        "aac",
        "-b:a",
        bitrate,
        "-ar",
        "48000",
        "-ac",
        "2",
        "-movflags",
        "+faststart",
        sound,
    )
    return sound


def assemble(foley=False, remux=False):
    folder, hd, mobile, label, bitrate = (
        (FOLEY, FOLEY_HD, FOLEY_MOBILE, "水滴拟音版", "320k")
        if foley
        else (BUILD, HD, MOBILE, "清音版", "288k")
    )
    sound = encode_sound(folder, bitrate)
    tags = [
        "-metadata",
        f"title=听见千岛湖 · 水下狮城（{label}）",
        "-metadata",
        "comment=杭州 · 淳安 · 建德 | 水下有故城，湖上有千山",
        "-metadata:s:a:0",
        "language=zxx",
        "-movflags",
        "+faststart",
    ]
    temp = folder / "master.mp4"

    def mux(source, dest):
        ff(*source, "-i", sound, "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", *tags, temp)
        temp.replace(dest)

    if remux:
        # Keep both H.264 streams from the clear release, including its 720p encode.
        sources = [OUTPUT / f"qiandao-clear-{height}p.mp4" for height in (1080, 720)]
        for path in sources:
            if not path.is_file():
                raise FileNotFoundError(f"Place both v1.1.0 videos in outputs/. Missing {path}")
        for source, dest in zip(sources, (hd, mobile), strict=True):
            mux(["-i", source], dest)
        print(hd, mobile, sep="\n")
        return

    mux(["-f", "concat", "-safe", "0", "-i", scenes(foley)], hd)
    ff(
        "-i",
        hd,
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
    temp.replace(mobile)
    print(hd, mobile, sep="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--foley", action="store_true", help="Build the Foley edition from rendered scenes"
    )
    modes.add_argument(
        "--remux", action="store_true", help="Replace only the soundtrack of the v1.1.0 downloads"
    )
    args = parser.parse_args()
    assemble(foley=args.foley or args.remux, remux=args.remux)
