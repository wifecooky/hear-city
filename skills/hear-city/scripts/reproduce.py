"""Check a committed film from a clean export. No release, fetch or workflow execution."""

import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from audit_common import inside, label, parser, read, run
from release import readme_links


def digest(path):
    h = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def verify_file(path, expected):
    if digest(path) != label(expected).lower():
        raise ValueError(f"SHA-256 不匹配 {path.name}")


def checksums(manifest):
    entries = {}
    for line in manifest.read_text(encoding="utf8").splitlines():
        match = re.fullmatch(r"([a-fA-F0-9]{64}) [ *](.+)", line)
        if not match:
            raise ValueError("SHA256SUMS 格式不正确")
        expected, name = match.groups()
        if name in entries:
            raise ValueError(f"校验条目重复 {name}")
        verify_file(inside(manifest.parent, name), expected)
        entries[name] = expected
    if not entries:
        raise ValueError("校验表为空")
    return entries


def sources(root, manifest):
    data = read(inside(root, manifest))
    if not isinstance(data, dict) or not data:
        raise ValueError("需要按编号保存的素材清单")
    for row in data.values():
        for key in ("source", "license"):
            if label(row[key]).lower() in {
                "unknown",
                "todo",
                "待确认",
                "未知",
                "待补",
                "tbd",
            }:
                raise ValueError(f"{key} 尚未确认")
        verify_file(inside(root, row["file"]), row["sha256"])
    return len(data)


def export(repo, root, archive):
    git = ["git", "-C", str(repo.resolve(strict=True))]
    commit = sp.check_output(git + ["rev-parse", "--verify", "HEAD"], text=True).strip()
    tree = sp.check_output(git + ["ls-tree", "-r", "-z", "--full-tree", commit])
    modes = {}
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        info, f = entry.split(b"\t", 1)
        mode = info.split()[0]
        if mode not in (b"100644", b"100755"):
            raise ValueError(f"请单独检查链接或子模块 {os.fsdecode(f)}")
        modes[os.fsdecode(f)] = mode
    sp.run(git + ["archive", "--format=zip", "-o", str(archive), commit], check=True)
    with ZipFile(archive) as z:
        for f in z.infolist():
            if f.is_dir():
                continue
            dest = root / f.filename
            if f.filename not in modes or not dest.resolve().is_relative_to(
                root.resolve()
            ):
                raise ValueError(f"异常归档路径 {f.filename}")
            dest.parent.mkdir(exist_ok=True, parents=True)
            with z.open(f) as src, dest.open("xb") as out:
                shutil.copyfileobj(src, out)
            if modes[f.filename] == b"100755":
                dest.chmod(0o755)
    return commit


def audit(args):
    if args.command == [] or (args.command and not args.compare):
        raise ValueError("--run 需指定命令和至少一对 --compare 新产物 仓内样例")
    result = dict(review=[], readmes={}, sources={}, rebuilt={}, downloads={})
    if args.checksums:
        result["downloads"] = checksums(args.checksums.resolve(strict=True))
    with TemporaryDirectory() as folder:
        root = Path(folder) / "snapshot"
        root.mkdir()
        result["commit"] = export(args.repo, root, root.parent / "snapshot.zip")
        for name in args.readme or ["README.md"]:
            result["readmes"][name] = readme_links(inside(root, name), root)
        for manifest in args.sources:
            result["sources"][manifest] = sources(root, manifest)
        for name in args.require:
            inside(root, name)
        result["required"] = args.require
        expected = {}
        for output, ref in args.compare:
            path = Path(output)
            if (
                path.is_absolute()
                or ".." in path.parts
                or (root / path).exists()
                or output in expected
            ):
                raise ValueError(f"需要仓内未生成的新路径 {output}")
            expected[output] = digest(inside(root, ref))
        if args.command:
            env = dict(
                PATH=os.environ["PATH"],
                HOME=folder,
                TMPDIR=folder,
                LANG="en_US.UTF-8",
                PYTHONDONTWRITEBYTECODE="1",
            )
            sp.run(args.command, cwd=root, env=env, stdout=sys.stderr, check=True)
        elif expected:
            raise ValueError("--compare 需要显式 --run 命令")
        for output, sha in expected.items():
            verify_file(inside(root, output), sha)
            result["rebuilt"][output] = sha
    return result


if __name__ == "__main__":
    cli = parser(
        "仅核对 Git HEAD 干净副本。只有显式 --run 才运行受信任的本地重建命令。"
    )
    cli.add_argument("repo", type=Path)
    cli.add_argument("--readme", action="append", default=[])
    cli.add_argument("--sources", action="append", default=[])
    cli.add_argument("--require", action="append", default=[])
    cli.add_argument("--checksums", type=Path)
    cli.add_argument(
        "--compare",
        nargs=2,
        action="append",
        default=[],
        metavar=("OUTPUT", "REFERENCE"),
    )
    cli.add_argument("--run", dest="command", nargs=argparse.REMAINDER)
    run(cli, audit)
