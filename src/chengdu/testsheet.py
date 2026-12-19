from pathlib import Path
from render import surface
import art,ink,skia as sk,numpy as np,sys
def save(buf,path):
    im=sk.Image.fromarray(buf,colorType=sk.ColorType.kRGBA_8888_ColorType)
    im.save(str(path),sk.EncodedImageFormat.kJPEG,94)
if __name__=='__main__':
    cols=int(sys.argv[2]);times=[float(v) for v in sys.argv[3:]]
    w,h=(216,384) if cols>=4 else (288,512)
    sheet=np.zeros((((len(times)-1)//cols+1)*h,cols*w,4),np.uint8)
    buf,surf=surface(w,h,w/900,Path(sys.argv[1]))
    for i,t in enumerate(times):
        with ink.move():
            if hasattr(art,'draw_portrait'):art.draw_portrait({},None,0,t)
            elif t<4 or 21<=t<28:art.porcelain(t,t>=21)
            else:art.check(t)
        surf.getCanvas().flush();x=i%cols*w;y=i//cols*h;sheet[y:y+h,x:x+w]=buf
    save(sheet,'build/check.jpg')
