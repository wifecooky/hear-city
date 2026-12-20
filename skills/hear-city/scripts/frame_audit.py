"""Find visual outliers in an encoded film, including silent excerpts."""

from fractions import Fraction
import json
from pathlib import Path
import subprocess as sp

import numpy as np

from audit_common import parser, run
from media import FF, local, streams
from story import load


def scan(images, times, fps, cuts=None):
    """Compare adjacent luma and tile deltas within each shot. Frame IDs are zero based."""
    n, h, w = images.shape
    cuts = {0: "", **(cuts or {})}
    if n < 2 or len(times) != n or not np.isfinite(times).all() or fps <= 0:
        raise ValueError("需要至少两帧和对应的时间戳")
    if any(i < 0 or i >= n for i in cuts):
        raise ValueError("切点超出视频时长")
    times = np.asarray(times) - times[0]
    light = images.mean(axis=(1, 2))
    mad, local_max = np.zeros(n), np.zeros(n)
    for i in range(1, n):
        delta = np.abs(images[i].astype(np.int16) - images[i - 1])
        mad[i] = delta.mean()
        local_max[i] = delta.reshape(h // 10, 10, w // 10, 10).mean(axis=(1, 3)).max()
    review = []
    points = sorted(cuts)

    def flag(kind, i, **props):
        shot = cuts[max(k for k in points if k <= i)]
        review.append(
            dict(
                kind=kind,
                frame=int(i),
                at=round(float(times[i]), 4),
                shot=shot,
                **props,
            )
        )

    for i in np.where(np.abs(np.diff(times) * fps - 1) > 0.25)[0] + 1:
        flag(
            "timestamp",
            i,
            interval_frames=round(float((times[i] - times[i - 1]) * fps), 2),
        )

    # Keep short brightness pulses visible even when they coincide with a cut.
    pulse = set()
    for i in range(1, n - 1):
        if light[i] - light[i - 1] < 32:
            continue
        for j in range(i + 1, min(n, i + round(fps * 0.18) + 1)):
            if light[i] - light[j] >= 30:
                flag("flash", i, rise=round(float(light[i] - light[i - 1]), 1), end=j)
                pulse.update(range(i, j + 1))
                break
    shot_stats = []
    for a, b in zip(points, points[1:] + [n]):
        step = mad[a + 1 : b]
        baseline = float(np.median(step)) if len(step) else 0
        tile = float(np.median(local_max[a + 1 : b])) if len(step) else 0
        shot_stats.append(
            dict(
                shot=cuts[a],
                first=a,
                end=b,
                median_delta=round(baseline, 2),
                cut_light=round(float(light[a] - light[a - 1]), 1) if a else 0,
            )
        )
        still = None
        for i in range(a + 1, b):
            if mad[i] < 0.045 and local_max[i] < 2:
                if still is None:
                    still = i - 1
            elif still is not None:
                if (i - still) / fps >= 0.45:
                    flag("hold", still, end=i)
                still = None
            if i in pulse:
                continue
            change = float(light[i] - light[i - 1])
            if abs(change) > 32:
                flag("light_step", i, change=round(change, 1))
            elif mad[i] > max(14, baseline * 6) or (
                local_max[i] > max(85, tile * 5) and mad[i] > max(2, baseline * 3)
            ):
                flag(
                    "jump",
                    i,
                    delta=round(float(mad[i]), 2),
                    tile=round(float(local_max[i]), 2),
                )
        if still is not None and (b - still) / fps >= 0.45:
            flag("hold", still, end=b)
    return dict(
        frames=n,
        fps=fps,
        shots=shot_stats,
        review=sorted(review, key=lambda x: x["frame"]),
    )


def audit(args):
    path = local(args.video)
    (v,) = [s for s in streams(path) if s["codec_type"] == "video"]
    fps = float(Fraction(v["r_frame_rate"]))
    cuts = {}
    plan_seconds = None
    if args.project:
        plan, rows = load(args.project)
        plan_seconds = plan["duration"]
        cuts = {round(row["first"] * fps / plan["fps"]): row["id"] for row in rows}
    elif args.cuts:
        cuts = {i: str(i) for i in args.cuts}
    stamps = json.loads(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_frames",
                "-show_entries",
                "frame=best_effort_timestamp_time",
                "-of",
                "json",
                path,
            ]
        )
    )["frames"]
    times = [float(r["best_effort_timestamp_time"]) for r in stamps]
    if plan_seconds is not None and abs(len(times) - plan_seconds * fps) > 1:
        raise ValueError("视频与项目帧数不符，局部样片请改用 --cuts 或单独检查")
    w, h = (160, 90) if v["width"] >= v["height"] else (90, 160)
    data = sp.check_output(
        [
            *FF,
            "-noautorotate",
            "-i",
            path,
            "-map",
            "0:v:0",
            "-vf",
            f"scale={w}:{h}",
            "-pix_fmt",
            "gray",
            "-fps_mode",
            "passthrough",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    frames = np.frombuffer(data, dtype=np.uint8).reshape(-1, h, w)
    result = scan(frames, times, fps, cuts)
    result["video"] = path.name
    return result


if __name__ == "__main__":
    cli = parser("逐帧复看闪白、跳变、停顿和时间戳。整片提供项目目录以排除已知切点。")
    cli.add_argument("video", type=Path)
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--project", type=Path)
    group.add_argument("--cuts", nargs="+", type=int, help="局部视频的切入帧号")
    run(cli, audit)
