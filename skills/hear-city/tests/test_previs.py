"""Small end-to-end whitebox, layer, style and fallback tests, entirely local."""

import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest
from review_fixture import accept_fixture
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ink
import media
from render import surface
from layercache import Layers


ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"


class Previs(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.p = Path(folder.name)
        self.cache = self.p / "cache"
        self.b = self.p / "build"
        self.dir = ROOT / "examples" / "gestures"
        self.plan = json.loads((self.dir / "film.json").read_text())
        self.plan.update(
            duration=0.5,
            shots=[dict(self.plan["shots"][0], seconds=0.5, style_at=[0, 0.5, 1])],
        )
        self.save()

    def save(self):
        (self.p / "film.json").write_text(json.dumps(self.plan))

    def render(self, mode, *args):
        return sp.check_output(
            [
                sys.executable,
                "-B",
                S / "render.py",
                mode,
                self.p,
                "--art",
                self.dir / "study.py",
                *args,
            ],
            text=True,
        )

    def test_single_layer_invalidation(self):
        def stats():
            return json.loads(
                self.render("whitebox", "--cache", self.cache).splitlines()[0]
            )

        self.assertEqual(stats()["gesture.draw"], 6)
        first = (self.b / "whitebox.mp4").read_bytes()
        self.assertEqual(stats(), {"gesture.hit": 6, "paper.hit": 6, "label.hit": 6})
        self.assertEqual((self.b / "whitebox.mp4").read_bytes(), first)
        self.plan["shots"][0]["view"] = "换字幕"
        self.save()
        self.assertEqual(
            stats(), {"gesture.hit": 6, "paper.hit": 6, "label.draw": 1, "label.hit": 5}
        )
        self.assertNotEqual((self.b / "whitebox.mp4").read_bytes(), first)

    def test_dimensions_and_sound(self):
        self.render(
            "whitebox", "--portrait", "--audio", ROOT / "examples" / "porcelain.wav"
        )
        tracks = media.streams(self.b / "9x16" / "whitebox.mp4")
        self.assertEqual([s["codec_type"] for s in tracks], ["video", "audio"])
        v = tracks[0]
        self.assertEqual(
            (v["width"], v["height"], v["nb_frames"], v["r_frame_rate"]),
            (360, 640, "6", "12/1"),
        )
        self.assertAlmostEqual(float(tracks[1]["duration"]), 0.5, places=2)
        self.assertFalse((self.b / "9x16/review.json").exists())
        self.render(
            "animatic",
            "--legacy",
            "--cache",
            self.cache,
            "--audio",
            ROOT / "examples" / "porcelain.wav",
        )
        accept_fixture(self.p)
        self.render("style")
        self.assertEqual(len(list(self.b.glob("style-*.png"))), 3)
        self.assertFalse((self.b / "master.mp4").exists())
        self.render("rig")
        v = media.streams(self.b / "rig.mp4")[0]
        self.assertEqual((v["width"], v["height"], v["nb_frames"]), (1280, 720, "24"))

    def test_colored_story(self):
        p = self.p / "story"

        def cli(module, *args):
            sp.check_call([sys.executable, "-B", module, *args], stdout=sp.DEVNULL)

        cli(S / "story.py", "init", p, "--example")
        cli(p / "porcelain_guide.py")
        cli(
            S / "render.py",
            "animatic",
            p,
            "--shot",
            "brush",
            "--art",
            p / "porcelain_story.py",
            "--audio",
            p / "build/guide.wav",
        )
        v, a = media.streams(p / "build/animatic-brush.mp4")
        self.assertEqual(
            (v["width"], v["height"], v["r_frame_rate"], v["nb_frames"]),
            (1280, 720, "24/1", "168"),
        )
        self.assertAlmostEqual(float(a["duration"]), 7, places=2)
        self.assertFalse((p / "build/whitebox.mp4").exists())

    def test_portrait_story_dispatch(self):
        f = self.p / "two_cameras.py"
        f.write_text(
            "from ink import rect\ndef draw_animatic(*args): raise AssertionError('wrong camera')\ndef draw_animatic_portrait(*args): rect(0,0,900,1600,'c95b39')\n"
        )
        sp.check_call(
            [
                sys.executable,
                "-B",
                S / "render.py",
                "animatic",
                self.p,
                "--shot",
                "sugar",
                "--portrait",
                "--art",
                f,
            ],
            stdout=sp.DEVNULL,
        )
        self.assertFalse((self.b / "9x16/review.json").exists())
        v = media.streams(self.b / "9x16/animatic-sugar.mp4")[0]
        self.assertEqual((v["width"], v["height"], v["nb_frames"]), (720, 1280, "12"))

    def test_missing_whitebox_never_draws_finished_art(self):
        f = self.p / "art.py"
        f.write_text('def draw(*args): raise AssertionError("reached full art")')
        result = sp.run(
            [sys.executable, "-B", S / "render.py", "whitebox", self.p, "--art", f],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("draw_whitebox", result.stderr)
        self.assertFalse((self.b / "whitebox.mp4").exists())

    def test_dependencies_and_restore(self):
        buf, surf = surface(64, 36, 0.04, None)
        original = ink.C
        dep = self.p / "dependency"
        for value, expected in (("v1", "draw"), ("v1", "hit"), ("v2", "draw")):
            dep.write_text(value)
            layers = Layers(self.cache, 64, 36, 1600, 48, "whitebox")
            layers.paint(
                "hand", 2, {}, lambda: ink.dot(50, 50, 25, "aabbcc"), sources=[dep]
            )
            self.assertEqual(layers.stats["hand." + expected], 1)

        def fail():
            raise RuntimeError("stop")

        with self.assertRaises(RuntimeError):
            layers.paint("other", 3, {}, fail)
        self.assertIs(ink.C, original)

    def test_glyphs(self):
        class Face:
            def __init__(self, missing):
                self.missing = missing

            def unicharToGlyph(self, code):
                return int(chr(code) not in self.missing)

        with patch.dict(ink.fonts, dict(brush=Face("·@"), text=Face("@"))):
            ink.glyph_runs.cache_clear()
            self.addCleanup(ink.glyph_runs.cache_clear)
            self.assertEqual(
                ink.glyph_runs("成都·浣花溪", True),
                (("brush", "成都"), ("text", "·"), ("brush", "浣花溪")),
            )
            with self.assertRaisesRegex(ValueError, "U\\+0040"):
                ink.glyph_runs("缺@字")
