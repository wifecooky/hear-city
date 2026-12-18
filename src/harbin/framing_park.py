"""One optical centre for the whole park. Never animate an exhibit's ground position."""

from design import *

PALACE_X, PALACE_Z = 350.0, 0.424
PALACE_Y = 523 + 3 * sin(24) + 148 + (551 - 492) * PALACE_Z
WHEEL = (1349.0, 440.0, 176.0)
SCULPTURE = (894.0, 672 + 0.32 * (523 + 3 * sin(24) + 148 - 640), 0.796)
PAN = 156.0
# The optical centre maps the last slide camera exactly onto the shot of the castle.
Z0 = 1.473 / PALACE_Z
X0 = 800 + 1.473 * (923 - 163 - 36 * sin(0.52 * 60) - 800)
Y0 = 523 + 3 * sin(24) - 62 + 1.473 * (551 - 450)
PX = (Z0 * PALACE_X - X0) / (Z0 - 1)
PY = (Z0 * PALACE_Y - Y0) / (Z0 - 1)


def zoom(t):
    return Z0 ** (1 - E(t, 60, 63.68))


def projector(t):
    z = zoom(t)
    return PX * (1 - z), PY * (1 - z), z


def screen(t, x, y):
    left, top, z = projector(t)
    return left + x * z, top + y * z
