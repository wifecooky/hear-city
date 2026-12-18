"""Cross-check projections in local 1600x900 units, before the final 1.2x render."""

from design import *
from hats import heading, on_band
from route import path_y, travel_turn, cabin_turn
from exhibit import back_walk, FRONT_BASE, SIDE_BASE
from promenade import passers, ROWS
from walk import walker


def clear_under_display(t):
    x0, y0, z = 1465 - 84 * (t - 40.5), 687, 0.41 + 0.027 * (t - 40.5)
    mag = 1.0
    dist = []
    for x, y, sz, clock, j, d in back_walk(t, False):
        # Include the swinging toe, the full width of the shoe and its shadow.
        r = 26 * mag * sz
        px = 800 + (x - 800) * mag
        py = 450 + (y - 450) * mag + 5 * mag * sz
        if px + r < x0 - 399 * z or px - r > x0 + 410 * z:
            continue
        side = clamp(((px + r - x0) / z - 342) / 68)
        edge = y0 + z * lerp(FRONT_BASE, SIDE_BASE, side)
        dist.append(edge - py)
    return min(dist)


def clearance(t, lane):
    from framing_park import PALACE_Y, PALACE_Z, SCULPTURE

    far_edge = max(PALACE_Y + 19 * PALACE_Z, SCULPTURE[1] + SCULPTURE[2] * 60)
    if lane > 0:
        far_edge = ROWS[lane - 1][0] + 11 * ROWS[lane - 1][1]
    close_edge = ROWS[lane][0] - 6 if lane < 2 else 900
    return min(
        min(y - 13 * sz - far_edge, close_edge - y - 5 * sz) for x, y, sz, *_ in passers(t, lane)
    )


def hat_match(t, girl):
    if 33 <= t < 40.5:
        turn = cabin_turn(t, -1 if girl else 1)
    else:
        turn = travel_turn(t, walker(t, girl)[-1], girl)
    x, _, _ = on_band(heading(turn))
    # Compare front centreline of the ribbed band projected onto the
    # eyebrow radius with the bridge of the nose inside the same neck pose.
    return [x * 58 / 66, 0, 48 * turn, 0]


def more(trial):
    trial(
        "头冰展台前沿和侧面下方净空", "clearance", 40.5, 43.5, lambda t: [clear_under_display(t)], 0
    )
    for k in range(3):
        trial(
            "片尾第%d条步道与冰塔底座间距" % (k + 1),
            "clearance",
            60.54,
            72,
            lambda t: [clearance(t, k)],
            0,
        )
    for site, t1, t2 in [
        ("红专街", 13.5, 16.5),
        ("索菲亚", 19.5, 25.5),
        ("中央大街", 25.5, 30),
        ("索道", 33, 40.5),
        ("冰雪大世界", 40.5, 43.5),
    ]:
        for g in (True, False):
            trial(
                site + ("红帽" if g else "蓝帽") + "正中织纹与眉心朝向",
                "contact",
                t1,
                t2,
                lambda t: hat_match(t, g),
                0.005,
            )


if __name__ == "__main__":
    print("plinth", min((clear_under_display(i / 48), i / 48) for i in range(1944, 2088)))
    print("paths", [min(clearance(i / 48, k) for i in range(2906, 3456)) for k in range(3)])
