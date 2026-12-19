"""Measure the gap between opaque foreground pixels in the 48 fps dock shot."""

from pathlib import Path
import ink
from render import surface
from scipy.ndimage import distance_transform_edt
import journey
import numpy as np
import json

ROOT = Path(__file__).resolve().parents[2]
fonts = ROOT / "assets/fonts"


def measure():
    result = []
    # Record the very same calls that the film uses, omitting other layers.
    original_person, original_swallow = journey.person, journey.swallow
    for n in range(144):
        buf, surf = surface(1920, 1080, 1.2, fonts)
        masks = {}

        def capture(name, draw_one, *args):
            ink.C.clear(0)
            draw_one(*args)
            masks[name] = buf[:, :, 3].copy() > 40

        journey.person = lambda *a: capture("person", original_person, *a)
        journey.swallow = lambda *a: capture("swallow", original_swallow, *a)
        try:
            journey.dock(n / 48)
        finally:
            journey.person = original_person
            journey.swallow = original_swallow
        if "swallow" not in masks:
            continue
        a, b = masks["person"], masks["swallow"]
        if not b.any():
            continue
        x, y = np.flatnonzero(b.any(0)), np.flatnonzero(a.any(0))
        # Distance along x is a guaranteed lower bound when well clear.
        apart = max(x[0] - y[-1], y[0] - x[-1])
        if apart >= 48:
            continue
        crop = (slice(0, 440), slice(50, 948))
        gap = distance_transform_edt(~a[crop])[b[crop]].min()
        result.append(
            dict(
                frame=n + 432,
                time=round(9 + n / 48, 4),
                gap=round(float(gap), 3),
                overlap=int((a & b).sum()),
            )
        )
    q = min(result, key=lambda sample: sample["gap"])
    print("Closest approach", q)
    assert q["gap"] >= 6 and all(row["overlap"] == 0 for row in result)
    (ROOT / "build/nanjing/wing-clearance.json").write_text(
        json.dumps(result, indent=2)
    )


if __name__ == "__main__":
    measure()
