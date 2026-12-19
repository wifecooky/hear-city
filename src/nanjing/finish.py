"""Mux the reviewed cut without a second video encode at 1080p."""

from pathlib import Path
import json
import subprocess as sp
from hashlib import sha256
from media import FF, picture, video_hash
from verify import inspect
from continuity import inspect_file
from story import load

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BUILD = ROOT / "build/nanjing"
OUT = ROOT / "outputs/nanjing"
CREDIT = "ferryhorn.WAV by EricBuechel (https://freesound.org/people/EricBuechel/sounds/682496/), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Excerpt trimmed, retimed, filtered, faded, panned and mixed."


def main():
    plan, rows = load(HERE)
    fps = plan["fps"]
    master = BUILD / "master.mp4"
    picture(master, audio=False, fps=fps, seconds=plan["duration"], aspect="16:9")
    tracks = inspect_file(BUILD / "tracks.json", fps, rows[-1]["end"])
    if tracks["issues"]:
        raise ValueError("请先复查动作轨迹")
    scored = (BUILD / "Nanjing-A.m4a").is_file()
    audio = BUILD / ("mix.wav" if scored else "effects.wav")
    name = "nanjing-swallow" if scored else "nanjing-swallow-effects"
    title = "听见南京 · 一城入书（燕子归书）" + ("" if scored else " · 独立拟音")
    OUT.mkdir(exist_ok=True, parents=True)
    movies = []
    hashes = []
    hd = OUT / (name + "-1080p48.mp4")
    for h in [1080, 720]:
        final = OUT / f"{name}-{h}p48.mp4"
        tmp = BUILD / f"{name}-{h}.part.mp4"
        if h == 1080:
            cmd = [
                "-i",
                master,
                "-i",
                audio,
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-ar",
                "48000",
                "-ac",
                "2",
                "-b:a",
                "288k",
            ]
        else:
            cmd = [
                "-i",
                hd,
                "-map",
                "0:v:0",
                "-map",
                "0:a:0",
                "-vf",
                "scale=1280:720:flags=lanczos,setsar=1",
                "-c:v",
                "libx264",
                "-preset",
                "fast",
                "-threads",
                "6",
                "-crf",
                "17",
                "-maxrate",
                "5M",
                "-bufsize",
                "8500k",
                "-pix_fmt",
                "yuv420p",
                "-colorspace",
                "bt709",
                "-color_primaries",
                "bt709",
                "-color_trc",
                "bt709",
                "-c:a",
                "copy",
            ]
        sp.run(
            [
                *FF,
                "-y",
                *cmd,
                "-map_metadata",
                "-1",
                "-metadata",
                "title=" + title,
                "-metadata",
                "comment=" + CREDIT,
                "-movflags",
                "+faststart",
                tmp,
            ],
            check=True,
        )
        report = inspect(tmp, fps, plan["duration"], aspect="16:9")
        if report["height"] != h or report["frames"] != rows[-1]["end"]:
            raise ValueError("成片尺寸或帧数错误")
        if h == 1080 and report["video_sha256"] != video_hash(master):
            raise ValueError("封装时画面被改动")
        if movies and movies[0]["pcm_sha256"] != report["pcm_sha256"]:
            raise ValueError("两档成片的音轨不一致")
        report["file"] = final.name
        tmp.replace(final)
        movies.append(report)
        print(final, report["lufs"], report["dbtp"], report["review"], flush=True)
        with final.open("rb") as f:
            digest = sha256()
            for block in iter(lambda: f.read(1 << 20), b""):
                digest.update(block)
        hashes.append(f"{digest.hexdigest()}  {final.name}\n")
    (OUT / (name + "-SHA256SUMS")).write_text("".join(hashes), encoding="utf8")
    (BUILD / (name + "-verify.json")).write_text(
        json.dumps(dict(movies=movies, continuity=tracks), ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf8",
    )


if __name__ == "__main__":
    main()
