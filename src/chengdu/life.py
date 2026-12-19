from bamboo import *
import tourist as visitor
import numpy as np
def walkclock(t):
    if t<28:return 10.99+(t-23)*.798
    if t<38:return 14.95+.882*(t-32)
    if t>57:return 20.13+(t-58.61)*1.23
    return 13.98+(t-46)*1.19
def holdclock(t):
    return walkclock(t)
def alley_tourist(t):
    v=walkclock(t);x,y,q,b=visitor.girl_pos(v)
    return v,x,y,(187+.63*(x-175))
def ik_path_circle(r):
    p=sk.Path();p.addCircle(0,0,r);return p
def wardrobe(t,X,Y,z,mode):
    c=walkclock(t)
    def prop(x,y,r,T,rot,back):
        with move(x,y,1,rot=rot):
            if mode=='candy':
                # A slim bamboo skewer terminates inside the amber body.
                line(0,98,0,5,'7a351d',3.53);line(0,98,0,6,'edb757',2.25)
                line(-.5,67,-.5,6,'fff09b',.62)
                sweet(-2,-12,.413,1,T)
            else:
                line(0,93,0,4,'652717',5.65);line(-.5,92,-.5,5,'e3a046',3.54)
                line(-1.3,69,-1.3,29,white,.63,.92)
                for yy in [51,53,61,92]:
                    line(-2.5,yy,2.5,yy,'7b3529',1.4)
                    line(-1.7,yy-.5,1,yy-.5,'ffe28b',.63)
                turn=ease(T,15.71,16.37)*(1-ease(T,18.21,19.39))
                yaw=13+45*turn*sin((T-15.96)*4.96+.692)
                with move(0,0,cos(radians(yaw)),1):
                    oval(0,0,r+2,r+3,'632c24')
                    oval(0,0,r+.7,r+2,lin(-33,-31,33,24,white,'fcecc2','f1bd6a'))
                    oval(0,0,r-3,r-1,'bf5b2c',1,.65)
                    oval(0,0,r-1,r+1,'e5a348',1,.51)
                    cur([(-37,19),(-24,18,-4,-11,26,-18)],'764135',1.54)
                    cur([(-12,6),(-11,-7,-6,-14)],'764135',.8)
                    cur([(-26,15),(-8,18,1,12)],'764135',.62)
                    for j in range(5):
                        leaf(-24+9*j,14-7*j,.25,-51+134*(j%2),'417157')
                        flower(-19+10*j,9-6*j,.22+.11*(j%3),'d6412c' if j%2 else 'ee7856',j*19)
                    flower(-7,-13,.21,'fa684d')
                    for X,Y in [(-2,13),(-18,-9),(22,11),(31,0),(-9,25)]:
                        oval(X,Y,1.6,.91,'d96b48',.76)
                    with clip(ik_path_circle(r-2)):
                        x=-35+48*cos(T*5.2)
                        poly([(x-11,-45),(x+4,-47),(x-20,50),(x-37,50)],white,.20)
    with move(X,Y,z):
        visitor.girl(c,prop,mode!='candy')
def alley(t):
    v=(t-23)/5
    field(vert(41,1230,'539ba5','f7dd94','f99e5a'))
    green(t,218)
    rect(-170,946,1380,941,vert(946,1571,'e8c792','b38a6a','503b39'))
    pan=.744*(alley_tourist(t)[1]-alley_tourist(23)[1])
    for i in range(12):
        Y=949+i*i*6.5
        line(-10,Y,950,Y,I,3,.61);line(-10,Y+3,959,Y+3,'ffed9c',2,.5)
        for j in range(-7,14):
            x=476+(j-i%2*.5)*(96+i*24)-pan*(96+i*24)/264
            line(x,Y,x+(x-450)*.113,Y+13*i+5,I,3,.38)
    for a,b,c,d in sp[:84]:
        yy=1009+606*b
        xx=a*1771-pan*(96+24*sqrt((yy-949)/6.5))/264-76
        oval(xx,yy,8+112*d,1+10*c,'ffdf84',.21)
        line(xx-11,yy+14,xx+33*d,yy+14+b*3,'603b32',1.4,.47)
        oval(xx+54,yy-5,5+12*c,1.8,'eadaca',.29)

    # 两侧门头叠向纵深
    with move(-192*v,0):
        rect(-321,417,1937,571,vert(450,997,'343437','af8976','886e5c'))
        for i in range(17):
            y=451+31*i;line(-300,y,1360,y,'392f2f',3,.43)
            for j in range(16):
                x=-218+106*j+i%2*53;line(x,y,x,y+31,'392f2f',2,.43)
        for xx in [-63,540,1096]:
            with move(xx,508):
                rect(-161,-22,322,512,'4b332e')
                rect(-145,-14,290,494,'202931')
                for j in (-1,1):
                    with move(0,0,j,1):
                        rect(53,18,84,436,lin(53,0,137,0,'6f211e','ae3325','823326'))
                        for k in range(8):
                            for l in range(2):dot(71+l*40,40+53*k,5,'ffc86d')
                        dot(68,235,12,'5c231f');oval(67,248,12,15,'d3a952',1,4)
                        rect(138,61,42,338,'ac3922')
                        with move(160,113,j,1):
                            for j0,c in enumerate('花开锦官城' if j>0 else '春来蓉巷暖'):
                                text(c,0,59*j0,37,'ffe19a',True,1,True)
                with move(0,-15,.523,.69):roof(0,0,1,.29)
                rect(-146,-59,292,102,'d79850',1,7);rect(-141,-54,282,91,'182f33',1,5)
                text('宽巷子' if xx==540 else '锦城',0,13,63,'ffe7a4',True,1,True)
                for i in [-1,1]:lantern(213*i,114,.86,t,.54)
        limb(-489,-396,t,1.44)
        for xx,scale in [(196,.87),(847,.94)]:
            with move(xx,1000,scale):
                oval(0,-2,73,10,'352623',.47)
                poly([(-45,-89),(42,-89),(43,-13,28,-3,0,-2),(-29,-4,-45,-27,-45,-89)],lin(-42,-52,52,-52,'532424','b85425','753724'))
                rect(-49,-94,98,15,'e5a756',1,6)
                for i in range(18):
                    leaf(0,-96,1.48+.58*sin(i*3),-161+i*8.65+1.9*osc(t,i),'2f5a35' if i%2 else '718234')
        for x in [90,1031]:
            for j in range(5):
                u=x+j*17
                line(u,373,u,401,'573628',2)
                dot(u,407-abs(j-2)*6,3,gold)
    # Penumbra, shafts of light
    poly([(643,0),(950,0),(277,1370),(-151,1394)],lin(109,427,678,858,('ffde78',0),('ffea99',.21),('ffde81',0)))
    c,x,y,X=alley_tourist(t)
    oval(X,1271,143,21,'442924',.35,blur=6)
    oval(X-64,1285,151,17,'442924',.25,blur=7)
    wardrobe(t,X-1.374*x,1269-1.374*699,1.374,'fan')
    if v<.75:
        x=lerp(-206,1114,v/.72)
        oriole(x,398-111*sin(pi*v*1.6),.647,t,fold=0,feet=0,pitch=4*osc(t))
    with move(-368*v,0):
        lantern(21,310,1.52,t,.43)
        willow(-181,-248,t,1.3)
    cart=lerp(1181,558,pan/461)
    rect(cart,1074,797,614,vert(1074,1568,'3f1c19','762e1f','351d1f'))
    for k in range(7):
        line(cart+k*72+13,1081,cart+k*72+13,1548,'2e1923',3)
        line(cart+k*72+15,1081,cart+k*72+15,1548,'c5592f',2)
    rect(cart+51,1094,135,289,'601e1a',1,4)
    for j in (56,180):
        line(cart+j,1098,cart+j,1378,gold,2)

    rect(cart-5,1036,797,48,'ac4f27')
    line(cart+5,1043,cart+516,1043,'e8a955',10)
    with move(cart+293,1011,1):
        oval(0,17,105,19,'391821')
        poly([(-87,-72),(-82,15,-55,24,13,18),(68,18,84,10,87,-72)],lin(-94,-24,93,-24,'70301b','fdbc55','854124','c77321'))
        oval(0,-72,87,29,'f9ce78');oval(0,-72,76,23,'752518')
        line(-11,-78,141,-215,'d59141',16);line(-11,-79,141,-216,'ffd794',4)
    for j,c in enumerate('糖画'):text(c,cart+118,1190+j*117,114,'ffe4ae',True,1,True)
    spot(t)
    label(t,23,28,'宽窄巷子','市 井',y=1401)
# 用糖浆沿同一条路径浇线，出画后重新以竹签为支点。
def curve(points):
    all=[points[0]]
    for c in points[1:]:
        if len(c)==2: all.append(c);continue
        a,b=all[-1]
        for i in range(1,15):
            v=i/14;u=1-v
            all.append((a*u*u+2*c[0]*u*v+c[2]*v*v,b*u*u+2*c[1]*u*v+c[3]*v*v))
    return all
outlines=[[(5,57),(36,55,56,20),(58,10,63,-24),(98,-29),(81,-41,65,-41),(47,-89,-11,-41),(-25,-23,-57,6),(-136,36),(-117,52),(-131,73),(-44,45),(-22,58,5,57)],[(5,57),(6,40,-30,37),(-9,-10,18,-18),(42,-23,25,2),(-9,29,-49,34),(-112,46)], [(-9,43),(67,23,37,-12),(7,-24,0,-8),(65,-26),(38,-52,0,-31)],[(31,-37),(37,-52,50,-39),(47,-24,35,-35),(59,-35)]]
sugarpaths=[curve(c) for c in outlines]
def lines(u):
    st=[0,.51,.727,.929,1]
    for i,arr in enumerate(sugarpaths):
        v=clamp((u-st[i])/(st[i+1]-st[i]))
        if v<=0:continue
        ds=np.linalg.norm(np.diff(arr,axis=0),axis=1);runs=np.r_[0,np.cumsum(ds)]
        end=runs[-1]*v;j=min(len(arr)-1,np.searchsorted(runs,end,side='right'))
        yield arr[:j]+[(np.interp(end,runs,[p[0] for p in arr]),np.interp(end,runs,[p[1] for p in arr]))]
def sweet(x,y,z,u,time=31.6):
    with move(x,y,z):
        for linepts in lines(u):
            cur(linepts,'903317',10.6);cur(linepts,'d9780d',8)
            cur(linepts,'ffba30',5.7)
            with move(-.4,-1.32):cur(linepts,'fff0ab',1.87)
            for j,(xx,yy) in enumerate(linepts[1::9]):
                dot(xx-1,yy-1.9,.72,'fffadb',.8)
                dot(xx+.9,yy+1.32,1,'d14c06',.64)
        if u>.933:
            dot(40,-39,5,'b44116')
            dot(39,-40.7,1.7,'ffed91')
        if u>.98:
            for j,(xx,yy) in enumerate([(27,-52),(-47,43),(-111,53),(-6,-44),(58,-27)]):
                f=clamp((cos(time*4.83+j*3.1)-.72)/.28)
                if f>0:
                    with move(xx,yy,f,rot=13):
                        poly([(0,-13),(1,-2),(9,0),(1,1),(0,13),(-1.2,2),(-10,0),(-2,-2)],white,.9)
                        glow(0,0,18,'ffdc64',.72)
def syrup(t):
    # Close the outline, fill the wing and lift before returning to the throat.
    # The tool follows a short dry arc between disconnected lines.
    if t<29.93:
        u=lerp(.29,.51,ease(t,27.71,29.17)) if t<29.17 else lerp(.51,.727,ease(t,29.17,29.93))
    elif t<30.30:u=.727
    elif t<31.055:u=lerp(.727,.929,ease(t,30.30,31.055))
    else:u=lerp(.929,1,ease(t,31.246,31.574))
    x,y=list(lines(u))[-1][-1]
    for a,b,dest in [(29.93,30.30,2),(31.055,31.246,3)]:
        if a<=t<=b:
            m=ease(t,a,b);n=sin(m*pi)
            x=lerp(x,sugarpaths[dest][0][0],m)
            y=lerp(y,sugarpaths[dest][0][1],m)-n*16
    lift=max(pulse(t,29.872,30.06,30.333),pulse(t,31.022,31.14,31.28))
    flow=1-max(ease(t,29.88,29.93)-ease(t,30.29,30.346),ease(t,31.012,31.055)-ease(t,31.22,31.29),ease(t,31.53,31.585))
    return u,x,y,lift,flow,ease(t,31.583,31.985)
def lip(t):
    u,x,y,lift,flow,drop=syrup(t)
    return x+42+drop*176,y-73-drop*149-lift*13,-20+11*lift+19*drop
def serve(t):
    field(vert(0,1600,'713020','c46428','492723'))
    for i in range(20):line(-43,i*116+34,977,i*116-51,'f7b867',4,.37)
    with move(457,834,1.018+.097*(t-28)/4,rot=-8+2*(t-28)):
        rect(-474,-514,948,1000,'563025',1,48)
        rect(-465,-535,930,1004,lin(-389,-451,364,429,'9ba998','fff5ce','c4c4a2'),1,46)
        for i in range(59):
            a,b,c,d=sp[i];x=-430+851*a;y=-482+b*876
            cur([(x,y),(x+42,y-23,x+22+78*d,y-85)],'5e716b',1.88,.12)
        with move(34,57,2.92):
            u,x,y,lift,flow,drop=syrup(t)
            if t>30.79:
                k=ease(t,30.8,31.63)
                line(5,52+108*(1-k),5,272,'6f4120',7)
                line(4,52+108*(1-k),4,272,'dba946',4)
            with move(3,6):
                for points in lines(u):cur(points,'83370e',12,.21)
            sweet(0,0,1,u,t)
            sx,sy,rot=lip(t)
            with move(x,y):
                stem=[(0,0),(2,-24,8,-45,11,sy-y+9)]
                if flow>.001:
                    cur(stem,'ac4517',3.4,flow)
                    cur(stem,'ffcb49',1.79,flow)
                    dot(0,0,5.5,'ffc55a',flow)
                with move(sx-x,sy-y,1,rot=rot):
                    line(25,-4,326,-96,'622214',12);line(27,-5,319,-96,'ebb249',5)
                    oval(0,0,41,31,vert(-20,36,'eaa043','84351d'))
                    oval(0,-8,43,21,'ffe599');oval(0,-8,39,18,'9b330c')
                    oval(-6,-5,33,14,'ed8c0a');cur([(-32,-6),(-16,-15,9,-9)],'ffe377',2.7)
    label(t,28,32,'成都糖画','一 把 铜 勺')
def falsebird(t):
    defocus(t)
    lantern(131,278,1.22,t,.47)
    lantern(781,274,.79,t,.37)
    c=walkclock(t); x,y,q,b=visitor.girl_pos(c)
    z=3.42
    # The candy is pivoted by the same fingers as the stick. Her eyes follow it.
    px=81+4*ease(t,32,33.64)
    wardrobe(t,px-x*z,669-(y-389)*z,z,'candy')
    with move(757,951,.48):
        twig(0,t,1)
        for i in range(4):leaf(-194+i*51,62-i*6,1.3+i*.37,76-i*4,'375c34' if i%2 else '577c46')
    perched(782,961,1.21,t,-1,False,15*pulse(t,32.32,33.13,33.86)-27*pulse(t,34.31,35.18,35.66)+21*pulse(t,35.69,36.29,37.52))
    spot(t)
    rect(0,1107,900,493,vert(1107,1600,('382126',0),('1a2024',.77)))
    a=ease(t,33.92,34.36)-ease(t,36.14,36.68)
    text('是你吗？',450,1238,52,cream,True,a)
def dumpling(x,y,z,r,t,level):
    with move(x,y,z,rot=r):
        oval(6,17,125,67,'752212',.58)
        blob=[(-110,17),(-94,-26,-58,-81,4,-75),(76,-73,87,-22,119,12),(132,26,102,44,92,42),(17,9,4,21,-57,44),(-89,60,-128,45,-110,17)]
        poly(blob,rad(-20,-32,117,'fff9de','ffdaa0','e7944b','b04e20'))
        with clip(path(blob)):
            oval(0,-14,85,59,lin(-66,-42,-38,37,'fdedb9','fbb971'),.8)
            for j in range(11):
                a=-1.41+.28*j
                X=105*sin(a);Y=12-76*cos(a)
                with move(X,Y,1,rot=degrees(a)*.75):
                    poly([(-17,-9),(-7,-23,18,-13,23,-6),(14,7,9,23,1,29),(2,8,-12,7,-17,-9)],lin(-15,0,18,13,'bd6934','fff4ca','ffc477'))
                    cur([(1,-6),(-6,4,6,12,2,26)],white,2.13,.79)
            for a,b,c,d in gr[:23]:oval(199*a-98,94*b-62,4*c,2+c,'b9571e',.33)
            poly([(-113,29),(2,-37,18,25,71,-9),(137,0,135,30,149,58),(-120,84)],'b12b09',.53*level)
            for a,b,c,d in ls[:15]:
                oval(a*212-106,b*82-33,6+c*10,2+6*d,'cb390b',.64*level)
                oval(a*212-106,b*82-35,6*c,1.7,'ffdc88',.96*level)
            cur([(-65,-16),(-40,-42,-8,-36)],white,6,.72)
def food(t):
    field(vert(0,1420,'2d1921','783320','303125'))
    table(0,t,.3)
    with move(444,875,1.024+.146*ease(t,37,42),rot=-11+6*ease(t,37,42)):
        k=ease(t,37.38,39.53)
        oval(13,153,478,339,'4e2016',.77)
        poly([(-452,-20),(-390,595,395,611,453,-17)],lin(-438,245,406,252,'7f9f8c','ffdd94','b5c7ad','3e7072'))
        for i in range(-3,4):
            with move(i*83,381-i*i*12,1,.51,rot=-i*13):flower(0,0,1.13,'206478')
        oval(0,0,460,325,lin(-440,-90,402,289,'c4e0ce',white,'c3d9c4'))
        for R in [449,420,409,372]:oval(0,0,R,R*.7,'276080',.86,4)
        for i in range(38):
            with move(433*cos(i*tau/38),304*sin(i*tau/38),.76,.5):flower(0,0,.57,'346487')
        oval(0,2,377,257,rad(61,24,447,'8b210a','bc3310','e55507','f8a226'))
        for i,(a,b,c,d) in enumerate(sp[:142]):
            x=(1.8*a-1)*342;y=(2*b-1)*sqrt(max(0,1-x*x/361**2))*238
            oval(x,y,11*c,7*d,'ffd65d' if i%2 else '720e08',.79)
        for j in range(6):
            a=j*pi/3-t*.012
            dumpling(226*cos(a),147*sin(a),1.092,30*sin(j*7)-6,t,k)
        dumpling(-58,-42,1,-22,t,k);dumpling(26,32,1.2,15,t,k)
        # 与勺口严格接触的红油，落点跟随手腕扫过饺子
        v=ease(t,37.43,39.57);ex=ease(t,39.51,40.18);en=1-ease(t,36.93,37.68)
        X=-209+361*v+387*ex+302*en;Y=-377+27*osc(t)-238*(en+ex)
        a=ease(t,37.51,37.93);b=ease(t,39.42,39.64)
        if a>b:
            def streampos(q):
                return X-61-48*sin(q*pi*.84)-.09*q*(X+52),lerp(Y+1,-32,q**1.36)
            path1=[streampos(lerp(b,a,i/30)) for i in range(31)]
            cur(path1,'ad2606',29);cur(path1,'fc5f0d',20);cur(path1,'ffd36d',5)
            if a>.97:
                ax,ay=streampos(1);oval(ax,ay,47,14,'b91b04',.86)
                for i in range(8):
                    q=(i/8+4*t)%1;dot(ax+(i-3.5)*q*19,ay-42*sin(q*pi),4*(1-q),'ff8816')
        with move(X,Y,rot=-24+15*(en+ex)):
            line(94,-23,762,-233,'552526',52);line(94,-33,762,-244,'c98d48',31)
            oval(41,-51,131,96,vert(-108,45,'ffdc76','c66c24','69291e'))
            oval(36,-79,134,67,'ffe787');oval(36,-77,127,61,'72220c')
            oval(33,-73,120,52,'c73a0b');oval(45,-72,84,35,'e6550c')
            cur([(-65,-75),(-36,-103,49,-106)],'ffe083',7)
            cur([(-86,-56),(-105,-13,-39,48,64,42)],'ffb24a',3)
            cur([(96,5),(143,-13,158,-40,160,-48)],'f6a136',4,.91)
            for i in range(8):
                oval(10+20*cos(i)+70*sin(i+2*t),-59-23*cos(4*i),5,2,'fff3a4',.73)

        for i,(a,b,c,d) in enumerate(gr[:180]):
            tt=38.46+i*.0102
            if t<tt-.52:continue
            q=clamp((t-tt+.52)/.52)
            X=(a-.5)*514*sqrt(1-(b*2-1)**2);Y=(b-.5)*328
            # Fall from above the top edge, then a small rebound on the dumpling.
            bnc=max(0,t-tt)
            h=13*sin(pi*clamp(bnc/.073))*(1 if i%3 else .45)
            with move(X+95*(1-q)+sin(d*32)*13*ease(bnc,0,.076),Y-1241*(1-q**1.81)-h,1,rot=291*d+q*128+21*ease(bnc,0,.08)):
                if i%3==0:
                    rect(-9,-7,21,17,'1e681e',1,3);rect(-8,-7,19,9,'9ccb31',1,2)
                    line(-4,-6,-4,3,'f7f28d',1.5)
                else:
                    oval(1,2,9,4,'96320b',.48);oval(0,0,8,3.6,'ffedb1')
        for j in range(5):
            q=(j*.2+t*.38)%1;X=160*osc(t*.35,j);Y=-173-400*q
            poly([(X,Y),(X-95,Y-105,X+116,Y-171,X+23,Y-232)],cream,.26*sin(q*pi),13,8)
    label(t,37,42,'钟水饺','红 油 里 的 回 甜',y=1257)
def tea_guest(t,x,d,k):
    seat=898
    chair(x,813,.222)
    with move(x,seat,d,1):
        lift=(ease(t,42.31,43.28)-ease(t,43.93,44.91)) if k==0 else .06*(1+osc(t,k))
        talk=(1-lift)*osc(t*1.83,k)
        # Seat, folded shins and fabric of the far and near jacket sleeves.
        for i in (0,1):
            with move(2*i,2*i):
                cur([(-8,-4),(21,-4,32,-5,33,2),(28,24,27,36)],'1c2b36',13)
                line(30,36,41,36,'251b22',9)
                line(28,41,43,41,'efaf63',1.5)
        line(0,-36,27,-25,'834029',9)
        line(27,-26,47,-37,'d89a5e',6)
        color=['be6b2b','1a6161','433947','904028'][k]
        poly([(-20,-4),(-24,-32,-15,-57,-4,-54),(12,-57,14,-33,15,-5),(19,5,-6,5,-20,-4)],lin(-19,-22,17,-42,'42222d',color,'ebb169'))
        with move(-1,-63,rot=3*talk+7*lift):
            oval(4,0,10.8,14.4,'e9ab6d')
            poly([(8,-7),(12,-7,12,-3,16,0),(13,2),(10,5)],'eab477')
            poly([(-8,8),(-22,-13,1,-23,11,-14),(15,-10,14,-8,12,-6),(7,-11,3,-5,1,-4),(-3,5)],'28202d' if k else '585051')
            dot(-1,0,2.53,'ca8354')
            line(8,-2.1,11,-2.4,'422929',1.5)
            if k%2:dot(-11,-11,7,'231e2b')
            line(11,4,13,4,'9a4733',1)
        cur([(-13,-54),(-6,-47,4,-45,9,-42)],'ffe6ae',2.4)
        xx=lerp(48,24,lift);yy=lerp(-34,-62,lift)+.7*talk
        cur([(0,-41),(8,-22,18,-25-8*lift)],color,12)
        line(18,-25-8*lift,xx-7,yy+8,color,9)
        line(xx-12,yy+5,xx+1,yy+5,'efba7a',6)
        with move(xx,yy,1,rot=-12*lift):
            oval(0,7,10,2,'dacc9a')
            poly([(-10,0),(-8,10,6,10,9,0)],'fff1c7')
            oval(0,0,10,3,'79b0b3');oval(0,-.6,8,1.8,'ba7237')
            line(-7,4,6,4,'547575',1.6)
        oval(xx-4,yy+5,3,2.5,'e9a268')
def tearoom(t):
    if t<46:
        field(vert(-14,1343,'ca6646','ffdd86','f78d39','427f68'))
        glow(306,327,487,'ffdf6b',.97);dot(306,351,103,'ffeb9c')
        green(t,408,.26)
        rect(-80,934,1120,59,'4d3727')
        for j in range(19):rect(j*61-21,939,52,8,'a76033')
        with move(-100*ease(t,42,46),0):
            house(553,635,.92,t,.61)
            for j,xx in enumerate([317,720]):
                for x in [xx-23,xx+23]:line(x,877,x+2,952,'4a241b',9)
                oval(xx,871,72,12,'522922');rect(xx-69,869,138,10,'663525')
                line(xx-64,870,xx+64,870,gold,2,.72)
                bowl(t,xx+8,859,.038,1,(-18,0,1,.4))
                for d in (1,-1):tea_guest(t,xx-83*d,d,2*j+(d<0))
                glow(xx,787,126,'ff9a49',.27)
            for xx in (146,509,916):
                chair(xx,831,.181)
        rect(-34,992,979,888,vert(994,1513,'af793c','367d6d','122e32'))
        for j in [0,1]:
            u=553-100*ease(t,42,46)+(-326+645*j)*.92
            for k,(a,b,c,d) in enumerate(gr[:79]):
                X=u+(a-.5)*102+17*osc(t*1.3,24*b)
                Y=1016+b*b*438
                oval(X,Y,2+d*22,.7+c*2.5,'ffbc4d',.63*(1-b)*(.67+.33*cos(t*2+13*c)))
        for k,(a,b,c,d) in enumerate(sp):
            y=999+b*625
            x=a*938+31*sin(t*1.8+b*45)
            line(x-c*82,y,x+c*59,y,'ffdb6b' if k%3 else '132729',2+d*5,.15+.42*d)
        willow(-79,-98,t,1.2,14,.4)
        willow(678,-105,t,1.13,-3,.39)
        for X in [60,856]:lantern(X,268,.97,t,.95)
        for j in range(6):
            with move(990,1550,1,rot=j*17-84):
                cur([(0,5),(25,-285,49,-529,34,-653)],'183b32',6)
                leaf(34,-609,2.26,-96+4*osc(t,j),'24523e')
                leaf(35,-542,2.54,-73+4*osc(t,j),'3a6239')
                leaf(37,-421,2.98,-125+3*osc(t,j),'153b2d')
                for k in range(4):leaf(21,-204-69*k,2.94,-134+18*k,'2b5942')
        twig(1053,t,.63,462)
        cur([(344,1093),(305,1106,251,1097,226,1074)],'432e24',7)
        for j in range(5):
            leaf(237+j*24,1080+17*sin(j*.65),.92+j*.06,67+41*(-1)**j+osc(t,j)*3,'214c37' if j%2 else '48633a')
        x,y,s,body,feet,fold,bend=land(t,44.2,628,1045,1.12,1,False)
        oriole(x,y,s,t,1,False,fold,feet,bend,pitch=body,head=-12*chirp(t,False),time=t-44.2)
        label(t,42,46,'人民公园','黄 昏')
    else:
        field(vert(0,1452,'103f42','8a5334','261321'))
        for i,(a,b,c,d) in enumerate(ls[:83]):
            dot(960*a-30,1033*b,8+d*56,'ff9b28' if i%2 else 'ffdf81',.07+c*.23)
        for i in range(3):lantern(179+i*300,136+(i%2)*177,.74+i*.29,t,1)
        chair(103,755,.89)
        c=walkclock(t);x,y,q,b=visitor.girl_pos(c)
        wardrobe(t,258-3.25*x,608-(y-389)*3.25,3.25,'fan')
        table(1135,t,1)
        bowl(t,562,1125,.74,1,(-35,-15,1,-9+2*sin(t*1.3)))
        label(t,46,50.97,'鹤鸣茶社','茶 还 热 着',y=1262)
    spot(t,.45)
