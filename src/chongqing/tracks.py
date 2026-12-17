"""Sample rig points in the same coordinates used to draw each shot."""

import json
from math import atan, ceil, cos, floor, hypot, pi, sin

from ink import clamp
from ink import lerp as L

import streets as st
from evening import boat_pos
from locations import BUILD
from passage import cable_line, cable_pose, cable_slope, closing, sway, wall_edge
from railway import bogies, carriage_pose, rail_cam, rail_nose
from scenery import E
from traveller import foot, joints, step_at, step_point

rows = []


def test(kind, name, lo, hi, fn, **options):
    first = ceil(lo * 48)
    samples = [[round(v, 6) for v in fn(n / 48)] for n in range(first, ceil(hi * 48))]
    rows.append(dict(kind=kind, name=name, first=first, samples=samples, **options))


def train(t):
    x = rail_nose(t)
    a, b, ang = carriage_pose(x)
    a -= rail_cam(t)
    b -= 86
    dx = 249 * cos(ang * pi / 180)
    dy = 249 * sin(ang * pi / 180)
    return a, b, a + dx, b + dy, a - dx, b - dy, clamp((x - 479) / 499)


test("travel", "李子坝车头越过站口后的朝向与跟拍", 7.91, 15.36, train)


def traction(t):
    x = rail_nose(t)
    a, b, ang = carriage_pose(x)
    dx = 153 * cos(ang * pi / 180)
    dy = 153 * sin(ang * pi / 180)
    bx, by = bogies(x)[1]
    return a + dx, b + dy, bx, by


test("contact", "前转向架与弯梁", 7.91, 15.36, traction, tolerance=0.65)


def sole(t):
    q = step_at(t)
    i = int(floor(q)) % 2
    a, b, k, u, rot = foot(q, i)
    assert u <= 1
    x, y = step_point(k)
    return a, b, x + 21, y


test("contact", "下梯坎支撑脚的前脚掌与踏面", 16.09, 24.98, sole, tolerance=0.1)


def clearance(t):
    q = step_at(t)
    worst = 0
    extension = 0
    for i in range(2):
        a, b, k, u, rot = foot(q, i)
        rs = rot * pi / 180
        # Left edge of each tread, riser, full length of sole, and raised toe.
        for z, v in [(d, 0) for d in range(-37, 1)] + [(4, -1.7)]:
            x = a + z * cos(rs) - v * sin(rs)
            y = b + z * sin(rs) + v * cos(rs)
            floorY = step_point(floor((x - 405 + 34) / 68))[1]
            worst = max(worst, y - floorY)
        hip, knee, ankle = joints(q, i)
        extension = max(
            extension,
            abs(hypot(hip[0] - knee[0], hip[1] - knee[1]) - 82),
            abs(hypot(ankle[0] - knee[0], ankle[1] - knee[1]) - 84),
        )
    return 0, 0, worst, extension


test("contact", "双脚鞋底穿阶与大小腿长度误差", 16.09, 24.98, clearance, tolerance=0.1)


def lantern(t):
    a, b, r = st.transition_lamp(t)
    u = E(25.31, 25.83, t)
    return (
        L(a, 800, u),
        L(b, 463, u),
        L(r, 387 * st.pot_zoom(t), u),
        1 - u,
        E(24.92, 25.77, t),
    )


test("match", "灯笼外缘与锅内沿", 23.25, 26.32, lantern)


def steam_match(t):
    u = E(32.24, 32.71, t)
    return (
        800,
        L(463 - 12 * E(31, 32.46, t), 479, u),
        L(126 * st.pot_zoom(t), 300 * (1.02 - 0.051 * E(32.04, 34.82, t)), u),
        1 - u,
        u,
    )


test("match", "锅格到索道门框的叠化", 31.2, 33.17, steam_match)


def door(t):
    x = closing(t)
    return x + 130, 0, x, 0, x + 260, 0, 1


test("travel", "站台观察右侧车门合拢", 33.48, 35.21, door)


def tram(t):
    x, y, s = cable_pose(t)
    a = sway(t) * pi / 180
    cx = x - sin(a) * 171 * s
    cy = y + cos(a) * 171 * s
    nose = cx + 190 * s * cos(a)
    rear = cx - 173 * s * cos(a)
    vis = (min(1600, nose) - max(0, wall_edge(t), rear)) / (nose - rear)
    return cx, cy, nose, cy + 190 * s * sin(a), rear, cy - 173 * s * sin(a), clamp(vis)


def support(t):
    x, y, s = cable_pose(t)
    theta = atan(cable_slope(x))
    u, v = 42 * s * cos(theta), 42 * s * sin(theta)
    return x + u, y + v, x + u, cable_line(x + u)


test("travel", "末栋楼后红色轿厢露出到俯看江面之前", 43.25, 52.2, tram)
test("contact", "索轮前缘接触承载索", 43.25, 52.2, support, tolerance=0.6)


def tide(t):
    a = E(54.002, 54.53, t)
    return (
        800,
        L(581 - 778 * E(52.18, 54.2, t), 657 - 854 * (1 - E(54.25, 56.47, t)), a),
        1,
        1 - a,
        a,
    )


test("match", "俯仰运镜经过倒影换岸", 52.07, 56.56, tide)


def ferry(t):
    x = boat_pos(t)
    y = 770 + sin(t * 2) * 2 * 1.13
    return (
        x,
        y,
        x + 140 * 1.13,
        y,
        x - 126 * 1.13,
        y,
        clamp((1600 - x + 126 * 1.13) / (266 * 1.13)),
    )


test("travel", "两岸切镜，保持船头朝向、尺度和航速", 59.75, 66.98, ferry)
(BUILD / "continuity.json").write_text(
    json.dumps(dict(fps=48, tracks=rows), ensure_ascii=False)
)
