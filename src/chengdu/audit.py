"""检查动点与地面、手柄、椭圆枝条的关系，并对每次变脸做像素反证。"""
from pathlib import Path
from math import ceil,radians,sin,cos,floor,hypot,pi
import sys,json,numpy as np
from render import surface
from continuity import tread_clearance
import base,ink,art,tourist as girl,bamboo
def contact(t,k):
    v,x,y,screen=art.alley_tourist(t)
    fx,fy,r,h=girl.foot(v,k%2);a=radians(r)
    # 依支撑相位分别绕后跟和前掌旋转，去除机位位移
    p=-12 if r<0 else 32
    pan=.744*(x-art.alley_tourist(23)[1])
    return [screen+(fx-x+p*cos(a))*1.374+pan,fy+p*sin(a),187+.63*(art.alley_tourist(23)[1]-175)+(girl.track(k)-art.alley_tourist(23)[1]+p)*1.374,696+(k%2)*4]
def clearance(t,j):
    x,y,r,_=girl.foot(art.walkclock(t),j);r=radians(r)
    sole=[]
    for u,v in [(-12,0),(28,0),(32,0),(34,-4),(34,-8)]:
        sole.append((x+u*cos(r)-v*sin(r),y+v*cos(r)+u*sin(r)))
    return [tread_clearance(sole,[(-1000,1900,696+j*4)])]
def hand(t):
    h,v,r,x,y=girl.wrist(art.walkclock(t),not 32<=t<37)
    return [h,v,x-76*sin(radians(r)),y+76*cos(radians(r))]
def arm(t):
    T=art.walkclock(t)
    x,y,q,b=girl.girl_pos(T);hx,hy,r,u,v=girl.wrist(T,not 32<=t<37)
    sx,sy,ex,ey,rx,ry=girl.arm_pose(T,(hx-x,hy-y,r),q,b)
    return [hypot(sx-ex,sy-ey),hypot(rx-ex,ry-ey),81,84]
def flight(t):
    x,y,z=art.ridgeflight(t);r=radians(art.ridge_angle(t))
    xx=x+92*z*cos(r);yy=y+92*z*sin(r)
    X=x-114*z*cos(r);Y=y-114*z*sin(r)
    return [x,y,xx,yy,X,Y,max(0,min(xx,900)-max(0,X))/(xx-X)]
def rail_foot(t,i):
    h=art.hero(t)
    u,z=art.footpos(t-6,h.fold,h.feet,h.bend,i)
    x,y,r=art.railcam(t)
    return [h.x+h.size*u,h.y+h.size*z,x+r*art.SIZE*(4+11*i),y]
def left_perch(t,i):
    h=art.hero(t)
    u,z=art.footpos(t-6,h.fold,h.feet,h.bend,i)
    dx,dy,b=art.shore_motion(t)
    # Project the toes back onto the moving branch, including its recoil.
    X=450+(h.x+h.size*u-453-dx)/1.27
    Y=(h.y+h.size*z-707-dy)/1.27-b
    return [X,Y,287+1.6*(4+11*i),-9]
def arrival(t,i):
    t-=6
    x,y,s,pitch,step,fold,bend=art.pose_home(t)
    dx,dy=art.footpos(t,fold,step,bend,i)
    X=x-dx*s;Y=y-14+s*dy
    # top of the drawn 29-unit branch stroke at the toe
    a=0;b=1
    for k in range(18):
        q=(a+b)/2;u=1-q
        if 222*u**3+3*441*u*u*q+3*585*q*q*u+798*q**3<X:a=q
        else:b=q
    top=6*u**3-45*u*u*q+42*u*q*q-8*q**3-14.5
    return [X,Y,618-(4+i*11)*1.49,top]
def garden_contact(t,i):
    x,y,z,r,feet,fold,bend=art.land(t,44.2,628,1045,1.12,1,False)
    u,v=art.footpos(t,fold,feet,bend,i)
    X=x+z*u;Y=y+z*v
    a=0;b=1
    for k in range(19):
        q=(a+b)/2;p=1-q
        if 222*p**3+3*441*p*p*q+3*585*q*q*p+798*q**3<(X-462)/.63:a=q
        else:b=q
    top=1053+.63*(6*p**3-45*p*p*q+42*p*q*q-8*q**3-14.5)
    return [X,Y,628+1.12*(4+i*11),top]
def feeding(t):
    X,Y,R=bamboo.stick(t)
    a=radians(R)
    x,y=bamboo.grip(t,-1)
    stem_x=(x-X)*cos(a)+(y-Y)*sin(a)
    stem_y=(y-Y)*cos(a)-(x-X)*sin(a)
    return [stem_x,stem_y,-248+12*bamboo.feeding(t),0]
def jaw(t):
    q=bamboo.snap(t)
    X,Y,R=bamboo.stick(t)
    u,v=bamboo.project_pose(*bamboo.nod(t),-12,39-4*q)
    return [X,Y,u,v]
import silk
def on_willow(t,partner,foot):
    h=art.sunrise(t,partner)
    u,z=art.footpos(t,h.fold,h.feet,h.down,foot)
    sign=-1 if h.angle<0 else 1
    x=h.x+sign*h.size*u
    y=h.y+h.size*z-art.dawn_branch(t)
    lo=0;hi=1
    for _ in range(19):
        q=(lo+hi)*.5;v=1-q
        if 222*v**3+3*441*v*v*q+3*585*v*q*q+798*q**3<x:lo=q
        else:hi=q
    top=6*v**3-45*v*v*q+42*v*q*q-8*q**3-14.5
    return [x,y,(626 if sign<0 else 662) + sign*(4+11*foot)*1.64 if partner else (268 if t<6.115 else 562)+(4+11*foot)*1.705,top]
def length3(t,side):
    a,b,c=silk.joints(side,41+(t-51)*11/8)
    return [float(np.linalg.norm(b-a)),float(np.linalg.norm(c-b)),238,245]
def check_cues():
    doc=json.loads(Path('film.json').read_text())
    points=[]
    offset=0
    for row in doc['shots'][:2]:
        for e in row['events']:
            if e['file'] in ('ask.wav','answer.wav'):
                t=offset+e['at']
                other=e['file']=='answer.wav'
                ready=art.sunrise(t+.085,other)
                assert ready.chirp>.42 and ready.feet==1
                assert art.sunrise(t+.085,not other).chirp==0
                if not other:assert art.sunrise(t+.34,False).chirp>.85
                points.append([t,other])
        offset+=row['seconds']
    points.sort()
    assert [v for t,v in points]==[False,True,False,True,False]
    assert art.sunrise(points[-1][0],True).x>1100
    Path('proof/duet.json').write_text(json.dumps(points))
check_cues()
for fps in (48,24):
    tracks=[]
    def track(name,kind,start,end,func,**opt):
        i=ceil(start*fps);j=floor(end*fps)
        tracks.append(dict(name=name,kind=kind,first=i,samples=[func(k/fps) for k in range(i,j+1)],**opt))
    for k in range(7):
        T=23+(.60*k-.015)/.798
        track('巷内第%d次承重'%(k+1),'contact',max(23,T),min(27.99,T+1.139*.60/.798),lambda t:contact(t,k))
    for i in (0,1):
        for name,partner,a,b in [('左鸟同枝',False,0,6.11),('右鸟同枝',True,0,4.23),
                                  ('回身落脚',True,4.62,5.13),('跳向空位',False,6.6,8.94)]:
            # The claws wrap several units into the branch. Test both the
            # planted x coordinate and the vertical distance to the bark.
            track(name+'足%d'%i,'contact',a,b,lambda t:on_willow(t,partner,i*2-1),tolerance=2.6)
        track('川剧肩肘腕%d'%i,'contact',51,58.624,lambda t:length3(t,i*2-1),tolerance=.001)
        track('鞋底%d离地'%i,'clearance',23,27.99,lambda t:clearance(t,i),tolerance=.001)
        track('归鸟足趾%d落枝'%i,'contact',71.29,73.8,lambda t:arrival(t,2*i-1))
        track('木栏起跳%d'%i,'contact',59.53,61.28,lambda t:rail_foot(t,2*i-1),tolerance=.02)
        track('锦江先到的黄鹂%d'%i,'contact',64.98,65.98,lambda t:left_perch(t,2*i-1),tolerance=.05)
        track('茶社足趾%d落枝'%i,'contact',44.20,45.99,lambda t:garden_contact(t,2*i-1))
    track('竹节与前掌','contact',16,22.98,feeding,tolerance=.02)
    track('竹尖与咬合位置','contact',16,22.98,jaw,tolerance=.02)
    for name,x,y in [('巷中持扇',23,27.99),('举起糖画',32,36.99),('茶座摇扇',46,50.99),('散戏落扇',58.625,60.54)]:
        track(name+' · 掌心与握柄','contact',x,y,hand)
        track(name+' · 肩肘腕骨长','contact',x,y,arm,tolerance=.01)
    track('飞越城区','travel',10,15.95,flight)
    Path(f'build/tracks{fps}.json').write_text(json.dumps(dict(fps=fps,tracks=tracks),ensure_ascii=False))
buf,surf=surface(360,640,.4,Path(sys.argv[1]))
orig=base.mask
def pose(t,f):
    base.mask=lambda t,_:orig(t,f)
    with ink.move():art.draw_portrait({},None,0,t)
    surf.getCanvas().flush()
    return buf.copy()
try:
    d=[]
    for fps in (24,48):
        for n,time in enumerate([48.208,50.31]):
            match=51+(time-41)*8/11
            ix=ceil(fps*match)
            diffs=[]
            for k in (ix-1,ix):
                u=pose(k/fps,n);v=pose(k/fps,n+1)
                diffs.append(int(np.any(u!=v,axis=-1).sum()))
            d.append(dict(fps=fps,sec=match,changed_pixels=diffs))
    assert all(k['changed_pixels']==[0,0] for k in d)
    print(d);Path('proof/masks.json').write_text(json.dumps(d))
finally:base.mask=orig
