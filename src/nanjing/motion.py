"""Sample source geometry on the preview and future 48 fps clocks."""

import math
from paper import (
    ship,
    walkdist,
    feet,
    e,
    pathy,
    stroll,
    fairwalk,
    ferrypos,
    traintip,
    cutpose,
    trunkz,
)
from cast import legsolve, STEP
from homeflight import course, ALIGHT
from shears import anchors, frame, blade_tip, snaptimes, tips, rotxy, ringpos, L
from vista import swoop


def sample(fps):
    tracks = []

    def track(name, kind, start, data, **kw):
        tracks.append(
            dict(name=name, kind=kind, first=round(start * fps), samples=data, **kw)
        )

    boats = [
        ("宁浦轮渡", 0, 4.5, ferrypos, 394, 338),
        ("文德桥画舫", 41, 5, lambda t: ship(1.2 * t), 304, 293),
        ("照壁画舫", 70, 6, lambda t: ship(t, False), 304, 293),
    ]
    for label, first, length, where, nose, tail in boats:
        row = []
        for i in range(round(length * fps)):
            x, y, z = where(i / fps)
            cover = max(0, min(x + z * nose, 1600) - max(0, x - tail * z)) / (
                (tail + nose) * z
            )
            row.append([x, y, x + nose * z, y, x - tail * z, y, min(1, cover)])
        track(label, "travel", first, row)
    row = []
    for i in range(round(4.5 * fps)):
        x = traintip(i / fps)
        row.append(
            [x + 844, 350, x, 350, x + 1688, 350, min(1, max(0, (1600 - x) / 1688))]
        )
    track("下层列车车头", "travel", 0, row)
    for first, lab, z, start, length, distance in [
        (22, "石象路", 0.589, 362, 5.5, stroll),
        (41, "过桥", 0.305, 51, 5, lambda t: t * 141 * 1.2),
        (46, "入巷", 0.685, 244, 5, lambda t: walkdist(t * 1.2)),
        (55.5, "街市", 0.656, 773, 4, fairwalk),
    ]:
        path = []
        floor = []
        step = []
        pins = [None, None]
        for i in range(round(length * fps)):
            t = i / fps
            d = distance(t)
            x = d + start
            y = pathy(x) if first == 41 else 814
            stride = STEP[{22: "stone", 41: "cross", 46: "lane", 55.5: "bazaar"}[first]]
            phase = d / (2 * stride * z)
            path.append([x, y, x + 51, y, x - 51, y, 1])
            grade = 0.000536 * (x - 355) if first == 41 else 0
            rest = {
                22: e(t, 4.57, 5.13),
                41: 0,
                46: e(t * 1.2, 5.25, 5.81),
                55.5: e(t, 3, 3.55),
            }[first]
            low = 0
            for j in range(2):
                dx, dy, _ = feet(phase + j * 0.5, stride, rest=rest)
                _, _, (px, py), r, _ = legsolve(phase, j, rest, grade, stride=stride)
                ang = math.radians(r)
                for q in (-22, 54):
                    xx = px + q * math.cos(ang) - 24 * math.sin(ang)
                    yy = py + 24 * math.cos(ang) + q * math.sin(ang)
                    low = max(low, (yy - grade * xx) * z)
                if (phase + j * 0.5 + 1e-10) % 1 < 0.5:
                    pin = x + dx * z
                    if pins[j] is None:
                        pins[j] = pin
                    step.append([pin, 0, pins[j], 0])
                else:
                    pins[j] = None
            floor.append([-low])
        track(lab + "方向", "travel", first, path)
        track(lab + "支撑脚横向滑动", "contact", first, step, tolerance=0.001)
        track(lab + "鞋尖相对脚下切平面", "clearance", first, floor, tolerance=0.02)

    gap = []
    for i in range(4 * fps):
        x, y, ang = cutpose(i / fps)
        p = math.radians(ang)
        gap.append([2 * L * math.sin(p)])
    track("两刀尖打开后闭合", "clearance", 59.5, gap)
    assert all(cutpose(q)[2] < 0.42 for q in (0.88, 1.89, 2.87))
    for n in [8, 12]:
        pts = []
        for i in range(1, 6 * fps):
            t = i / fps
            if 0.275 + 0.283 * n - 0.432 * t < 0.44:
                break
            pts.append([trunkz(t, n) - trunkz(t - 1 / fps, n)])
        track("梧桐近大远小" + str(n), "clearance", 16 + 1 / fps, pts)
    for j in (-1, 1):
        data = []
        for i in range(4 * fps):
            g = cutpose(i / fps)[2]
            # The articulated thumb and middle finger are locally anchored in each eye.
            x, y = ringpos(j, g)
            hx, hy = anchors(g)[0 if j < 0 else 1](0, 0)
            data.append([x, y, hx, hy])
        track(
            "上环拇指" if j < 0 else "下环中指", "contact", 59.5, data, tolerance=0.01
        )
    for k, t in enumerate(snaptimes):
        start = math.floor(t * fps) / fps if fps == 24 else math.ceil(t * fps) / fps
        data = []
        for it in range(3):
            val = start + it / fps
            px, py, theta = blade_tip(val)
            ux, uy = rotxy((-L, 0), theta + cutpose(val)[2])
            tx, ty, th = frame(val)
            wx, wy = rotxy(tips[k], th)
            data.append([px + ux, py + uy, tx + wx, ty + wy])
        track(
            "第%d剪刃尖到剪口" % (k + 1),
            "contact",
            59.5 + start,
            data,
            tolerance=2 if fps == 24 else 0.005,
        )
    path = []
    for i in range(6 * fps):
        t = i / fps * 7 / 6
        x, y = swoop(t)
        a = math.radians(15 * math.cos(1.02 * t) - 7)
        dx = 56 * math.cos(a)
        dy = 56 * math.sin(a)
        size = 0.41 + 0.21 * math.sin(math.pi * t / 7)
        to, fromx = x + 67 * size * math.cos(a), x - 124 * size * math.cos(a)
        coverage = max(0, min(1600, to) - max(0, fromx)) / (to - fromx)
        path.append([x, y, x + dx, y + dy, x - dx, y - dy, coverage])
    track("燕子掠过台城的前进方向", "travel", 32.5, path, max_angle=40)
    path = []
    begin = math.ceil(0.08 * fps)
    for i in range(begin, math.floor(ALIGHT * fps) + 1):
        t = i / fps
        x, y, size, pitch, *_ = course(t)
        angle = math.radians(pitch)
        dx, dy = size * math.cos(angle), size * math.sin(angle)
        page = math.radians(-2 + 0.32 * t)

        def screen(d):
            return 808 + 0.961 * (
                (x + d * dx) * math.cos(page) - (y + d * dy) * math.sin(page)
            )

        visibility = min(1, max(0, screen(66) / (screen(66) - screen(-122))))
        path.append(
            [x, y, x + 66 * dx, y + 66 * dy, x - 122 * dx, y - 122 * dy, visibility]
        )
    track("归燕从书页下方飞入诗句", "travel", 66.5 + begin / fps, path)
    from occlusion import insert_test, wing_test

    track("乌衣巷燕子入檐遮挡", "travel", 46, wing_test(fps))
    track("台城手记抬起与放下", "match", 38, insert_test(fps))
    return dict(fps=fps, tracks=tracks)
