"""Check the returning bird's drawn silhouette, including wingtips and forked tail."""

from render import surface
import ink
from light import move, text
from homeflight import return_to_word, course, ALIGHT, LAST_X, LAST_Y
import numpy as np


def check(fonts, fps=48):
    scale = 0.8
    rgba, surf = surface(1280, 960, scale, fonts)
    free = []
    for i in range(round(1.9 * fps)):
        t = i / fps
        with move(0, 140), move(808, 484, 0.961, rot=-2 + 0.32 * t):
            ink.C.clear(0)
            for j, line in enumerate(["朱雀桥边野草花", "乌衣巷口夕阳斜"]):
                for k, c in enumerate(line):
                    text(c, 114 + k * 70, -158 + j * 71, 53, "5c5043", True, brush=True)
            for k, c in enumerate("旧时王谢堂前"):
                text(c, 102 + k * 73, 26, 72, "162535", True, 1, True)
            words = rgba[:, :, 3] > 25
            ink.C.clear(0)
            return_to_word(t)
            bird = rgba[:, :, 3] > 25
            assert not np.any(bird & words), ("bird touches poem", i)
            rows = bird.any(axis=1).nonzero()[0]
            if rows.size:
                free.append((900 - (rows[-1] + 1) / scale + 140, t))
    print("minimum lower clearance, timestamp", min(free))
    assert min(free)[0] > 0
    assert np.allclose(course(ALIGHT)[:2], (LAST_X, LAST_Y), atol=0.001)
