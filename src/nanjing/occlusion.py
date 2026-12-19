"""Compare actual wing mattes with and without the foreground eave, at the two frame rates."""

from pathlib import Path
import math
from render import surface
from light import *
from passage import swallow_position, doorwaybird
from swift import swallow
from paper import journal_pose


def wing_test(fps):
    fonts = Path(__file__).resolve().parents[2] / "assets/fonts"
    buf, surf = surface(454, 410, 1, fonts)
    track = []
    visible = []
    for i in range(5 * fps):
        t = i * 1.2 / fps
        x, y, s, ang, turn = swallow_position(t)
        assert s >= 0.15
        a = ang * pi / 180

        def sample(clipped):
            ink.C.clear(0)
            mag = min(5.0, 1.5 / s)
            with move(225 - x * mag, 201 - y * mag, mag):
                if clipped:
                    doorwaybird(t, swallow)
                else:
                    swallow(
                        x,
                        y,
                        s,
                        t / 1.2,
                        ang,
                        0.57 + 0.19 * sin(2 * t) - 0.29 * turn,
                        (0.54 + 0.22 * sin(4 * t)) * (1 - 0.57 * turn),
                        depth=turn,
                    )
            return float(buf[:, :, 3].sum())

        ratio = sample(True) / sample(False) if t > 4.2 else 1
        visible.append(ratio)
        # Entry edge in the unscaled view (the push starts only much later).
        scroll = 480 * e(t, -1, 5.4)
        enter = clamp((x + 1530 - scroll + 67 * s) / (189 * s))
        track.append(
            [
                x,
                y,
                x + 60 * s * cos(a),
                y + 60 * s * sin(a),
                x - 120 * s * cos(a),
                y - 120 * s * sin(a),
                enter * ratio,
            ]
        )
    last = max(i for i, v in enumerate(visible) if v > 0.005)
    assert last < fps * 4.55 and max(visible[last + 1 :]) < 0.005
    print(
        fps,
        "eave occludes swallow at",
        round(46 + (last + 1) / fps, 3),
        "last samples",
        [(last + j, round(visible[last + j], 2)) for j in range(-11, 2)],
    )
    return track


def insert_test(fps):
    frames = []
    for i in range(3 * fps):
        t = i / fps - 0.5
        x, y, s, sy, theta = journal_pose(t)
        sky = e(t, 1.62, 2.23)
        frames.append([x, y, 640 * s, 1 - sky, sky])
    return frames
