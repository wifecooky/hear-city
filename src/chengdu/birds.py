"""Black-naped orioles. Root at breast. Local forward is to the right."""
from base import *
import remiges as wing
from math import tau,radians
def chirp(t,russet):
    strokes=[(1.54,.46),(61.96,.51),(66.94,.47),(69.02,.49)] if russet else [( .47,.147),(.727,.246),(7.74,.13),(7.96,.206),(17.04,.145),(17.3,.19),(33.56,.15),(33.815,.23),(44.33,.147),(44.586,.233),(60.43,.15),(60.67,.228),(65.83,.155),(66.09,.252),(68.1,.16),(68.37,.227)]
    return max([pulse(t,a-.01,a+d*.29,a+d) for a,d in strokes])
def root(t,fold,squash=0):
    return 39+fold*(7+1.46*sin(4.2*t))-squash
def footpos(t,fold,step,squash,i):
    y=lerp(17,root(t,fold,squash),step)
    x=lerp(-43+5*i,4+i*11,step)
    return x,y
def foot(t,fold,step,squash,i):
    x,y=footpos(t,fold,step,squash,i)
    j=(x-9*step+4,y-12+2*i)
    cur([(-11+10*i,9),j,(x,y)],'573d33',3.3)
    cur([(-11+10*i,9),j,(x,y)],'c58a50' if i>0 else '754a35',1.79)
    for l in [-1,1]:
        cur([(x,y),(x+9*l,y-2,x+8.75*l,y+6*step)],'694032',2.19)
        cur([(x,y-.4),(x+8*l,y-2,x+8.75*l,y+3*step)],'e7b675',1.08)
    if i==1:cur([(x-3,y),(x-2,y-3,x+3,y+4)],'875336',1.4)
def wingcoat(angle,side,bat,roll,brake,fold,size):
    # Distal feathers continue rotating after the elbow stops.
    f=fold+side*.035*sin(fold*pi)
    cover=ease(f,.64,.948) if side>0 else ease(f,.51,.90)
    if cover>.999:return
    with layer(1-cover) if cover>0 else move():
        r=wing.geometry(angle-.052*(side<0),side,bat,roll,brake,f,.329)
        wing.plumage(r,level=3 if side>0 else 2)

def oriole(x,y,s,t,d=1,russet=False,fold=1,feet=None,squash=0,pitch=0,head=0,phase=0,roll=0,bat=1,time=None,call=None):
    feet=fold if feet is None else feet
    c=chirp(t,russet) if call is None else call; tone='ffa524' if russet else 'ffcf1a';light='ffe349' if russet else 'fff462'
    a=phase+tau*(time if time is not None else t)*(3.21 if russet else 3.47)
    approach=time is not None and 42<t and feet is not None
    if approach:
        # A last upstroke, momentary suspension, then both wrists sweep back.
        v=min(time,-.073)
        a=1.11+tau*(3.26*(v+.073)+3.26*(1-((.073-min(time,.073))/.146)**2)*.073*(time>-.073))
        bat=1-.18*ease(time,-.47,-.12)
        roll=.13*sin(6*time-.3)*(1-fold)
    with move(x,y,s*d,s,rot=pitch*d):
        if feet>.001:
            for i in [-1,1]:foot(t,fold,feet,squash,i)
        with move(0,0,1,rot=-24*fold-9*max(0,feet-fold)):
            with move(-29,-1,1,rot=-6-8*fold+cos(a-.7)*3*(1-fold)+2.2*fold*osc(t*1.83,russet)+squash*.92):
                for j in range(-2,3):
                    with move(0,0,1,rot=j*(3.0+2.04*fold+6.5*max(0,feet-fold))):
                        L=90-1.52*j*j
                        poly([(4,-5),(-27,-7,-L,-7,-L-1,-2),(-L-3,5,-L+5,8,0,5)],lin(-L,0,-9,0,'142031','364149','192632'))
                        if j:poly([(-L+13,-5),(-L-2,-8,-L-6,1,-L,4),(-L+3,7,-L+10,7,-L+17,6),(-L+10,1,-L+13,-5)],tone)
                        cur([(-6,0),(-39,-2,-L+4,1)],cream,.62,.44)
            brake=max(feet-.29*fold,0)
            wingcoat(a,-1,bat,roll,brake,fold,s)
            poly([(-66,-6),(-31,-15,-8,-33,27,-33),(44,-30,66,-14,53,10),(35,44,-23,33,-46,10)],lin(4,-31,-9,35,light,tone,'f18b12','ffd454'))
            poly([(-31,18),(13,31,38,15,46,-2),(55,18,9,48,-31,18)],'ffe579',.68)
            for i in range(8):
                cur([(32-6*i,14+sin(i*.6)*4),(32-6*i,19,28-6*i,23)],'fff58a',1.2,.33)
            for i,(u,v,w,b) in enumerate(ls[:45]):
                x=7+u*32;y=9+v*13-x*.087
                cur([(x,y),(x-1,y+3,x-4,y+4)],'fff9aa' if i%3 else 'b26720',.6+w,.52*b)
            with move(36,-16-2*c,1,rot=22*fold+head-7*c+3*osc(t*.9,russet+.2)*fold):
                poly([(-24,-8),(-15,-43,26,-34,30,-6),(38,18,15,38,-4,37),(-21,32,-32,8,-24,-8)],lin(-13,-31,16,27,light,tone,'eda127'))
                cur([(-18,-21),(-4,-34,16,-30,23,-20)],'fff488',1,.96)
                poly([(-27,-12),(-14,-6,3,-15,29,-7),(33,-4,30,2,25,2),(7,0,2,14,-31,4)],'192531')
                for j in range(5):
                    cur([(-26,-10+2.7*j),(-21,2*j-5,-14,2*j-6)],'6e836a',.54,.57)
                cur([(-15,-18),(-3,-26,15,-27,22,-18)],'fff5a2',1.6,.51)
                cur([(5,4),(12,8,21,2)],tone,.78,.78)
                dot(12,-3,6.57,'69321e');dot(12,-3,5.85,'cf5421');dot(12,-3,4.32,'111622');dot(13.3,-4.73,1.75,white)
                q=(t+.65*russet+.6)%3.07
                if q<.09:oval(12,-3,6.4,6*max(0,sin(q/.09*pi)),'172330')
                poly([(25,-4),(37,-7,51,1,56,7),(41,3,29,4,23,2)],lin(24,0,55,1,'e77837','c1492d','602a26'))
                with move(25,1,1,rot=16*c):
                    poly([(0,1),(13,1,24,3,30,6),(8,11,-3,6,0,1)],'b94427')
                    cur([(0,2),(8,0,26,5)],'66242a',1)
                cur([(26,-3),(30,-5,43,-2)],'ffbd73',.8)
                dot(32,-2,.88,'6b3628')
            wingcoat(a,1,bat,roll,brake,fold,s)
            if fold>.56:
                with layer(ease(fold,.56,.875)) if fold<.875 else move():
                    poly([(19,-11),(-8,-39,-29,-7,-89,7),(-65,16,-14,27,17,1)],lin(-35,-17,-11,15,'132232','303e48','131c2d'))
                    for j in range(5):
                        cur([(-73+j*5,7+j),(-42,3+j*3,-12+j*3,-11+j*2)],'8e8e6a',.69,.77)
                    poly([(-43,1),(-22,-5,0,-23,13,-14),(26,-4,6,5,-3,0),(-26,3,-37,13,-61,11)],'172434')
                    cur([(-61,11),(-39,10,-32,3,-26,3)],tone,3)
                    cur([(-21,0),(-16,2,-9,1,-1,-4)],tone,1.75)
                    cur([(-25,-10),(-9,-22,9,-21,17,-12)],'f9c02e',2)
                    for i in range(6):
                        x=8-i*5
                        cur([(x,-9+.75*i),(x-3,-4+i,x-7,-5+1.2*i)],'728076',.81,.79)
                    cur([(-64,12),(-41,14,-25,9,-13,9)],'ffc648',1,.63)
def perched(x,y,s,t,d=1,russet=False,head=0,squash=0):
    oriole(x,y-root(t,1,squash)*s,s,t,d,russet,1,1,squash=squash,head=head)
def departure(t,at,x,y,s,d=1,russet=False):
    p=t-at
    down=9*pulse(p,-.286,-.115,.05)+(0 if russet else 2*osc(t))*(1-ease(p,-.28,-.08))
    prev=-9+8*sin(t*2.5+1)-9*chirp(t,True) if russet else -6+8*sin(t*3)
    head=lerp(prev,-7,ease(p,-.285,.05))
    fold=1-ease(p,-.106,.177);feet=1-ease(p,0,.21)
    v=max(0,p)
    X=x+d*(339*v+166*v*v)
    Y=y-root(t,fold,down)*s-(237*v+79*sin(v*2.66))+11*sin(v*21)*ease(p,0,.26)
    oriole(X,Y,s*(1-.17*clamp(v)),t,d,russet,fold,feet,down,-10*ease(p,0,.24),head,phase=1.62,time=p)
def twig(y,t,s=1,x=0,sg=1,night=False):
    deep='231d29' if night else '412c21';light='ba7952' if not night else '93562c'
    with move(x,y,s*sg,s):
        v=[(-988 if night else -223,69),(-223,69),(-64,54,114,42,222,6),(441,-15,585,14,798,-8),(980,-25,1021,-74,1114,-72),(1634,-172)]
        cur(v,deep,29);cur(v,light,17)
        cur([(-201,61),(-37,43,148,18,221,1),(365,-4,597,12,815,-12),(968,-25,1052,-81,1114,-75)],'fcc46d',4,.63)
        for u in [162,716,881]:
            with move(u,0,.84,rot=2.3*osc(t*.64,u)):
                cur([(0,8),(27,24,107,22,135,108)],deep,6)
                for j in range(6):leaf(40+j*19,25+j*j*3,1.07+j*.097,45+(-1)**j*39,('254947' if j%2 else '368268') if night else ('568337' if j%2 else '91ae36'))
def land(t,at,x,y,s,d,second):
    a=t-at;q=clamp(-a/1.41)
    fold=ease(a,.003,.566)
    feet=ease(a,-.372,-.048)
    bend=8.25*pulse(a,-.01,.082,.298)-1.83*pulse(a,.203,.331,.54)
    sz=s*(1-.52*q)
    h=x-d*(763*q**1.47)
    V=y-(212*q**1.8+127*sin(q*2.49)+8*sin(q*27)*ease(q,.13,.49))
    return h,V-root(t,fold,bend)*sz,sz,-12*pulse(a,-.62,-.226,0),feet,fold,bend
