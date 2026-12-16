import ctypes as ct
import ink
from math import cos


from locations import BUILD

lib = ct.CDLL(str(BUILD / "ripples.so"))
fl = ct.c_float
screen = None
camera = (1, 0, 0)
aperture = left = 0
centre = (800, 410)


def ptr():
    ink.C.flush()
    h, w, _ = screen.shape
    return ct.c_void_p(screen.ctypes.data), w, h


def water(level, t, night=0, boat=None, light=848, pond=False):
    if screen is None:
        return
    p, w, h = ptr()
    s, ox, oy = camera
    k = w / 1600
    vals = (
        k * s,
        k * ox,
        k * oy,
        level,
        t,
        *(boat.water_args() if boat else (0, 0, 0, 1, 0, 0.21, 0, 0)),
        light,
        night,
        aperture,
        left,
        *centre,
    )
    lib.ripples(p, w, h, *map(fl, vals), int(pond))


def soften(radius):
    if screen is None or radius < 0.78:
        return
    p, w, h = ptr()
    lib.blur(p, w, h, fl(radius * w / 1600.0))


def finish(n):
    p, w, h = ptr()
    lib.tone(p, w, h, n, fl(0.20 + 0.016 * cos(n / 92)), fl(1))


def plate():
    ink.C.flush()
    return screen.copy()


def reveal(before, defocus, x, y, r, u):
    p, w, h = ptr()
    lib.iris(
        p,
        ct.c_void_p(before.ctypes.data),
        ct.c_void_p(defocus.ctypes.data),
        w,
        h,
        *map(fl, (x, y, r, u)),
    )


def rack(radius, amount):
    if amount <= 0.0:
        return
    sharp = plate() if amount < 1 else None
    soften(radius)
    if sharp is not None:
        p, w, h = ptr()
        lib.blend(p, ct.c_void_p(sharp.ctypes.data), w, h, fl(amount))
