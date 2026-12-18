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
        self.plan.pop("visitor")
        for row in self.plan["shots"]:
            del row["why"], row["visit"]
            row.pop("themes", None)
            row.pop("stop", None)
        self.save()
        before = self.f.read_bytes()
        for command, mode in (
            ("story.py", "plan"),
            ("review.py", "audit"),
            ("review.py", "submit"),
            ("render.py", "animatic"),
        ):
            self.cli(command, mode, error="story、why 和 visit")
        self.assertFalse((self.b / "review.json").exists())
        self.cli("story.py", "plan", "--legacy")
        self.cli("review.py", "audit", "--legacy")
        self.assertEqual(before, self.f.read_bytes())
        timeline = json.loads((self.b / "timeline.json").read_text())
        self.assertNotIn("story", timeline)
        self.assertEqual(timeline["shots"][-1]["end"], 3120)
        self.assertIn(self.plan["shots"][3]["view"], self.sheet.read_text())
        self.assertFalse((self.b / "review.json").exists())

    def test_pitch_before_timing_or_art(self):
        self.plan.pop("shots")
        self.plan.pop("duration")
        self.save()
        self.cli("story.py", "pitch", "--portrait")
        pitch = (self.b / "9x16/游客视角.md").read_text()
        self.assertIn(self.plan["visitor"]["reason"], pitch)
        self.assertIn(self.plan["visitor"]["first_time"], pitch)
        self.plan["visitor"]["first_time"] = "待填"
        self.save()
        self.cli("story.py", "pitch", error="visitor.first_time")
        self.assertFalse(list(self.b.rglob("review.json")))

    def test_legacy_flag_cannot_skip_new_fields(self):
        self.plan.pop("story")
        for row in self.plan["shots"]:
            del row["why"], row["visit"]
        self.save()
        self.cli("story.py", "plan", "--legacy", error="去掉 --legacy")
        self.cli("review.py", "submit", "--legacy", error="去掉 --legacy")

    def test_replaying_v220_still_requires_the_original_story(self):
        self.plan.pop("visitor")
        for row in self.plan["shots"]:
            row.pop("themes", None)
            row.pop("stop", None)
        self.save()
        self.cli("story.py", "plan", error="visitor.reason")
        self.cli("story.py", "plan", "--legacy")
        self.plan["shots"][0].pop("why")
        self.save()
        self.cli("story.py", "plan", "--legacy", error="rim 缺少 why")

    def test_brief_highlight_warns_without_blocking(self):
        self.plan["visitor"]["highlight"] = "rim"
        for duration, warn in ((1.98, True), (2, False)):
            with self.subTest(duration=duration):
                self.plan["shots"][0]["seconds"] = duration
                self.plan["shots"][-1]["seconds"] = 12 - duration
                self.save()
                output = self.cli("story.py", "plan")
                self.assertEqual("短于两秒" in output, warn)
                self.assertTrue((self.b / "timeline.json").is_file())

    def test_route_and_highlight(self):
        self.save()
        self.cli("story.py", "plan")
        sheet = self.sheet.read_text()
        self.assertIn("41–49 秒 · market", sheet)
        self.assertIn(self.plan["shots"][1]["stop"]["jump"], sheet)
        self.assertIn("市井生活", sheet)
        self.assertIn("未选自然风光", sheet)
        self.plan["visitor"]["highlight"] = "unknown"
        stop = self.plan["shots"][1]["stop"]
        stop.update({"from": "错误起点", "season": "秋", "via": "", "jump": ""})
        self.save()
        self.cli("review.py", "audit", error="visitor.highlight")
        for message in ("stop.from", "stop.via", "stop.jump"):
            self.assertIn(message, self.sheet.read_text())

    def test_backwards_clock_and_selective_coverage(self):
        for r in self.plan["shots"]:
            r.pop("themes", None)
        self.assertTrue(any("themes" in msg for msg in travel.issues(self.plan)))
        self.plan["shots"][0]["themes"] = ["市井生活"]
        self.assertFalse(travel.issues(self.plan))
        self.plan["shots"][5]["stop"]["jump"] = ""
        self.assertTrue(any("stop.jump" in msg for msg in travel.issues(self.plan)))
        self.plan["shots"][5]["stop"]["jump"] = "转到另一天早上"
        self.assertFalse(travel.issues(self.plan))
