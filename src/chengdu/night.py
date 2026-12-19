from life import *
import reflections as mirror
from functools import lru_cache
def tiles(x,y,w,h,stage=False):
    with move(x,y,w/460,h/127):
        poly([(-157,-104),(-218,-22,-238,-61),(-233,-4,236,-4,234,-61),(223,-24,153,-104)],vert(-107,0,'0e2031','45323d','961e18'))
        for j in range(-16,17):
            a=j/16
            cur([(151*a,-106),(164*a,-47-51*a**6,231*a,-39-17*a**6)],'b27f4c',1.6,.61)
        for j in [-1,1]:
            with move(0,0,j,1):
                cur([(156,-97),(179,-78,221,-19,239,-67)],'cc6022',9)
                cur([(155,-99),(176,-86,228,-26,239,-66)],'ffdc6b',4)
                cur([(131,-104),(170,-109,181,-121,175,-133)],'ef7c22',6)
                dot(177,-127,5.5,'fff1b8')
        cur([(-171,-116),(-157,-103,-136,-99,-110,-101),(124,-101),(151,-99,161,-103,177,-123)],'ffbd54',5)
        cur([(-239,-63),(-214,-22,-81,-27,0,-29),(87,-29,216,-22,239,-64)],'512128',13)
        cur([(-239,-63),(-213,-19,-81,-27,0,-29),(87,-29,216,-22,239,-64)],'ffe279',6)
        for j in range(-19,20):dot(j*11,-21-14*abs(j/19)**5,2.8,'ff9b2e')
def hall(x,y,w,h,k):
    with move(x,y):
        rect(-w/2,-h,w,h,vert(-h,0,'69202b','d64c22','811f1e'))
        for j in range(k):
            X=-w/2+j*w/k;W=w/k
            rect(X+3,7-h,W-6,h-11,vert(7-h,-3,'9a2217','ffb625','fff183'))
            for q in [1,2,3]:line(X+q*W/4,11-h,X+q*W/4,-5,'a33d19',1.5)
            line(X+2,-h*.5,X+W-2,-h*.5,'a93418',2)
            line(X,-h,X,-1,'6d191a',7);line(X-1,-h,X-1,0,'f79b30',2)
            if j%2:
                oval(X,-h+12,5.7,7.3,'ff6922');dot(X,-h+12,3,'ffeb7b')
        line(-w/2,0,w/2,0,'ffed91',3)
def bridge():
    # 连廊、三孔桥身、向江面探出的重檐亭
    with move(450,934):
        for x,w,h in [(-330,129,85),(0,159,101),(330,129,85)]:
            with move(x,0):
                P=[(-w,0),(-w,-h*1.34,w,-h*1.34,w,0)]
                cur(P,'75392d',51);cur(P,'cc732d',38);cur(P,'ffb324',20);cur(P,'feef8f',8);cur(P,'fff8a4',3)
                for j in range(19):
                    q=pi*j/18
                    line(w*cos(q),-h*sin(q), (w+18)*cos(q),-(h+17)*sin(q),'ffe59b',2,.85)
        for x in (-489,-179,179,489):
            rect(x-18,-117,36,117,lin(x-18,0,x+18,0,'f19124','663638','ab4d1a'))
            rect(x-24,-113,48,17,'ffb334');rect(x-22,-14,44,14,'b0511e')
            line(x-15,-112,x-15,0,'fda634',3);line(x+15,-105,x+15,0,'fd8f33',3)
        line(-522,-118,522,-118,'73351f',17);line(-521,-117,521,-117,'ffde7f',5)
        rect(-537,-146,1074,19,'9f3f25')
        for j in range(-24,25):rect(j*22,-156,4,33,'fbc16c')
        line(-536,-154,536,-154,'ffda7b',4)
        for i in [-1,1]:
            hall(i*301,-153,415,76,14)
            tiles(i*301,-216,492,66)
            hall(i*404,-155,115,95,5)
            tiles(i*404,-239,172,59)
        hall(0,-151,236,101,8)
        tiles(0,-213,356,89)
        hall(0,-255,191,64,6)
        tiles(0,-294,316,109)
        rect(-68,-258,136,44,'451c21',1,3)
        text('安顺廊桥',0,-225,29,'ffd57d',True,1,True)
        for k in [-440,-290,-136,0,136,290,440]:
            glow(k,-166,99,'ff871a',.36)
        for j in range(49):
            x=-520+j*22;dot(x,-129,3.1,'ffec8a')
def riverbank():
    field(vert(24,937,'081e38','124368','965366','fe873e'))
    glow(628,656,795,'ffad55',.34)
    for a,b,c,d in ls:
        dot(a*954,b*666,1.9*c,'fff3c2',.71*d)
        if b>.43:oval(a*1064-96,234+b*362,182*c,4*d,'ffb075',.089)
    dot(451,222,80,'fff4c3');glow(451,221,221,'ffe594',.35)
    for i in range(23):
        a,b,c,d=ls[i]
        x=-28+i*47
        highrise(x,880,58,214+71*b+152*abs((x-436)/504)*c,i,1,0,1)
    for x,w,h,j in [(-35,134,449,1),(108,97,346,25),(202,69,320,3),(705,84,352,9),(825,97,519,12),(775,56,291,15)]:
        highrise(x,878,w,h,j,1,1,1)
        line(x,878-h,x,821,'70e9f0',2,.68)
        line(x+w*.7,878-h,x+w*.7,804,'f6784e',2)
        rect(x+5,880-h,w*.61,5,'ffd66a')
    for j in range(14):patch(j*78-19,813,64,('0d2930','153338','3b4d3d'),j*4)
    rect(-160,863,1227,140,vert(863,951,'28303e','142e3f','102739'))
    for j in range(72):
        x=j*14
        dot(x,866,3,gold)
        glow(x,864,14,gold,.48)
    # Window grids and parapet luminaires are part of the reflection source.
    for x,w,h,k in [(-35,134,449,1),(108,97,346,25),(202,69,320,3),(705,84,352,9),(825,97,519,12)]:
        for j in range(5):
            X=x+4+j*w*.134
            for i in range(20):
                y=890-h+13*i
                a,b,c,d=ls[(i*19+j*3+k)%231]
                if a>.49:rect(X,y,w*.095,4+3*d,'ffcd79' if c>.45 else '60d7fa',.48+.35*b)
        glow(x+w*.56,883-h,45,'f58d46',.42,.72)
    bridge()
    for x,w,h in [(120,129,85),(450,159,101),(780,129,85)]:
        for j in range(-10,11):
            q=j/10;Y=934-h*sqrt(1-q*q)
            glow(x+w*q,Y,33,'ffac29',.35)
    for x in [266,634]:
        glow(x,927,99,'ff9226',.33)
        glow(x,932,43,'ffc046',.36)
    for j in [-1,1]:
        with move(450,0,j,1):
            for k in range(8):
                xx=75+55*k
                for i in range(3):
                    line(xx+5*i,796,xx+5*i,806,'a83817',1.8)
                X=147+86*k
                line(X,697,X,720,'b34423',1.7)
                oval(X,709,7,9,rad(X,708,10,'fff0a4','ff7a2c','a0271c'))
                glow(X,710,32,'fe7c22',.54)
                dot(X,723,2.4,gold)
    for i in range(26):
        x=18+i*35
        glow(x,783,38,'ff963c',.24,.66)
@lru_cache(1)
def backdrop():
    old=ik.C;p=sk.Surface(1580,1320);ik.C=p.getCanvas()
    ik.C.scale(1.4,1.4);ik.C.translate(114,0)
    riverbank()
    p.flushAndSubmit();ik.C=old
    return p.makeImageSnapshot()
def boat_pose(t):
    d=t-68
    return -200+83.5*d,1057+21*sin(d*.22)+3.6*sin(t*2.4),.63+.009*d
def hull(t):
    poly([(-219,-62),(150,-59),(238,-81),(226,-37,185,-4,91,1),(-167,2),(-194,-6,-219,-62)],'42222d')
    cur([(-216,-57),(181,-41,235,-79)],gold,6)
    cur([(-176,-16),(38,-16,162,-17,191,-35)],'c7511c',4)
    hall(-7,-60,306,73,10)
    tiles(-7,-121,398,78)
    for i in (-162,144):
        with clip(path([(i-21,-134),(i+21,-134),(i+21,-18),(i-21,-18)])):
            lantern(i,-94,.342,t,1)
    for j in range(-10,11):dot(j*17,-49,3.16,'fff2a5')
    for j in range(6):
        with move(-115+43*j,-88,.37):
            oval(0,-5,14,19,'71352a')
            poly([(-19,23),(-18,0,5,-9,19,13),(24,52),(-25,52)],'632827')
    line(-166,-61,162,-61,'ffdf88',5)
    line(-169,-64,164,-64,'742124',3)
    for j in range(-7,8):line(21*j,-45,21*j,-66,'ffb447',3)
def river(t,bottom):
    img=backdrop()
    with clip(path([(-90,-20),(1002,-20),(1002,935),(-90,935)])):
        with move(-114,0,1/1.4):ik.C.drawImage(img,0,0,mirror.linear)
        for i,(a,b,c,d) in enumerate(ls[:48]):
            x=a*898
            y=783 if i%2 else 807
            glow(x,y,19+26*b,'ffb637',(.24+.22*sin(1.9*t+i*42))*d,.71)
        for x,Y in [(108,532),(825,359),(705,526)]:
            glow(x+8,Y,20,'ffbf75',.55+.27*cos(2*t+Y))
            for j in range(7):
                z=x+5+(j*37%57)
                rect(z,Y+12+j*13,5.5,4.5,gold,.51+.38*sin(t*.85+j*7+x))
        for j in (1,-1):
            with move(450,0,j,1):
                for i in range(4):
                    x=163+80*i
                    oval(x,709,8.5,10,rad(x-3,704,14,'ffe278','ff8229','b92b1b'))
                    glow(x,709,28,'ff8932',.43+.14*cos(t*2+i))
                for k in range(5):
                    x=60+78*k
                    with move(x,779):
                        glow(0,0,50,'ffb42b',.38+.15*osc(t,k+j))
    X,Y,S=boat_pose(t)
    def paint():
        with move(260,220,rot=.72*osc(t)):hull(t)
    boat=mirror.picture(520,224,paint) if t>67.75 else None
    mirror.draw_river(t,img,boat,X,Y,S,bottom)
    rect(-95,934,1140,bottom-932,vert(934,1612,('092638',0),('0e2141',.28),('08283b',.06)))
    for i,(a,b,c,d) in enumerate(gr[:180]):
        x=a*1040-56+21*sin(1.19*t+32*b)
        y=940+1046*b*b+3*osc(t,97*d)
        length=2+22*c*(1+b)
        if y<bottom:
            oval(x,y,length,.48+1.7*b,'ffcc62' if i%3 else '5db1c0',(.17+.14*sin(t*2+17*c))*(1-.73*b))
def cruise(t):
    if t<67.67:return
    X,Y,S=boat_pose(t)
    with move(X,Y,S,rot=.72*osc(t)):
        glow(3,22,290,'ffb229',.32,.31)
        for j in range(13):
            q=(.50*t+j/13)%1
            for d in (1,-1):
                cur([(-102-879*q,d*134*q+4),(-33-444*q,d*34*q+7,192,2)],'ffdc80',2.6,sin(pi*q)*(1-q)*.57)
        hull(t)
        for a,b,c,d in gr[:56]:
            x=215-801*a
            v=(.53*t+d)%1
            oval(x,6+4*b+21*a*v,4+29*c,.51+1.48*b,'fffbe6',.44*sin(v*pi)*(1-a))
def pose_home(t):
    return land(t,65.29,618,0,1.49,-1,True)
def stage_background(t):
    # Pull back from the final pose, tilt past the front row, then rack focus.
    dt=ease(t,58.20,59.49)
    blur=ease(t,58.46,59.27)
    blend=ease(t,59.018,59.79)
    with layer(1-blend):
        c=ik.C
        filt=sk.Paint()
        if blur>0:
            filt.setImageFilter(sk.ImageFilters.Blur(.1+32*blur,.1+32*blur,sk.TileMode.kClamp))
            c.saveLayer(None,filt)
        field('1b1123')
        with move(450+126*dt,734-1038*dt,1-.47*dt):
            with move(-450,-734):
                opera(41+(min(t,58.42)-51)*11/8+.47*max(t-58.42,0))
                for side in (-1,1):
                    with move(450,0,side,1):
                        rect(518,-400,402,2450,lin(497,0,927,0,'511528','260e1f','120e1d'))
                        line(523,-196,523,1662,'e68127',10)
                        lantern(660,377,1.27,t,1)
                        lantern(773,698,1.08,t,1)
        rect(-90,0,1226,1812,vert(0,1400,('112037',.03),('180e25',.51),('092136',.99)),dt)
        rect(-40,-140,1050,2110,vert(0,1480,('271229',.9),('162034',.8),('0a233a',.92)),ease(t,58.90,59.31))
        if blur>0:c.restore()
        for i,(a,b,z,d) in enumerate(ls[:39]):
            x=927*a+103*dt-140;y=1701*b-318*dt
            dot(x,y,8+48*z*blur,'ffc171' if i%3 else 'f77625',blur*d*.32)
            glow(x,y,16+75*z*blur,'e88247',blur*d*.29)
def night(t):
    # Start at the bank, low over the reflected bird; one continuous pull-back.
    a=ease(t,61.4,65.64);v=ease(t,67.21,72.29)
    zoom=1.42-.24*a-.18*v
    camera=792-386*a-406*v
    stage=ease(t,58.235,59.57)
    water=ease(t,59.018,59.79)
    if t>59.018:
        with move(450,800-camera*zoom+199*(1-stage),zoom):
            with move(-450,-800):river(t,810+camera+800/zoom);cruise(t)
    else:field('251220')
    if t<59.79:stage_background(t)
    cy=707+86*a+492*v;size=1.27-.296*a-.33*v
    cy+=1160*(1-stage)
    with move(453-54*v-72*(1-stage),cy,size):
        with move(-450,0):
            for x1,sg in [(-675,1),(1598,-1)]:
                with move(x1,57 if sg==1 else -89,sg,1):
                    cur([(0,21),(197,-21,371,36,509,10)],'291821',48)
                    cur([(0,12),(197,-30,371,27,509,1)],'79512b',21)
                    for j in range(5):leaf(401+17*j,8,1.62,26*j,'174446')
            b=3.5*osc(t,1)+5*pulse(t,65.24,65.4,65.6)
            with move(0,b):
                tilt=25-32*ease(t,59.73,60.37)+19*pulse(t,60.9,61.52,62.17)-15*pulse(t,61.93,62.39,65.63)+7*osc(t,1)
                tilt=lerp(-25+6*osc(t*1.7),tilt,ease(t,59.10,59.7))
                if 58.89<t<63.08:
                    def sitter():
                        twig(0,t,1,0,1,True)
                        perched(287,-9,1.6,t,1,False,tilt)
                    with layer((1-ease(t,61.22,63.06))*.69*water):mirror.bird_ref(t,sitter)
                    for j in range(3):
                        k=((t*.43+j*.33)%1)
                        oval(316,301,204*k,53*k,'83cdce',.48*water*(1-k)*(1-ease(t,61.46,63)),2)
                twig(0,t,1,0,1,True)
                perched(287,-9,1.6,t,head=tilt)
                if t>63.84:
                    x,y,s,r,feet,fold,bend=pose_home(t)
                    oriole(x,y-14,s,t,-1,True,fold,feet,bend,pitch=r,head=7*osc(t,7)-11*chirp(t,True),time=t-65.29)
    with move(0,-717*(1-water)):
        with move(-126*(1-ease(t,60.95,62.93)),0):willow(-198,-221,t,1.28,-5,.76)
        willow(820,-263,t,1.23,9,.78)
    with layer(stage) if stage<1 else move():spot(t,.93)
    if t<62.26:label(t,59.65,62.2,'锦江','夜 色')
    if t>67.44:
        l=ease(t,67.7,68.68)-ease(t,70.16,71.21)
        text('安 顺 廊 桥',450,442,41,cream,True,l)
    if t>=70.77:
        for i,c in enumerate('听见成都'):
            f=ease(t,70.77+i*.18,71.65+i*.18)
            X=205+i*152;Y=469+(1-f)*23+sin(i*4)*7
            text(c,X+4,Y+4,159,'152138',True,f*.88,True)
            text(c,X,Y,159,'fff6cc',True,f,True)
        f=ease(t,71.99,72.72)
        rect(765,396,53,58,'c24327',f,5)
        text('蓉',791,444,43,white,True,f,True)

    rect(0,0,900,1600,'081827',ease(t,76.56,78))
