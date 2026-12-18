"""Local approval lifecycle, using only temporary synthetic clips and feedback."""

import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest
import wave

from review_fixture import accept_fixture

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"
AUDIO = ROOT / "examples/porcelain.wav"
ART = """from ink import rect
def draw_animatic(plan, row, u, t):
    rect(0, 0, 1600, 1600, 'eeeeee')
    rect(200+300*u, 300, 150, 120, 'c85d16')
"""


class Review(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.p = Path(folder.name)
        self.b = self.p / "build"
        self.file = self.p / "film.json"
        self.art = self.p / "study.py"
        self.art.write_text(ART)
        self.plan = json.loads((ROOT / "examples/film.json").read_text())
        self.plan.update(duration=0.5, shots=[dict(self.plan["shots"][0], seconds=0.5)])
        self.plan["visitor"]["highlight"] = "rim"
        self.save()

    def save(self):
        self.file.write_text(json.dumps(self.plan))

    def cli(self, action, *args, error=None):
        script = (
            "render.py" if action in ("animatic", "master", "style") else "review.py"
        )
        r = sp.run(
            [sys.executable, "-B", S / script, action, self.p, *args],
            capture_output=True,
            text=True,
        )
        if error is None:
            self.assertEqual(r.returncode, 0, r.stderr)
        else:
            self.assertNotEqual(r.returncode, 0)
            self.assertIn(error, r.stderr)
        return r.stdout

    def preview(self):
        self.cli("animatic", "--art", self.art, "--audio", AUDIO)
        return json.loads((self.b / "review.json").read_text())["version"]

    def test_no_early_render_even_single_shot_or_cache(self):
        sentinel = self.p / "unread.py"
        sentinel.write_text("raise AssertionError('loaded artwork before approval')")
        self.cli("master", "--art", sentinel, error="缺少整片")
        version = self.preview()
        self.assertIn(version, self.cli("status"))
        self.cli("style", "--art", sentinel, "--shot", "rim", error="待确认")
        self.cli(
            "master", "--art", sentinel, "--cache", self.p / "cache", error="待确认"
        )
        self.cli(
            "approve", "--version", version, "--story", "--shots", error="--motion"
        )
        self.cli(
            "approve",
            "--version",
            "old",
            "--story",
            "--shots",
            "--motion",
            error="版本",
        )
        self.cli("require", error="待确认")
        self.assertFalse((self.b / "master.mp4").exists())

    def test_revisions_and_framing(self):
        previous = self.preview()
        accept_fixture(self.p)
        self.cli("require", "--portrait", error="缺少整片")
        self.plan.update(music="Revised instrumental arrangement")
        self.plan["shots"][0].update(cue="piano enters", style_at=[0, 1])
        self.save()
        self.assertIn(previous, self.cli("require"))
        for key in ("cut", "view", "motion"):
            row = self.plan["shots"][0]
            self.plan["shots"][0] = dict(row, **{key: "修改过的走位"})
            self.save()
            self.cli("require", error="已变化")
            self.plan["shots"][0] = row
        self.save()
        with (self.b / "animatic.mp4").open("ab") as f:
            f.write(b"changed")
        self.cli("require", error="已变化")
        version = self.preview()
        self.assertNotEqual(previous, version)
        self.cli("require", error="待确认")
        self.cli(
            "approve",
            "--version",
            previous,
            "--story",
            "--shots",
            "--motion",
            error="版本",
        )
        accept_fixture(self.p)
        self.cli("revise")
        self.cli("require", error="缺少整片")
        self.assertTrue((self.b / "animatic.mp4").is_file())
        self.assertIn("待确认", self.cli("submit"))
        self.cli("require", error="待确认")

    def test_audit_preserves_approval_and_story_changes_need_review(self):
        version = self.preview()
        record = self.b / "review.json"
        pending = record.read_bytes()
        self.cli("audit")
        self.assertEqual(record.read_bytes(), pending)
        self.cli("require", error="待确认")
        accept_fixture(self.p)
        confirmed = record.read_bytes()
        self.cli("audit")
        self.assertEqual(record.read_bytes(), confirmed)
        self.assertIn(version, self.cli("require"))
        for obj, key in [
            (self.plan["story"], "logline"),
            (self.plan["shots"][0], "why"),
            (self.plan["shots"][0], "visit"),
        ]:
            old = obj[key]
            obj[key] = "另一段旅程"
            self.save()
            self.cli("require", error="已变化")
            obj[key] = old

    def test_audio_color_and_motion(self):
        self.cli("animatic", "--art", self.art, error="需要声音")
        silent = self.p / "silent.wav"
        with wave.open(str(silent), "wb") as wav:
            wav.setparams((1, 2, 48000, 0, "NONE", "silence"))
            wav.writeframes(bytes(48000))
        self.cli("animatic", "--art", self.art, "--audio", silent, error="静音")
        for code, msg in (
            (ART.replace("c85d16", "232323"), "色彩"),
            (ART.replace("300*u", "0"), "静止"),
        ):
            self.art.write_text(code)
            self.cli("animatic", "--art", self.art, "--audio", AUDIO, error=msg)
        self.assertFalse((self.b / "review.json").exists())
        self.assertFalse((self.b / "animatic.mp4").exists())
