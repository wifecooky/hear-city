"""Build a portable skill offline. Only verify-remote reads GitHub. No publishing."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
import zipfile

SKILL = Path(__file__).resolve().parents[1]
ROOT_FILES = {"README.md", "SKILL.md", "requirements.txt", "agents/openai.yaml"}
TYPES = {
    "scripts": {".py"},
    "tests": {".py"},
    "references": {".md"},
    "examples": {".py", ".json", ".jsonl", ".md"},
}
PRIVATE = re.compile(
    rb"(?:/(?:Users|home|private/var|var/folders)/[^/\s]+/|[a-zA-Z]:[\\/]Users[\\/])"
    rb"|(?:github_pat_|gh[pousr]_)[a-zA-Z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    rb"|(?:api[_-]?key|access[_-]?token|password)\s*[:=]\s*[\"'][^\"'\s]{8,}",
    re.I,
)


def payload(root):
    """Use the skill layout as an allowlist. Drop unneeded files, fail on private content."""
    root = root.resolve(strict=True)
    files = {}
    for file in sorted(root.rglob("*")):
        rel = file.relative_to(root)
        name = rel.as_posix()
        if any(
            part.startswith(".")
            or part in {"__pycache__", "build", "tmp", "dist", "outputs"}
            for part in rel.parts
        ):
            continue
        if file.is_symlink():
            raise ValueError(f"请检查符号链接 {name}")
        if not file.is_file() or file.name.startswith(("tmp_", "temp_")):
            continue
        if (
            name not in ROOT_FILES
            and name != "examples/porcelain.wav"
            and file.suffix not in TYPES.get(rel.parts[0], set())
        ):
            continue
        data = file.read_bytes()
        if PRIVATE.search(data):
            raise ValueError(f"检测到私人路径或凭证，请清理 {name}")
        files[f"hear-city/{name}"] = data
    for name in ROOT_FILES | {
        "scripts/story.py",
        "scripts/travel.py",
        "scripts/visitor.py",
        "scripts/review.py",
        "scripts/release.py",
        "scripts/audit_common.py",
        "scripts/typography.py",
        "scripts/scene_check.py",
        "scripts/frame_audit.py",
        "scripts/audio_audit.py",
        "scripts/reproduce.py",
        "references/audits.md",
        "examples/tokyo/README.md",
        "examples/tokyo/typography.json",
        "examples/tokyo/lantern.py",
        "examples/tokyo/scene.json",
        "examples/tokyo/sync.json",
        "examples/film.json",
        "examples/harbin/film.json",
        "examples/porcelain.wav",
    }:
        if "hear-city/" + name not in files:
            raise ValueError(f"缺少 {name}")
    return files


def tag_for(files):
    match = re.search(
        r'^  version: "(\d+\.\d+\.\d+)"$', files["hear-city/SKILL.md"].decode(), re.M
    )
    if not match:
        raise ValueError("请检查 SKILL.md 中的版本号")
    return "hear-city-v" + match[1]


def compare(files, other, label):
    changed = [
        s for s in sorted(files.keys() | other.keys()) if files.get(s) != other.get(s)
    ]
    if changed:
        raise ValueError(f"{label} 与源码不一致，涉及 {', '.join(changed[:8])}")


def readme_links(path, root):
    """Check relative Markdown links, HTML image paths and local headings."""
    text = path.read_text(encoding="utf8")
    text = re.sub(r"^```.*?^```[^\n]*", "", text, flags=re.S | re.M)
    targets = re.findall(r"\]\(([^)\n]+)\)", text) + re.findall(
        r'(?:src|href)="([^"]+)"', text
    )
    count = 0
    for url in targets:
        parts = urlsplit(url)
        if parts.scheme in ("http", "https") and parts.hostname:
            continue
        dest = (
            (path.parent / unquote(parts.path)).resolve()
            if parts.path
            else path.resolve()
        )
        if (
            parts.scheme
            or parts.netloc
            or not dest.is_relative_to(root.resolve())
            or not dest.exists()
        ):
            raise ValueError(f"{path.name} 的本地链接无效 {url}")
        if parts.fragment:
            doc = dest / "README.md" if dest.is_dir() else dest
            body = doc.read_text(encoding="utf8")
            ids = set(re.findall(r'(?:id|name)="([^"]+)"', body))
            for title in re.findall(r"^#{1,6} +(.+)$", body, re.M):
                ids.add(re.sub(r"[^\w -]", "", title.lower().strip()).replace(" ", "-"))
            if unquote(parts.fragment) not in ids:
                raise ValueError(f"{path.name} 找不到锚点 {url}")
        count += 1
    return count


def examples(root):
    """Run the same entry points as a reader, leaving the original projects untouched."""
    script = root / "scripts/story.py"

    def run(*args):
        subprocess.run(
            [sys.executable, "-B", "-S", script, *args],
            check=True,
            stdout=subprocess.DEVNULL,
        )

    with TemporaryDirectory() as folder:
        p = Path(folder) / "harbin"
        p.mkdir()
        src = root / "examples/harbin"
        (p / "film.json").write_bytes((src / "film.json").read_bytes())
        run("pitch", p)
        run("plan", p)
        for name in ("游客视角.md", "文旅自审.md"):
            if (p / "build" / name).read_bytes() != (src / name).read_bytes():
                raise ValueError(f"哈尔滨示例无法复现 {name}")
        subprocess.run(
            [
                sys.executable,
                "-B",
                "-S",
                root / "scripts/scene_check.py",
                root / "examples/tokyo/scene.json",
                "--strict",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        example = Path(folder) / "porcelain"
        run("init", example, "--example")
        run("plan", example)
        run("plan", example, "--portrait")
        for prefix in ("", "9x16"):
            tl = json.loads(
                (example / "build" / prefix / "timeline.json").read_text(
                    encoding="utf8"
                )
            )
            if tl["shots"][-1]["end"] != 3120 or tl["aspect"] != (
                "9:16" if prefix else "16:9"
            ):
                raise ValueError("景德镇示例画幅或帧数不一致")


def preflight(repo, installed):
    files = payload(SKILL)
    compare(files, payload(installed), "本地安装版")
    compare(files, payload(repo / "skills/hear-city"), "仓库版")
    count = readme_links(repo / "README.md", repo)
    for name in files:
        if name.endswith(".md"):
            count += readme_links(SKILL.parent / name, SKILL)
    print(
        f"源码、安装目录、仓库共 {len(files)} 个文件一致。核对了 {count} 个本地链接。"
    )
    return files


def manifest(path):
    return (
        hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.name + "\n"
    ).encode()


def verify(folder, files):
    archive = folder / (tag_for(files) + ".zip")
    if (folder / "SHA256SUMS").read_bytes() != manifest(archive):
        raise ValueError("SHA-256 校验失败")
    with zipfile.ZipFile(archive) as z:
        if sorted(z.namelist()) != sorted(files):
            raise ValueError("压缩包的文件清单不一致")
        compare(files, {name: z.read(name) for name in files}, "压缩包")
        with TemporaryDirectory() as d:
            # Only local, byte-for-byte matched package contents reach the example runner.
            z.extractall(d)
            examples(Path(d) / "hear-city")
    print(
        f"{archive.name} 校验通过，已复现哈尔滨自审表和景德镇双画幅策划，复核了东京场景采样。"
    )


def build(folder, files):
    folder.parent.mkdir(parents=True, exist_ok=True)
    if folder.exists() or folder.is_symlink():
        raise ValueError("保留原目录，请选新的 --out 或改用 check")
    with TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp) / "ready"
        stage.mkdir()
        archive = stage / (tag_for(files) + ".zip")
        with zipfile.ZipFile(archive, "x") as z:
            for name, data in sorted(files.items()):
                info = zipfile.ZipInfo(name)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(
                    info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9
                )
        (stage / "SHA256SUMS").write_bytes(manifest(archive))
        verify(stage, files)
        stage.rename(folder)
    print(folder.resolve())


def release_links(repo, github):
    """Check this repository's release URLs without downloading every film."""
    prefix = f"https://github.com/{github}/releases/"
    readme = (repo / "README.md").read_text(encoding="utf8")
    links = set(re.findall(re.escape(prefix) + r"(?:tag|download)/[^)\s\"#]+", readme))
    if not links:
        return
    pages = json.loads(
        subprocess.run(
            [
                "gh",
                "api",
                f"repos/{github}/releases?per_page=100",
                "--paginate",
                "--slurp",
            ],
            check=True,
            capture_output=True,
            timeout=90,
        ).stdout
    )
    published = set()
    for page in pages:
        for item in page:
            if not item["draft"]:
                published.add(item["html_url"])
                published.update(
                    asset["browser_download_url"]
                    for asset in item["assets"]
                    if asset["state"] == "uploaded"
                )
    broken = sorted(links - published)
    if broken:
        raise ValueError("仓库 README 中的发行链接未找到 " + ", ".join(broken))
    print(f"已核对 README 中的 {len(links)} 个本仓库发行页和附件链接。")


def remote(folder, tag, github, film):
    """Read a fixed skill release and compare with the trusted local package."""
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", github) or github.startswith("-"):
        raise ValueError("请用 owner/repo 指定仓库")
    if not re.fullmatch(r"hear-city-v\d+\.\d+\.\d+", tag):
        raise ValueError("只允许校验 Skill 标签")

    def gh(*args):
        return subprocess.run(
            ["gh", "release", *args, "--repo", github],
            check=True,
            capture_output=True,
            timeout=90,
        ).stdout

    latest = json.loads(gh("view", "--json", "tagName"))["tagName"]
    if latest.startswith("hear-city-") or (film and latest != film):
        raise ValueError(f"请复核最新影片标签，当前为 {latest}")
    with TemporaryDirectory() as d:
        names = ("SHA256SUMS", tag + ".zip")
        gh("download", tag, "--dir", d, "--pattern", names[0], "--pattern", names[1])
        for name in names:
            if (Path(d) / name).read_bytes() != (folder / name).read_bytes():
                raise ValueError(f"远端 {name} 与本地校验结果不符")
    print(f"{tag} 已下载，SHA-256 和原包一致。最新影片仍为 {latest}。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", required=True, type=Path, help="本地仓库根目录")
    common.add_argument(
        "--installed", type=Path, default=Path.home() / ".agents/skills/hear-city"
    )
    common.add_argument("--out", type=Path, required=True, help="版本交付目录")
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("build", parents=[common], help="离线检查并打包到新目录")
    actions.add_parser("check", parents=[common], help="离线复核已有包、文档和示例")
    fetch = actions.add_parser(
        "verify-remote", parents=[common], help="仅在授权发布后联网下载核验"
    )
    fetch.add_argument("--github", required=True, help="owner/repo")
    fetch.add_argument("--film-tag", required=True, help="发布前记录的最新影片标签")
    args = parser.parse_args()
    files = preflight(args.repo, args.installed)
    if args.action == "build":
        return build(args.out, files)
    verify(args.out, files)
    if args.action == "verify-remote":
        remote(args.out, tag_for(files), args.github, args.film_tag)
        release_links(args.repo, args.github)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, zipfile.BadZipFile, subprocess.SubprocessError) as e:
        raise SystemExit(f"未完成　{e}") from None
