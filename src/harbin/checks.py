"""Sample only the clocks and physical coordinates used by the animation."""

from art import *


def ride_pose(t):
    x, y, z, a = launchpose(t)
    dx, dy = 199 * z * cos(radians(a)), 199 * z * sin(radians(a))
    return [x, y, x + dx, y + dy, x - dx, y - dy, 1]


def contact(t):
    x, y, xf, yf, xb, yb, _ = ride_pose(t)
    return [yf, yb, 604 + 0.18 * (xf - 800), 604 + 0.18 * (xb - 800)]


def onwire(t):
    x = cross_data(t)[0]
    return [x, cable(x), x + 102, cable(x + 102), x - 102, cable(x - 102), 1]


def wheel(t):
    x = onwire(t)[0]
    a = atan2(-0.132 - 0.00006 * (x - 682), 1)
    return [
        cable(x) + 34 * sin(a),
        cable(x) - 34 * sin(a),
        cable(x + 34 * cos(a)),
        cable(x - 34 * cos(a)),
    ]


def build(fps):
    tracks = []

    def trial(name, kind, start, end, fn, tol=0.1):
        r = range(round(start * fps), round(end * fps))
        tracks.append(
            dict(
                name=name, kind=kind, first=r.start, tolerance=tol, samples=[fn(k / fps) for k in r]
            )
        )

    trial("索道轿厢沿钢索前进", "travel", 33, 40.5, onwire)
    trial("前后轮轴与钢索高度", "contact", 33, 40.5, wheel)
    from lookout import RUNS, cart_x, surface_y

    for j, (start, color) in enumerate(RUNS):

        def along(t):
            x = cart_x(t, start)
            return [x, surface_y(x), x + 15, surface_y(x + 15), x - 15, surface_y(x - 15), 1]

        trial(
            "冰滑梯远景第%d辆滑板的行进方向" % (j + 1),
            "travel",
            max(43.5, start + 0.5),
            min(49.5, start + 2.91),
            along,
        )
    trial("侧面滑板朝向与行进方向", "travel", 49.5, 52.5, ride_pose)
    trial("滑板前后承重点与滑道", "contact", 49.5, 52.5, contact)
    trial("第一视角沿冰道向前", "travel", 52.5, 60, lambda t: [0, rideclock(t), 0, 1, 0, 0, 1])
    from hauling import haul_pose, block_loc
    from walk import walker, gait

    for j in range(2):
        for d in (-1, 1):

            def rope(t):
                a, z, _, _, h, r, p, *_ = haul_pose(t, j, d)
                bx, by = block_loc(t)
                return [a[0] + z * d * r[0], a[1] + z * r[1], bx + 213 * d, by - 70 - 43 * j]

            def grip(t):
                a, z, _, _, h, r, p, *_ = haul_pose(t, j, d)
                u = (r[0] - h[0], r[1] - h[1])
                k = sum((p[i] - h[i]) * u[i] for i in range(2)) / sum(c * c for c in u)
                assert 0 <= k <= 1
                return [p[0], p[1], h[0] + k * u[0], h[1] + k * u[1]]

            crew = ("左" if d < 0 else "右") + ("远" if not j else "近")
            trial("出水时绳结与头冰 " + crew, "contact", 1.75, 6, rope)
            trial("双手与拉绳 " + crew, "contact", 1.75, 6, grip)
    for scene, start, end, scroll in [
        ("红专街", 13.5, 16.5, 84),
        ("索菲亚广场", 19.5, 25.5, 0),
        ("中央大街", 25.5, 30, 126),
        ("冰雪大世界", 40.5, 43.5, 84),
    ]:
        for g in (True, False):

            def stance(t):
                x, y, sz, clock, span, _ = walker(t, g)
                xx, yy, sz0, phase0, *_ = walker(start, g)
                ds = []
                for side in (-1, 1):
                    dx, dy, a, k, planted = gait(clock, side, span)
                    if not planted:
                        continue
                    q = clock + (0.5 if side < 0 else 0)
                    contact_x = x + scroll * (t - start) + sz * (dx - k * (1 - cos(radians(a))))
                    first = xx + sz * span * (
                        0.593 / 2 + int(q) - phase0 - (0.5 if side < 0 else 0)
                    )
                    ds.append(hypot(first - contact_x, sz * (dy + k * sin(radians(a)))))
                assert ds
                return [max(ds), 0, 0, 0]

            trial(
                scene + ("红衣" if g else "蓝衣") + "旅人支撑脚相对地面位移",
                "contact",
                start,
                end,
                stance,
            )
    from overlap import more

    more(trial)
    from pigeons import birds, flight, bones

    def bird_clearance(t):
        people = [walker(t, g)[:3] for g in (True, False)]
        centres = [flight(t, j)[:3] for j in range(len(birds))]
        return [
            min(
                [900.0]
                + [
                    Y - 515 * Z - y - 70 * z
                    for x, y, z in centres
                    for X, Y, Z in people
                    if abs(x - X) < 97
                ]
            )
        ]

    def separation(t):
        cloud = [flight(t, j)[:3] for j in range(len(birds))]
        return [
            min(
                [900.0]
                + [
                    hypot(y - Y, x - X) - 47 * (z + Z)
                    for j, (x, y, z) in enumerate(cloud)
                    for X, Y, Z in cloud[:j]
                    if x < 1650 and y > -50
                ]
            )
        ]

    def tip_limit(t):
        limits = []
        for j in range(len(birds)):
            x, y, z, age, phase, *_ = flight(t, j)
            for near in (False, True):
                pts = bones(E(age, -0.146, 0.061), phase, near)[3]
                limits.append(70 - max(hypot(X - 2, Y + 4) for X, Y in pts))
        return [min(limits)]

    trial("鸽群翼尖与主角帽顶间距", "clearance", 19.5, 25.5, bird_clearance, 0)
    trial("鸽群个体间距", "clearance", 19.5, 25.5, separation, 0)
    trial("单侧翼展上限", "clearance", 19.5, 25.5, tip_limit, 0)
    from framing_park import screen, zoom, WHEEL, SCULPTURE, PALACE_X, PALACE_Y

    for label, (bx, by, _) in [("冰雕", SCULPTURE), ("摩天轮", WHEEL)]:

        def registration(t):
            x, y = screen(t, bx, by)
            a, b = screen(t, PALACE_X, PALACE_Y)
            return [(x - a) / zoom(t), (y - b) / zoom(t), bx - PALACE_X, by - PALACE_Y]

        trial("拉远时" + label + "相对冰塔的位置", "contact", 60, 72, registration, 0.005)
    return dict(fps=fps, tracks=tracks)
