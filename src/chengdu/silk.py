"""Continuous cloth over two articulated arms. All positions in the torso frame."""
from base import *
import numpy as np
from math import radians
from functools import lru_cache
import reflections as media

def gesture(r,t):
    if r<0:
        return pulse(t,41.46,42.837,44.27)+.85*pulse(t,47.26,48.24,49.12)
    return pulse(t,43.81,44.89,46.31)+.92*pulse(t,49.37,50.33,51.16)
def joints(r,t):
    # Blade rotates first, upper and lower arms follow. Fixed segment lengths.
    out=ease(t,41,42.26)-.62*pulse(t,45.46,46.85,47.92)-.21*ease(t,50.61,51.62)
    lift=gesture(r,t)
    up=gesture(r,t+.085)
    late=gesture(r,t-.082)
    settle=ease(t,50.31,51.03)
    shoulder=np.array([r*(179+7*up),235-32*up-11*out+5*r*sin(t*2.2)+9*settle,0.])
    def limb(length,drop,forward):
        a=radians(drop);b=radians(forward)
        return length*np.array([r*cos(a)*cos(b),sin(a),cos(a)*sin(b)])
    elbow=shoulder+limb(238,53-18*out-41*up-5*r*settle,7+6*lift)
    wrist=elbow+limb(245,35-17*out-64*late-12*r*settle,16+9*lift)
    return shoulder,elbow,wrist

def boundaries(r,t):
    s,e,w=joints(r,t)
    # A weighted fold hangs below the bones. The heavy lower border lags
    # behind the wrist, while the ridge is supported directly by the arm.
    a,b,c=joints(r,t-.128)
    up=gesture(r,t+.085)
    free=gesture(r,t-.158)
    extension=(w-e)/245
    front=np.array([r,0,0])
    down=np.array([0,1,0])
    depth=np.array([0,0,1])
    def pt(x,y,z):return np.array([r*x,y,z])
    top=[pt(0,112,-17),pt(89,122,-8),s-92*down-12*depth-11*front,
         s*.6+e*.4-87*down+12*front,e-74*down,
         e*.53+w*.47-72*down,w-71*down,w+extension*98-69*down,w+extension*176-68*down]
    tail=15*sin(3.5*t+1.4*r)
    low=[pt(0,393,121),pt(91,369-5*up,117),pt(176,355-29*up,87),
         pt(221,415-97*free,30),pt(.89*abs(b[0])-25,b[1]+196+24*free,b[2]*.36-26),
         pt(.47*abs(b[0])+.46*abs(c[0])-25,.43*b[1]+.57*c[1]+290+76*free+tail,c[2]*.41-21),
         pt(.94*abs(c[0])-3,c[1]+408+147*free+tail,c[2]*.61-39),
         pt(.98*abs(c[0])+80,c[1]+427+148*free+tail,c[2]*.69-42),
         pt(abs(c[0])+140,c[1]+422+150*free+tail,c[2]*.68-55)]
    return np.array(top),np.array(low)
@lru_cache(1)
def grid():
    k=np.linspace(-8,8,337)
    u=(k+8.)/16.
    v=np.linspace(0,1,91)[:,None]
    return k,u,v

def curve(nodes,k):
    # Cubic interpolant with a shared tangent on both sides of every join.
    x=k+8
    i=np.minimum(x.astype(int),15)
    q=(x-i)[:,None]
    d=np.gradient(nodes,axis=0)
    return ((1+2*q)*(1-q)**2*nodes[i]+q*(1-q)**2*d[i]+
            q*q*(3-2*q)*nodes[i+1]-q*q*(1-q)*d[i+1]).T

def cloth(t):
    k,u,v=grid()
    left=boundaries(-1,t);right=boundaries(1,t)
    def edge(i):
        return curve(np.concatenate((left[i][:0:-1],right[i])),k)
    x,y,z=edge(0)
    X,Y,Z=edge(1)
    l=np.abs(k)
    def step(x):
        q=np.clip(x,0,1)
        return q*q*(3-2*q)
    side=step((l-1.72)/1.55)
    s=np.sin;c=np.cos
    # Wind the cloth around the upper half of each arm before it falls free.
    blend=(v-.092*s(2*pi*v))
    xx=x+blend*(X-x)
    yy=y+blend*(Y-y)
    zz=z+(Z-z)*v
    mantle=103*s(v*pi*.93)**.66
    barrel=(83+6*c(l*1.7))*s(pi*v)**.65+36*s(2*pi*v)*(1-v)
    zz+=mantle*(1-side)+barrel*side
    # Tension runs from the elbow towards the seam below it. The folds
    # reorient when the elbow bends. No vertical cut through the gold edging.
    up=gesture(-1,t-.064)*(k<0)+gesture(1,t-.064)*(k>0)
    elbow=np.exp(-((l-3.74)/.68)**2)
    taper=step((l-1.3)/1.2)
    b=17*v+3.8*l-6*v*l+1.86*up
    a=7.1*l+5.8*v+1.4*s(v*3.6+l*2.1)-up*2
    silk=(7*s(a)+3*c(2*a-.4)+5*s(b))*(.53+v*.76)
    gather=elbow*(6+10*up)*s(29*v-5*l)*s(pi*v)**1.7
    zz+=(silk+gather+6*c(2.8*l-7*v-1.8*t)*v)*taper
    zz+=3.7*c(7*k)*s(pi*v)**2*(1-taper)
    yy+=taper*(4*s(a)+3.1*c(5*l+4*v-1.7*t))*(v**2+.41)
    yy+=(1-taper)*v**4*(5*c(7*k)-4.6*c(3.7*k))
    xx+=k*.95*v**2*s(a-1.44)
    # Cord and braid are rolled into the real surface, not drawn in screen space.
    zz+=5*np.exp(-((v-.926)/.016)**2)+3*np.exp(-((v-.872)/.009)**2)
    zz-=16*step((v-.947)/.053)
    return xx,yy,zz,u,v

def vine(x,y,r,deg=0):
    with move(x,y,r,rot=deg):
        cur([(-3,5),(27,4,51,-23,29,-35),(4,-49,4,-9,23,-22),(30,-28,20,-33,19,-27)],'762126',4)
        cur([(-4,4),(27,4,51,-23,29,-35),(4,-49,4,-9,23,-22),(30,-28,20,-33,19,-27)],'ffa548',2.15)
        poly([(-7,3),(2,-16,-7,-21,-4,-37),(8,-29,17,-8,-7,3)],'fda74f')
        cur([(-6,1),(1,-17,0,-21)],cream,1.3)
        dot(8,-44,2.2,'ffeab2')
def peony(x,y,r,phase=0):
    with move(x,y,r,rot=phase):
        for k in range(9):
            with move(rot=k*40):
                cur([(0,0),(0,-24,-13,-29,0,-48),(14,-29,0,-13,0,0)],'882128',5)
                poly([(0,0),(0,-24,-13,-29,0,-48),(14,-29,0,-13,0,0)],vert(-49,-7,'fff2a6','dd782d','8b181b'))
                cur([(0,-42),(0,-28,4,-27,0,-17)],'fff0aa',1.4)
        for k in range(9):
            with move(rot=k*40+20):
                poly([(0,0),(-14,-13,-9,-34,0,-33),(9,-34,12,-16,0,0)],vert(-33,-7,'fff6c7','ffcd63','a33321'))
                dot(0,-28,2,'ed8129')
        dot(0,0,19,'8f1a23');dot(0,0,18,'ffd581',1,2.4)
        flower(0,0,.735,'ffe787',20,'bc351b')
        dot(0,0,6.6,'133b42');dot(-1,-2,3.8,'6fcbac');dot(-2,-3,1.1,white)
@lru_cache(1)
def weave():
    def paint():
        with move(1600,0,2):
            rect(-807,0,1614,482,vert(0,480,'ad2225','cf241a','b51620','8b1020','4a1026'))
            for j in range(-22,23):
                x=j*42
                for i in range(12):
                    y=i*38
                    cur([(x-22,y),(x,y-19),(x+22,y),(x,y+19),(x-22,y)],'ff8c27',1,.25)
                    dot(x,y,1.6,'f89f37',.53)
            for r in (-1,1):
                with move(0,0,r,1):
                    # The turquoise insets continue the colours of the crown.
                    for j in range(8):
                        x=70+j*108
                        y=187+24*sin(j*3.35)
                        cur([(x-58,y+52),(x-47,y+11,x+7,y-45,x+68,y-32)],'f6ab3f',2.2)
                        vine(x+38,y+8,1.02,32)
                        vine(x-40,y+47,.93,195)
                        vine(x+18,y-81,.89,-127)
                        vine(x+19,y+138,.87,114)
                        peony(x,y,.99 if j%2==0 else .83,j*26)
                    for j in range(16):
                        flower(26+52*j,57+j%2*24,.59,'e89a3a',25,'ffcf6f')
                    for j in range(8):
                        with move(44+105*j,340,1):
                            cur([(-56,16),(-28,33,-33,-6,3,-6),(41,-7,36,33,56,16)],'ffc254',2.5)
                            cur([(-56,26),(-27,40,-29,2,3,2),(39,1,34,41,56,26)],'e7873e',2)
                            flower(0,21,.596,'ffb54d',19)
                    # Narrow cuff facing.
                    for x in (585,596,663,674,703,718):rect(x,0,5,479,'fec258')
                    rect(602,0,59,480,'173c40')
                    for i in range(9):flower(632,27+i*54,1.1,'ffca61',31,'a62026')
            # Twin rows of couched cord across the entire width.
            rect(-800,378,1600,102,'571226')
            rect(-800,389,1600,33,'123842')
            for y,w in [(377,5),(386,2),(421,5),(431,2),(441,10),(462,4),(473,3)]:
                rect(-800,y,1600,w,vert(y,y+w,'fff6b8','ffc461','b35621'))
            for x in range(-800,806,38):
                with move(x,405):
                    poly([(-18,0),(0,-12),(18,0),(0,12)],'d79240',1,1.9)
                    dot(0,0,6.7,'ffdf8e');dot(0,0,4.5,'cb4420');dot(-1,-1,1.7,cream)
            # Embroidered cloud collar shaped by the cloth itself.
            for j,w,c in [(0,9,'6c1721'),(-4,3,'ffd373'),(-15,2,'f5b65b')]:
                with move(0,j):
                    l=[(-282,7),(-261,117,-231,204,-139,230),(-84,248,-53,292,0,335),(53,292,84,248,139,230),(231,204,261,117,282,7)]
                    if j==0:poly(l,vert(0,338,'590c22','892122','b61c20','701422'))
                    cur(l,c,w)
            for r in (-1,1):
                with move(0,0,r,1):
                    for i in range(3):
                        vine(59+i*39,218-i*23,.93,45-12*i)
            with move(0,235):
                dot(0,0,65,'5f1326');dot(0,0,62,'ffc94f',1,3.3)
                dot(0,0,56,'164147');dot(0,0,54,'ec9f3d',1,2)
                peony(0,0,1.09)
    return media.picture(3200,960,paint)

def goldbird(x,y,r):
    # Two opposed birds in couching stitch, on the robe below the cloud collar.
    with move(x,y,r*.71,.81,rot=-r*4):
        for i in range(4):
            u=-124+i*9;h=66+i*12
            poly([(-28,9),(u*.54,42,u+8,h-23,u,h),(u+18,h-12,-46,55,-13,24)],'f7ad46')
        poly([(-91,30),(-44,17,-34,-22,11,-16),(32,-11,46,-8,49,-29),
              (72,-29,64,-3,55,11),(26,57,-8,50,-40,31)],vert(-24,43,'ffe39b','f4992e','fee8a6'))
        for i in range(7):
            with move(-11-i*4,7+i,1,rot=5*i):
                poly([(15,8),(-12,-14,-60,-34,-67,-98+8*i),(-33,-76+7*i,-7,-57,15,8)],'ffce62')
                cur([(11,4),(-37,-55,-35,-39,-60,-88+8*i)],'954029',2.6)
        dot(54,-29,24,'ffdf81')
        cur([(31,-31),(46,-39,63,-36,72,-31)],'7c291e',6)
        dot(59,-34,6,'441d22');dot(60,-36,2.3,cream)
        poly([(73,-33),(107,-26),(74,-24)],'fec660')
        cur([(28,-9),(12,39,-49,28)],'c66324',2)
        for i in range(6):
            cur([(-25+9*i,27),(-21+i*9,32,-24+i*9,33)],'a64424',2)

@lru_cache(1)
def tunic():
    def paint():
        with move(1024,0,2):
            rect(-512,0,1024,1024,vert(0,1024,'460f23','9d1425','601126','310e25'))
            for i in range(-9,10):
                for j in range(16):
                    vine(54*i,59*j,.76,117*(i%2))
            c=[(-217,160),(-136,407,-209,765,-340,1080),(340,1080),(209,765,136,407,217,160)]
            poly(c,vert(130,1024,'0b1926','115259','16434d','101f32'))
            cur(c,'f7be5e',12)
            with clip(path(c)):
                for k in range(-7,8):
                    for j in range(13):
                        x=k*63+32*(j%2);y=j*78
                        cur([(x-31,y),(x,y-34,x+31,y)],'6ca79a',2,.7)
                        cur([(x-31,y+7),(x,y-27,x+31,y+7)],'76a68b',1.5,.53)
                        dot(x,y-4,3,'77a98b',.64)
                for r in (-1,1):
                    with move(0,0,r,1):
                        vine(152,294,.68,7)
                        vine(17,410,.92,47)
                        cur([(195,128),(123,452,200,736,303,1065)],'e3a742',4)
                        cur([(188,129),(116,456,190,736,293,1066)],'f8cf7c',2.6)
                        for i in range(3):
                            for j in range(5):
                                vine(26+j*(33+6*i),617+i*114,1.03,37*j)
                        peony(77,691,1.32,37)
                    goldbird(-82*r,330,r)
            rect(-512,432,1024,94,'5f1225')
            for y in [431,443,511,522]:
                rect(-512,y,1024,6,vert(y,y+6,'fff2a7','f7bd58','a6632e'))
            for x in range(-420,448,60):
                with move(x,480):
                    poly([(-24,0),(0,-25),(24,0),(0,25)],'efaa49')
                    poly([(-19,0),(0,-20),(19,0),(0,20)],'153c44')
                    flower(0,0,.64,'f3b854')
            dot(0,480,57,'f3c35f');dot(0,480,52,'791a21');peony(0,480,1.03)
            for j in range(5):
                for i in range(12):
                    x=96*i+48*(j%2)-604;y=817+j*44
                    for z in (0,1,2):cur([(x-49,y+8*z),(x,y-51+8*z,x+49,y+8*z)],'e7c679',2.9,.81)
    return media.picture(2048,2048,paint)

def lining(X,Y,Z,U,V,t):
    # The inside is sewn to the same hem. It trails the arm by a fraction
    # of a beat and returns behind the robe, never straight down to the floor.
    k,u,_=grid()
    q=np.linspace(0,1,29)[:,None]
    a=np.abs(k)
    fall=np.clip((a-1.28)/3.9,0,1)
    fall=fall*fall*(3-2*fall)
    pull=gesture(-1,t-.23)*(k<0)+gesture(1,t-.23)*(k>0)
    x=X[-1]+(-.22*X[-1]+17*np.sin(4*k+2.7*t))*q*fall
    y=Y[-1]+q*(12+fall*(164+86*pull+24*np.cos(k*2.56+3.1*t)))
    z=Z[-1]-(181+28*np.cos(k*4.4-q))*np.sin(q*1.52)
    return x,y,z,u,q
@lru_cache(1)
def lining_color():
    def paint():
        rect(0,0,1600,384,vert(0,384,'310e22','631326','851327','471121'))
        for i in range(24):
            for j in range(5):
                flower(i*68+32*(j%2),53+j*61,.78,'a32933',18,'dd612b')
        for y in (336,357,366):rect(0,y,1600,6,'db8038')
    return media.picture(1600,384,paint)
