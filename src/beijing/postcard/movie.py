"""Parallel native Skia backgrounds, rigs and optical transitions."""

from pathlib import Path
import argparse, subprocess, concurrent.futures, time
import shots


def render(job):
    start = time.monotonic()
    i, fps = job
    s = shots.story[i]
    folder = Path("build") / str(fps)
    folder.mkdir(parents=True, exist_ok=True)
    dst = folder / (s["id"] + ".mp4")
    a = int(s["first"] * fps / 48)
    b = int(s["end"] * fps / 48)
    w, h = (1280, 720) if fps == 24 else (1920, 1080)
    shots.f.S = w / 1600
    enc = (
        "-crf 16 -preset fast -maxrate 28M -bufsize 56M"
        if fps == 48
        else "-crf 18 -preset veryfast"
    )
    cmd = f"ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s {w}x{h} -r {fps} -i - -an -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p -color_trc bt709 -color_primaries bt709 -colorspace bt709 -threads 2 -c:v libx264 {enc} -profile:v high -g {fps * 2} -video_track_timescale 24000".split()
    tmp = dst.with_suffix(".part.mp4")
    with subprocess.Popen([*cmd, tmp], stdin=subprocess.PIPE) as proc:
        for n in range(a, b):
            proc.stdin.write(shots.frame(n / fps).data)
    if proc.returncode:
        raise RuntimeError(dst)
    tmp.replace(dst)
    print(i, s["id"], fps, b - a, round(time.monotonic() - start, 2), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("fps", type=int, choices=[24, 48])
    ap.add_argument("only", nargs="*", type=int)
    args = ap.parse_args()
    jobs = [(i, args.fps) for i in args.only or range(len(shots.story))]
    with concurrent.futures.ProcessPoolExecutor(5) as ex:
        list(ex.map(render, jobs))
    p = Path("build") / str(args.fps)
    (p / "list.txt").write_text(
        "".join("file " + s["id"] + ".mp4\n" for s in shots.story)
    )
    if all((p / (s["id"] + ".mp4")).is_file() for s in shots.story):
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                p / "list.txt",
                "-an",
                "-c",
                "copy",
                "-movflags",
                "faststart",
                p / "movie.mp4",
            ],
            check=True,
        )
