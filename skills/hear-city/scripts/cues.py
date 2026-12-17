"""Place local one-shots relative to each cut. A changed edit moves its sounds too."""

import argparse
import math
from pathlib import Path
import subprocess as sp

import numpy as np

from framing import add_aspect, layout, size
from media import FF, PCM, RATE, guard, local, streams
from story import load


def stem(folder, plan, shots):
    root = (folder / "audio").resolve()
    out = np.zeros((round(shots[-1]["end"] / plan["fps"] * RATE), 2))
    count = 0
    for shot in shots:
        for e in shot.get("events", []):
            file = local(root / e["file"])
            if not file.is_relative_to(root) or file.suffix.lower() not in {
                ".wav",
                ".flac",
                ".aiff",
                ".m4a",
                ".mp3",
            }:
                raise ValueError("音效必须取自项目 audio/ 下的本地音频文件")
            at = float(e["at"])
            pan = float(e.get("pan", 0))
            speed = float(e.get("speed", 1))
            db = float(e.get("db", 0))
            if not (-1 <= pan <= 1 and 0.25 <= speed <= 4 and -100 <= db <= 24):
                raise ValueError("偏移声像、速度或增益超出范围")
            start = round(RATE * (shot["first"] / plan["fps"] + at))
            if not 0 <= start < len(out):
                raise ValueError(f"{shot['id']} 声音起点不在片内")
            data = sp.check_output(
                [
                    *FF,
                    "-i",
                    file,
                    "-map",
                    "0:a:0",
                    "-af",
                    f"aresample={RATE},asetrate={round(RATE * speed)},aresample={RATE}",
                    "-t",
                    str(len(out) / RATE + 0.1),
                    *PCM,
                    "-",
                ]
            )
            part = np.frombuffer(data, dtype="<f4").reshape(-1, 2)
            if not len(part) or start + len(part) > len(out):
                raise ValueError(f"{file.name} 空白或尾音超过片长，请先修剪")
            angle = (pan + 1) * math.pi / 4
            gain = (
                np.array([math.cos(angle), math.sin(angle)])
                * math.sqrt(2)
                * 10 ** (db / 20)
            )
            out[start : start + len(part)] += part * gain
            count += 1
    peak = float(abs(out).max())
    if not count or not 0 < peak < 1:
        raise ValueError(f"请检查 events，音效数 {count}，峰值 {peak:.3f}")
    print(f"{count} 个音效，峰值 {20 * math.log10(peak):.2f} dBFS")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--board", action="store_true")
    add_aspect(p)
    args = p.parse_args()
    plan, shots = load(args.folder)
    sound = stem(args.folder, plan, shots)
    plan, dest = layout(args.folder, plan, args.aspect)
    tmp = dest / "effects.part.wav"
    final = dest / "effects.wav"
    sp.run(
        [*FF, "-y", *PCM, "-i", "-", "-c:a", "pcm_f32le", tmp],
        input=sound.astype("<f4").tobytes(),
        check=True,
    )
    tmp.replace(final)
    if args.board:
        video = dest / "board.mp4"
        stream = streams(video)[0]
        if (stream["width"], stream["height"]) != size(plan["aspect"], 540):
            raise ValueError("预演尺寸与项目画幅不一致，请重跑 render.py board")
        if abs(float(stream["duration"]) - len(sound) / RATE) > 0.09:
            raise ValueError("预演与音轨时长不一致，请重跑 render.py board")
        tmp = dest / "audition.part.mp4"
        sp.run(
            [
                *FF,
                "-y",
                "-i",
                video,
                "-i",
                final,
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                tmp,
            ],
            check=True,
        )
        tmp.replace(dest / "audition.mp4")


if __name__ == "__main__":
    guard(main)
