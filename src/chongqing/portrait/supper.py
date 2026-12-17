"""Follow the lantern, transfer to a copper rim and reframe the tram doors."""

from math import sin, pi, cos
from ink import dot, glow, lin, line, move, oval, poly, rect, vert
from scenery import E, cream, inkblue, layer, navy
from hotpot import rolling, steam_threads
import streets as st
import passage as pa
from day9 import lane


def kettle(t):
    # Framing changes gradually from a matched circle to a whole place setting.
    return (
        450 - 17 * E(27.3, 30.6, t) * (1 - E(30.75, 32.43, t)),
        761 + 32 * E(25.5, 28, t) - 43 * E(30.73, 32.51, t),
        1.207
        - 0.38 * E(25.5, 28.95, t)
        + 0.07 * E(28.95, 30.79, t)
        + 1.355 * E(30.79, 32.58, t),
    )


def shade(t):
    x = 1118 - 668 * E(23.3, 25.52, t)
    y = 258 + 503 * E(23.5, 25.52, t)
    r = 101 + 366.1 * E(23.68, 25.52, t)
    return x, y, r


def lantern(t):
    x, y, r = shade(t)
    a, b, c = st.transition_lamp(t)
    with move(x, y, r / c), move(-a, -b):
        st.lantern_cut(t)


def pot(t):
    u = t - 25.5
    x, y, z = kettle(t)
    with (
        move(x, y, z, rot=(-10 + 2.63 * u) * (1 - E(30.52, 32.46, t))),
        move(-800, -450),
    ):
        rect(
            -466,
            -1022,
            2525,
            2955,
            vert(-818, 1522, "311920", "ab5633", "81402a", "361c24"),
        )
        for j in range(-9, 16):
            a = j * 134
            rect(-371, a, 2342, 5, "40212a")
            rect(-371, a + 6, 2342, 2, "d6824d")
            for k in range(8):
                line(-379, a + 17 * k + 8, 1893, a + 17 * k + 9, "e4a265", 2, 0.16)
        glow(819, 410, 1147, "ffb650", 0.25)
        # Porcelain side dishes above and below, clear of the lid and handles.
        for a, b, r, v in [
            (453, -197, 172, True),
            (911, -258, 192, False),
            (1330, -74, 159, True),
            (201, 776, 145, False),
            (516, 1112, 176, False),
            (1220, 1196, 253, True),
        ]:
            oval(a + 21, b + 19, r + 22, r + 6, "200d20", 0.27)
            st.bowl(a, b, r, v)
        with move(1266, 146, rot=-12):
            rect(-33, 64, 129, 27, "441d21", 1, 9)
            rect(-36, 61, 127, 24, "fddda4", 1, 9)
            for j in [0, 27]:
                line(j, 4, j + 33, 602, "3d1c23", 16)
                line(j + 1, 5, j + 8, 126, "ebaf55", 8)
                line(j + 4, 29, j + 5, 53, "9f281e", 9)
        with move(444, 1301, rot=-9):
            for j in [0, 32]:
                line(5, j, 547, j + 21, "33172a", 13)
                line(9, j, 155, j + 6, "d49a54", 7)
                line(42, j + 1, 51, j + 2, "e34928", 7)
        with move(800, 450):
            for j in [-1, 1]:
                oval(421 * j, 0, 65, 97, "d07932", 1, 22)
                oval(421 * j, 0, 68, 98, "ffc971", 1, 7)
            dot(0, 7, 432, "341a20", 0.5)
            dot(0, 0, 421, "693332")
            dot(
                0,
                0,
                416,
                lin(
                    -420, -90, 378, 31, "d4803f", "fff4aa", "a14920", "e6a446", "ffeb94"
                ),
            )
            for i in range(0, 360, 15):
                with move(rot=i):
                    dot(400, 0, 4.5, "984524")
                    dot(401, -1, 2.7, "ffe7a0")
                    poly([(392, -32), (396, 2, 392, 43)], cream, 0.43, 1.3)
            dot(0, 0, 387, "612a28")
            dot(0, 0, 368, vert(-374, 370, "7e1e21", "ec4d19", "a12512"))
            rolling(t)
            dot(0, 0, 374, "ffaa52", 1, 9)
            dot(0, 0, 388, "efa456", 1, 3)
        steam_threads(t)
        for j in range(19):
            a = (j * 0.421 + u * 0.47) % 1
            glow(
                517 + 1030 * (j * 0.37 % 1) + 93 * cos(3 * a + j),
                675 - 837 * a,
                105 + 214 * a,
                cream,
                0.37 * sin(pi * a),
            )


def veil(t):
    alpha = E(31.30, 32.475, t) * (1 - E(32.565, 33.48, t))
    if alpha < 0.0001:
        return
    for k in range(19):
        f = (k * 0.337 + t * 0.35) % 1
        glow(
            444 + 528 * cos(k * 5.47 + f),
            1690 - 2100 * f,
            555,
            "ffe2bb",
            0.71 * alpha * sin(pi * f),
        )
    rect(0, 0, 900, 1600, "ffefd1", 0.22 * alpha)


def platform(t):
    # Stations have extra headroom for exposed girders and a platform edge.
    c = E(35.13, 36.57, t)
    z = 1.17 + 2.05 * c
    center = 450 + 142 * c
    cy = 763 + 183 * c
    deck = cy + (873 - 479) * z
    rect(-4, -4, 908, 1608, vert(0, 1600, "142337", "553932", "79544a", "2b2733"))
    # Follow the original projecting carriage transform about its passenger,
    # leaving the platform and lintel outside the growing field of view.
    tracked = E(35.18, 36.85, t)
    ratio = 1.02 - 0.051 * E(32.04, 34.82, t)
    inner = ratio + 1.14 * tracked
    dx = 800 - 268 * tracked + 102 * pa.ramp(t, 35.3, 36.32)
    dy = 479 + 124 * tracked
    with move(center, cy, z * ratio / inner), move(-dx, -dy):
        pa.station(t)
    top = cy - 479 * z
    for i in range(4):
        x = -260 + i * 475
        line(x, -155, x + 314, top - 13, inkblue, 28)
        line(x + 9, -155, x + 319, top - 11, "b47551", 7)
    rect(-10, top - 87, 925, 105, vert(top - 87, top + 3, "362738", "6b4237", "201b2a"))
    for i in range(14):
        x = -22 + 78 * i
        line(x, top - 80, x + 78, top - 5, "141d29", 13)
        line(x, top - 73, x + 78, top - 6, "754032", 4)
    for x in (118, 598):
        rect(x, top - 13, 194, 14, "ffcc7c", 1, 5)
        rect(x + 6, top - 10, 182, 6, "fff5d6", 1, 3)
        glow(x + 94, top - 9, 213, "ffb450", 0.46, 0.39)
    rect(0, top + 2, 900, 17, "221f2d")
    with move(0, 0):
        rect(-10, deck, 920, 539, vert(deck, 1600, "da9754", "674343", "27303e"))
        rect(0, deck - 4, 900, 14, navy)
        for j in range(-5, 6):
            line(452 + j * 122, deck, 460 + j * 291, 1674, "301d2b", 3, 0.7)
        for j in range(4):
            rect(-5, deck + 44 + j * j * 36, 910, 4, "4d2f34")
        rect(-10, deck + 61, 936, 55, "f0b353")
        for x in range(0, 940, 20):
            for j in range(2):
                oval(x, deck + 79 + 21 * j, 6, 4, "9d5936")
                oval(x - 2, deck + 77 + 21 * j, 6, 3, "ffe19a")
        rect(-10, deck + 121, 936, 6, "502f2e")


def supper(t):
    if t < 25.92:
        k = E(24.95, 25.79, t)
        if k < 1:
            lane(t)
        if k > 0:
            with layer(k):
                pot(t)
        with layer(1 - E(25.31, 25.84, t)):
            lantern(t)
        x, y, r = shade(t)
        glow(x, y, 1244, "ffbf65", 0.29 * sin(k * pi))
    else:
        u = E(32.23, 32.76, t)
        if u < 1:
            pot(t)
        if u > 0:
            with layer(u):
                platform(t)
        if t < 33.49:
            veil(t)
