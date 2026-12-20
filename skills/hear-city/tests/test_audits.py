"""Offline tests for review-only diagnostics and clean builds."""

from argparse import Namespace
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import audio_audit
import frame_audit
import reproduce
import scene_check
import typography
from media import RATE

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"


def kinds(report):
    return {r["kind"] for r in report["review"]}


class Temporary(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)


class Typography(Temporary):
    def test_font_group_fallback_drift(self):
        entries = [
            dict(
                lang="ja",
                role="牌匾",
                font="one",
                text="風雷",
                first=19,
                positions=[[1, 2, 1, 2], [11, 22, 11, 22]],
            ),
            dict(
                lang="ja",
                role="牌匾",
                font="two",
                text="舟町",
                first=45,
                positions=[[11, 22, 11, 22], [14, 22, 12, 22]],
            ),
            dict(lang="zh", role="牌匾", font="two", text="城"),
        ]
        for name in ["one", "two"]:
            (self.root / name).touch()
        with patch.object(typography, "skia") as sdk:
            face = sdk.Typeface.MakeFromFile.return_value
            face.unicharToGlyph.side_effect = lambda code: int(code != ord("町"))
            report = typography.check(dict(labels=entries), self.root)
            self.assertEqual(
                kinds(report), {"mixed_face", "missing_glyph", "anchor_drift"}
            )
            self.assertEqual(len(report["review"]), 3)
            self.assertEqual(report["review"][-1]["frame"], 46)
            self.assertEqual(report["labels"][2]["tracking"], "not_sampled")
            entries[0]["positions"][0][0] = float("nan")
            with self.assertRaises(ValueError):
                typography.check(dict(labels=entries), self.root)

    def test_no_font_escape(self):
        with self.assertRaises(ValueError):
            typography.check(
                dict(labels=[dict(text="字", role="题字", lang="zh", font="../x")]),
                self.root,
            )


class Scene(Temporary):
    def test_motion_and_cast(self):
        track = dict(first=9, name="入画", limit=1)
        data = dict(
            tracks=[
                dict(track, kind="join", samples=[[1, 2, 1, 2], [0, 0, 1, 2]]),
                dict(track, kind="step", samples=[[1, 0], [2, 0], [9, 0]]),
                dict(track, kind="detached", samples=[0, 0, 3]),
                dict(track, kind="clearance", samples=[4, 2, -1]),
            ],
            cast=[
                dict(
                    name="旅伴",
                    reference=dict(clip="红"),
                    poses=[dict(frame=4, actual=dict(clip="蓝"))],
                )
            ],
            street=[
                dict(
                    frame=5,
                    signs=[
                        dict(text="写真", box=[2, 3, 5, 7]),
                        dict(text="写真", box=[5, 6, 5, 7]),
                    ],
                )
            ],
        )
        r = scene_check.inspect(data)
        self.assertEqual(
            kinds(r),
            {
                "join",
                "clearance",
                "step",
                "detached",
                "identity",
                "repeat_sign",
                "overlap",
            },
        )
        self.assertEqual([x["frame"] for x in r["tracks"]], [10, 11, 11, 11])
        with self.assertRaises(ValueError):
            scene_check.inspect({})
        with self.assertRaises(ValueError):
            scene_check.inspect(
                dict(street=[dict(data["street"][0], frame=3120)]), ROOT / "examples"
            )

    def test_project_timing_and_no_fabricated_samples(self):
        report = scene_check.inspect(project=ROOT / "examples")
        self.assertEqual(report["frames"], 3120)
        self.assertEqual(report["geometry"], "not_sampled")
        self.assertEqual(sum(r["seconds"] for r in report["shots"]), 65)
        with patch.object(
            scene_check,
            "load",
            return_value=(
                {"fps": 24},
                [dict(id=str(i), first=i * 24, end=(i + 1) * 24) for i in range(4)],
            ),
        ):
            self.assertIn(
                "uniform_timing", kinds(scene_check.inspect(project=self.root))
            )

    def test_cli_strict_and_report_protection(self):
        target = self.root / "report.json"
        source = self.root / "sample.json"
        source.write_text(
            json.dumps(
                dict(
                    tracks=[
                        dict(kind="clearance", first=1, name="塔", samples=[0], limit=4)
                    ]
                )
            )
        )
        args = [
            sys.executable,
            "-B",
            "-S",
            S / "scene_check.py",
            source,
            "--report",
            target,
        ]
        bad = sp.run(args + ["--strict"], capture_output=True)
        self.assertEqual(bad.returncode, 2)
        body = target.read_bytes()
        self.assertEqual(json.loads(body)["review_count"], 1)
        self.assertEqual(sp.run(args, capture_output=True).returncode, 2)
        self.assertEqual(target.read_bytes(), body)


class Frames(Temporary):
    def test_flash_at_cut_and_hold(self):
        frames = np.full((45, 20, 30), 60, dtype=np.uint8)
        frames[20] = 200
        frames[21:] = 100
        times = np.arange(45) / 24
        times[32:] += 1 / 24
        result = frame_audit.scan(frames, times, 24, {20: "photo"})
        self.assertEqual(kinds(result), {"flash", "timestamp", "hold"})
        flash = next(r for r in result["review"] if r["kind"] == "flash")
        self.assertEqual(
            (flash["shot"], flash["frame"], flash["end"]), ("photo", 20, 21)
        )

    def test_local_jump_and_declared_cut(self):
        frames = np.full((20, 90, 160), 30, dtype=np.uint8)
        frames[10:, :30, :30] = 130
        at = np.arange(len(frames)) / 48
        self.assertEqual(kinds(frame_audit.scan(frames, at, 48)), {"jump"})
        self.assertEqual(kinds(frame_audit.scan(frames, at, 48, {10: "cut"})), set())
        with self.assertRaises(ValueError):
            frame_audit.scan(frames, at[:-1], 48)

    def test_actual_muted_portrait_decode(self):
        clip = self.root / "portrait.mp4"
        sp.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "testsrc2=s=90x160:r=24:d=1",
                "-an",
                "-c:v",
                "libx264",
                clip,
            ],
            check=True,
        )
        result = frame_audit.audit(Namespace(video=clip, project=None, cuts=[12]))
        self.assertEqual(
            (result["frames"], result["fps"], len(result["shots"])), (24, 24, 2)
        )
        self.assertNotIn("timestamp", kinds(result))


class Sound(Temporary):
    def test_delays_and_pan(self):
        events = [[1.0, 0.28, "快门", 0, "a.wav"], [2.32, 1, "花火", -0.6, "b.wav"]]
        sync = {
            "快门": {"targets": [dict(action=1.1, lead=0.1)]},
            "花火": {"targets": [dict(action=2, delay=0.32, pan=-0.61)]},
        }
        result = audio_audit.check(events, sync)
        self.assertEqual(kinds(result), set())
        self.assertEqual(result["stems"], "not_sampled")
        events[1][3] = 0.8
        events[0][0] = 1.12
        self.assertEqual(kinds(audio_audit.check(events, sync)), {"sync", "pan"})
        self.assertIn("count", kinds(audio_audit.check(events[:1], sync)))

    def test_repeated_sounds_and_masking(self):
        events = [dict(at=t, file="bell.wav") for t in (0.2, 0.5, 0.8)]
        self.assertEqual(kinds(audio_audit.check(events, {})), {"repeated_settings"})
        sync = {
            "bell.wav": dict(
                repeat_ok=True, targets=[dict(action=r["at"]) for r in events]
            )
        }
        music = np.full((RATE, 2), 0.2)
        result = audio_audit.check(events, sync, 1, (np.zeros_like(music), music))
        self.assertEqual(kinds(result), {"listen"})
        self.assertEqual(
            kinds(audio_audit.check(events, sync, 1, (music * 0.7, music))), set()
        )
        events[-1]["speed"] = 1.2
        self.assertEqual(kinds(audio_audit.check(events, {})), set())
        with self.assertRaises(ValueError):
            audio_audit.check(events, {}, 0.5)

    def test_project_clock(self):
        plan = json.loads((ROOT / "examples/film.json").read_text())
        for r in plan["shots"]:
            r.pop("events", None)
        plan["shots"][1]["events"] = [dict(file="boat.wav", at=0.125)]
        (self.root / "film.json").write_text(json.dumps(plan))
        raw, duration = audio_audit.events(self.root)
        self.assertEqual(raw[0]["at"], plan["shots"][0]["seconds"] + 0.125)
        self.assertEqual(duration, 65)


class Reproduce(Temporary):
    def test_source_license_hash_and_unsafe_manifest(self):
        sample = self.root / "audio.wav"
        sample.write_bytes(b"test")
        sha = reproduce.digest(sample)
        manifest = self.root / "SHA256SUMS"
        manifest.write_text(f"{sha}  audio.wav\n")
        self.assertEqual(reproduce.checksums(manifest), {"audio.wav": sha})
        data = dict(file=sample.name, source="field", license="CC0", sha256=sha)
        source = self.root / "sources.json"
        source.write_text(json.dumps({"1": data}))
        self.assertEqual(reproduce.sources(self.root, source.name), 1)
        for bad in [dict(data, license=""), dict(data, sha256="0" * 64)]:
            source.write_text(json.dumps({"1": bad}))
            with self.assertRaises(ValueError):
                reproduce.sources(self.root, source.name)
        for name in ["../sample", str(sample)]:
            manifest.write_text(f"{sha}  {name}\n")
            with self.assertRaises(ValueError):
                reproduce.checksums(manifest)

    def test_clean_head_ignores_worktree_and_checks_real_outputs(self):
        repo = self.root / "repo"
        repo.mkdir()

        def git(*args):
            sp.run(
                [
                    "git",
                    "-C",
                    repo,
                    "-c",
                    "user.name=Tester",
                    "-c",
                    "user.email=test@example.invalid",
                    "-c",
                    "core.hooksPath=" + os.devnull,
                    "-c",
                    "commit.gpgSign=false",
                    *args,
                ],
                env=dict(
                    os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1"
                ),
                check=True,
                capture_output=True,
            )

        git("init", "-q")
        (repo / "README.md").write_text("[ref](ref.txt)")
        (repo / "ref.txt").write_text("ok")
        git("add", "README.md", "ref.txt")
        git("commit", "-qm", "fixture")
        (repo / "README.md").write_text("[broken](missing.txt)")
        (repo / "out.txt").write_text("local")
        args = Namespace(
            repo=repo,
            readme=[],
            sources=[],
            require=[],
            checksums=None,
            compare=[("out.txt", "ref.txt")],
            command=[
                sys.executable,
                "-S",
                "-c",
                "from pathlib import Path; Path('out.txt').write_text('ok')",
            ],
        )
        self.assertIn("out.txt", reproduce.audit(args)["rebuilt"])
        self.assertEqual((repo / "out.txt").read_text(), "local")
        args.command[-1] = args.command[-1].replace("'ok'", "'bad'")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            reproduce.audit(args)
