"""Shared CLI and input validation for read-only review reports."""

import argparse
import json
import math
from pathlib import Path
import subprocess


def parser(description):
    p = argparse.ArgumentParser(description=description)
    p.add_argument("--report", type=Path, help="另存 JSON，拒绝覆盖已有文件")
    p.add_argument("--strict", action="store_true", help="有待复看片段时也返回 2")
    return p


def number(value):
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
    ):
        raise ValueError(f"需要有限数值，收到 {value!r}")
    return value


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("需要非空文字")
    return value.strip()


def records(value):
    if not isinstance(value, list) or not value:
        raise ValueError("采样列表不能为空")
    return value


def frame_id(value):
    if type(value) is not int or value < 0:
        raise ValueError(f"需要从 0 开始的整数帧号，收到 {value}")
    return value


def read(path):
    return json.loads(Path(path).read_text(encoding="utf8"))


def inside(root, name):
    root = root.resolve(strict=True)
    path = Path(label(name))
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"需要目录内的相对路径 {name}")
    result = (root / path).resolve(strict=True)
    if not result.is_relative_to(root) or not result.is_file():
        raise ValueError(f"文件超出范围或不可用 {name}")
    return result


def run(cli, audit):
    args = cli.parse_args()
    try:
        if args.report and (args.report.exists() or args.report.is_symlink()):
            raise ValueError(f"不会覆盖已有报告 {args.report}")
        data = audit(args)
        flagged = len(data["review"])
        data.update(status="review" if flagged else "ok", review_count=flagged)
        body = json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False)
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            with args.report.open("x", encoding="utf8") as file:
                file.write(body + "\n")
            print(f"{args.report} · 待复看 {flagged} 项")
        else:
            print(body)
        if flagged and args.strict:
            raise SystemExit(2)
    except (
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        AttributeError,
        OSError,
        ArithmeticError,
        subprocess.CalledProcessError,
    ) as error:
        cli.error(str(error))
