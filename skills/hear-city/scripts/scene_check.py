"""Review pacing, on-screen geometry and character continuity from renderer samples."""

from itertools import combinations
import math
from pathlib import Path

from audit_common import frame_id, label, number, parser, read, records, run
from story import load


def pacing(project, review):
    plan, rows = load(project)
    times = [(r["end"] - r["first"]) / plan["fps"] for r in rows]
    if len(rows) >= 4 and max(times) - min(times) < 0.25:
        review.append(dict(kind="uniform_timing", seconds=times[0]))
    hero = plan.get("visitor", {}).get("highlight")
    shots = []
    for r, t in zip(rows, times):
        stop = r.get("stop", {})
        shots.append(
            dict(
                shot=r["id"],
                first=r["first"],
                seconds=round(t, 3),
                season=stop.get("season"),
                place=stop.get("place"),
                highlight=hero == r["id"],
            )
        )
    return shots, rows[-1]["end"]


def track(data):
    kind = label(data["kind"])
    name = label(data["name"])
    start = frame_id(data["first"])
    limit = number(data["limit"])
    samples = records(data["samples"])
    if limit < 0:
        raise ValueError("阈值不能为负数")
    if kind == "join":
        vals = [
            math.hypot(number(x) - number(u), number(y) - number(v))
            for x, y, u, v in samples
        ]
    elif kind == "step":
        points = [(number(x), number(y)) for x, y in samples]
        if len(points) < 2:
            raise ValueError("移动轨迹至少两帧")
        vals = [math.dist(a, b) for a, b in zip(points, points[1:])]
        start += 1
    elif kind in ("clearance", "detached"):
        vals = [number(x) for x in samples]
        if kind == "detached":
            for x in vals:
                frame_id(x)
    else:
        raise ValueError(f"未知的轨迹类型 {kind}")
    low = kind == "clearance"
    worst = (min if low else max)(vals)
    problem = worst < limit if low else worst > limit
    return dict(
        name=name,
        kind=kind,
        frame=start + vals.index(worst),
        value=round(worst, 4),
        limit=limit,
        count=len(samples),
    ), problem


def signs(row, review):
    frame = frame_id(row["frame"])
    rects = []
    for sign in records(row["signs"]):
        x, y, w, h = map(number, sign["box"])
        if min(w, h) <= 0:
            raise ValueError("看板宽高须为正数")
        rects.append((label(sign["text"]), x, y, x + w, y + h))
    for (a, x, y, r, b), (c, u, v, s, t) in combinations(rects, 2):
        if min(r, s) > max(x, u) and min(b, t) > max(y, v):
            review.append(dict(kind="overlap", frame=frame, signs=[a, c]))
        if a == c and max(x - s, u - r, y - t, v - b) < max(r - x, s - u):
            review.append(dict(kind="repeat_sign", frame=frame, text=a))


def inspect(data=None, project=None):
    result = dict(review=[], tracks=[], sign_frames=0, poses=0)
    review = result["review"]
    if project:
        result["shots"], result["frames"] = pacing(project, review)
    if data is None:
        if project is None:
            raise ValueError("提供项目或采样文件")
        result["geometry"] = "not_sampled"
        return result

    def within(frame):
        frame_id(frame)
        if project and frame >= result["frames"]:
            raise ValueError(f"场景采样超出项目片长 {frame}")

    for item in data.get("tracks", []):
        stat, bad = track(item)
        within(item["first"] + stat["count"] - 1)
        result["tracks"].append(stat)
        if bad:
            review.append(stat)
    for row in data.get("street", []):
        within(row["frame"])
        signs(row, review)
        result["sign_frames"] += 1
    for actor in data.get("cast", []):
        name = label(actor["name"])
        if not isinstance(actor["reference"], dict) or not actor["reference"]:
            raise ValueError("需要角色外观基准")
        for pose in records(actor["poses"]):
            frame = frame_id(pose["frame"])
            within(frame)
            for key, val in actor["reference"].items():
                if pose["actual"].get(key) != val:
                    review.append(
                        dict(
                            kind="identity",
                            frame=frame,
                            name=name,
                            feature=key,
                            expected=val,
                            actual=pose["actual"].get(key),
                        )
                    )
            result["poses"] += 1
    if not (result["tracks"] or result["poses"] or result["sign_frames"]):
        raise ValueError("没有可核对的场景采样")
    return result


if __name__ == "__main__":
    cli = parser("按镜头复核时长，检查角色、漂浮、地标遮挡和看板")
    cli.add_argument("manifest", type=Path, nargs="?")
    cli.add_argument("--project", type=Path)
    run(
        cli,
        lambda args: inspect(
            read(args.manifest) if args.manifest else None, args.project
        ),
    )
