"""Rebuild poses from camera-independent landmarks, with separate prop observations."""

import json
from functools import lru_cache
from math import dist, sin, cos, radians, atan2, degrees
from pathlib import Path
from handrig import Handle, solve, errors, solve_scull


@lru_cache
def samples(name):
    return [
        json.loads(row)
        for row in Path(__file__).with_name(name + ".jsonl").read_text().splitlines()
    ]


def visitor(name, row):
    sx, sy, x, y, r, fx, fy, p = row
    radius, start, end = {
        "silk": (16 * 46 / 250, 178 * 46 / 250, 479 * 46 / 250),
        "tea": (2.825, 4, 93),
        "sugar": (1.765, 5, 98),
    }[name]
    handle = Handle.upright((x, y), r, radius, 76 - start, end - 76)
    arm = solve(
        (sx, sy), handle, kind="pinch" if name == "sugar" else "wrap", pressure=p
    )
    # Use the independent object centre supplied to the city's draw callback.
    a = radians(r)

    def on_prop(d):
        return fx - d * sin(a), fy + d * cos(a)

    drawn = Handle(on_prop(start), on_prop(end), radius, 76 - start)
    return [(arm, drawn)]


def boat(row):
    x, y, hx, hy, px, py, rx, ry, ax, ay, wx, wy = row
    # Lock the far hand to the shaft above the pin, the near one to the rope.
    angle = degrees(atan2(hx - px, py - hy))
    h = Handle.upright(
        (x, y), angle, 4.4, dist((x, y), (hx, hy)), dist((x, y), (px, py))
    )
    shaft = Handle((hx, hy), (px, py), 4.4, h.station)
    far, near = solve_scull(((-8, 6), (8, 7)), h, (rx, ry))
    rope = near.handle
    return [(far, shaft), (near, Handle((x, y), rope.bottom, 1.25, rope.station))]


def frame(name, n):
    row = samples(name)[n]
    return boat(row) if name == "oar" else visitor(name, row)


def check():
    report = {}
    for name in ("sugar", "tea", "silk", "oar"):
        rows = []
        last = []
        for n in range(len(samples(name))):
            solved = frame(name, n)
            for i, (arm, prop) in enumerate(solved):
                e = errors(arm, prop)
                if max(e.values()) > 1e-4:
                    raise ValueError(f"{name} frame {n} arm {i}: {e}")
                step = dist(last[i][0].elbow, arm.elbow) / arm.scale if last else 0.0
                rows.append(dict(**e, elbow_step=step, tilt=abs(arm.tilt)))
            last = solved
        report[name] = {
            "frames": len(samples(name)),
            "poses": len(rows),
            "max": {key: max(row[key] for row in rows) for key in rows[0]},
        }
    return report


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
