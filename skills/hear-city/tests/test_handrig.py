"""Offline joint, screen coverage, error injection and city-transfer tests."""

from dataclasses import replace
from math import dist
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples/gestures"))
import handrig as h
import poses
import audit


class Hands(unittest.TestCase):
    def setUp(self):
        self.handle = h.Handle.upright((90, 28), 0, 2.825, 72, 17)
        self.pose = h.solve((0, 0), self.handle)

    def test_perturb_actual_prop(self):
        self.assertLess(max(h.errors(self.pose, self.handle).values()), 1e-8)
        for x, y in ((94, 28), (90, 31)):
            observed = h.Handle.upright((x, y), 0, 2.825, 72, 17)
            result = h.errors(self.pose, observed)
            self.assertAlmostEqual(result["contact"], x - 90)
            self.assertAlmostEqual(result["slip"], y - 28)
        self.assertGreater(
            h.errors(self.pose, replace(self.handle, radius=4))["contact"], 1
        )
        self.assertGreater(
            h.errors(replace(self.pose, elbow=(0, 0)), self.handle)["bone"], 70
        )

    def test_hand_handedness_and_radius(self):
        left = h.solve((180, 0), self.handle, side=-1, bend=-1)
        self.assertEqual(len(self.pose.joints), 21)
        for a, b in zip(self.pose.joints, left.joints):
            self.assertAlmostEqual(a[0] + b[0], 180)
            self.assertEqual(a[1:], b[1:])
        larger = h.solve((0, 0), replace(self.handle, radius=4))
        self.assertGreater(
            dist(larger.wrist, self.handle.center),
            dist(self.pose.wrist, self.handle.center),
        )
        self.assertLess(larger.joints[4][2], 0)
        self.assertGreater(larger.joints[6][2], 0)
        closed = h.solve((0, 0), self.handle, pressure=1)
        self.assertNotEqual(closed.joints[8], self.pose.joints[8])
        self.assertEqual(closed.joints[6], self.pose.joints[6])

    def test_invalid_pose(self):
        for kw in (
            dict(side=0),
            dict(bend=0),
            dict(kind="mystery"),
            dict(lengths=(10, 15)),
            dict(pressure=-0.01),
            dict(scale=0),
        ):
            with self.assertRaises(ValueError):
                h.solve((0, 0), self.handle, **kw)
        for kw in (
            dict(station=1),
            dict(radius=0),
            dict(radius=200),
            dict(bottom=self.handle.top),
        ):
            with self.assertRaises(ValueError):
                h.solve((0, 0), replace(self.handle, **kw))
        with self.assertRaises(ValueError):
            h.errors(replace(self.pose, joints=self.pose.joints[:-1]), self.handle)
        with self.assertRaises(ValueError):
            h.solve_scull(((0, 0), (4, 0)), self.handle, self.handle.center)

    def test_two_cities(self):
        stats = audit.run()
        self.assertEqual(sum(d["frames"] for d in stats.values()), 864)
        self.assertEqual(sum(d["poses"] for d in stats.values()), 1056)
        for name, d in stats.items():
            with self.subTest(name):
                self.assertLess(d["max"]["elbow_step"], 2.0)
                self.assertLess(d["max"]["tilt"], 56.0)
                self.assertGreaterEqual(d["minimum_alpha"], 250)
        self.assertEqual(
            poses.frame("tea", 69)[0][0].kind, poses.frame("silk", 87)[0][0].kind
        )
        for n in range(192):
            (far, shaft), (near, rope) = poses.frame("oar", n)
            self.assertLess(dist(far.handle.center, rope.top), 0.0001)
            self.assertGreater(dist(far.handle.center, near.handle.center), 12)
