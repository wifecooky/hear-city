"""Contact proof rendered directly from the time-coded scene functions."""

import sys
import numpy as np
import skia as sk
from render import surface
from story import load
import art
import water

from locations import BUILD, PROJECT, REPO

plan, rows = load(PROJECT)
times = list(map(float, sys.argv[1:]))
w = 704
h = w * 9 // 16
cols = min(2, len(times))
out = np.empty((((len(times) + cols - 1) // cols) * h, w * cols, 4), np.uint8)
out[:] = 255
for i, t in enumerate(times):
    r = next(r for r in rows if r["first"] <= t * 48 < r["end"])
    buf, s = surface(w, h, w / 1600, REPO / "assets/fonts")
    water.screen = buf
    art.draw(plan, r, (t * 48 - r["first"]) / (r["end"] - r["first"]), t)
    s.getCanvas().flush()
    water.finish(round(t * 48))
    a, b = (i // cols) * h, (i % cols) * w
    out[a : a + h, b : b + w] = buf
img = sk.Image.fromarray(out, colorType=sk.ColorType.kRGBA_8888_ColorType)
img.save(str(BUILD / "proof.jpg"), sk.EncodedImageFormat.kJPEG, 96)
