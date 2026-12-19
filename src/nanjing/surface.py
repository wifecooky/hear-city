from light import *
import ctypes as ct
from pathlib import Path
import numpy as np


@lru_cache(1)
def render_river():
    p = Path(__file__).resolve().parents[2] / "build/nanjing/qinhuai.so"
    engine = ct.CDLL(str(p)).river
    engine.argtypes = (
        [ct.c_void_p, ct.c_int, ct.c_int] * 3 + [ct.c_float] * 4 + [ct.c_int]
    )
    engine.restype = None
    return engine


def surface_image(layer):
    ref = layer[0]
    frame = np.asarray(ref)
    assert frame.flags["C_CONTIGUOUS"]
    if ref.colorType() != sk.ColorType.kRGBA_8888_ColorType:
        frame = np.ascontiguousarray(frame[:, :, [2, 1, 0, 3]])
    return frame


def qinhuai(bank, boat, t, x, y, s, night):
    back, ship = surface_image(bank), surface_image(boat)
    res = np.empty((448, 1920, 4), np.uint8)

    def params(a):
        return [a.ctypes.data, a.shape[1], a.shape[0]]

    render_river()(*params(back), *params(ship), *params(res), t, x, y, s, int(night))
    im = sk.Image.fromarray(res, colorType=sk.ColorType.kRGBA_8888_ColorType)
    blit(im, 0, 528, 1600, 372)


def sidelight(t, late):
    # bounce and specular reflection belong on the bank before the water samples it
    st = 1 if late else 0.69
    if late:
        for j in range(20):
            x = 272 + 55 * j
            k = 0.5 + 0.5 * sin(0.91 * t + 0.36 * j)
            glow(x, 451, 65, "ff9b3a", 0.1 + 0.1 * k, 1.31)
            dot(x, 485, 2.6, "ffcf52", 0.65)
            glow(x, 484, 14, "ffb045", 0.27 + 0.21 * k)
        glow(801, 378, 128, "ffdc62", 0.19 + 0.057 * sin(1.4 * t), 0.86)
        # Warm grazing light picks up the projecting gold. It also enters the river sampler.
        for sign in (-1, 1):
            for i, (xx, yy) in enumerate(
                [
                    (293, 386),
                    (353, 392),
                    (407, 351),
                    (464, 386),
                    (548, 339),
                    (631, 392),
                    (705, 366),
                ]
            ):
                x = 800 + sign * (800 - xx)
                amp = (0.5 + 0.5 * cos(1.21 * t - 0.62 * i + 0.27 * sign)) ** 3
                glow(x, yy, 33, "ffbd36", 0.09 + 0.27 * amp)
                glow(x - 3 * sign, yy - 7, 10, "ffffa3", 0.1 + 0.43 * amp)
        for x in (231, 1369):
            for j in (-1, 1):
                glow(x + j * 14, 270, 21, "ffb632", 0.38)
        for i in range(74):
            x = 12 + i * 22
            k = 0.63 + 0.24 * cos(i * 0.43 + t)
            dot(x, 511, 2.1, "ffe1ae", k)
            glow(x, 512, 10, "ffad5a", k * 0.44, 0.68)
    for i in range(17):
        x = 16 + 99 * i
        if late and 206 < x < 1392:
            continue
        k = 0.55 + 0.41 * sin(i * 4.41 + 0.8 * t)
        for j in range(2):
            y = 469 - 100 * j
            glow(x, y, 42, "ffac41", st * (0.13 + k * 0.16), 1.35)
            if i % 3 == 1:
                dot(x, y - 40, 2.55, "ffedb6", 0.95)
    for x in (64, 169, 1394, 1499) if late else (6, 380, 920, 1160):
        glow(x, 457, 63, "ff8a3c", st * (0.42 + 0.08 * sin(x + 1.32 * t)), 1.27)
        glow(x, 464, 28, "ffe58d", st * (0.31 + 0.18 * sin(x + 2.14 * t)), 1.1)
