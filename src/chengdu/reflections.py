from pathlib import Path
import ctypes as ct
import numpy as np
import skia as sk
from functools import lru_cache
from base import ik,move
rgba=sk.ColorType.kRGBA_8888_ColorType
linear=sk.SamplingOptions(sk.FilterMode.kLinear)
@lru_cache(1)
def waves():
    lib=ct.CDLL(str(Path('build/water.so').resolve()))
    p,i,f=ct.c_void_p,ct.c_int,ct.c_float
    lib.ripples.argtypes=[p,p,i,i,i,i,f,p,f,f,f]
    lib.ripples.restype=None
    lib.birdref.argtypes=[p,p,i,i,f]
    lib.birdref.restype=None
    return lib
def picture(w,h,paint):
    old=ik.C;surf=sk.Surface(w,h)
    try:
        ik.C=surf.getCanvas()
        ik.C.clear(0)
        paint()
        surf.flushAndSubmit()
        return surf.makeImageSnapshot().toarray(colorType=rgba)
    finally:ik.C=old
@lru_cache(1)
def bank_pixels(img):
    # Ripple integration: subpixel lights occupy an area on the water.
    p=sk.Surface(img.width(),img.height())
    f=sk.Paint(ImageFilter=sk.ImageFilters.Blur(2.4,2.95,sk.TileMode.kClamp))
    p.getCanvas().drawImage(img,0,0,linear,f)
    return p.makeImageSnapshot().toarray(colorType=rgba)
def draw_river(t,bank,boat,px,py,scale,bottom):
    b=bank_pixels(bank)
    dst=np.empty((int((bottom-934)*1.2)+2,1280,4),np.uint8)
    waves().ripples(dst.ctypes.data,b.ctypes.data,b.shape[1],b.shape[0],1280,len(dst),t,
                    None if boat is None else boat.ctypes.data,px,py-934,scale)
    with move(-84,933.9,1/1.2):
        ik.C.drawImage(sk.Image.fromarray(dst,colorType=rgba),0,0,linear)
def bird_ref(t,paint):
    def frame():
        with move(59,342,1.16):paint()
    orig=picture(1200,444,frame)
    dst=np.empty_like(orig)
    waves().birdref(dst.ctypes.data,orig.ctypes.data,1200,444,t)
    with move(0,159,1,-.82):
        with move(-59/1.16,-342/1.16,1/1.16):
            ik.C.drawImage(sk.Image.fromarray(dst,colorType=rgba),0,0,linear)
