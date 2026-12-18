"""Local integration checks for native portrait artwork and release files."""

import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest
from review_fixture import accept_fixture

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import framing
import media
import pack
import story

S = Path(story.__file__).parent


def run(script, *args):
    return sp.check_output([sys.executable, "-B", S / script, *args], text=True)


def dimensions(path):
    stream = media.streams(path)[0]
    return stream["width"], stream["height"]


class PortraitTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.p = Path(folder.name) / "双画幅 片段"
        self.b = self.p / "build"

    def test_landscape_default_and_invalid_aspect(self):
        run("story.py", "init", self.p, "--city", "重庆")
        plan = json.loads((self.p / "film.json").read_text())
        self.assertEqual(plan["aspect"], "16:9")
        plan.pop("aspect")
        legacy, output = framing.layout(self.p, plan)
        self.assertEqual((legacy["canvas"], output), ((1600, 900), self.b))
        with self.assertRaises(ValueError):
            story.start(self.p / "bad", "重庆", aspect="4:3")
        self.assertFalse((self.p / "bad").exists())
        plan.update(motif="到站铃", experience="看江", aspect="1:1")
        with self.assertRaisesRegex(ValueError, "aspect"):
            story.timeline(plan)

    def test_alternate_build_preserves_original(self):
        run("story.py", "init", self.p, "--example")
        run("story.py", "plan", self.p)
        run("render.py", "board", self.p, "--shot", "rim")
        saved = {
            path: pack.digest(path)
            for path in (
                self.p / "film.json",
                self.b / "timeline.json",
                self.b / "board-rim.mp4",
            )
        }
        run("story.py", "plan", self.p, "--aspect", "9:16")
        run("render.py", "board", self.p, "--portrait", "--shot", "rim")
        alt = self.b / "9x16"
        self.assertEqual(dimensions(self.b / "board-rim.mp4"), (960, 540))
        self.assertEqual(dimensions(alt / "board-rim.mp4"), (540, 960))
        self.assertEqual(
            json.loads((alt / "timeline.json").read_text())["canvas"], [900, 1600]
        )
        self.assertEqual(
            (alt / "Suno-Styles.txt").read_bytes(),
            (self.b / "Suno-Styles.txt").read_bytes(),
        )
        for path, before in saved.items():
            self.assertEqual(pack.digest(path), before)

    def test_native_portrait_mix_review_and_pack(self):
        p, b = self.p, self.b
        run("story.py", "init", p, "--example", "--portrait")
        plan, _ = story.load(p)
        self.assertEqual(plan["aspect"], "9:16")
        plan.update(shots=plan["shots"][:2], duration=2)
        plan["visitor"]["highlight"] = "rim"
        for row in plan["shots"]:
            row.update(
                seconds=1,
                events=[dict(file="porcelain.wav", at=0.15, speed=2.5, db=-16)],
            )
        (p / "film.json").write_text(json.dumps(plan), encoding="utf8")
        art = p / "porcelain.py"
        run("story.py", "plan", p)
        for mode in ("board", "covers"):
            run("render.py", mode, p, "--art", art)
        run("cues.py", p, "--board")
        run("render.py", "animatic", p, "--art", art)
        accept_fixture(p)
        run("render.py", "master", p, "--art", art)
        self.assertEqual(dimensions(b / "audition.mp4"), (540, 960))
        for name, shape in (
            ("profile", (1080, 1440)),
            ("share", (1440, 1080)),
            ("portrait", (1080, 1920)),
        ):
            pack.cover(b / (name + ".jpg"), shape)
        master = b / "master.mp4"
        self.assertEqual(dimensions(master), (1080, 1920))
        with self.assertRaisesRegex(ValueError, "16:9"):
            media.picture(master, False, aspect="16:9")
        tracks = b / "tracks.json"
        tracks.write_text(
            json.dumps(
                dict(
                    fps=48,
                    tracks=[
                        dict(
                            kind="contact",
                            name="rim",
                            first=40,
                            samples=[[1, 1, 1, 1]] * 9,
                        )
                    ],
                )
            )
        )
        run(
            "continuity.py",
            p,
            "--tracks",
            tracks,
            "--video",
            master,
            "--clips",
            b / "review",
        )
        clips = list((b / "review").glob("*.mp4"))
        self.assertEqual(len(clips), 2)
        self.assertTrue(all(dimensions(f) == (540, 960) for f in clips))
        music = []
        for hz in (220, 330):
            sound = p / "audio" / f"{hz}.wav"
            sp.run(
                [
                    *media.FF,
                    "-f",
                    "lavfi",
                    "-i",
                    f"sine=frequency={hz}:sample_rate=48000:duration=2",
                    "-af",
                    "afade=t=in:d=0.1,afade=t=out:st=1.5:d=0.5",
                    "-ac",
                    "2",
                    sound,
                ],
                check=True,
            )
            music.append(sound)
        out = p / "exports" / "v1"
        run(
            "mix.py",
            "--picture",
            master,
            "--fx",
            b / "effects.wav",
            "--a",
            music[0],
            "--b",
            music[1],
            "--lite",
            "--out",
            out,
        )
        for edge in (1080, 720):
            a = out / f"A-{edge}p48.mp4"
            other = out / f"B-{edge}p48.mp4"
            report = json.loads(run("verify.py", a, "--project", p, "--other", other))
            for movie in report["movies"]:
                self.assertEqual(movie["aspect"], "9:16")
                self.assertEqual(movie["frames"], 96)
                self.assertEqual(
                    (movie["width"], movie["height"]), framing.size("9:16", edge)
                )
        video = out / "B-1080p48.mp4"
        r = json.loads(run("recheck.py", p, master, video, "--strict"))
        self.assertEqual((r["width"], r["height"], r["differences"]), (1080, 1920, []))
        dest = p / "pack"
        run(
            "pack.py",
            "--video",
            video,
            "--title",
            "竖屏测试",
            "--seconds",
            "2",
            "--profile",
            b / "profile.jpg",
            "--share",
            b / "share.jpg",
            "--poster",
            b / "portrait.jpg",
            "--out",
            dest,
        )
        self.assertEqual(
            pack.digest(dest / "04-竖屏封面-9x16.jpg"), pack.digest(b / "portrait.jpg")
        )
        self.assertEqual(len((dest / "SHA256SUMS").read_text().splitlines()), 4)
        self.assertIn("1080 × 1920", (dest / "发布核对单.md").read_text())


if __name__ == "__main__":
    unittest.main()
