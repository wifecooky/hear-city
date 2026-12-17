"""Tiny local masters with a one-frame spill across a cut."""

import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import recheck
from media import FF, streams


class RecheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.root = Path(folder.name)
        shots = [
            dict(id=s, view=s, cut=s, sound=s, seconds=1)
            for s in ("train", "steps", "pot")
        ]
        plan = dict(
            city="山城",
            title="过江",
            motif="铃",
            experience="走",
            fps=24,
            duration=3,
            shots=shots,
        )
        (cls.root / "film.json").write_text(json.dumps(plan))
        cls.before, cls.after = cls.root / "a.mp4", cls.root / "b.mp4"
        for file, enabled in [(cls.before, "0"), (cls.after, "between(n,23,24)")]:
            sp.run(
                [
                    *FF,
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=red:s=1280x720:r=24:d=3",
                    "-vf",
                    f"drawbox=w=100:h=60:c=blue:t=fill:enable='{enabled}'",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-g",
                    "1",
                    "-crf",
                    "0",
                    "-pix_fmt",
                    "yuv420p",
                    file,
                ],
                check=True,
            )

    def test_exact_edges_and_clips(self):
        r = recheck.compare(self.root, self.before, self.after, ["steps"])
        self.assertEqual(
            [(d["shot"], d["first"], d["count"]) for d in r["differences"]],
            [("train", 23, 1), ("steps", 24, 1)],
        )
        self.assertEqual([d["frame"] for d in r["review"]], [23])
        self.assertEqual([d["frame"] for d in r["cuts"]], [24, 48])
        out = self.root / "clips"
        recheck.clips(self.before, self.after, r, out)
        for side in ("before", "after"):
            rows = json.loads((out / side / "index.json").read_text())
            self.assertEqual(
                [(i["first"], i["end"]) for i in rows], [(0, 48)] * 2 + [(24, 72)] * 2
            )
            self.assertEqual(len(streams(out / side / rows[0]["file"])), 1)

    def test_declared_overlap_and_unrendered_shot(self):
        r = recheck.compare(
            self.root, self.before, self.after, ["train", "steps", "pot"]
        )
        self.assertEqual([d["shot"] for d in r["review"]], ["pot"])
        self.assertEqual([c["frame"] for c in r["cuts"]], [24, 48])
        with self.assertRaises(ValueError):
            recheck.compare(self.root, self.before, self.after, ["typo"])

    def test_reproduction_and_strict_mode(self):
        r = recheck.compare(self.root, self.before, self.before, [])
        self.assertEqual(r["differences"], [])
        self.assertEqual(r["review"], [])
        proc = sp.run(
            [
                sys.executable,
                "-B",
                recheck.__file__,
                self.root,
                self.before,
                self.after,
                "--shot",
                "steps",
                "--strict",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 2, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["review"][0]["shot"], "train")


if __name__ == "__main__":
    unittest.main()
