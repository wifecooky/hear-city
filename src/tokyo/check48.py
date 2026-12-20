"""Timing checks at the actual 48 fps master exposures."""

from movie import PLAN as plan, BUILD, FONTS as fonts
from render import surface
import ink
from math import floor, hypot
import album as al
import friends as fr
import sparks, moat, orange
from sequence import screen, local, edits, start
from continuity import analyse

import json

events = json.loads((BUILD / "sound48.json").read_text())
assert len(events) == 106
shutters = [row[0] for row in events if row[2] == "快门"]
cue = [row[0] for row in events if row[2] == "花火"]
countdown = [row[0] for row in events if row[2] == "定时自拍"]
assert len(shutters) == len(al.exposure) == 4 and len(cue) == len(sparks.events)
assert countdown == [63, 64, 65]
lags = [
    round(s - screen("fireworks" if a[0] < 29.5 else "second", a[0]), 3)
    for s, a in zip(cue, sparks.events)
]
times = [
    screen(k, a)
    for k, a in zip(("first", "second", "third", "both"), al.exposure.values())
]
offsets = [
    round(s + d - t, 4)
    for s, d, t in zip(shutters, [0.116, 0.115, 0.116, 0.115], times)
]
assert max(abs(s) for s in offsets) < 1 / 48
assert all(0.29 <= s < 0.45 for s in lags)
assert all(((t * 48) % 1) == 0 for t in times)
# Capture the actual local transforms used to paint camera, phone and finger stacks.
buf, surf = surface(24, 16, 1, fonts)


def sample(j, start, end):
    lenspos = []
    off = []

    def record():
        p = ink.C.getTotalMatrix().mapXY(0, 0)
        return (p.x(), p.y())

    def rig(*a, **kwargs):
        lenspos.append(record())

    def grip(sign, h, reach):
        off.append(record())

    fn, g = fr.phone if j else fr.device, fr.grip
    if j:
        fr.phone = rig
    else:
        fr.device = rig
    fr.grip = grip
    try:
        for i in range(round(start * 48), round(end * 48)):
            fr.held(
                local("reverse" if j else "photographer", i / 48), "w" if j else "p", j
            )
    finally:
        fr.grip = g
        if j:
            fr.phone = fn
        else:
            fr.device = fn
    assert len(lenspos) * 2 == len(off)
    assert all(off[i * 2] == off[i * 2 + 1] == p for i, p in enumerate(lenspos))
    return dict(sampled=len(lenspos), grips_follow_prop=True)


result = dict(
    shutter_offsets=offsets,
    burst_lag=lags,
    countdown=countdown,
    camera=sample(False, 6.25, 9),
    phone=sample(True, 52.75, 56.5),
)
(BUILD / "geometry48.json").write_text(json.dumps(result, indent=2))
print(result)

assert sum(round(row["seconds"] * 48) for row in plan["shots"]) == 3456
assert [row["id"] for row in plan["shots"]] == [k for k, _, _ in edits]
track = []
for i in range(162):
    x, y, a, l = moat.state(i / 48)
    track.append([x, y, x + 251 * 1.24, y, x - 245 * 1.24, y, 1])
assert all(b[0] > a[0] for a, b in zip(track, track[1:]))
boat = dict(name="千鸟渊船头及位移", kind="travel", first=0, samples=track)
train = []


def trace(t, x, y, k, wide):
    head = x + 910 * k
    rear = x - 910 * k - 3 * 1885 * k
    train.append(
        [x, y, head, y, rear, y, max(0, min(head, 1600) - max(0, rear)) / 1600]
    )


save = orange.carriage
try:
    orange.carriage = trace
    for j in range(78):
        orange.arrival(44.5 + j / 48)
finally:
    orange.carriage = save
assert all(b[0] > a[0] for a, b in zip(train, train[1:]))
line = dict(
    name="银座线列车出站",
    kind="travel",
    first=round(48 * start["ginza"]),
    samples=train,
)
tracks = dict(fps=48, tracks=[boat, line])
(BUILD / "paths48.json").write_text(json.dumps(tracks, ensure_ascii=False))
info = analyse(tracks, 48, 3456)
assert info["issues"] == 0, info
print(info)
# Measure in the same canvas used to transform the hands. Wrist inserts fit
# inside each palm, and both inboard extensions are collinear with their blade.
import faces

gaps = []
sweep = []
for j in (0, 1):
    tips = []
    palm = []

    def tiprec(a, b, c, col):
        tips.append(c)

    def palmrec(sign, h, reach):
        v = 27 + ((15 if sign == 1 else -5) if j else (5 if sign == 1 else 0))
        pt = ink.C.getTotalMatrix().mapXY(sign * (h + 6), v)
        palm.append((pt.x(), pt.y()))

    oldw, oldg = fr.wrist, fr.grip
    fr.wrist, fr.grip = tiprec, palmrec
    try:
        key = "reverse" if j else "photographer"
        for i in range(180 if j else 132):
            fr.held(local(key, start[key] + i / 48), "w" if j else "p", j)
    finally:
        fr.wrist, fr.grip = oldw, oldg
    gaps.extend(hypot(a - c, b - d) for (a, b), (c, d) in zip(tips, palm))
assert len(gaps) == 624 and max(gaps) < 0.002
for i in range(162):
    t = i / 48
    for side in (-1, 1):
        (px, py), (hx, hy), (bx, by) = moat.hardware(t, side)
        assert abs((hx - px) * (by - py) - (hy - py) * (bx - px)) < 0.00001
        assert abs((hypot(hx - px, hy - py) / hypot(bx - px, by - py)) - 0.334) < 1e-6
    sweep.append(moat.state(t)[0] + 1.24 * moat.hardware(t, 1)[2][0])
assert any(x > y for x, y in zip(sweep, sweep[1:]))
# Sample the position used by each sandal during the contact interval.
anchor = {}
touch = []
for i in range(102):
    t = local("asakusa", 13.5 + i / 48)
    dist = (t - 33) * 151
    phase = (dist - 0.54 * 151) / (179.2 * 0.708)
    for leg in (0, 1):
        v = phase + leg / 2
        dx, dy, ro = faces.feet(v, 89.6)
        if abs(dy) < 1.0e-8:
            anchor.setdefault((leg, floor(v)), []).append(dist + 0.708 * dx)
            if v % 1 < 1 / (48 * 0.84):
                touch.append(13.5 + i / 48)
maxdrift = max(max(z) - min(z) for z in anchor.values())
assert maxdrift < 1e-6 and len(touch) == 5
hits = [q[0] for q in events if q[2] == "木屐"]
assert len(hits) == len(touch)
steps = [round(u - v, 4) for u, v in zip(touch, hits)]
assert max(abs(n) for n in steps) <= 1 / 48
result.update(
    wrist_positions=len(gaps),
    max_wrist_error=max(gaps),
    sandal_max_drift=maxdrift,
    oar_frames=len(sweep),
    wooden_step_offsets=steps,
)
print("contact", len(gaps), max(gaps), maxdrift, steps)
result.update(exposures=times, transport=info, shots=len(plan["shots"]))
(BUILD / "geometry48.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
