"""Sample the actual route and sightline at the master frame rate.
The v01 fixture reconstructs the earlier formulas, including its lateral clip.
"""

import json

from math import cos, sin, radians, pi
from ink import clamp
from aperture import sightline, E
from course import route
from walk import wrist
from story import load

from locations import BUILD, PROJECT

fps = load(PROJECT)[0]["fps"]


def sample(name, kind, start, stop, fn, **limits):
    i = round(start * fps)
    return dict(
        name=name,
        kind=kind,
        first=i,
        **limits,
        samples=[fn(j / fps) for j in range(i, round(stop * fps))],
    )


def travel(t, night=False, street=False):
    b = route(t, night, street)

    # Undo the common water-plane foreshortening before comparing velocities.
    def plane(a):
        x, y = b.screen(a, 0, 0)
        return x, 4 * y

    return [*plane(0), *plane(298), *plane(-286), 1]


def window(t):
    x, y, r, _ = sightline(t)[1]
    return [x, y, r, 1 - E(16.12, 17.97, t), E(15.34, 17.42, t)]


def grip(t):
    x, y, theta, u, v = wrist(t)
    # Grip location on the handle is at mark 413 on a 250-unit reference fan.
    a = radians(theta)
    return x, y, u - sin(a) * 46 * 413 / 250, v + cos(a) * 46 * 413 / 250


def old_boat(t):
    u = clamp((t - 4) / 7.95)
    x = 432 + 787 * u + 137 * sin(pi * u)
    y = 461 + 171 * u + 28 * sin(pi * u)
    scale = 0.286 + 0.498 * E(0.02, 0.74, u) - 0.16 * E(0.75, 1, u)
    # Old boat was always a side elevation. Estimate the clipping fraction from the left pier.
    show = clamp((x + 295 * scale - 589) / (596 * scale)) if u < 0.34 else 1
    return [x, 4 * y, x + 295 * scale, 4 * y, x - 301 * scale, 4 * y, show]


def old_window(t):
    radius = (
        46 * 5.35 ** E(14.18, 17, t)
        if t <= 17
        else 246 + 63 * E(17, 18.52, t) + 681 * E(18.35, 21.8, t) ** 2
    )
    # Only the old content weights and radius are tested. Do not infer the full old camera path.
    return [800, 410, radius, 1 - E(15.8, 17, t), E(17, 18.52, t)]


def write(file, rows):
    (BUILD / file).write_text(
        json.dumps(dict(fps=fps, tracks=rows), ensure_ascii=False, allow_nan=False),
        encoding="utf8",
    )


if __name__ == "__main__":
    write(
        "continuity.json",
        [
            sample("晨舟过桥", "travel", 0, 11, travel),
            sample("岸边跟拍", "travel", 11, 14.7, lambda t: travel(t, street=True)),
            sample("绢扇接园窗", "match", 14.7, 21.97, window, expand=True),
            sample("提扇握点", "contact", 14.7, 17.3, grip, tolerance=0.12),
            sample("暮舟入画", "travel", 48, 65.1, lambda t: travel(t, night=True)),
        ],
    )
    write(
        "previous.json",
        [
            sample("旧版桥下横移", "travel", 4, 10.78, old_boat),
            sample("旧版扇窗内容交接", "match", 15.5, 19.5, old_window, expand=True),
        ],
    )
