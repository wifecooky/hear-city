"""Plan and audit local fixtures. A worksheet never signs off on a movie."""

from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import story
import travel

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"


class Travel(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name) / "一次旅行"
        self.b = self.p / "build"
        self.f = self.p / "film.json"
        self.sheet = self.b / "文旅自审.md"
        self.plan = json.loads((ROOT / "examples/film.json").read_text())
        self.p.mkdir()

    def save(self):
        self.f.write_text(json.dumps(self.plan, ensure_ascii=False))

    def cli(self, script, action, *args, error=None):
        result = sp.run(
            [sys.executable, "-B", S / script, action, self.p, *args],
            text=True,
            capture_output=True,
        )
        if error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        return result.stdout

    def test_new_project_and_missing_answers(self):
        new = self.p / "旅行"
        with redirect_stdout(io.StringIO()):
            story.start(new, "苏州", motif="船过桥洞的橹声")
        plan = json.loads((new / "film.json").read_text())
        self.assertFalse(travel.legacy(plan))
        self.assertIn("why", plan["shots"][0])
        self.assertIn("visit", plan["shots"][0])
        self.assertTrue(travel.issues(plan))
        self.plan["story"]["identity"] = self.plan["city"]
        self.plan["story"]["payoff"] = "待填……"
        for row in self.plan["shots"]:
            row.pop("visit")
        self.plan["shots"][2].pop("why")
        self.save()
        self.cli("story.py", "plan", error="story.identity")
        report = self.sheet.read_text()
        for field in ["story.payoff", "shape", "why", "visit"]:
            self.assertIn(field, report)
        self.assertFalse((self.b / "timeline.json").exists())

    def test_report_follows_frames_and_aspect(self):
        self.plan["shots"][0].update(seconds=4.18, why="A | B\n新行")
        self.plan["shots"][-1]["seconds"] = 7.82
        self.save()
        self.cli("story.py", "plan")
        primary = self.sheet.read_bytes()
        self.cli("review.py", "audit", "--portrait")
        alt = (self.b / "9x16" / self.sheet.name).read_text()
        self.assertEqual(primary, self.sheet.read_bytes())
        self.assertIn("9:16", alt)
        self.assertIn("A \\| B 新行", alt)
        self.assertIn(f"{round(4.18 * 48) / 48:g}–", alt)
        self.assertIn(self.plan["story"]["payoff"], alt)
        self.assertIn(self.plan["shots"][1]["visit"], alt)
        self.assertIn(self.plan["shots"][2]["sound"], alt)
        self.assertFalse(list(self.b.rglob("review.json")))

    def test_list_like_edit_warns_without_approving(self):
        for row, place in zip(self.plan["shots"], ("广场", "老街", "公园")):
            row.update(why=place, visit=place, view=place)
        self.plan["shots"][3]["why"] = self.plan["shots"][2]["cut"]
        self.plan["shots"][4]["why"] = self.plan["shots"][3]["why"]
        self.save()
        stdout = self.cli("review.py", "audit")
        for tag in ("rim", "wheel", "shape → brush", "brush → kiln"):
            self.assertIn(tag, stdout)
        self.assertFalse((self.b / "review.json").exists())

    def test_incomplete_draft_stops_before_animation_or_external_submission(self):
        self.plan["shots"][2]["why"] = "..."
        self.save()
        sentinel = self.p / "untouched.py"
        sentinel.write_text("raise AssertionError('drawing loaded too soon')")
        self.cli("render.py", "animatic", "--art", sentinel, error="shape")
        self.cli("review.py", "submit", error="shape")
        self.assertFalse((self.b / "animatic.mp4").exists())
        self.assertFalse((self.b / "review.json").exists())

    def test_legacy_keeps_timeline_and_source(self):
        self.plan.pop("story")
        for row in self.plan["shots"]:
            del row["why"], row["visit"]
        self.save()
        before = self.f.read_bytes()
        self.cli("story.py", "plan")
        self.cli("review.py", "audit")
        self.assertEqual(before, self.f.read_bytes())
        timeline = json.loads((self.b / "timeline.json").read_text())
        self.assertNotIn("story", timeline)
        self.assertEqual(timeline["shots"][-1]["end"], 3120)
        self.assertIn(self.plan["shots"][3]["view"], self.sheet.read_text())
        self.assertFalse((self.b / "review.json").exists())
