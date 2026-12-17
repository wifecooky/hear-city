"""Trajectory regressions without rendering the animation or contacting any service."""

from pathlib import Path
import json
import subprocess as sp
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import continuity
from media import FF, streams


def assess(kind, samples, **options):
    row = dict(name="镜头", kind=kind, samples=samples, first=48, **options)
    return continuity.analyse(dict(fps=48, tracks=[row]), 48, 144)["tracks"][0]


class ContinuityTest(unittest.TestCase):
    def test_bow_leads_turn(self):
        track = [
            [0, 0, 3, 0, -3, 0, 1],
            [1, 0, 4, 3, -2, -3, 1],
            [2, 1, 2, 4, 2, -2, 1],
            [2, 2, 2, 5, 2, -1, 1],
        ]
        self.assertEqual(assess("travel", track)["review"], [])

    def test_side_slip_and_reverse(self):
        for dx, dy, angle in ((0, 1, 90), (-1, 0, 180)):
            s = [
                [i * dx, i * dy, i * dx + 2, i * dy, i * dx - 2, i * dy, 1]
                for i in range(12)
            ]
            issue = assess("travel", s)["review"][0]
            self.assertEqual((issue["frame"], issue["value"]), (49, angle))

    def test_emergence(self):
        r = assess(
            "travel", [[i, 0, i + 2, 0, i - 2, 0, int(i >= 4)] for i in range(12)]
        )
        self.assertEqual(r["review"][0]["frame"], 52)

    def test_joint(self):
        r = assess("contact", [[1, 0, 1, 0], [20, 5, 20, 5], [20, 5, 24, 8]])
        self.assertEqual(r["review"][0]["value"], 5)

    def test_shoe_between_endpoints(self):
        # Heel and toe both clear the stairs but the sole hits the upper edge.
        stairs = [(0, 10, 10), (10, 20, 20)]
        shoe = [(5, 8), (15, 18)]
        for points in (shoe, shoe[::-1]):
            self.assertEqual(continuity.tread_clearance(points, stairs), -3)
        self.assertEqual(
            continuity.tread_clearance([(6, 9), (7, 10), (8, 8)], stairs), 0
        )
        self.assertEqual(continuity.tread_clearance([(3, 6), (3, 9)], stairs), 1)

    def test_clearance_in_flight_and_penetration(self):
        rows = [[0], [7], [4], [-0.1]]
        self.assertFalse(assess("clearance", rows, tolerance=0.1)["review"])
        issue = assess("clearance", rows)["review"][0]
        self.assertEqual((issue["frame"], issue["value"]), (51, 0.1))

    def test_missing_or_invalid_stair_geometry(self):
        for stairs in ([], [(1, 3, 5)], [(0, 2, 5), (3, 5, 7)], [(0, 4, float("nan"))]):
            with self.assertRaises(ValueError):
                continuity.tread_clearance([(0, 2), (4, 3)], stairs)
        with self.assertRaises(ValueError):
            assess("clearance", [[0]] * 3, tolerance=-1)

    def test_aligned_match(self):
        rows = [[10 + i, 15, 36 + i, 1 - i / 24, i / 24] for i in range(25)]
        self.assertFalse(assess("match", rows, expand=True)["review"])

    def test_blank_pause_reverse_and_jump(self):
        rows = [[10, 12, 46, 0, 0] for _ in range(28)]
        rows.append([82, 20, 41, 0, 1])
        checks = {a["check"] for a in assess("match", rows, expand=True)["review"]}
        for k in [
            "推镜停顿秒数",
            "半径步长变化",
            "中心步长变化",
            "转场内容缺口",
            "推镜中半径回退",
        ]:
            self.assertIn(k, checks)

    def test_invalid_coverage_and_range(self):
        for arr in (
            [[0, 3, 6, 0, 2]] * 3,
            [[0, 0, 4, 1, 0]] * 97,
            [[1, 0, float("nan"), 0, 1]] * 3,
            [],
        ):
            with self.assertRaises(ValueError):
                assess("match", arr)
        with self.assertRaises(ValueError):
            continuity.analyse({"fps": 24, "tracks": []}, 48, 144)
        with self.assertRaises(ValueError):
            assess("travel", [[0, 0, 0, 0, 0, 0, 1]] * 6)

    def test_excerpts_keep_frames(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            movie = path / "clip.mp4"
            sp.run(
                [
                    *FF,
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=red:s=1280x720:r=24:d=2",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    movie,
                ],
                check=True,
            )
            report = {
                "fps": 24,
                "frames": 48,
                "tracks": [dict(first=16, end=25, name="转场")],
            }
            continuity.excerpts(movie, report, path / "clips")
            rows = json.loads((path / "clips/index.json").read_text())
            self.assertEqual(len(rows), 2)
            for i, row in enumerate(rows):
                meta = streams(path / "clips" / row["file"])[0]
                self.assertEqual(int(meta["nb_frames"]), 33)
                self.assertAlmostEqual(float(meta["duration"]), 33 * (i + 1) / 24)
            with self.assertRaises(ValueError):
                continuity.excerpts(movie, report, path / "clips")


if __name__ == "__main__":
    unittest.main()
