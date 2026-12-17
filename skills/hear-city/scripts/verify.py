"""Decode one release, or prove two editions share the same video but different mixes."""

import argparse
from hashlib import sha256
from itertools import groupby
import json
from pathlib import Path
import subprocess as sp

import numpy as np

from framing import add_aspect, size
from media import FF, RATE, guard, local, meter, pcm, picture, video_hash
from story import load
from continuity import inspect_file


def inspect(path, fps=None, seconds=None, *, aspect=None):
    meta = picture(path, True, fps, seconds, aspect=aspect)
    fps = meta["fps"]
    w, h = size(meta["aspect"], 63)
    raw = sp.check_output(
        [
            *FF,
            "-i",
            local(path),
            "-map",
            "0:v:0",
            "-vf",
            f"scale={w}:{h}",
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    frames = np.frombuffer(raw, "uint8").reshape(-1, w * h)
    if len(frames) != meta["frames"]:
        raise ValueError(f"{path} 解码帧数与时间戳数量不符")
    luma = frames.mean(axis=1)
    if luma.max() < 5:
        raise ValueError(f"{path} 没有可见画面")
    delta = np.abs(np.diff(frames.astype(np.int16), axis=0)).mean(axis=1)
    audio = pcm(path, meta["seconds"])
    loud, peak = meter(audio)
    if not np.isfinite([loud, peak]).all():
        raise ValueError(f"{path} 音轨静音或不可测")
    warnings = []
    if abs(loud + 16) > 1.0:
        warnings.append("复听整体响度，参考 −16 LUFS")
    if peak > -1:
        warnings.append("真峰值高于 −1 dBTP，检查削波")
    if abs(audio[-int(RATE * 0.03) :]).max() > 0.01:
        warnings.append("最后 30 毫秒仍有明显信号，检查尾奏是否被截断")
    if abs(audio[0]).max() > 0.005:
        warnings.append("首个采样不接近零，复听起音")
    for name, mask in [("疑似停帧", delta < 0.015), ("近黑场", luma < 4)]:
        cursor = 0
        for value, group in groupby(mask):
            count = sum(1 for _ in group)
            if value and count >= fps * 0.5:
                warnings.append(
                    f"{name} {cursor / fps:.2f}–{(cursor + count) / fps:.2f}s"
                )
            cursor += count
    return dict(
        file=path.name,
        **meta,
        lufs=loud,
        dbtp=peak,
        video_sha256=video_hash(path),
        pcm_sha256=sha256(audio.tobytes()).hexdigest(),
        review=warnings,
    )


def compare(a, b):
    if (a["frames"], a["fps"], a["video_sha256"]) != (
        b["frames"],
        b["fps"],
        b["video_sha256"],
    ):
        raise ValueError("A/B 画面不一致，请从同一份无声母片封装")
    if a["pcm_sha256"] == b["pcm_sha256"]:
        raise ValueError("A/B 两版声音完全相同，检查是否选错文件")
    return "画面码流相同，解码后的混音不同"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--other", type=Path)
    p.add_argument("--tracks", type=Path, help="检查与这份母片对应的逐帧轨迹")
    p.add_argument("--project", type=Path)
    p.add_argument("--fps", type=int)
    p.add_argument("--seconds", type=str)
    p.add_argument("--report", type=Path)
    add_aspect(p)
    a = p.parse_args()
    if a.project:
        if a.seconds or a.fps:
            p.error("--project 自带时长和帧率")
        plan, _ = load(a.project)
        a.seconds, a.fps = plan["duration"], plan["fps"]
        a.aspect = a.aspect or plan.get("aspect")
    rows = [
        inspect(f, a.fps, a.seconds, aspect=a.aspect) for f in [a.video, a.other] if f
    ]
    result = {"movies": rows}
    result["continuity"] = (
        inspect_file(a.tracks, rows[0]["fps"], rows[0]["frames"])
        if a.tracks
        else {"status": "not_sampled", "note": "未提供轨迹，未检查运动和转场几何"}
    )
    if a.other:
        result["comparison"] = compare(*rows)
    output = json.dumps(result, ensure_ascii=False, indent=2)
    print(output, flush=True)
    if a.report:
        with a.report.open("x", encoding="utf8") as f:
            f.write(output + "\n")


if __name__ == "__main__":
    guard(main)
