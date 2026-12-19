"""杜甫草堂。两只鸟相向停在一根柳枝，右鸟回身离枝，左鸟跳到空出来的地方。"""
from birds import *
from dataclasses import dataclass
from math import exp

TURN=(4.24,4.61)
HOP=(6.115,6.583)
LEAVE=(8.945,5.132)
def pair_calls(t,partner):
    if partner:
        return max(pulse(t,start-.013,start+.126,start+.485) for start in (1.39,3.41))
    return max(max(pulse(t,start-.01,start+.054,start+.146),
                   pulse(t,start+.242,start+.346,start+.496)) for start in (.37,2.41,6.91))
def gust(t):
    return ease(t,4.28,5.25)-ease(t,5.52,6.56)
def dawn_branch(t):
    return (758+3.1*sin(t*2.16)+7.6*gust(t)*sin(t*5.5)
            -5.2*pulse(t,5.14,5.225,5.45)+5.7*pulse(t,6.55,6.663,6.84))
def dawn_lens(t):
    pan=ease(t,6.065,7.43)
    z=1.027+.052*ease(t,0,4.19)-.066*ease(t,4.17,5.56)+.238*pan
    return 450-188*pan+15*ease(t,4.35,5.42),806+41*ease(t,4.105,5.52)-18*pan,z

@dataclass
class Pose:
    x:float
    y:float
    size:float
    fold:float
    feet:float
    down:float
    pitch:float
    head:float
    angle:float
    phase:float
    chirp:float

def sunrise(t,partner):
    # All offsets above the twig are measured in the moving willow's coordinates.
    start,end=TURN if partner else HOP
    p=t-LEAVE[partner]
    q=clamp((t-start)/(end-start))
    rise=4*q*(1-q)
    u=ease(t,start-.002,end+.008)
    c=pair_calls(t,partner)
    side=1 if not partner else -cos(pi*u)
    if partner:
        x=626+36*u
        s=1.64
        # Partner turns on a small hop, then waits a beat facing the outgoing arc.
        look=-3+5*sin(3.8*t)+12*pair_calls(t-.12,False)-17*c-14*ease(t,4,4.22)
        look+=15*ease(t,4.485,4.666)-20*ease(t,4.71,5.11)
        hop=49*rise
        spread=0.
    else:
        x=268+294*u
        s=1.705
        look=(-4+5*cos(t*3.63)+14*pair_calls(t-.1,True)-17*c
              -34*ease(t,5.11,5.74)+49*ease(t,5.79,6.12)-19*ease(t,6.22,6.84)
              +30*pulse(t,7.39,7.732,8.06)-25*ease(t,7.94,8.40))
        hop=103*rise
        spread=.64*rise**1.65
    look=lerp(look,-6,ease(p,-.23,.12))
    squash=(7.3*pulse(t,start-.19,start-.061,start+.039)+
            8*pulse(t,end-.029,end+.043,end+.19)+9*pulse(p,-.23,-.08,.028))
    squash+=1.7*cos(t*3.46)-2*c
    v=max(0.,p)
    a=v-.023*(1-exp(-v/.023))
    s*=1-.23*ease(v,0,1.22)
    f=1-ease(p,-.12,.156)-spread
    feet=(1-ease(p,0,.194))*(1-.76*rise)
    x+=395*a+134*a*a
    y=dawn_branch(t)-lerp(11.7,14.1,u)-root(t,f,squash)*s-hop
    y-=248*a+103*sin(a*2.29)-7*sin(21*v)*ease(p,0,.26)
    pitch=-29*ease(p,0,.152)+24*ease(p,.13,.80)-12*rise*cos(pi*q)
    phase=1.64+tau*p*(3.21 if partner else 3.47)
    if start<t<end:phase=1.04+tau*q
    return Pose(x,y,s,f,feet,squash,pitch,look,side,phase,c)

def wheel(b,t):
    u=b.angle
    v=sqrt(max(0,1-u*u))
    # Tail vanishes in depth as the shoulders pivot. View-dependent fan spread.
    with move(b.x,b.y,b.size):
        for j in (2,-2,1,-1,0):
            a=radians(38+j*5.1-2*osc(t*1.83,1)-b.down*.92)
            length=91-1.52*j*j
            x=-(26+length*cos(a))*u-9*j*v
            y=11+length*sin(a)*u*u+(25-j*j*1.1)*v*v
            cur([(-25*u,9),(x*.855,y*.85,x,y)],'172635',12.75)
            if j:cur([(x*.925,y*.924),(x,y)],'ffb027',8.15)
            cur([(-27*u,8),(.848*x,.864*y)],'66746c',.59,.8)
        # Two shoulder joints on an ellipsoid, the distal tip on the far
        # side passes behind the breast, never through the chest.
        def covert(k):
            near=u*k<0
            d=-k
            x=k*(27.3*v if near else 35*v**5)
            y=-3+4*v
            width=(.968*abs(u)+.25*v) if near else .30
            rot=-d*(24*abs(u)+64*v*v if near else 64+12*abs(u))
            with move(x,y,d*width,1,rot=rot):
                poly([(19,-11),(-8,-39,-29,-7,-89,7),(-65,16,-14,27,17,1)],lin(-35,-17,-11,15,'132232','303e48','131c2d'))
                for j in range(5):
                    cur([(-73+j*5,7+j),(-42,3+j*3,-12+j*3,-11+j*2)],'8e8e6a',.72,.77)
                poly([(-43,1),(-22,-5,0,-23,13,-14),(26,-4,6,5,-3,0),(-26,3,-37,13,-61,11)],'172434')
                cur([(-61,11),(-39,10,-32,3,-26,3)],'ffb525',3)
                cur([(-25,-10),(-9,-22,9,-21,17,-12)],'f9c02e',2)
                cur([(-21,0),(-16,2,-9,1,-1,-4)],'ffb628',1.75)
        # Only the ankle is drawn over the tail.
        for k in (-1,1):
            x0=4*u+k*11
            y0=17+(root(t,1,b.down)-17)*b.feet
            cur([(5*u+k*11,9),(x0-2*u,20),(x0,y0)],'975433',3.3)
            for i in (-1,1):cur([(x0,y0),(x0+i*7,y0-2,x0+i*9,y0+4)],'be8046',2.2)
        near=-1 if u>0 else 1

        covert(-near)
        with move(-1*u,0,1,rot=-24*u):
            rx=55-20*v*v
            oval(0,0,rx,31+4*v,lin(-8,-29,9,34,'ffe659','ffa629','f08b16','ffcd46'))
            for j in range(8):
                x=19*u-14+4*j
                cur([(x,14),(x+2*u,19,x-2*u,24)],'fff58a',1.3,.49)
        covert(near)
        # Both eyes stay on the spherical head. Bill leads the breast.
        h=sin(min(pi/2,atan2(u,v)+.29*v))
        e=sqrt(max(0,1-h*h))
        with move(26.45*u,-29-5*v,1,rot=(b.head-2)*h):
            oval(3*h,1,30-3*v,34,lin(-13,-31,16,27,'ffe34c','ffa626','eda127'))
            cur([(-15,-21),(-4,-34,13,-30,21,-20)],'fff78d',1,.69)
            poly([(3*h-28+3*v,-9),(3*h-9,-8,3*h+10,-17,3*h+28-3*v,-8),
                  (3*h+29-3*v,3),(3*h+4,1,3*h-10,12,3*h-29+3*v,3)],'192531')
            for k in (-1,1):
                x=12*h+18.7*k*e
                radx=6.45*(1-ease(-k*h,.19,.52))
                if radx<=0:continue
                with move(x,-3,radx/6.45,1):
                    dot(0,0,6.12,'d65423');dot(0,0,4.53,'111622');dot(1,-1.7,1.7,white)
            X=56*h;W=25*h;d=8*e
            poly([(W-d,-3+4*e),(W+9*h,-8+5*e,X,6+8*e),(W+d,7+2*e),(W-d,4+3*e)],lin(0,-4,0,9,'f99349','b03326'))
            cur([(W-d,2+4*e),(X,6+6*e),(W+d,2+4*e)],'622932',1.2)
def morning_pair(t):
    y=dawn_branch(t)
    twig(y,t)
    for partner in (False,True):
        b=sunrise(t,partner)
        if b.x-b.size*143>1040:continue
        if partner and abs(b.angle)<.993:
            wheel(b,t)
        else:
            side=1 if b.angle>0 else -1
            freq=3.21 if partner else 3.47
            oriole(b.x,b.y,b.size,t,side,partner,b.fold,b.feet,b.down,
               b.pitch,b.head,b.phase-tau*freq*t,bat=.79 if HOP[0]<t<HOP[1] else 1,call=b.chirp)
