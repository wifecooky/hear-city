"""Hear Harbin | One clock for all 15 shots, sampled at 48 fps."""

from vista import *
from lookout import lookout


def draw(plan, row, u, t):
    if t < 1.75:
        shatter(t)
    elif t < 6:
        extraction(t)
    elif t < 16.5:
        if t > 8.05:
            market(t)
        if t < 13.8:
            postcard(t)
    elif t < 19.5:
        bun(t)
    elif t < 25.5:
        pigeons(t)
    elif t < 30:
        avenue(t)
    elif t < 33:
        sticks(t)
    elif t < 40.5:
        crossing(t)
    elif t < 43.5:
        lit_arch(t)
    elif t < 49.5:
        lookout(t)
    elif t < 52.5:
        launch(t)
    elif t < 60:
        rider(t)
    else:
        vista(t)


draw_animatic = draw
