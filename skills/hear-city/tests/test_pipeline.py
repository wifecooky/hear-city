"""Run locally with python3 -m unittest discover -s tests. No network or real accounts."""

import contextlib
from datetime import datetime, timezone
from pathlib import Path
import io
import json
import sys
import tempfile
import unittest
from review_fixture import accept_fixture
from unittest.mock import patch
import subprocess as sp

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import story
import pack
import media
from cues import stem
from verify import compare

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"


def sample():
    return json.loads((ROOT / "examples/film.json").read_text(encoding="utf8"))


class FilmTest(unittest.TestCase):
    def test_time_and_prompts(self):
        p = sample()
        rows = story.timeline(p)
        self.assertEqual((rows[0]["first"], rows[-1]["end"]), (0, 3120))
        self.assertTrue(all(a["end"] == b["first"] for a, b in zip(rows, rows[1:])))
        self.assertIn("57.00s", story.styles(p, rows))
        p["shots"][0]["seconds"] = 4.18
        p["shots"][-1]["seconds"] = 7.82
        rows = story.timeline(p)
        self.assertEqual(rows[-1]["end"], 3120)
        self.assertIn("57.19s", story.styles(p, rows))

    def test_invalid_plans(self):
        for changes in (
            {"seconds": -1},
            {"seconds": 5},
            {"id": "wheel"},
            {"view": ""},
            {"id": "../x"},
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                p = sample()
                p["shots"][0].update(changes)
                story.timeline(p)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "保留"
            path.mkdir()
            with self.assertRaises(ValueError):
                story.start(path, "不替换")
            with self.assertRaises(ValueError), media.stage(path):
                self.fail("覆盖旧包")
            target = Path(d) / "new"
            with self.assertRaises(RuntimeError), media.stage(target) as root:
                (root / "temp").write_text("partial")
                raise RuntimeError("测试中止")
            self.assertFalse(target.exists())

    def test_timezones(self):
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        times = pack.convert_time(
            "2026-12-17 19:30", "Asia/Shanghai", "Asia/Tokyo", now
        )
        self.assertIn("20:30 +0900", times[1])
        self.assertIn(
            "12-18",
            pack.convert_time("2026-12-17 23:45", "Asia/Shanghai", "Asia/Tokyo", now)[
                1
            ],
        )
        for text in ("2025-12-17 19:30", "2026-03-08 02:30", "2026-11-01 01:30"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                pack.convert_time(text, "America/New_York", "Asia/Tokyo", now)

    def test_same_audio_or_wrong_picture(self):
        a = dict(frames=3120, fps=48, video_sha256="picture", pcm_sha256="musicA")
        with self.assertRaises(ValueError):
            compare(a, a)
        with self.assertRaises(ValueError):
            compare(a, dict(a, video_sha256="new", pcm_sha256="musicB"))
        self.assertIn("相同", compare(a, dict(a, pcm_sha256="musicB")))

    def test_swapped_covers(self):
        with patch.object(
            pack,
            "streams",
            return_value=[dict(codec_name="mjpeg", width=1440, height=1080)],
        ):
            with self.assertRaises(ValueError):
                pack.cover(Path("wrong.jpg"), (1080, 1440))

    def test_sample_accurate_event(self):
        with (
            tempfile.TemporaryDirectory() as d,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            path = Path(d) / "测试 短片"
            story.start(path, None, example=True)
            p, rows = story.load(path)
            rows = rows[:1]
            rows[0]["events"] = [dict(file="porcelain.wav", at=1)]
            x = stem(path, p, rows)
            self.assertEqual(x.shape, (192000, 2))
            self.assertTrue((x[:48000] == 0).all())
            self.assertGreater(float(np.max(abs(x[48000:]))), 0.05)
            rows[0]["events"][0]["at"] = 3.9
            with self.assertRaises(ValueError):
                stem(path, p, rows)
            with self.assertRaises(ValueError):
                media.pcm(path / "audio" / "porcelain.wav", 4)

    def test_short_render_and_mux(self):
        with (
            tempfile.TemporaryDirectory() as d,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            folder = Path(d) / "片 段"
            story.start(folder, None, example=True)

            def run(name, *argv):
                sp.run(
                    [sys.executable, "-B", S / name, *argv], check=True, stdout=sp.PIPE
                )

            plan = sample()
            plan.update(shots=plan["shots"][:1], duration=4)
            plan["visitor"]["highlight"] = "rim"
            plan["shots"][0]["events"] = [dict(file="porcelain.wav", at=0.3, db=-13)]
            (folder / "film.json").write_text(json.dumps(plan))
            art = folder / "porcelain.py"
            run("story.py", "plan", folder)
            run("cues.py", folder)
            run("render.py", "animatic", folder, "--art", folder / "porcelain_story.py")
            accept_fixture(folder)
            run("render.py", "master", folder, "--art", art)
            run("render.py", "covers", folder, "--art", art)
            b = folder / "build"
            out = folder / "exports" / "test"
            music = folder / "audio" / "guide.wav"
            sp.run(
                [
                    *media.FF,
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=frequency=330:sample_rate=48000:duration=4",
                    "-af",
                    "afade=t=in:d=0.15,afade=t=out:st=3.25:d=0.75",
                    "-ac",
                    "2",
                    music,
                ],
                check=True,
            )
            run(
                "mix.py",
                "--picture",
                b / "master.mp4",
                "--fx",
                b / "effects.wav",
                "--a",
                music,
                "--out",
                out,
            )
            video = out / "A-1080p48.mp4"
            self.assertEqual(media.picture(video, True, 48, 4)["frames"], 192)
            run(
                "pack.py",
                "--video",
                video,
                "--profile",
                b / "profile.jpg",
                "--share",
                b / "share.jpg",
                "--out",
                folder / "pack",
                "--title",
                "测试",
                "--seconds",
                "4",
            )
            self.assertEqual(
                pack.digest(video), pack.digest(folder / "pack" / "01-正片.mp4")
            )
            self.assertIn("未指定时间", (folder / "pack" / "发布核对单.md").read_text())
            proof = media.streams(folder / "pack" / "复核" / "双封面缩略图.png")[0]
            self.assertEqual((proof["width"], proof["height"]), (468, 264))
            self.assertNotIn("缩略图", (folder / "pack" / "SHA256SUMS").read_text())


if __name__ == "__main__":
    unittest.main()
