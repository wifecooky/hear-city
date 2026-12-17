"""Shared motion study. The left camera can be replaced with a production scene."""

from contextlib import contextmanager
from math import cos, sin
import skia as sk
import ink
from ink import move, poly, line, rect, dot, oval, text, lin, vert
import handrig
import costume
import poses

PAPER = "f6f1e3"
INK = "112f36"
CAPTIONS = {
    "sugar": "拇指在后，食指轻捏竹签",
    "tea": "扇柄随手腕转动",
    "silk": "沿用握扇手型，行走后举扇",
    "oar": "远手握橹，近手牵绳",
}


def boxes(p):
    if p["aspect"] == "9:16":
        return [(38, 150, 824, 621), (38, 790, 824, 376), (38, 1185, 824, 326)]
    return [(48, 122, 663, 707), (731, 122, 821, 373), (731, 515, 821, 314)]


@contextmanager
def panel(box, x=0, y=0, k=1):
    a, b, w, h = box
    with move():
        ink.C.clipRect(sk.Rect.MakeXYWH(a, b, w, h))
        with move(a + w / 2 - x * k, b + h / 2 - y * k, k):
            yield


def paper(plan, white):
    w, h = plan["canvas"]
    rect(0, 0, w, h, PAPER)
    for i, (a, b, x, y) in enumerate(boxes(plan)):
        rect(
            a,
            b,
            x,
            y,
            (
                "e0e4e4"
                if white
                else lin(a, b, a + x, b + y, "efe6ca", "ddccae", "c3c89c")
            )
            if i < 2
            else INK,
        )
        if i == 2:
            for dx in range(20, x, 32):
                for dy in range(20, y, 32):
                    dot(a + dx, b + dy, 0.85, "6fa99c", 0.34)


def caption(plan, row):
    i = tuple(CAPTIONS).index(row["id"]) + 1
    w, h = plan["canvas"]
    tall = w < h
    a = 38 if tall else 48
    rect(a, 40, 54, 54, "ad442b", 1, 3)
    text(f"{i:02}", a + 27, 78, 31, PAPER, True)
    text(row["view"], a + 79, 82, 45, INK, brush=True)
    text(
        CAPTIONS[row["id"]], a + 80 if tall else 752, 126 if tall else 79, 28, "546862"
    )
    text("HEAR CITY    /    2.0", w - 277, 75, 22, "905234")
    text("动作试片     /     48 帧采样", a, h - 29, 23, "6b665c")
    text("骨架", w - 443, h - 29, 23, "2b6a79")
    text("拇指", w - 336, h - 29, 23, "b34d2d")
    text("四指", w - 230, h - 29, 23, "257764")
    text("握点", w - 122, h - 29, 23, "997322")
    for j, c in enumerate(("77ccff", "f59249", "5ae6c4", "ffd668")):
        dot(w - 463 + 107 * j, h - 38, 8, c)


def prop(name, n, obj, i, white=False):
    data = poses.samples(name)[n]
    a, b = obj.top, obj.bottom
    r = obj.radius
    if name == "oar":
        if i == 1:
            line(*b, *data[8:10], "8196a4" if white else "957147", 2 * r)
        else:
            b = data[10:12]
    line(
        *a, *b, "526579" if white else ("895229" if name != "oar" else "59321f"), 2 * r
    )
    if not white:
        line(*a, *b, "d99b56" if not i else "f0c68a", r * 1.26)
        line(a[0] - 0.35 * r, a[1], b[0] - 0.35 * r, b[1], "fff2ba", 0.28 * r)
    if name == "oar":
        if not i:
            dot(*obj.bottom, 5.5, "5d707a" if white else "7b412a")
            dot(*obj.bottom, 2.2, "c4ced3" if white else "eeaf55")
        return
    with move(*data[5:7], rot=data[4]):
        if name == "sugar":
            bird = [
                (-26, -9),
                (-13, -6, -10, -14, 0, -14),
                (5, -26, 15, -21, 17, -15),
                (26, -14),
                (17, -11),
                (17, 3, 3, 12, -7, 8),
                (-25, 16),
                (-13, 4),
                (-26, -9),
            ]
            poly(
                bird, "8a9ba4" if white else vert(-17, 15, "ffc13e", "d87b17", "a8431b")
            )
            if not white:
                poly(bird, "b75418", 1, 1.7)
                poly(
                    [(-18, -6), (4, -4, 9, -13, 8, -3), (-4, 8, -7, 1, -18, -6)],
                    "ffdf76",
                    1,
                    1.8,
                )
                dot(11, -15, 1.6, "743213")
        else:
            yaw = 1 if name == "silk" else 0.9 + 0.1 * cos(n / 48 * 5)
            with move(0, 0, yaw, 1):
                dot(0, 0, 47, "98a7ad" if white else "8b4a23")
                dot(0, 0, 44, "c3ced3" if white else vert(-42, 44, "fff8dd", "f5d592"))
                if not white:
                    poly([(-40, 12), (-11, 10, 4, -11, 23, -16)], "67432d", 1, 1.4)
                    for j in range(5):
                        with move(-22 + j * 10, 6 - j * 5, rot=j * 37):
                            oval(2, -5, 2.4, 6.6, "3a7861")
                            for petal in range(5):
                                dot(
                                    3.5 * sin(petal * 1.257),
                                    3.5 * cos(petal * 1.257),
                                    2.7,
                                    "d86a46",
                                )
                            dot(0, 0, 1.4, "fbce73")


def action(name, n, solved, white=False):
    if len(solved) == 2:
        # Present both objects first. The rope emerges from behind the far fingers.
        for i, (arm, obj) in enumerate(solved):
            if not white:
                costume.far(arm)
            prop(name, n, obj, i, white)
        for arm, _ in solved:
            if white:
                costume.block(arm)
            else:
                costume.near(arm, costume.RIVER)
        return
    for i, (arm, obj) in enumerate(solved):
        robe = (
            costume.RIVER
            if name == "oar"
            else costume.APRICOT
            if name == "silk"
            else costume.JADE
        )
        if white:
            prop(name, n, obj, i, True)
            costume.block(arm)
        else:
            costume.far(arm)
            prop(name, n, obj, i)
            costume.near(arm, robe)


def camera(name, n, arm):
    if name == "oar":
        return -19, 40, 6.7
    return (67, -279 - 9 * sin(n * 0.013), 2.36)


def models(plan, row, n, mode, location=None):
    name = row["id"]
    solved = poses.frame(name, n)
    p = solved[0][0]
    x, y = p.handle.center
    oar = name == "oar"
    white = mode == "whitebox"
    left, detail, bones = boxes(plan)
    if location:
        location(left, name, n, row["source"] + n / 48, solved)
    else:
        with panel(left, *camera(name, n, p)):
            if oar:
                for j in range(6):
                    dx = (n * 0.13 + j * 23) % 82
                    line(dx - 65, 79 + j * 3, dx - 37, 79 + j * 3, "638485", 0.91)
                poly(
                    [(-48, 58), (46, 58), (29, 75), (-35, 75)],
                    "788993" if white else "72402a",
                )
            else:
                line(-8, -319, -8, -197, "8c9da4" if white else "345b5a", 72)
            action(name, n, solved, white)
    with panel(
        detail, x + (6 if oar else -12), y + (9 if oar else 1), 10.1 if oar else 7.7
    ):
        action(name, n, solved, white)
        if mode == "rig":
            for arm, _ in solved:
                costume.skeleton(arm, arm.scale)
    a, b, w, h = bones
    parts = [(a, b, 325, h), (a + 326, b, w - 326, h)]
    line(a + 325, b + 16, a + 325, b + h - 16, "4b696c", 1)
    for j, box in enumerate(parts):
        centers = (
            [(-13, 25, 4.25), (x + 5, y + 8, 8.5)]
            if oar
            else [(60, -258, 1.59), (x - 8, y, 6.35)]
        )
        with panel(box, *centers[j]):
            for arm, obj in solved:
                line(*obj.top, *obj.bottom, "e9bb63", obj.radius * 2, 0.32)
                costume.skeleton(
                    arm, (0.68 if oar else 1.9) if j == 0 else (0.56 if oar else 1.05)
                )


def run(plan, row, t, mode):
    paper(plan, mode == "whitebox")
    models(plan, row, round(t * 48) - row["first"], mode)
    caption(plan, row)


def draw_whitebox(plan, row, u, t):
    run(plan, row, t, "whitebox")


def draw_rig(plan, row, u, t):
    run(plan, row, t, "rig")


def draw(plan, row, u, t):
    run(plan, row, t, "master")


def draw_layers(cache, mode, plan, row, u, t, n):
    index = n - row["first"]
    name = row["id"]
    cache.paint("paper", None, [], lambda: paper(plan, mode == "whitebox"))
    cache.paint(
        "gesture",
        index,
        [name, poses.samples(name)[index]],
        lambda: models(plan, row, index, mode),
        sources=[poses.__file__, handrig.__file__, costume.__file__],
    )
    cache.paint("label", None, [row["view"], name], lambda: caption(plan, row))
