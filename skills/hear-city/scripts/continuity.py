"""Sampled motion checks. Geometry comes from the animation, not object recognition."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess as sp

import numpy as np

from framing import add_aspect, size
from media import FF, guard, picture, stage, streams
from story import load

# Each row is one frame. The last two columns of a match describe the visible
# outgoing and incoming subjects, excluding any blank matte or flash.
WIDTHS = {"travel": 7, "match": 5, "contact": 4, "clearance": 1}


def tread_clearance(sole, treads):
    """Minimum signed gap along a shoe outline. World y grows downwards.

    sole is an ordered polyline of (x, y) points after foot rotation. Treads
    are contiguous (left, right, top) intervals in increasing x order.
    """
    points = np.asarray(sole, dtype=float)
    steps = np.asarray(treads, dtype=float)
    if (
        points.ndim != 2
        or points.shape[1] != 2
        or len(points) < 2
        or steps.ndim != 2
        or steps.shape[1] != 3
        or not len(steps)
        or not np.isfinite(points).all()
        or not np.isfinite(steps).all()
    ):
        raise ValueError("需要鞋底折线和覆盖鞋底的踏面区间")
    if (
        (steps[:, 0] >= steps[:, 1]).any()
        or (steps[1:, 0] != steps[:-1, 1]).any()
        or points[:, 0].min() < steps[0, 0]
        or points[:, 0].max() > steps[-1, 1]
    ):
        raise ValueError("踏面须沿 x 连续排列并覆盖整条鞋底")
    gap = float("inf")
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 > x1:
            x0, y0, x1, y1 = x1, y1, x0, y0
        for left, right, top in steps:
            # Each clipped segment is linear. Checking both ends also catches
            # a collision at a stair edge between two clear shoe vertices.
            if x0 == x1:
                if left <= x0 <= right:
                    gap = min(gap, top - max(y0, y1))
                continue
            a, b = max(x0, left), min(x1, right)
            if a < b:
                x = b if y1 > y0 else a
                gap = min(gap, top - (y0 + (y1 - y0) * ((x - x0) / (x1 - x0))))
    return float(gap)


def _limit(track, key, default):
    value = track.get(key, default)
    if type(value) not in (int, float) or not np.isfinite(value) or value < 0:
        raise ValueError(f"{key} 需为非负有限数")
    return value


def inspect_track(track, fps, frames):
    if not isinstance(track, dict):
        raise ValueError("轨迹需要对象格式")
    name, kind, first = (track.get(k) for k in ("name", "kind", "first"))
    if (
        not isinstance(name, str)
        or not name.strip()
        or not isinstance(kind, str)
        or kind not in WIDTHS
    ):
        raise ValueError("轨迹需要 name 以及 travel、match、contact 或 clearance 类型")
    if type(first) is not int or first < 0:
        raise ValueError(f"{name} 的 first 应为非负整数帧")
    try:
        samples = np.asarray(track.get("samples"), dtype=float)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{name} 的采样行不合规") from exc
    if (
        samples.ndim != 2
        or samples.shape[1] != WIDTHS[kind]
        or len(samples) < 3
        or not np.isfinite(samples).all()
    ):
        raise ValueError(f"{name} 应至少连续采样三帧，每行 {WIDTHS[kind]} 个有限数")
    end = first + len(samples)
    if end > frames:
        raise ValueError(f"{name} 采样范围超过时间线")
    result = dict(name=name, kind=kind, first=first, end=end, metrics={}, review=[])

    def check(key, values, limit, offset=0):
        i = int(np.argmax(values))
        val = float(values[i])
        result["metrics"][key] = round(val, 5)
        if val > limit + 1e-8:
            frame = first + i + offset
            result["review"].append(
                dict(
                    check=key,
                    frame=frame,
                    seconds=round(frame / fps, 4),
                    value=round(val, 5),
                    limit=limit,
                )
            )

    def norm(a):
        return np.linalg.norm(a, axis=1)

    if kind == "clearance":
        check("穿入深度", np.maximum(0, -samples[:, 0]), _limit(track, "tolerance", 0))
        return result
    if kind == "contact":
        check(
            "接触点间距",
            norm(samples[:, :2] - samples[:, 2:]),
            _limit(track, "tolerance", 2),
        )
        return result
    delta = np.diff(samples[:, :2], axis=0)
    scale = fps / 48.0
    check(
        "中心步长变化",
        norm(np.diff(delta, axis=0)) * scale**2,
        _limit(track, "max_accel", 3),
        1,
    )
    if kind == "travel":
        visible = samples[:, 6]
        axis = samples[:, 2:4] - samples[:, 4:6]
        if (norm(axis) < 1e-8).any():
            raise ValueError(f"{name} 首尾重合，不能判定方向")
        speed = norm(delta)
        axis = axis[:-1]
        mask = (speed > 1e-7) & (visible[:-1] > 0.05) & (visible[1:] > 0.05)
        if not mask.any():
            raise ValueError(f"{name} 没有可见的移动段，请采样包含运动的连续区间")
        cosine = (axis * delta).sum(axis=1) / (norm(axis) * np.maximum(speed, 1e-8))
        angles = np.degrees(np.arccos(np.clip(cosine, -1, 1)))
        check(
            "朝向与位移夹角",
            np.where(mask, angles, 0),
            _limit(track, "max_angle", 30),
            1,
        )
        coverage = visible[:, None]
    else:
        r = samples[:, 2]
        if (r <= 0).any():
            raise ValueError(f"{name} 的半径必须为正")
        rate = np.diff(r)
        check(
            "半径步长变化",
            np.abs(np.diff(rate)) * scale**2,
            _limit(track, "max_scale_accel", 2),
            1,
        )
        if track.get("expand", False):
            check(
                "推镜中半径回退",
                np.maximum(0, -rate) * scale,
                _limit(track, "max_reverse", 0.3),
                1,
            )
            # Bound the longest uninterrupted hold, not the total number of slow frames.
            still = abs(rate) * scale < 0.02
            pos = np.arange(1, len(still) + 1)
            run = pos - np.maximum.accumulate(np.where(still, 0, pos))
            check("推镜停顿秒数", run / fps, _limit(track, "max_pause", 0.32), 1)
        coverage = samples[:, 3:]
        check(
            "转场内容缺口",
            np.maximum(0, 1 - coverage.sum(axis=1)),
            _limit(track, "max_gap", 0.42),
        )
    if (coverage < 0).any() or (coverage > 1).any():
        raise ValueError(f"{name} 可见比例应在 0 到 1 之间")
    check(
        "单帧可见比例变化",
        np.max(abs(np.diff(coverage, axis=0)), axis=1) * scale,
        _limit(track, "max_reveal", 0.22),
        1,
    )
    return result


def analyse(data, fps, frames):
    if not isinstance(data, dict) or data.get("fps") != fps:
        raise ValueError("轨迹与项目的 fps 不一致")
    rows = data.get("tracks")
    if not isinstance(rows, list) or not rows:
        raise ValueError("请提供非空 tracks")
    tracks = [inspect_track(row, fps, frames) for row in rows]
    if len({r["name"] for r in tracks}) != len(tracks):
        raise ValueError("各段轨迹需要独立名称")
    count = sum(len(r["review"]) for r in tracks)
    return dict(
        status="review" if count else "checked",
        fps=fps,
        frames=frames,
        issues=count,
        tracks=tracks,
    )


def inspect_file(file, fps, frames):
    raw = Path(file).read_bytes()
    return dict(
        analyse(json.loads(raw), fps, frames), tracks_sha256=sha256(raw).hexdigest()
    )


def excerpts(video, report, dest):
    """One normal-speed and one half-speed copy of each distinct interval."""
    fps = report["fps"]
    secs = report["frames"] / fps
    audio = any(i["codec_type"] == "audio" for i in streams(video))
    meta = picture(
        video, audio=audio, fps=fps, seconds=secs, aspect=report.get("aspect")
    )
    w, h = size(meta["aspect"], 540)
    with stage(dest) as directory:
        manifest = []
        ranges = sorted(set((r["first"], r["end"]) for r in report["tracks"]))
        for i, (start, stop) in enumerate(ranges, 1):
            left = max(0, start - round(fps * 0.5))
            right = min(report["frames"], stop + round(fps * 0.5))
            for speed in (1, 2):
                filename = f"{i:02d}-" + ("原速" if speed == 1 else "半速") + ".mp4"
                cmd = [
                    *FF,
                    "-ss",
                    str(left / fps),
                    "-i",
                    video,
                    "-map",
                    "0:v:0",
                    "-an",
                    "-vf",
                    f"scale={w}:{h},setsar=1,setpts={speed}*(PTS-STARTPTS)",
                    "-r",
                    f"{fps}/{speed}",
                    "-frames:v",
                    str(right - left),
                    "-c:v",
                    "libx264",
                    "-crf",
                    "16",
                    "-preset",
                    "veryfast",
                    "-pix_fmt",
                    "yuv420p",
                    "-movflags",
                    "+faststart",
                    directory / filename,
                ]
                sp.run(cmd, check=True)
                manifest.append(
                    dict(
                        file=filename,
                        first=left,
                        end=right,
                        subjects=[
                            r["name"]
                            for r in report["tracks"]
                            if (r["first"], r["end"]) == (start, stop)
                        ],
                    )
                )
        (directory / "index.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
        )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--tracks", type=Path, required=True)
    p.add_argument("--report", type=Path)
    p.add_argument("--video", type=Path)
    p.add_argument("--clips", type=Path)
    p.add_argument("--strict", action="store_true")
    add_aspect(p)
    args = p.parse_args()
    if bool(args.video) != bool(args.clips):
        p.error("--video 和 --clips 应一起提供")
    plan, rows = load(args.project)
    result = inspect_file(args.tracks, plan["fps"], rows[-1]["end"])
    if args.aspect or "aspect" in plan:
        result["aspect"] = args.aspect or plan["aspect"]
    if args.video:
        excerpts(args.video, result, args.clips)
    output = json.dumps(result, ensure_ascii=False, indent=2)
    if args.report:
        with args.report.open("x", encoding="utf8") as dst:
            dst.write(output + "\n")
    print(output)
    if args.strict and result["issues"]:
        raise SystemExit(2)


if __name__ == "__main__":
    guard(main)
