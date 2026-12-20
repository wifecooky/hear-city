from album import *
from asakusa import grounds, cake
from sumida import chime
from sequence import local
from moat import moat
from station import marunouchi
import crossing as cross, orange


def scramble(t):
    with camera(1.089 - 0.078 * e(t, -0.5, 2.95), 797, 571):
        blit(cross.blocks(False), 0, 0)
        cross.rivers(t + 2.43, False)
        cross.signalbox(1456, 548, 0.97, True)
        cross.signalbox(108, 346, 0.61, True)
    fall(t + 8, 13, 0.77)
    # The place name sits in open sky, clear of the curved 109 sign.
    with move(528, -35):
        name(t, 0, "涩谷十字路口", "秋", 2.44)


def draw_animatic(plan, row, u, t):
    k = row["id"]
    a = local(k, t)
    if k == "moat":
        moat(a)
    elif k == "sakura":
        river(a)
    elif k == "photographer":
        portrait("p", a, 0)
    elif k == "first":
        picture("p", a)
    elif k == "asakusa":
        grounds(a, False)
    elif k == "snack":
        cake(a)
    elif k == "pagoda":
        with camera(1.17 - 0.15 * e(u, -0.3, 1.12), 375, 374):
            grounds(a, True)
    elif k == "fu":
        chime(a)
    elif k == "fireworks":
        fireworks(a)
    elif k == "second":
        picture("f", a)
    elif k == "scramble":
        scramble(a)
    elif k == "ginza":
        orange.arrival(a + 44.5)
    elif k == "ginkgo":
        gold(a)
    elif k == "table":
        tea(a)
    elif k == "third":
        picture("g", a)
    elif k == "station":
        marunouchi(a)
    elif k == "lights":
        winter(a)
    elif k == "reverse":
        portrait("w", a)
        focus(a, e(a, 52.78, 53.57) * (1 - e(a, 54.55, 55.64)))
    elif k == "album":
        album(a)
    elif k == "both":
        picture("w", a)
    elif k == "end":
        winter(a, "end")
        if a < 68:
            with fog(1 - e(a, 67.5, 68)):
                picture("w", a)
    else:
        raise ValueError(k)
    finish(t)


# Master and thumbnails share the very same drawing code.
draw = draw_animatic
