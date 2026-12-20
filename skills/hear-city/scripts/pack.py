"""Create a checked, private staging folder. Never publish, log in, or schedule."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess as sp
from zoneinfo import ZoneInfo

from media import FF, guard, local, stage, streams
from verify import inspect


def convert_time(text, zone, display, now=None):
    local_time = datetime.strptime(text, "%Y-%m-%d %H:%M")
    origin = ZoneInfo(zone)
    converted = set()
    for fold in (0, 1):
        utc = local_time.replace(tzinfo=origin, fold=fold).astimezone(timezone.utc)
        if utc.astimezone(origin).replace(tzinfo=None) == local_time:
            converted.add(utc)
    if len(converted) != 1:
        raise ValueError("该时间处于夏令时跳过或重复的区间，请选明确时刻")
    utc = converted.pop()
    if utc <= (now or datetime.now(timezone.utc)):
        raise ValueError("预约时间已过。请确认新时间，不自动改期。")
    return [
        utc.astimezone(ZoneInfo(name)).strftime("%Y-%m-%d %H:%M %z") + " " + name
        for name in dict.fromkeys([zone, display])
    ]


def cover(path, expected):
    data = streams(path)
    if (
        len(data) != 1
        or data[0].get("codec_name") != "mjpeg"
        or path.suffix.lower() not in (".jpg", ".jpeg")
    ):
        raise ValueError(f"{path} 需为 JPEG 封面")
    if (data[0]["width"], data[0]["height"]) != expected:
        raise ValueError(f"{path} 应为 {expected[0]} × {expected[1]}，请按目标构图重排")


def proof(profile, share, dest):
    """One-sixth scale for visual inspection. Never include it in upload checksums."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    graph = (
        "[0:v]scale=180:240:flags=lanczos,pad=204:264:12:12:color=0x181818[a];"
        "[1:v]scale=240:180:flags=lanczos,pad=264:264:12:42:color=0x181818[b];"
        "[a][b]hstack"
    )
    sp.run(
        [
            *FF,
            "-n",
            "-i",
            local(profile),
            "-i",
            local(share),
            "-filter_complex",
            graph,
            "-frames:v",
            "1",
            "-update",
            "1",
            dest,
        ],
        check=True,
    )


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(2**20), b""):
            h.update(block)
    return h.hexdigest()


def make(a):
    dates = convert_time(a.when, a.zone, a.display_zone) if a.when else []
    cover(a.profile, (1080, 1440))
    cover(a.share, (1440, 1080))
    poster = getattr(a, "poster", None)
    if poster:
        cover(poster, (1080, 1920))
    with stage(a.out) as dest:
        report = inspect(a.video, a.fps, a.seconds)
        title = a.title.strip()
        names = list(dict.fromkeys(s.strip().lstrip("@") for s in a.mention))
        if not title or any(not s or "\n" in s or "\r" in s for s in [title, *names]):
            raise ValueError("标题和每个账号必须分别为单行非空文本")
        caption = "\n".join(filter(None, [title, " ".join("@" + m for m in names)]))
        schedule = "\n".join(dates) if dates else "未指定时间。仅供备料，不安排发表。"
        checks = []
        if (
            a.video.suffix.lower() != ".mp4"
            or min(report["width"], report["height"]) != 1080
        ):
            raise ValueError("请使用 1920 × 1080 或 1080 × 1920 的 MP4 正片")
        files = [
            (a.video, "01-正片.mp4"),
            (a.profile, "02-主页封面-3x4.jpg"),
            (a.share, "03-分享封面-4x3.jpg"),
        ]
        if poster:
            files.append((poster, "04-竖屏封面-9x16.jpg"))
        for src, name in files:
            path = dest / name
            shutil.copyfile(local(src), path)
            checksum = digest(path)
            if digest(src) != checksum:
                raise ValueError(f"复制校验失败 {src}")
            checks.append(checksum + "  " + name + "\n")
        proof(a.profile, a.share, dest / "复核" / "双封面缩略图.png")
        notes = (
            "；".join(report["review"])
            or "无自动检查提示，仍需人工复听首尾与关键动作。"
        )
        brief = f"""# {title} · 发布核对单

仅完成本地备料，未提交预约。源文件为 {a.video.name}，{report["seconds"]:g} 秒，{report["fps"]} fps，{report["width"]} × {report["height"]}（{report["aspect"]}）。

## 发表内容

{caption}

## 时间与封面

{schedule}

两个时区若均列出，表示同一时刻，只发一次。核对后台时区，不提前、改期或改成立即发布。
先看 复核/双封面缩略图.png，核对小图上的地标、主体和题字，放大检查边沿残留和露底。缩略图仅供审看。
个人主页用 02，分享卡片用 03。{"04 是独立竖屏海报。" if poster else ""}检查题字和主角是否完整。

## 提交前后

按本次授权核对账号及同片预约，保留旧片。文案若有 @，在平台内选择真实账号。按平台要求标注 AI 内容。

### 音乐用途

{a.usage or "未填，请核实来源和使用范围。"}

### 审听记录

{notes}

经授权提交后核对实际回执，记录平台显示时间与时区。状态不明时先查作品列表，避免重复发表。
"""
        (dest / "发布核对单.md").write_text(brief, encoding="utf8")
        (dest / "文案.txt").write_text(caption + "\n", encoding="utf8")
        (dest / "质检.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
        )
        (dest / "SHA256SUMS").write_text("".join(checks), encoding="utf8")
    print(f"已备料，未发布：{a.out}")
    print(schedule)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for option in ("video", "profile", "share", "out"):
        p.add_argument("--" + option, type=Path, required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--poster", type=Path, help="另附一张 1080 × 1920 竖屏 JPEG")
    p.add_argument("--mention", action="append", default=[])
    p.add_argument("--usage", default="")
    p.add_argument("--fps", type=int, default=48)
    p.add_argument("--seconds")
    p.add_argument("--when", metavar="YYYY-MM-DD HH:MM")
    p.add_argument("--zone", default="Asia/Shanghai")
    p.add_argument("--display-zone", default="Asia/Tokyo")
    opts = p.parse_args()
    guard(lambda: make(opts))
