"""One contiguous shot, sampled at its native timeline rate, including transition overlap."""

import sys
import time
import subprocess as sp
from render import surface
from ink import move, rect
from story import load
from media import FF
import art
import water

from locations import BUILD, PROJECT, REPO


def render(index):
    start = time.monotonic()
    plan, rows = load(PROJECT)
    row = rows[index]
    fps = plan["fps"]
    assert fps == 48
    output = BUILD / f"s{index:02d}.mp4"
    partial = output.with_suffix(".part.mp4")
    w, h = 1920, 1080
    buf, surf = surface(w, h, w / 1600, REPO / "assets/fonts")
    water.screen = buf
    cmd = [
        *FF,
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        f"{w}x{h}",
        "-r",
        str(fps),
        "-i",
        "-",
        "-an",
        "-vf",
        "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_primaries",
        "bt709",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-preset",
        "fast",
        "-crf",
        "16",
        "-video_track_timescale",
        "12288",
        partial,
    ]
    print(f"{index} {row['id']} start", flush=True)
    with sp.Popen(cmd, stdin=sp.PIPE) as enc:
        for i in range(row["first"], row["end"]):
            rect(0, 0, 1600, 900, "f4ead6")
            with move():
                art.draw(
                    plan, row, (i - row["first"]) / (row["end"] - row["first"]), i / fps
                )
            surf.getCanvas().flush()
            water.finish(i)
            enc.stdin.write(buf.data)
    if enc.returncode:
        raise RuntimeError(f"编码失败 {row['id']}")
    partial.replace(output)
    seconds = time.monotonic() - start
    print(
        f"{index} {row['id']} finished {seconds:.1f}s {output.stat().st_size / 1e6:.2f}MB",
        flush=True,
    )


if __name__ == "__main__":
    render(int(sys.argv[1]))
