from journey import *


def paint_frame(plan, row, u, t):
    key = row["id"]
    v = t - row["first"] / plan["fps"]
    if key == "jiang":
        crossing(v)
    elif key == "word":
        onboat(v)
    elif key == "pier":
        dock(v)
    else:
        later(key, v, t)
    finish(t)


from autumn import *


def later(key, v, t):
    if key == "city":
        city(v)
    elif key == "avenue":
        tunnel(v)
    else:
        end(key, v, t)


from hills import *


def end(key, v, t):
    if key == "stone":
        avenue_end(v)
    elif key == "summit":
        peak(v)
    elif key == "panorama":
        notes(v - 6)
    else:
        rest(key, v, t)


from paper import *


def rest(key, v, t):
    if key == "marks":
        notes(v)
    elif key == "cross":
        passbridge(v * 1.20)
    elif key in ("lane", "palace", "bazaar"):
        through_gate(t)
    elif key in ("snip", "cutout"):
        paper_change(t - 63.5)
    elif key == "close":
        carry(v)
    elif key == "night":
        finale(v)
    else:
        raise ValueError(key)


draw_animatic = draw_rig = draw = paint_frame


def through_gate(t):
    # The opening between the eaves fills with the distant painted sky.
    # Cross the second threshold through the red lattice of a foreground panel.
    d = e(t, 50.61, 51.22)
    if d < 1:
        with focus(7 * d):
            gateview((t - 46) * 1.2)
    if 0 < d < 1:
        with focus(6 * (1 - d), d):
            portal((t - 51) * 1.452)
        glow(861, 436, 1132, "ffe7ab", 0.53 * sin(pi * d))
    elif d >= 1 and t < 55.97:
        portal((t - 51) * 1.452)
    if t > 55.02:
        a = e(t, 55.02, 55.97)
        if a >= 1:
            bazaar(t - 55.5)
            return
        x = 1982 - 2364 * a
        with crop(x, 0, 2220, 900):
            bazaar(t - 55.5)
        with move(x, 0):
            rect(
                -181,
                0,
                362,
                900,
                lin(-181, 0, 181, 0, "421a28", "bd4826", "921e21", "451728"),
            )
            for side in (-1, 1):
                with move(0, 0, side, 1):
                    for b in (122, 132, 160):
                        rect(b, 0, 3, 900, "f89d4f", 0.86)
                    for j in range(9):
                        with move(0, 124 * j):
                            curve(
                                [
                                    (0, 5),
                                    (55, 63),
                                    (0, 119),
                                    (96, 119),
                                    (96, 6),
                                    (0, 6),
                                ],
                                "f3a051",
                                3,
                                0.75,
                            )
                            curve(
                                [
                                    (0, 20),
                                    (41, 63),
                                    (0, 106),
                                    (82, 106),
                                    (82, 18),
                                    (0, 18),
                                ],
                                "e37c3c",
                                2,
                                0.85,
                            )
                            dot(0, 63, 13, "ffbf67")


def paper_change(t):
    # Match the red silhouette to the left side of the paper on the lighted screen.
    lift = e(t, -0.16, 0.155)
    if lift < 1:
        with focus(9 * lift):
            snips(4 + t)
    if lift > 0:
        with focus(7 * (1 - lift), lift):
            unfold(t)
