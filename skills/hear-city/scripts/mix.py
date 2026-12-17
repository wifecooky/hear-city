"""Mix edited music against a locked effects stem. Never stretch a source to fill a cut."""

import argparse
import json
from pathlib import Path
import subprocess as sp

import numpy as np

from framing import size
from media import FF, PCM, guard, local, meter, pcm, picture, stage, video_hash


def balance(fx, score, target):
    # Never change relative foley levels to make one recording win the audition.
    gain = 0.0
    for i in range(4):
        mix = (fx + score * 10 ** (gain / 20)).astype("<f4")
        level, peak = meter(mix)
        if not np.isfinite([level, peak]).all():
            raise ValueError("混音无法计量，请检查分轨")
        if abs(level - target) <= 0.35 and peak <= -1.3:
            break
        if i < 3:
            correction = min(target - level, -1.5 - peak)
            gain += max(-16, min(16, correction))
    if peak > -1 or abs(mix).max() >= 1:
        raise ValueError("混音峰值过高，请先处理瞬态或统一调低效果音")
    return mix, dict(
        music_gain_db=round(gain, 2),
        lufs=level,
        dbtp=peak,
        review="建议手工调整音乐动态后复听" if abs(target - level) > 1 else "",
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ("picture", "fx", "a", "b", "out"):
        p.add_argument("--" + k, type=Path, required=k != "b")
    p.add_argument("--lite", action="store_true", help="同一母片额外压制一次 720p")
    p.add_argument("--target", type=float, default=-16.0)
    a = p.parse_args()
    if not -35 <= a.target <= -8:
        p.error("--target 期望 LUFS 范围为 -35 到 -8")
    v = picture(a.picture, audio=False)
    fx = pcm(a.fx, v["seconds"], wide=True)
    tracks = {"A": a.a}
    if a.b:
        tracks["B"] = a.b
    with stage(a.out) as folder:
        sources = [local(a.picture)]
        lite = folder / "lite.mp4"
        short = min(v["width"], v["height"])
        if a.lite and short > 720:
            w, h = size(v["aspect"], 720)
            sp.run(
                [
                    *FF,
                    "-i",
                    sources[0],
                    "-an",
                    "-vf",
                    f"scale={w}:{h}:flags=lanczos,setsar=1",
                    "-c:v",
                    "libx264",
                    "-crf",
                    "17",
                    "-threads",
                    "6",
                    "-preset",
                    "fast",
                    "-maxrate",
                    "5M",
                    "-bufsize",
                    "8500k",
                    "-pix_fmt",
                    "yuv420p",
                    lite,
                ],
                check=True,
            )
            sources.append(lite)
        report = {
            "picture": a.picture.name,
            "aspect": v["aspect"],
            "effects": a.fx.name,
            "target_lufs": a.target,
            "mixes": {},
        }
        base_hashes = [video_hash(x) for x in sources]
        last = None
        for k, track in tracks.items():
            music = pcm(track, v["seconds"], wide=True)
            if np.abs(music).max() < 0.00001:
                raise ValueError("配乐是静音")
            if last is not None and np.array_equal(music, last):
                raise ValueError("A/B 输入音频相同")
            last = music
            mixed, stats = balance(fx, music, a.target)
            stats["source"] = track.name
            report["mixes"][k] = stats
            stem = folder / f"{k}-混音.wav"
            sp.run(
                [*FF, *PCM, "-i", "-", "-c:a", "pcm_f32le", stem],
                input=mixed.astype("<f4", copy=False).tobytes(),
                check=True,
            )
            audio = folder / f"{k}.m4a"
            sp.run([*FF, "-i", stem, "-c:a", "aac", "-b:a", "288k", audio], check=True)
            for src, base_hash in zip(sources, base_hashes, strict=True):
                edge = 720 if src == lite else short
                out = folder / f"{k}-{edge}p{v['fps']}.mp4"
                sp.run(
                    [
                        *FF,
                        "-i",
                        src,
                        "-i",
                        audio,
                        "-map",
                        "0:v:0",
                        "-map",
                        "1:a:0",
                        "-map_metadata",
                        "-1",
                        "-c",
                        "copy",
                        "-movflags",
                        "+faststart",
                        out,
                    ],
                    check=True,
                )
                picture(out, True, v["fps"], v["seconds"], aspect=v["aspect"])
                if video_hash(out) != base_hash:
                    raise ValueError("封装后画面码流改变")
            audio.unlink()
        lite.unlink(missing_ok=True)
        (folder / "mix.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf8"
        )
        print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    guard(main)
