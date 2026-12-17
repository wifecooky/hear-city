"""Shot sequence and picture transitions, 48 fps."""

import json
from pathlib import Path
from album import *

story = json.loads(Path("build/timeline.json").read_text())["shots"]
assert story[-1]["end"] == 3840
SCENES = (
    intro,
    lift,
    tight,
    retreat,
    spoil,
    oops,
    follow,
    imp.guardians,
    corner,
    find,
    ascent,
    reveal,
    empty,
    waitfor,
    guest,
    album,
)
pads = [0, 0.23, 0, 0, 0, 0, 0.104, 0, 0.167, 0.167, 0.23, 0.083, 0.25, 0, 0, 0]


def frame(t, grain=True):
    i = max(j for j, r in enumerate(story) if t >= r["first"] / 48 - pads[j])

    def shot(j):
        return f.frame(SCENES[j], t - story[j]["first"] / 48)

    u = t - story[i]["first"] / 48
    if pads[i] and u < pads[i]:
        a = shot(i - 1)
        b = shot(i)
        f.fx.join(
            f.ptr(a), f.ptr(b), a.shape[1], a.shape[0], f.fl(0.5 + 0.5 * u / pads[i]), 0
        )
    else:
        a = shot(i)
    if grain:
        f.fx.printgrain(f.ptr(a), a.shape[1], a.shape[0], round(t * 48))
    if t >= 78.41:
        a[:, :, :3] = (a[:, :, :3] * (1 - E(t, 78.41, 79.958))).astype("uint8")
    return a
