"""Route overlapping shots using their shared transition clocks."""

from ink import clip

import streets as st
from evening import night
from passage import cross, steam
from railway import grove, pan, reveal
from scenery import box


def draw(plan, row, u, t):
    if t < 8.03:
        st.lift(t)
        p = pan(t)
        if p < 1602:
            with clip(box(p, -1, 1604 - p, 905)):
                st.rail_scene(t)
    elif t < 14.87:
        st.rail_scene(t)
    elif t < 23.18:
        x = reveal(t)
        if x > 0:
            with clip(box(0, 0, x + 2, 900)):
                st.rail_scene(t)
        if x < 1600:
            with clip(box(max(0, x), 0, 1600, 900)):
                st.lane(t)
        if t < 17.08:
            grove(t)
    elif t < 25.9:
        st.towards_pot(t)
    elif t < 32:
        st.table(t)
        if t > 31:
            steam(t)
    elif t < 54.25:
        cross(t)
    else:
        night(t)
