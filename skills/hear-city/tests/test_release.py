"""Local archives, documentation and a simulated read-only release service."""

import contextlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import release


class Release(unittest.TestCase):
    def setUp(self):
        d = TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.temp = Path(d.name)
        self.files = release.payload(release.SKILL)
        self.tag = release.tag_for(self.files)
        self.out = self.temp / "bundle"
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def test_deterministic_portable_and_no_overwrite(self):
        release.build(self.out, self.files)
        second = self.temp / "another"
        release.build(second, self.files)
        self.assertEqual(
            (self.out / "SHA256SUMS").read_bytes(), (second / "SHA256SUMS").read_bytes()
        )
        with self.assertRaisesRegex(ValueError, "保留原目录"):
            release.build(self.out, self.files)
        (self.out / "SHA256SUMS").write_text("wrong")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            release.verify(self.out, self.files)

    def test_new_checksum_cannot_hide_extra_members(self):
        self.out.mkdir()
        archive = self.out / (self.tag + ".zip")
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("../untrusted", "test")
        (self.out / "SHA256SUMS").write_bytes(release.manifest(archive))
        with self.assertRaisesRegex(ValueError, "清单"):
            release.verify(self.out, self.files)
        self.assertFalse((self.temp / "untrusted").exists())

    def test_private_data_cache_symlinks_and_drift(self):
        p = self.temp / "local"
        shutil.copytree(
            release.SKILL,
            p,
            ignore=shutil.ignore_patterns(".ruff_cache", "__pycache__"),
        )
        for name in (
            ".env",
            "scripts/.scratch.py",
            "scripts/tmp_work.py",
            "examples/build/data.json",
            "scripts/__pycache__/x.pyc",
            "examples/raw.mp3",
        ):
            f = p / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("ignore")
        self.assertEqual(release.payload(p), self.files)
        file = p / "references/notes.md"
        for text in ("/" + "Users/" + "sample/private", "github_" + "pat_" + "a" * 30):
            file.write_text(text)
            with self.assertRaisesRegex(ValueError, "私人路径或凭证"):
                release.payload(p)
        file.write_text("extra")
        with self.assertRaisesRegex(ValueError, "notes.md"):
            release.compare(self.files, release.payload(p), "安装版")
        file.unlink()
        file.symlink_to(p / "README.md")
        with self.assertRaisesRegex(ValueError, "符号链接"):
            release.payload(p)

    def test_links_and_anchors(self):
        p = self.temp / "README.md"
        p.write_text("## 旅行示例\n[跳转](#旅行示例)\n")
        self.assertEqual(release.readme_links(p, self.temp), 1)
        for text in ("[坏链接](#missing)", "[链接](missing.md)", '<img src="bad.jpg">'):
            p.write_text(text)
            with self.assertRaises(ValueError):
                release.readme_links(p, self.temp)

    def test_published_links_require_uploaded_assets(self):
        prefix = "https://github.com/fixture/city/releases/"
        url = prefix + "download/v1/film.mp4"
        item = dict(
            draft=False,
            html_url=prefix + "tag/v1",
            assets=[dict(browser_download_url=url, state="uploaded")],
        )
        (self.temp / "README.md").write_text(
            f"[Video]({url}) [Release]({item['html_url']})"
        )
        with patch.object(release.subprocess, "run") as call:
            call.return_value.stdout = json.dumps([[item]])
            release.release_links(self.temp, "fixture/city")
            self.assertEqual(call.call_args.args[0][:2], ["gh", "api"])
            call.return_value.stdout = json.dumps([[dict(item, draft=True)]])
            with self.assertRaisesRegex(ValueError, "发行链接"):
                release.release_links(self.temp, "fixture/city")

    def test_stale_example_is_not_shipped(self):
        files = dict(self.files)
        files["hear-city/examples/harbin/游客视角.md"] = b"old"
        with self.assertRaisesRegex(ValueError, "无法复现"):
            release.build(self.out, files)
        self.assertFalse(self.out.exists())

    def test_only_download_skill_and_preserve_film(self):
        self.out.mkdir()
        files = ("SHA256SUMS", self.tag + ".zip")
        for name in files:
            (self.out / name).write_bytes(b"trusted")
        latest = "v1.11.0"
        corrupt = False

        def serve(cmd, **kwargs):
            self.assertEqual(cmd[:2], ["gh", "release"])
            self.assertEqual(cmd[-2:], ["--repo", "fixture/city"])
            if cmd[2] == "view":
                result = json.dumps({"tagName": latest}).encode()
            else:
                self.assertEqual(cmd[2:4], ["download", self.tag])
                folder = Path(cmd[cmd.index("--dir") + 1])
                for name in files:
                    (folder / name).write_bytes(
                        b"bad" if corrupt and name.endswith(".zip") else b"trusted"
                    )
                result = b""
            return subprocess.CompletedProcess(cmd, 0, result)

        def check():
            release.remote(self.out, self.tag, "fixture/city", "v1.11.0")

        with patch.object(release.subprocess, "run", side_effect=serve):
            check()
            corrupt = True
            with self.assertRaisesRegex(ValueError, "远端"):
                check()
            latest = self.tag
            with self.assertRaisesRegex(ValueError, "最新影片"):
                check()
            with self.assertRaisesRegex(ValueError, "Skill 标签"):
                release.remote(self.out, "v1.11.0", "fixture/city", "v1.11.0")
