"""Render each frame at the delivery size. A shot can be replaced without retiming its neighbours."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import json,os,sys,subprocess,time
plan=json.loads(Path('film.json').read_text())
fps=48
def make(i):
    from render import surface
    import ink,skia as sk, art
    start=time.monotonic()
    w,h=1080,1920
    buf,surf=surface(w,h,w/900,Path(sys.argv[1]))
    rng=np.random.default_rng(693)
    pix=np.empty_like(buf)
    v=rng.normal(126,37,(h,w)).clip(0,255).astype(np.uint8)
    pix[:,:,:3]=v[:,:,None];pix[:,:,3]=255
    grain=sk.Image.fromarray(pix,colorType=sk.ColorType.kRGBA_8888_ColorType)
    brush=sk.Paint(Alphaf=.08,BlendMode=sk.BlendMode.kOverlay)
    row=plan['shots'][i]
    base=sum(j['seconds'] for j in plan['shots'][:i])*fps
    n=row['seconds']*fps
    out=Path("build/master-"+row['id']+".mp4")
    temp=out.with_suffix('.rendering.mp4')
    cmd=['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{h}','-r',str(fps),'-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-tune','animation','-threads','4','-crf','16','-movflags','+faststart',str(temp)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
        for j in range(n):
            t=(base+j)/fps
            # The camera is moving quickly past timber, tiles and reflection.
            # Integrate a half-frame exposure only on this piece of the pan.
            if 61.32<t<64.93:
                span=.22*art.ease(t,61.32,61.62)*(1-art.ease(t,64.28,64.93))
                for k in (-1,0,1):
                    with ink.move():art.draw_portrait(plan,row,j/(n-1),t+k*span/fps)
                    surf.getCanvas().flush()
                    if k==-1:total=buf.astype(np.uint16)
                    else:total+=buf
                buf[:]=((total+1)//3).astype(np.uint8)
            else:
                with ink.move():art.draw_portrait(plan,row,j/(n-1),t)
            with ink.move(0,0,900/w):ink.C.drawImage(grain,0,0,sk.SamplingOptions(),brush)
            surf.getCanvas().flush()
            enc.stdin.write(buf.data)
    if enc.returncode:raise SystemExit('H.264')
    temp.replace(out)
    print(row['id'],n,'frames',round(time.monotonic()-start,2),'s',flush=True)
def do(i):
    subprocess.run([sys.executable,__file__,sys.argv[1],'one',str(i)],check=True)
if __name__=='__main__':
    if sys.argv[2:3]==['one']:make(int(sys.argv[3]))
    elif sys.argv[2:3]==['join']:
        Path('build/cuts.txt').write_text(''.join('file master-%s.mp4\nduration %s.000\n'%(row['id'],row['seconds']) for row in plan['shots']))
        subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i build/cuts.txt -map 0:v -c:v copy -movflags +faststart build/master.mp4'.split(),check=True)
    else:
        with ThreadPoolExecutor(int(os.getenv('CHENGDU_JOBS', '3'))) as pool:
            list(pool.map(do,[i for i,row in enumerate(plan['shots']) if len(sys.argv)==2 or row['id'] in sys.argv[2:]]))
