"""Inspect real pixels near the grip on every frame of the sugar-bird shot."""
from pathlib import Path
from math import sin,cos,radians
import subprocess,sys,json,numpy as np
import art,tourist

def test(video):
    # Read the actual unscaled frames, not hand poses rendered separately.
    cmd=['ffmpeg','-nostdin','-v','error','-ss','32','-t','5','-i',video,'-an',
         '-vf','crop=560:628:240:884,format=rgb24','-f','rawvideo','-']
    samples=[]
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as proc:
        for i in range(240):
            t=32+i/48
            T=art.walkclock(t)
            x,y,q,b=tourist.girl_pos(T)
            hx,hy,rot,_,_=tourist.wrist(T,False)
            hx-=x;hy-=y
            ax,ay,ex,ey,rx,ry=tourist.arm_pose(T,(hx,hy,rot),q,b)
            # The local position of the two near fingers, the shaft as it
            # emerges on each side and a line from the inside of the cuff to
            # the metacarpus. The red channel of the skin is warmer than the
            # wood or the green background.
            a=radians(rot)
            points=[(hx-k*sin(a),hy+k*cos(a)) for k in [-11.4,-3,-22,17]]
            points.extend([(rx+d*(rx-ex)/84,ry+d*(ry-ey)/84) for d in range(-6,5)])
            frame=np.frombuffer(proc.stdout.read(560*628*3),np.uint8).reshape(628,560,3)
            row=[]
            for u,v in points:
                lx=round((81+4*art.ease(t,32,33.64)+3.42*u)*1.2)-240
                ly=round((669+(v+389)*3.42)*1.2)-884
                assert 2<=lx<558 and 2<=ly<626,(t,lx,ly)
                row.append(frame[ly-1:ly+2,lx-1:lx+2].mean(axis=(0,1)))
            samples.append(row)
    assert proc.returncode==0
    a=np.array(samples)
    print(a.min(axis=0).astype(int),a.max(axis=0).astype(int))
    summary=dict(samples=len(samples),fingers_past_rod=np.where(np.min(a[:,:2,2],axis=1)<110)[0].tolist(),
                 no_bamboo=np.where(np.max(a[:,2:4,2],axis=1)>114)[0].tolist(),
                 cuff_gap=np.where(np.min(a[:,4:,0],axis=1)<194)[0].tolist())
    print(str(summary)[:220])
    Path('proof/pinch.json').write_text(json.dumps(summary))
    assert not any(v for k,v in summary.items() if k!='samples')
if __name__=='__main__':test(sys.argv[1])
