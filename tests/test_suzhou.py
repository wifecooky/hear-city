"""Contact constraints in model space, independent of the moving camera."""

import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src/suzhou"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/hear-city/scripts"))

from walk import wrist, foot, track, phase
from course import oar, route
from aperture import radius, sightline


class Motion(unittest.TestCase):
    def test_support(self):
        for frame in range(10 * 48, 17 * 48):
            t = frame / 48
            support = 0
            for leg in (0, 1):
                x, y, a, h = foot(t, leg)
                angle = math.radians(a)
                pivot = 32 if a >= 0 else -12
                height = y + pivot * math.sin(angle)
                self.assertAlmostEqual(696 + 4 * leg - height, h)
                if h < 1e-7:
                    support += 1
                    step = min(6 - leg, 2 * math.floor((phase(t) - leg) / 2) + leg)
                    self.assertAlmostEqual(
                        x + pivot * math.cos(angle), track(step) + pivot, places=5
                    )
            self.assertGreaterEqual(support, 1)

    def test_grip(self):
        for frame in range(10 * 48, 17 * 48):
            hx, hy, rot, fx, fy = wrist(frame / 48)
            a = math.radians(rot)
            self.assertAlmostEqual(math.hypot(fx - hx, fy - hy), 76)
            self.assertAlmostEqual((fx - hx) * math.cos(a) + (fy - hy) * math.sin(a), 0)

    def test_scull(self):
        for frame in range(66 * 48):
            ph, pin, hand, end, wet, tip = oar(frame / 48)
            self.assertGreater(hand[0], pin[0])
            self.assertLess(tip[0], pin[0])
            self.assertLess(tip[2], 0)
            self.assertAlmostEqual(wet[2], 0)
            for j in range(2):
                self.assertAlmostEqual(
                    (wet[j] - pin[j]) * (hand[2] - pin[2]), -pin[2] * (hand[j] - pin[j])
                )

    def test_fan(self):
        for frame in range(15 * 48, 22 * 48):
            t = frame / 48
            self.assertGreater(radius(t + 1 / 48), radius(t))
            (x, y, s, tx, ty), (a, b, r, rot) = sightline(t)
            _, _, _, fx, fy = wrist(t)
            self.assertAlmostEqual(a, tx + (fx - x) * s)
            self.assertAlmostEqual(b, ty + (fy - y) * s)
            self.assertAlmostEqual(r, s * 46)

    def test_arch_clearance(self):
        for night, origin in [(False, 0), (True, 45.08)]:
            for frame in range(48 * 9):
                b = route(origin + frame / 48, night)
                stern = b.screen(-300, 0, 0)
                if stern[1] < 489:
                    for u in range(-300, 301, 60):
                        for v in [-81, 81]:
                            x, y = b.screen(u, v, 193)
                            self.assertLess(
                                ((x - 800) / 192) ** 2 + ((y - 489) / 137) ** 2, 1.0
                            )


if __name__ == "__main__":
    unittest.main()
