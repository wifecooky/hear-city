"""Check declared sound cues against picture timing and optional paired stems."""

from collections import defaultdict
from itertools import groupby
from pathlib import Path

import numpy as np

from audit_common import label, number, parser, read, records, run
from media import RATE, pcm
from story import load


def events(source):
    if source.is_dir():
        plan, rows = load(source)
        return [
            dict(e, at=r["first"] / plan["fps"] + number(e["at"]))
            for r in rows
            for e in r.get("events", [])
        ], plan["duration"]
    return read(source), None


def normalize(event):
    if isinstance(event, list):
        at, duration, name, pan, file = event
        event = dict(at=at, duration=duration, name=name, pan=pan, file=file)
    file = label(event["file"])
    name = label(event.get("name", file))
    at = number(event["at"])
    pan = event.get("pan", 0)
    speed = number(event.get("speed", 1))
    db = number(event.get("db", 0))
    if (
        (pan != "移动" and not -1 <= number(pan) <= 1)
        or not 0.25 <= speed <= 4
        or not -100 <= db <= 24
    ):
        raise ValueError(f"{name} 声像、速度或增益超出范围")
    if at < 0 or ("duration" in event and number(event["duration"]) <= 0):
        raise ValueError(f"{name} 时间无效")
    return dict(
        name=name,
        at=at,
        file=file,
        pan=pan,
        speed=speed,
        db=db,
        duration=event.get("duration"),
    )


def dbfs(a):
    return 10 * float(np.log10(max(1e-12, np.mean(a.astype(float) ** 2))))


def check(raw, rules, seconds=None, stems=None, music_gain=0):
    grouped = defaultdict(list)
    review = []
    measured = []
    if seconds is not None and number(seconds) <= 0:
        raise ValueError("片长必须为正数")
    number(music_gain)
    for e in sorted(map(normalize, records(raw)), key=lambda event: event["at"]):
        if seconds is not None and e["at"] >= seconds:
            raise ValueError(f"音效起点在片外 {e['name']}")
        grouped[e["name"]].append(e)
    if not isinstance(rules, dict):
        raise ValueError("同步表应使用声源名作为键")
    for name, cues in grouped.items():
        if rules.get(name, {}).get("repeat_ok") is True:
            continue
        for _, same in groupby(
            cues, lambda e: (e["file"], e["speed"], e["pan"], e["db"], e["duration"])
        ):
            streak = []
            for e in same:
                if streak and e["at"] - streak[-1] > 1.5:
                    streak = []
                streak.append(e["at"])
                if len(streak) == 3 and e["pan"] != "移动":
                    review.append(
                        dict(
                            kind="repeated_settings",
                            name=name,
                            at=streak[0],
                            file=e["file"],
                        )
                    )
    for name, rule in rules.items():
        if "targets" not in rule and rule.get("repeat_ok") is True:
            continue
        wanted = records(rule["targets"])
        cues = grouped.get(name, [])
        if len(wanted) != len(cues):
            review.append(
                dict(kind="count", name=name, expected=len(wanted), found=len(cues))
            )
            # Positional matching after a missing event would mislabel every later cue.
            continue
        tolerance = number(rule.get("tolerance", 0.04))
        if tolerance < 0:
            raise ValueError("同步容差不能为负数")
        for target, e in zip(wanted, cues):
            action = number(target["action"])
            delay = number(target.get("delay", 0))
            lead = number(target.get("lead", 0))
            if min(action, delay, lead) < 0 or (
                e["duration"] is not None and lead >= e["duration"]
            ):
                raise ValueError(f"{name} 动作、延迟或起音偏移无效")
            onset = e["at"] + lead
            if seconds is not None and max(onset, action + delay) >= seconds:
                raise ValueError(f"{name} 同步点在片外")
            error = onset - action - delay
            row = dict(
                name=name,
                at=round(onset, 4),
                offset_ms=round(error * 1000, 2),
                pan=e["pan"],
            )
            if abs(error) > tolerance + 1e-8:
                review.append(dict(kind="sync", **row))
            if "pan" in target:
                pan = number(target["pan"])
                if abs(pan) > 1:
                    raise ValueError("目标声像须在 -1 到 1 之间")
                if e["pan"] == "移动" or abs(pan - e["pan"]) > 0.15:
                    review.append(dict(kind="pan", expected=pan, **row))
            if stems is not None:
                left = max(0, round((onset - 0.02) * RATE))
                right = round((onset + 0.1) * RATE)
                fx, music = [dbfs(s[left:right]) for s in stems]
                gap = fx - music - music_gain
                row.update(fx_dbfs=round(fx, 1), fx_minus_music_db=round(gap, 1))
                if fx < -60 or gap < number(rule.get("min_margin_db", -12)):
                    review.append(dict(kind="listen", **row))
            measured.append(row)
    return dict(
        events=len(raw),
        sync=measured or "not_sampled",
        stems="120ms_rms" if stems is not None and measured else "not_sampled",
        music_gain_db=music_gain if stems is not None else None,
        review=review,
    )


def audit(args):
    raw, length = events(args.source)
    seconds = args.seconds if args.seconds is not None else length
    if length and seconds != length:
        raise ValueError("片长和项目不符")
    stems = None
    if args.effects or args.music:
        if not (args.effects and args.music and seconds and seconds > 0 and args.sync):
            raise ValueError("分轨对照需要 --effects、--music、片长和 --sync")
        if args.effects.samefile(args.music):
            raise ValueError("拟音与配乐需要独立分轨")
        stems = pcm(args.effects, number(seconds)), pcm(args.music, seconds)
    elif args.music_gain_db:
        raise ValueError("增益需要提供分轨")
    rules = read(args.sync) if args.sync else {}
    if args.sync and not rules:
        raise ValueError("同步表为空")
    return check(raw, rules, seconds, stems, args.music_gain_db)


if __name__ == "__main__":
    cli = parser("核对项目或声音日志，按画面动作、传播延迟与起音位置复核关键声")
    cli.add_argument("source", type=Path)
    cli.add_argument("--sync", type=Path)
    cli.add_argument("--effects", type=Path)
    cli.add_argument("--music", type=Path)
    cli.add_argument("--music-gain-db", type=float, default=0)
    cli.add_argument("--seconds", type=float)
    run(cli, audit)
