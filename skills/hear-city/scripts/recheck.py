"""Compare two local cuts on the same timeline after a partial render."""

import argparse
import json
from pathlib import Path
import subprocess as sp

from continuity import excerpts
from framing import add_aspect
from media import FF, guard, local, picture, stage, streams
from story import load


def decoded(path, fps, frames, aspect=None):
    audio = any(s["codec_type"] == "audio" for s in streams(path))
    meta = picture(path, audio=audio, fps=fps, aspect=aspect)
    if meta["frames"] != frames:
        raise ValueError(f"{path} 帧数与分镜不符，不能按原帧号对照")
    raw = sp.check_output(
        [
            *FF,
            "-i",
            local(path),
            "-map",
            "0:v:0",
            "-an",
            "-fps_mode",
            "passthrough",
            "-f",
            "framehash",
            "-hash",
            "sha256",
            "-",
        ],
        text=True,
    )
    hashes = [
        line.rsplit(",", 1)[-1].strip()
        for line in raw.splitlines()
        if line and not line.startswith("#")
    ]
    if len(hashes) != frames:
        raise ValueError(f"{path} 解码帧数异常")
    return meta, hashes


def compare(project, before, after, shots, aspect=None):
    plan, rows = load(project)
    fps, frames = plan["fps"], rows[-1]["end"]
    changed = set(shots)
    unknown = changed - {row["id"] for row in rows}
    if unknown:
        raise ValueError(f"分镜里没有这些镜头 {sorted(unknown)}")
    aspect = aspect or plan.get("aspect")
    first, old = decoded(before, fps, frames, aspect)
    second, new = decoded(after, fps, frames, aspect)
    if (first["width"], first["height"]) != (second["width"], second["height"]):
        raise ValueError("请使用同分辨率的两个版本")
    diffs, review, cuts = [], [], []
    for row in rows:
        name = row["id"]
        lo, hi = row["first"], row["end"]
        hits = [n for n in range(lo, hi) if old[n] != new[n]]
        if hits:
            diffs.append(dict(shot=name, count=len(hits), first=hits[0], last=hits[-1]))
            if name not in changed:
                review.append(
                    dict(
                        shot=name,
                        frame=hits[0],
                        seconds=hits[0] / fps,
                        reason="计划外的解码画面差异，复查构图和编码设置",
                    )
                )
        elif name in changed:
            review.append(
                dict(
                    shot=name,
                    frame=lo,
                    seconds=lo / fps,
                    reason="指定重绘的镜头画面未变，确认是否复用了旧片段",
                )
            )
    # Include both ends of each selected shot even if one has no motion track.
    for left, right in zip(rows, rows[1:]):
        a, b = left["id"], right["id"]
        if a in changed or b in changed:
            cuts.append(dict(name=f"{a} → {b}", frame=right["first"]))
    return dict(
        fps=fps,
        frames=frames,
        width=first["width"],
        height=first["height"],
        aspect=first["aspect"],
        planned=sorted(changed),
        differences=diffs,
        cuts=cuts,
        review=review,
    )


def clips(before, after, result, dest):
    pad = round(result["fps"] * 0.5)
    # excerpts adds a further half second on each side of the given interval.
    tracks = [
        dict(
            name=cut["name"],
            first=max(0, cut["frame"] - pad),
            end=min(result["frames"], cut["frame"] + pad),
        )
        for cut in result["cuts"]
    ]
    if not tracks:
        raise ValueError("没有相邻切点可导出，请用 --shot 指定有相邻镜头的片段")
    with stage(dest) as folder:
        for path, label in ((before, "before"), (after, "after")):
            excerpts(path, dict(result, tracks=tracks), folder / label)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("before", type=Path)
    p.add_argument("after", type=Path)
    p.add_argument(
        "--shot", action="append", default=[], help="计划改动画面的镜头 id，可重复"
    )
    p.add_argument("--clips", type=Path)
    p.add_argument("--report", type=Path)
    p.add_argument("--strict", action="store_true")
    add_aspect(p)
    args = p.parse_args()
    if args.clips and not args.shot:
        p.error("导出接缝对照时请指定 --shot")
    result = compare(args.project, args.before, args.after, args.shot, args.aspect)
    if args.clips:
        clips(args.before, args.after, result, args.clips)
    output = json.dumps(result, ensure_ascii=False, indent=2)
    if args.report:
        with args.report.open("x", encoding="utf8") as dst:
            dst.write(output + "\n")
    print(output)
    if args.strict and result["review"]:
        raise SystemExit(2)


if __name__ == "__main__":
    guard(main)
