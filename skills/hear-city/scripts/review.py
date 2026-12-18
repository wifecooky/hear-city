"""Track one user-reviewed, full-length animatic per project and aspect."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import secrets
import subprocess as sp

import numpy as np

from framing import add_aspect, layout, size
from media import FF, guard, pcm, picture
from story import load
import travel

CHECKS = ("story", "shots", "motion")
WAIT = (
    "先对照文旅自审表看片，复核故事和旅行体验。"
    "请把这版有声彩色动态分镜交给用户，等用户确认故事、镜头和动作后再精渲。"
)


def visual_hash(plan):
    # Music editing, sound events and sampling extra style frames don't re-cut a film.
    visual = {k: v for k, v in plan.items() if k != "music"}
    ignore = {"events", "sound", "cue", "style_at"}
    visual["shots"] = [
        {k: v for k, v in shot.items() if k not in ignore} for shot in plan["shots"]
    ]
    return hashlib.sha256(json.dumps(visual, sort_keys=True).encode()).hexdigest()


def file_hash(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def validate(plan, path):
    info = picture(path, seconds=plan["duration"], aspect=plan["aspect"])
    if np.max(np.abs(pcm(path, info["seconds"]))) < 1e-4:
        raise ValueError("分镜音轨为静音或接近静音，请加入可听见的临时拟音。")
    # Reject obvious placeholders. Story, camera and performance still need a viewer.
    w, h = size(plan["aspect"], 54)
    raw = sp.check_output(
        [
            *FF,
            "-i",
            path,
            "-an",
            "-vf",
            f"scale={w}:{h}:flags=area",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w, 3)
    if not frames.size or np.ptp(frames, axis=-1).max() < 12:
        raise ValueError("分镜未检测到明显色彩，请用彩色场景呈现人物与地点。")
    if np.ptp(frames, axis=0).max() < 10:
        raise ValueError("分镜画面近乎静止，请画出运镜和动作后再送审。")


def save(out, record):
    tmp = out / "review.part.json"
    tmp.write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf8"
    )
    tmp.replace(out / "review.json")


def submit(plan, out, video, *, compat=False):
    travel.require_complete(travel.issues(plan, compat))
    validate(plan, video)
    record = dict(
        version=secrets.token_hex(6),
        aspect=plan["aspect"],
        visual=visual_hash(plan),
        video=file_hash(video),
        state="pending",
    )
    target = out / "animatic.mp4"
    if video != target:
        video.replace(target)
    save(out, record)
    print(f"待确认 {record['version']} · {plan['aspect']} · {target.resolve()}\n{WAIT}")


def current(plan, out):
    path = out / "review.json"
    video = out / "animatic.mp4"
    if not path.is_file() or not video.is_file():
        raise ValueError(
            "缺少整片有声彩色动态分镜，请先运行 render.py animatic 并交给用户看片。"
        )
    record = json.loads(path.read_text(encoding="utf8"))
    if not isinstance(record, dict) or not record.get("version"):
        raise ValueError("分镜记录无效，请重新提交。")
    if (
        record.get("aspect") != plan["aspect"]
        or record.get("visual") != visual_hash(plan)
        or record.get("video") != file_hash(video)
    ):
        raise ValueError(
            "故事、镜头、动作、画幅或视频已变化，请重新生成整片分镜并交给用户确认。"
        )
    return record


def require(plan, out):
    record = current(plan, out)
    if record.get("state") != "approved" or record.get("checks") != list(CHECKS):
        raise ValueError(f"分镜 {record['version']} 待确认。{WAIT}")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    for name, help_text in [
        ("audit", "生成本画幅六项文旅自审表，不更改分镜确认状态"),
        ("status", "查看当前画幅的分镜版本和状态"),
        ("submit", "登记外部工具生成的整片 build/animatic.mp4，重置确认"),
        ("revise", "按反馈修改前撤销本版确认，保留视频"),
        ("approve", "仅在用户看过并明确同意后记录该版确认"),
        ("require", "在其他精渲脚本开头检查本版是否已确认"),
    ]:
        cmd = actions.add_parser(name, help=help_text)
        cmd.add_argument("folder", type=Path)
        add_aspect(cmd)
        if name in ("audit", "submit"):
            travel.add_legacy(cmd)
        if name == "approve":
            cmd.add_argument("--version", required=True)
            for check in CHECKS:
                cmd.add_argument("--" + check, action="store_true", required=True)
    args = parser.parse_args()
    plan, rows = load(args.folder)
    plan, out = layout(args.folder, plan, args.aspect)
    path = out / "animatic.mp4"
    if args.action in ("audit", "submit"):
        travel.audit(plan, rows, out, compat=args.legacy)
        if args.action == "audit":
            return
    if args.action == "submit":
        return submit(plan, out, path, compat=args.legacy)
    if args.action == "revise":
        (out / "review.json").unlink(missing_ok=True)
        print("已撤销本版记录。请按反馈修改并重新生成全片分镜。")
        return
    if args.action == "approve":
        record = current(plan, out)
        if args.version != record["version"] or record.get("state") != "pending":
            raise ValueError("请核对用户看到的分镜版本与当前待确认版本。")
        record.update(
            state="approved",
            checks=list(CHECKS),
            approved_at=datetime.now(timezone.utc).isoformat(),
        )
        save(out, record)
    if args.action == "status":
        record = current(plan, out)
        if record.get("state") == "pending":
            print(
                f"待确认 {record['version']} · {plan['aspect']} · {path.resolve()}\n{WAIT}"
            )
            return
    record = require(plan, out)
    print(
        f"故事、镜头、动作已确认 {record['version']} · {plan['aspect']} · {path.resolve()}"
    )


if __name__ == "__main__":
    guard(main)
