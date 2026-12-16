"""Assemble the two frame rates with one AAC track and cut the detail reels."""

import argparse
import json
import subprocess as sp

from .timeline import (
    AUDIO,
    BUILD,
    FLIGHT,
    FPS,
    HD,
    MOBILE,
    NAMES,
    SAMPLE_RATE,
    SMOOTH,
    STARTS,
    WALK,
)

AAC = AUDIO / "stereo.m4a"
# Trim by frame number in the source, preserving the real-time motion.
# Each row specifies the first frame, the frame count and an optional 16:9 crop (width, x, y).
WALK_CUTS = ((263, 108, (896, 0, 570)), (481, 120, (704, 582, 682)), (877, 108, (608, 938, 296)))
FLIGHT_CUTS = ((348, 132, None), (780, 156, None), (1520, 96, (1536, 192, 80)), (2436, 192, None))
COLOR = "-colorspace bt709 -color_trc bt709 -color_primaries bt709".split()
VIDEO = "-c:v libx264 -pix_fmt yuv420p -preset fast".split()
MASTER = [
    "-metadata",
    "title=听见北京 · 一声鸽哨，一座京城。",
    "-metadata:s:a:0",
    "language=zxx",
    "-movflags",
    "+faststart",
    "-video_track_timescale",
    "24000",
]


def probe(path):
    result = sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path])
    return json.loads(result)["streams"]


def encode(dest, *args):
    """On interruption keep the last complete file."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".part" + dest.suffix)
    try:
        sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args, tmp], check=True)
        tmp.replace(dest)
    finally:
        tmp.unlink(missing_ok=True)
    print(f"{dest.name}  {dest.stat().st_size / 1024**2:.1f} MiB", flush=True)


def soundtrack():
    encode(
        AAC,
        "-i",
        AUDIO / "mix.wav",
        "-map",
        "0:a:0",
        "-c:a",
        "aac",
        "-b:a",
        "288k",
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        "2",
    )


def assemble(fps, dest):
    folder = BUILD / str(fps)
    manifest = folder / "segments.txt"
    lines = []
    for name, start, end in zip(NAMES, STARTS[:-1], STARTS[1:], strict=True):
        path = folder / (name + ".mp4")
        (video,) = probe(path)
        count = (end - start) * fps // FPS
        if int(video["nb_frames"]) != count or video["r_frame_rate"] != f"{fps}/1":
            raise ValueError(f"{path} should contain {count} frames at {fps} fps")
        # Avoid accumulating the rounded durations in the individual MP4 headers.
        lines.extend([f"file '{path.name}'", f"duration {count / fps:.9f}"])
    manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
    encode(
        dest,
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        manifest,
        "-i",
        AAC,
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c",
        "copy",
        *MASTER,
    )


def standard():
    assemble(FPS, HD)
    encode(
        MOBILE,
        "-i",
        HD,
        "-map",
        "0:v:0",
        "-map",
        "0:a:0",
        "-vf",
        "scale=1280:720:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709",
        *VIDEO,
        *COLOR,
        *"-threads 7 -crf 18 -maxrate 4100k -bufsize 7100k -g 48 -c:a copy".split(),
        *MASTER,
    )


def reel(source, dest, title, fps, cuts, fade_in, fade_out, rate, buffer):
    inputs, filters, pairs = [], [], []
    for i, (start, count, crop) in enumerate(cuts):
        duration = count / fps
        inputs.extend(["-ss", str(start / fps), "-t", str(duration), "-i", source])
        framing = ""
        if crop:
            width, x, y = crop
            framing = f"crop={width}:{width * 9 // 16}:{x}:{y},"
        filters.append(
            f"[{i}:v]trim=end_frame={count},setpts=PTS-STARTPTS,{framing}"
            f"scale=1280:720:flags=lanczos,setsar=1[v{i}]"
        )
        filters.append(
            f"[{i}:a]atrim=end_sample={count * SAMPLE_RATE // fps},asetpts=PTS-STARTPTS,"
            f"afade=t=in:d={fade_in},afade=t=out:st={duration - fade_out}:d={fade_out}[a{i}]"
        )
        pairs.append(f"[v{i}][a{i}]")
    filters.append("".join(pairs) + f"concat=n={len(cuts)}:v=1:a=1[outv][outa]")
    encode(
        dest,
        *inputs,
        "-filter_complex",
        ";".join(filters),
        "-map",
        "[outv]",
        "-map",
        "[outa]",
        "-fps_mode",
        "cfr",
        "-r",
        str(fps),
        *VIDEO,
        *COLOR,
        *f"-threads 6 -crf 16 -g {2 * fps} -maxrate {rate} -bufsize {buffer}".split(),
        *"-c:a aac -b:a 256k -movflags +faststart".split(),
        "-metadata",
        f"title=听见北京 · {title}",
    )


def reels():
    reel(HD, WALK, "人物行走局部预览", FPS, WALK_CUTS, 0.105, 0.135, "10M", "14M")
    reel(SMOOTH, FLIGHT, "飞行与归巢", 48, FLIGHT_CUTS, 0.08, 0.109, "11M", "18M")


if __name__ == "__main__":
    actions = {
        "audio": soundtrack,
        "standard": standard,
        "smooth": lambda: assemble(48, SMOOTH),
        "reels": reels,
    }
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=actions)
    actions[parser.parse_args().action]()
