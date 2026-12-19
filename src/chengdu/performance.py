"""川剧场。颜料绘在空间曲面上。头、躯干、肩肘腕有独立的动作曲线。"""
from base import *
import base as studio
import silk
import reflections as media
import numpy as np
from functools import lru_cache
import ctypes as ct
from pathlib import Path
from math import radians,tau
S=np.sin;C=np.cos
def grid(n,m):
    u,v=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,n))
    return u,v
def rotate(x,y,z,yaw=0,nod=0,tilt=0):
    a,b,c=[radians(i) for i in (yaw,nod,tilt)]
    x,z=x*cos(a)+z*sin(a),z*cos(a)-x*sin(a)
    y,z=y*cos(b)+z*sin(b),z*cos(b)-y*sin(b)
    return x*cos(c)-y*sin(c),y*cos(c)+x*sin(c),z
def masktex(t,form):
    def paint():
        with move(340,380,2):
            rect(-182,-210,361,460,'170e1a')
            studio.mask(t,form)
    return media.picture(680,760,paint)
@lru_cache(1)
def shader():
    lib=ct.CDLL(str(Path('build/stage.so').resolve()))
    p,f,i=ct.c_void_p,ct.c_float,ct.c_int
    lib.mesh.argtypes=[p,p,i,i,f,f,f,p,i,i,p,i,i,i,f];lib.mesh.restype=None
    return lib
class Body:
    def __init__(self,t,R):
        self.R=R
        self.w=round(1388*R);self.h=round(1690*R)
        self.X=self.w*.5;self.Y=round(568*R)
        self.rgba=np.zeros((self.h,self.w,4),dtype=np.uint8)
        self.depth=np.full((self.h,self.w),-5e3,dtype=np.float32)
        self.light=sin(t*1.63)
    def surface(self,x,y,z,u,v,color,kind=0):
        arr=np.ascontiguousarray(np.stack(np.broadcast_arrays(x,y,z,u,v),axis=-1),dtype='f4')
        shader().mesh(self.rgba.ctypes.data,self.depth.ctypes.data,self.w,self.h,self.R,self.X,self.Y,arr.ctypes.data,*arr.shape[:2],color.ctypes.data,color.shape[1],color.shape[0],kind,self.light)
    def draw(self):
        with move(-self.X/self.R,-self.Y/self.R,1/self.R):
            ik.C.drawImage(sk.Image.fromarray(self.rgba,colorType=media.rgba),0,0,media.linear)
@lru_cache(1)
def skull():
    u,v=grid(112,146)
    a=(u-.5)*pi*1.67
    Y=v*338-162
    w=np.sqrt(np.maximum(.005,1-((Y-5)/173.5)**2))
    X=141*S(a)*w*(1-.088*np.clip((Y-56)/73,0,1))
    Z=138*C(a)*w
    # Facial relief: sloping temple, recessed eye sockets, nostrils, cheeks, brow and lips.
    def bump(dx,dy,wx,wy):
        return np.exp(-((np.abs(X)-dx)/wx)**2-((Y-dy)/wy)**2)
    h=26*bump(0,16,14,53)+36*bump(0,60,19,18)+14*bump(20,68,12,10)
    h+=10*bump(54,-30,44,16)-11*bump(59,-3,27,14)+13*bump(78,32,31,26)
    h+=11*bump(15,106,39,28)+9*bump(0,114,26,9)+19*bump(0,148,35,23)
    Z+=h*np.clip(C(a)*3,0,1)
    U=np.where(C(a)>.02,.5+X/340,.012)
    return X,Y,Z,U,(Y+190)/380
@lru_cache(12)
def jacquard(kind):
    def paint():
        if kind=='collar':
            rect(0,0,1024,1024,vert(0,1024,'bc6727','ffdb8b','fff5cd','f4a448','ffc36b'))
            for i in range(36):
                x=28*i
                line(x,0,x,910,'b77745',2,.57)
                line(x+7,0,x+7,835,'fffce6',4,.89)
            for y in [890,925,954]:rect(0,y,1024,13,'af4d23')
        elif kind=='crown':
            rect(0,0,1024,1024,vert(0,1001,'0e1627','144d55','105d5c','131826'))
            for j in range(25):
                x=512+(j-12)*54
                line(x,0,x,931,gold,13)
                for k in range(8):dot(x,242+k*76,5,white)
                for v0 in [386,673]:
                    with move(x,v0,.96,3.2):
                        dot(0,0,23,gold);dot(0,0,19,rad(-6,-12,32,'fff6aa','ed3624' if j%2 else '4bdbb3','101931'));dot(-6,-7,5,white)
                with move(x,838,1,3.6):flower(0,0,1.18,white,20)
            with move(512,586,1.08,3.41):
                for k in range(8):
                    with move(rot=k*45):
                        petal=[(0,-12),(-27,-22,-14,-47,0,-62),(14,-47,27,-22,0,-12)]
                        poly(petal,'ffcd5b')
                        poly([(0,-14),(-14,-26,-6,-46,0,-51),(6,-46,14,-26,0,-14)],'a8431e')
                        cur([(0,-22),(0,-39)],'ffe389',3)
                dot(0,0,25,'ecae34');dot(0,0,20,rad(-7,-6,26,'b4ffe3','168e87','103947'))
                dot(-5,-9,3.2,white)
            for v0 in (95,133,936,980):rect(0,v0,1024,17,gold)
    return media.picture(1024,1024,paint)
def action(t):
    beat=silkpass(t)
    # Preparation precedes the drum, the torso catches the head and the tassels settle last.
    def lean(v):
        return (31*pulse(v,41.6,42.93,44.24)-35*pulse(v,44.05,44.94,46.48)
                +14*pulse(v,46.31,46.87,47.53)-26*pulse(v,47.04,47.84,48.21)
                +21*pulse(v,48.16,48.62,49.91)+21*pulse(v,49.34,50.02,50.33)
                -17*pulse(v,50.25,50.54,51.11))
    f=snaphead(t)
    yaw=lean(t)+26*f
    nod=6*cos(2.9*t)*(1-ease(t,50.04,50.63))+14*abs(f)+9*pulse(t,41.04,41.57,42.19)-4*pulse(t,50.49,50.86,52.2)
    nod+=10*ease(t,50.94,51.61)
    theta=3.6*beat+4*f+3*sin(t*2.5)*(1-ease(t,50.33,50.97))
    body=lean(t-.17)*.73+11*snaphead(t-.18)
    return yaw,nod,theta,body
def actor(t):
    yaw,nod,roll,body=action(t)
    close=ease(t,46.35,47.73)
    stage=Body(t,1.69 if close==0 else 2.23)
    ang=radians(yaw)
    # Plumes insert into the rotary crown instead of floating above it.
    for r in (-1,1):
        anchor=rotate(107*r,-205,19,yaw,nod,roll)
        with move(anchor[0]*.95-r*95,anchor[1]*.95+181,rot=roll+r*.18*nod):
            plume(t-.084*r,r)
    X,Y,Z,U,V=silk.cloth(t)
    stage.surface(*rotate(X,Y,Z,body),U,V,silk.weave(),3)
    LX,LY,LZ,LU,LV=silk.lining(X,Y,Z,U,V,t)
    stage.surface(*rotate(LX,LY,LZ,body),LU,LV,silk.lining_color(),4)
    u,v=grid(96,198)
    a=(u-.5)*1.46*pi
    # Taper from raised shoulder to sash. Pleats open into the skirt.
    R=205+27*np.exp(-((v-.082)/.091)**2)+183*v**2
    R+=(3.1+14*v**2)*C(a*24+S(4*v-t*2.1)*v*1.68)+1.7*C(a*41-5*v)
    R+=8*np.exp(-((v-.475)/.047)**8)
    X=R*S(a)+17*S(4*v+t*2.1)*v
    Y=166+986*v+S(a)**2*42
    Z=R*C(a)*.58-43
    stage.surface(*rotate(X,Y,Z,body),u,v,silk.tunic(),5)
    u,v=grid(62,149)
    a=(u-.5)*1.69*pi
    # Ivory standing collar separated from the chin.
    R=88+51*S(pi*.56*v)+1.4*C(a*34)
    X=R*S(a)
    Y=61+141*v-38*S(a)**2*v+4*C(8*a)*v**5
    Z=(97+60*v)*C(a)+30
    stage.surface(*rotate(X,Y,Z,body*.8),u,v,jacquard('collar'),6)
    rise=-6+14*abs(snaphead(t))+.8*nod
    def turn(x,y,z):
        x,y,z=rotate(x*.93,y*.93,z*.93,yaw,nod,roll)
        return x+11*sin(radians(body)),y+rise,z+66
    X,Y,Z,U,V=skull()
    stage.surface(*turn(X,Y,Z),U,V,masktex(t,0 if t<48.208 else 1 if t<50.31 else 2),1)
    # Sculpted lacquer headdress, with an embossed, scalloped gold lip.
    u,v=grid(54,192)
    a=(u-.5)*1.6*pi
    R=134+15*(1-v)+1.73*S(a*22)*S(v*pi)**2+1.42*C(13*pi*v)
    Y=-104-(1-v)*(137+30*C(a)**2+8*C(a*8)+17*np.exp(-(a/.21)**2))
    stage.surface(*turn(R*S(a),Y,(R-5)*C(a)),u,v,jacquard('crown'),2)
    def projected(x,y,z):
        x,y,z=turn(x,y,z)
        s=1710/(1780-z)
        return x*s,y*s,s
    def sidejewel(r):
        x,y,s=projected(148*r,-127,4)
        lag=16*snaphead(t-.13)+8*sin(t*3.57)*r-5*sin(ang)
        with move(x,y,r*s,s,rot=lag*.54):
            for j in range(4):
                ex=29+24*j;ey=-38-24*j+9*sin(t*2.3-j*.72)
                line(-18,-23,ex,ey,'56201a',7);line(-18,-23,ex,ey,gold,3.2)
                dot(ex,ey,21,rad(ex-8,ey-12,31,'ff992c','d21d1d','5c0f25'))
                for k in range(19):
                    a=k*tau/19
                    line(ex+4*cos(a),ey+4*sin(a),ex+19*cos(a),ey+19*sin(a),'ff9952',1.4,.87)
                dot(ex-4,ey-5,3.4,cream)
            cur([(0,-48),(49,0,24,65,13,181)],gold,3)
            for j in range(9):
                m=j/8;xx=16+9*sin(m*pi);yy=-19+24*j
                dot(xx,yy,10,rad(xx-3,yy-5,15,white,'ffc95a','872820'))
            with move(17,180,rot=lag*1.17):
                for j in range(-6,7):
                    cur([(0,0),(3*j,25,j*3+6*osc(t*1.82),69,j*4+21*osc(t*1.72),139-abs(j)*2)],['a51221','e63420','ff8921'][j%3],4.7)
                dot(0,-2,13,rad(-4,-5,17,white,gold,'bd4317'))
    near=-1 if yaw>0 else 1
    stage.draw()
    sidejewel(-near)
    sidejewel(near)
    fillet=[projected(149*sin(j*.066),-237-30*cos(j*.066)**2,147*cos(j*.066))[:2] for j in range(-20,21)]
    cur(fillet,'9e451e',11);cur(fillet,gold,6)
    for j in range(-4,5):
        z=j*.329
        x,y,s=projected(148*sin(z),-237-30*cos(z)**2-14*(not j),148*cos(z))
        r=14 if j else 29
        with move(x,y,s):
            if j==0:
                for k in range(10):
                    with move(rot=k*36):
                        poly([(0,0),(-10,-12,-8,-24,0,-36),(8,-24,10,-12,0,0)],'ffcf65')
                        cur([(0,-5),(0,-28)],'cd5220',2)
                dot(0,0,21,'943c1c');dot(0,0,18,gold)
                dot(0,0,14,rad(-6,-5,19,'c6ffe7','2bba96','16404b'))
            else:
                dot(0,0,r+2.9,rad(-3,-6,r*1.29,'ffffdf',gold,'80331b'))
                dot(0,0,r-3,rad(-r*.37,-r*.5,r*1.63,'ffe19b','ff4524','721024'))
            dot(-3,-6,2.75,white)
