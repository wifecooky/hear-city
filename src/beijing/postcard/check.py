"""Extract contact points from the pose solvers, before the final lens transform."""

import json, sys
from pathlib import Path
import traveller as tr
from base import walk, arrival, E, sin, cos, hypot
from walkabout import backtime

sys.path.insert(0, "tools")
from continuity import analyse

fps = 48
tracks = []


def log(name, begin, samples, tol=0.1, kind="contact"):
    tracks.append(
        dict(
            kind=kind,
            first=round(begin * 48),
            name=name,
            samples=samples,
            tolerance=tol,
        )
    )


for sign, s in [(1, "近爪"), (-1, "远爪")]:
    samples = []
    first = 60 + (1 - sign)
    for i in range(first, 216):
        a = arrival.Arrival(i / fps, fixed_camera=True)
        x, y, *_ = a.contact(sign)
        X, Y = a.x + x * a.z, a.y + y * a.z
        tx = a.rail_x + (10.92 * sign + 2.9) * a.z
        ty = a.rail_y + (14 + 2.39 * sign) * a.zoom
        samples.append([X, Y, tx, ty])
    log("落栏后" + s + "与木栏", 65.5 + first / 48, samples)
assert all(
    arrival.Arrival(i / 48, fixed_camera=True).fold > 0.998 for i in range(102, 216)
)

for side in [0, 1]:
    clear = []
    samples = []
    for i in range(4 * 48):
        k = backtime(i / 48)
        step = 21
        z = 7.09
        x = 1080 - z * 2 * step * k
        _, _, ft = walk.pose(0.029 - k, step)[0][side]

        def sole(d):
            return x + z * (
                ft.ankle[0] + d * cos(ft.angle) - walk.SOLE * sin(ft.angle)
            ), z * (ft.ankle[1] + d * sin(ft.angle) + walk.SOLE * cos(ft.angle))

        clear.append([-max(sole(walk.HEEL)[1], sole(walk.TOE)[1])])
        X, Y = sole(ft.point)
        # The sole rolls heel/flat/toe. Track the fixed point after subtracting pivot motion.
        if ft.phase <= walk.TOE_OFF:
            if not samples:
                first = i
                fixed = X - z * ft.point
            samples.append([X - z * ft.point, Y, fixed, 0])
        if samples and (ft.phase > walk.TOE_OFF or i == 4 * 48 - 1):
            if len(samples) > 2:
                log(
                    "倒退%s脚锁定 %d" % ("近" if side else "远", first),
                    13 + first / 48,
                    samples,
                )
            samples = []
    log("倒退鞋底 %d" % side, 13, clear, 0.001, "clearance")

for start, d, up in [
    (5, 4, lambda t: E(t, 1.28, 2.84)),
    (23, 3, lambda t: 1 - E(t, 0.18, 1.35)),
    (39, 6, lambda t: 0.043 + 0.025 * sin(t * 5)),
    (57, 7, lambda t: 1 - E(t, 0.3, 1.54) + E(t, 5.22, 6.71)),
]:
    for front in [True, False]:
        samples = []
        for frame in range(d * fps):
            t = frame / fps
            pos = tr.pose(up(t), t, cos(t * 1.84 * tr.pi) if start == 39 else 0)
            a, b, c = tr.joints(pos, front)
            # Reconstruct the wrist from the elbow and the fixed lower arm length.
            r = hypot(c[0] - b[0], c[1] - b[1])
            x, y = (b[j] + (c[j] - b[j]) * 172 / r for j in range(2))
            assert abs(hypot(a[0] - b[0], a[1] - b[1]) - 149) < 0.001
            samples.append(
                [x, y, *tr.locate(pos, 12 if front else 95, 67 if front else 84)]
            )
        log(
            ("按快门的右腕" if front else "托镜头的左腕") + " %d" % start,
            start,
            samples,
            0.01,
        )
out = dict(fps=fps, tracks=tracks)
Path("build/tracks.json").write_text(json.dumps(out, ensure_ascii=False))
a = analyse(out, 48, 3840)
print(len(tracks), "tracks", a["issues"], "issues")
if a["issues"]:
    print([t for t in a["tracks"] if t["review"]])
assert a["issues"] == 0
