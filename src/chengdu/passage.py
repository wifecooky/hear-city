"""The audience reverse shot and the oriole leaving the teahouse.
One continuous local coordinate system for rail, sugar skewer and the real bird."""
from night import *
from math import exp
from dataclasses import dataclass

X0=528
Y0=751
SIZE=1.07
TAKEOFF=61.28
LANDING=64.98

def lens(t):
    # Centre the empty air between the two beaks, with a slow stop to listen.
    u=ease(t,58.75,60.31)
    r=.924+.045*ease(t,46,50.86)+.507*u
    x=497-11*ease(t,46,51)-242*u
    y=760-11*ease(t,46,51)+29*u
    return x,y,r

def railcam(t):
    x,y,r=lens(t)
    u=max(0,t-TAKEOFF)
    shift=884*(u-.43*(1-exp(-u/.43)))
    v=ease(t,TAKEOFF,62.49)
    return x-shift,y+196*v,r-.223*v

def night_air(t):
    # Beyond the eaves, shapes are repeated at two depths. No part of the
    # actor is dissolved into the landscape.
    if t<61.57:field(vert(-160,1262,'061931','123855','4e626f','ee915b','512f41'))
    d=max(t-61.18,0)
    if t>=61.57:
        lift=ease(t,61.57,62.74)
        if lift<1:field(vert(-160,1262,'061931','123855','4e626f','ee915b','512f41'))
        with layer(lift) if lift<1 else move():cityview(t)
        rect(0,418,900,1260,vert(418,786,('435373',0),('4a4257',.91)),lift*(1-ease(t,62.15,62.79)))
    fog=1-ease(t,61.57,62.74)
    if fog>0:
        with layer(fog):
            glow(655-43*d,579,670,'f0b46c',.19)
            for i,(a,b,c,k) in enumerate(ls[:121]):
                x=1204*a-13*d-93
                dot(x,b*831,1.8*c,cream,.14+.45*k+.12*cos(t+7*i))
                if i%9==1:oval(x,288+b*429,116*k,1.8+c*2,'fff4bd',.10)
            for k in range(3):
                q=1170+119*k-201*ease(t,61.28,62.35)
                with move(0,q):
                    for j in range(23):
                        a,b,c,z=ls[k*47+j]
                        x=(j*83-(64+51*k)*d+168)%1720-352
                        h=193+159*b+63*c
                        with move(x,0,.88+k*.086):
                            poly([(0,0),(0,-h),(67,-h-3),(85,-h+4),(85,0)],'30465b' if not k else '1c3044')
                            poly([(67,0),(67,-h),(85,-h+4),(85,0)],'122437')
                            line(0,-h,66,-h-3,'ffbb61' if j%4 else '73d6dc',1.83,.82)
                            if j%5==2:
                                line(51,-h-40,51,-h,'2c343f',1.7)
                                dot(51,-h-41,2.21,'ff9d32')
                            for i in range(14):
                                p,o,l,m=gr[(21*j+i)%234]
                                if p>.27:rect(6+25*m,-h+7+i*13,6+22*l,3.74,'fdb868' if o<.61 else '6fc8e1',.31+.62*p)
    # Dark blue tiles and lit timber grilles close to the window.
    for j in range(8):
        offset=j*481-493-523*d
        if offset<-335 or offset>1241:continue
        h=908+64*cos(j*4.22)-58*ease(t,61.31,62.17)+1016*ease(t,62.43,63.64)
        with move(offset,h):
            rect(-240,0,492,810,vert(0,660,'1b2330','421d2a','211b28'))
            hall(1,167,458,162,9)
            tiles(1,10,563,137)
            with clip(path([(-249,-61),(249,-61),(249,261),(-249,261)])):
                for x in (-195,0,195):
                    lantern(x,44,.40,t,.76)
            for i in (-1,1):
                line(234*i,21,234*i,544,'6a2322',23)
                line(230*i,21,230*i,544,'e89437',3)
            rect(-276,191,552,136,'381a20')
            tiles(1,284,602,114)
            hall(0,468,496,201,10)
            tiles(1,510,603,111)
            rect(-238,501,487,421,'0a1d2a')
            for i in range(6):
                patch(i*99-233,504-73*cos(i*5),94,('0e2029','1e3231','93612e'),i*8)
    if t<63.4:rect(0,1210,945,618,vert(1210,1652,('192232',0),'081a28'),1-ease(t,62.23,63.4))

def scrollwork(x,base,w,high):
    # Mortise-and-tenon transom with a continuous key fret.
    with move(x,base,w/120,high/120):
        for r in (1,-1):
            with move(60,60,r,r):
                cur([(-60,-60),(60,-60),(60,0),(-2,0),(-2,-35),(34,-35),(34,-18),(16,-18)],'331b22',10)
                cur([(-60,-61),(60,-61),(60,-1),(-2,-1),(-2,-36),(34,-36),(34,-19),(16,-19)],'c77e39',2)
        with move(0,60,1,rot=45):rect(-8,-8,16,16,'a33221');rect(-4,-4,8,8,'ffb946')

def pavilion(t):
    rect(-750,-830,2030,884,vert(-12,190,'421e20','b03c23'))
    rect(-750,32,2020,67,'321b21')
    for j in range(17):scrollwork(j*105-651,102,105,98)
    for y in (32,86,109,197,212):
        line(-750,y,1269,y,'592321',12)
        line(-750,y-4,1269,y-4,'d88439',2.36)
    rect(-623,-250,624,1880,lin(-270,0,0,0,'231b23','653023'))
    for x in [19,1215]:
        rect(x-46,-480,92,2460,lin(x-46,0,x+46,0,'371823','a54125','781e1c','351927'))
        line(x-23,207,x-23,1798,'ffc16b',3,.88)
        rect(x-52,197,104,93,'7d301d')
        for k in (196,211,263,282):line(x-49,k,x+52,k,gold,3)
        flower(x,238,.97,'e7a049')
    for i,x in enumerate([166,525,856,1132]):
        lantern(x,[256,306,206,187][i],[.96,.87,.77,.53][i],t,1,0)
    rect(-514,Y0+16,1777,1298,vert(Y0,1510,('431a1a',.54),'3a1b1d','1e151d'))
    for x in range(-360,1169,104):
        rect(x-2,Y0+10,13,315,'401d1b')
        rect(x+1,Y0+13,3,302,'dc863d')
        scrollwork(x,Y0+57,104,94)
        scrollwork(x,Y0+152,104,97)
    rect(-605,Y0,1865,43,vert(Y0,Y0+43,'f5b360','9b4522','501e1c','724023'),1,4)
    line(-550,Y0+6,1248,Y0+6,'ffda73',2)
    line(-550,Y0+28,1248,Y0+28,'281627',4)
    for k in range(-2,12):dot(k*112,Y0+17,3.13,'e3a45c')
    for a,b,c,d in ls[26:92]:
        X=1200*a-51;Y=207+731*b
        glow(X,Y,8+73*c,'ffb252',.09+.21*d)
        dot(X,Y,1+10*c,cream,.13*d)
    rect(1246,-118,19,2241,lin(1246,0,1265,0,"5f231a","271521"))
    glow(0,562,594,'ff962f',.41)

def souvenir(t):
    # Daytime sugar drawing on its original skewer in a little bamboo tube.
    with move(810,656):
        oval(15,542,96,16,'32131f',.58)
        oval(0,352,43,13,'efaa4c')
        oval(0,351,39,9,'642b1b')
        line(-30,365,0,43,'713415',10)
        line(-30,365,0,43,'f7c15a',5.6)
        line(-30,365,-2,46,'fff8bf',1.31)
        poly([(-44,351),(-13,364,21,364,43,351),(40,518),(41,543,-37,543,-40,519)],lin(-44,403,43,403,'7d3a1c','d47b2c','efd073','a75d1e','6a2d1b'))
        for i in range(15):
            x=i*5.5-39
            line(x,366,x*.9,518,'ffd484' if i%3 else '81370f',.8,.73)
        for y in (375,506):
            cur([(-43,y),(1,y+21,43,y)],'6c2719',9)
            cur([(-43,y-2),(1,y+18,43,y-2)],'ffe38e',2.5)
        flower(0,449,1.1,'9c371e',17)
        glow(4,-11,193,'ffac34',.31)
        with move(0,0,-1.12,1.12,rot=4):
            sweet(-5,0,1,1,t)
            for xx,yy in [(-110,48),(35,-55),(63,-33),(-55,24)]:
                glow(xx,yy,22,'ffe783',.43)

def guest_plate(t):
    chair(74,764,.88)
    z=3.06;clock=walkclock(t)
    x,y,_,_=visitor.girl_pos(clock)
    wardrobe(t,169-z*x,558-(y-389)*z,z,'fan')
    edge=[(-480,1135),(990,1135),(1027,1135,1036,1165,1047,1240),(1186,2388),(-480,2388)]
    with clip(path(edge)):table(1135,t,1)
    cur([(-460,1135),(990,1135),(1027,1135,1036,1165,1047,1240),(1186,2388)],'a46b3b',4)
    bowl(t,377,1124,.647,1,(-35,-15,1,-9+2*sin(t*1.3)))
    souvenir(t)
def audience(t):
    night_air(t)
    x,y,r=lens(t)
    with move(x-r*X0,y-r*Y0,r):
        pavilion(t)
        guest_plate(t)
    label(t,46,50.97,'鹤鸣茶社','茶 还 热 着',y=1316)
    spot(t,.45)

# Camera clears the eaves, holds the far bank, then tilts down to water level.
def cityview(t):
    phase=t-6
    delta=1-ease(t,62.77,64.91)
    zoom=1.42-.125*delta
    # The complete city plate is wider than the mobile frame on both sides.
    pan=220*(1-ease(t,61.33,64.84))
    camera=792-913*delta
    with move(450+pan,800-camera*zoom,zoom):
        with move(-450,-800):
            river(phase,810+camera+800/zoom)

def shore_motion(t):
    p=max(0,LANDING-t)
    dx=584*p**1.56
    dy=240*p**1.45+790*ease(p,.28,1.34)
    bob=3.5*osc(t-6,1)+5.1*pulse(t,64.966,65.09,65.37)
    return dx,dy,bob
def twig_view(t):
    dx,dy,b=shore_motion(t)
    with move(453+dx,707+dy+1.27*b,1.27):
        with move(-450,0):
            twig(0,t-6,1,0,1,True)

@dataclass
class BodyPose:
    x:float
    y:float
    size:float
    fold:float
    feet:float
    bend:float
    pitch:float
    head:float
    phase:float
    call:float
    roll:float=0.
    beat:float=1.
    braking:bool=False

def call_at(t):
    return max(pulse(t,59.68,59.735,59.842),pulse(t,59.934,60.016,60.17))
def hero(t):
    p=t-TAKEOFF
    a=t-LANDING
    d=max(0,p)
    local=t-6
    # The far answer is heard only after both notes have been sung to the sugar bird.
    angle=(3+16*pulse(t,59.35,59.65,59.95)-12*call_at(t)
           +15*pulse(t,60.10,60.40,60.77)-32*ease(t,60.55,60.80)
           +11*ease(t,61.04,61.36))
    if p<=0:
        X,Y,r=railcam(t)
        f=1-ease(p,-.108,.17)
        b=8.1*pulse(p,-.221,-.09,.061)
        return BodyPose(X,Y-root(local,f,b)*r*SIZE,r*SIZE,f,1,b,0,angle,1.63+tau*3.47*p,call_at(t))
    # Takeoff arc and pursuit, shown in the moving camera. Airspeed is measured
    # in world coordinates. Foreground, roofs and bank scroll at distinct depths.
    launch=d-.028*(1-exp(-d/.028))
    x=244+218*(1-exp(-launch*2.8))-244*ease(t,62.42,64.47)+27.99*ease(t,64.36,64.98)
    y0=778-root(local,1-ease(p,-.108,.17),8.1*pulse(p,-.221,-.09,.061))*SIZE*1.476
    y=y0-361*(1-exp(-3.36*launch))+189*ease(t,61.69,62.14)+21*sin(4.27*d)*ease(p,0,.43)
    y+=5.1*sin(tau*3.47*p)*ease(p,.08,.56)
    u=ease(t,63.08,64.87)
    x+=12*sin(3.3*d)*ease(d,.25,.72)*(1-u)
    size=1.476*SIZE-.411*ease(d,.05,1.29)+.86368*ease(t,63.28,64.98)
    pitch=-35*exp(-2.65*d)+6.4*osc(t*1.63)*ease(d,0,.6)
    stretch=1-ease(p,-.108,.17)
    feet=1-ease(p,0,.179)
    bend=8.1*pulse(p,-.221,-.09,.061)
    f=ease(a,.003,.566)
    if a>-.65:
        stretch=f;feet=ease(a,-.372,-.048)
        bend=8.25*pulse(a,-.01,.082,.298)-1.83*pulse(a,.203,.331,.54)
    dx,dy,b=shore_motion(t)
    endY=707+1.27*(b-9)-root(local,f,bend)*size
    y=lerp(y,endY-157*min(1,max(0,-a))**1.44,u)
    pitch=lerp(pitch,12*ease(t,62.95,63.77)-13*ease(t,64.05,64.54)-11*pulse(a,-.57,-.198,0)+ease(a,-.194,0),ease(t,63.24,63.86))
    pitch*=ease(p,0,.097)
    pitch*=1-ease(a,-.085,0)
    head=lerp(-18,-3,ease(p,0,.27))+3.8*osc(t*1.7)*ease(p,.05,.37)
    tilt=25-32*ease(local,59.73,60.37)+19*pulse(local,60.9,61.52,62.17)-15*pulse(local,61.93,62.39,65.63)+7*osc(local,1)
    head=lerp(head,tilt,ease(a,.31,.73))
    # A single unwrapped wingbeat phase into the final brake.
    landing_phase=1.11+tau*(3.26*(a+.073))
    free_phase=1.63+tau*3.47*p
    phase=lerp(free_phase,landing_phase+tau*13,ease(t,62.21,64.04))
    beat=1-.58*pulse(t,61.51,61.71,61.92)-.77*pulse(t,62.31,62.82,63.31)-.55*pulse(t,63.59,63.91,64.35)-.18*ease(a,-.47,-.12)
    return BodyPose(x,y,size,stretch,feet,bend,pitch,head,phase,0,.13*sin(6*a-.3)*(1-stretch),beat,a>=-.21)

def show_hero(t):
    h=hero(t)
    oriole(h.x,h.y,h.size,t-6,fold=h.fold,feet=h.feet,squash=h.bend,
           pitch=h.pitch,head=h.head,phase=h.phase-tau*3.47*(t-6),
           roll=h.roll,bat=h.beat,time=t-LANDING if h.braking else None,call=h.call)

def follow(t):
    if t<63.6:night_air(t)
    else:cityview(t)
    x,y,r=railcam(t)
    if t<63.54:
        with move(x-r*X0,y-r*Y0,r):
            pavilion(t)
            oval(X0-14,Y0+1,85,6,'351322',.64*(1-ease(t,TAKEOFF,61.45)))
    if t>=63.6:
        dx,dy,b=shore_motion(t)
        if t>64.06:
            def image():
                twig(0,t-6,1,0,1,True)
                with move(450-(453+dx)/1.27,-(707+dy)/1.27-b,1/1.27):
                    show_hero(t)
            with move(453+dx,707+dy+1.27*b,1.27):
                with move(-450,0):
                    with layer(.69*ease(t,64.06,64.94)):mirror.bird_ref(t-6,image)
                    for j in range(3):
                        k=(((t-6)*.43+j*.33)%1)
                        oval(316,301,204*k,53*k,'83cdce',.48*(1-k)*ease(t,64.53,65.46),2)
        twig_view(t)
    show_hero(t)
    if t<62.97:
        with move(x-r*X0,y-r*Y0,r):
            guest_plate(t)
    if t>=63.35:
        with move(0,-1004*(1-ease(t,63.35,64.84))):
            with move(-126,0):willow(-198,-221,t-6,1.28,-5,.76)
            willow(820,-263,t-6,1.23,9,.78)
    if t<59.68:
        warmth=1-ease(t,58.62,59.68)
        glow(608,492,993,'ff8d34',.23*warmth)
        rect(0,0,900,1600,vert(80,1500,('da421c',.19),('b82520',.22)),warmth)
    spot(t-6,.45+.48*ease(t,61.43,63.14))
    if t>65.65:label(t-6,59.65,62.2,'锦江','夜 色')
