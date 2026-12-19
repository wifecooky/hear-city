from city import *
def stalk(x,y,z,t,r=0,C='206146',c='7dad4f',h=255,wind=None):
    with move(x,y,z,rot=r+.83*sin(.77*t+(x if wind is None else wind))):
        for j in range(9):
            Y=-j*h
            rect(-23,Y-h,46,h-4,lin(-23,0,23,0,C,c,C))
            line(-14,Y-h+7,-14,Y-7,'c4db65',1.47,.53)
            rect(-26,Y-12,51,9,C,1,4)
            rect(-24,Y-11,46,5,'dbd275',.55,3)
            if j%2:
                with move(0,Y-9,(-1)**(j//2),1,rot=2.8*osc(t,6*j)):
                    cur([(0,0),(79,-92,212,-84)],C,6)
                    for i in range(8):leaf(31+25*i,-29-55*sin(i*.253),1.65+.53*sin(i),15+(-1)**i*46,C if i%3 else c)
def sway(t):
    return 95*pulse(t,16,16.64,17.82)+18*sin(10*t+.89)*pulse(t,16.61,17.18,18.35)-496*ease(t,17.35,18.72)
bites=[18.87,19.42,20.18,21.21,21.76,22.52]
def snap(t):
    return sum(pulse(t,a-.147,a,a+.193) for a in bites)
def feeding(t):
    return sum(ease(t,a-.204,a-.014) for a in bites)
def nod(t):
    return 8*osc(t*1.3)-7*snap(t),5+11*osc(t*.73)+7*snap(t),-11+2.82*cos(3*t)+10*ease(t,20.13,21)+2*snap(t)
def project_pose(x,y,q,u,v):
    a=radians(q)
    return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
def stick(t):
    # The leading node moves toward the mouth by one bite. The paw follows that same node.
    x,y,q=nod(t)
    X,Y=project_pose(x,y,q,-12,39-4*snap(t))
    return X,Y,-29+5.8*osc(t*.84)+q*.58-3*snap(t)
def grip(t,i):
    if i<0:return project_pose(*stick(t),-248+12*feeding(t),0)
    return 228-18*osc(t*.51),224+8*osc(t,2)
def fur(x,y,rx,ry,r,c='ffefb3',n=42):
    for j,(a,b,d,e) in enumerate(ls[:n]):
        z=tau*a
        u=rx*cos(z);v=ry*sin(z)
        line(x+u*.95,y+v*.95,x+u+(d-.5)*r,y+v+(b-.2)*r,c,1.5+1.4*e,.18+.44*b)
def paw(t,r):
    # Elbows and upper arms stay attached to the body, independently of head rotation.
    X,Y=grip(t,r)
    ax,ay=197*r,95
    ex,ey=278*r+11*osc(t+.3*r),235+12*osc(t,r)
    for w,c in [(150,'0e1921'),(135,'16282f'),(108,'1a3034')]:
        cur([(ax,ay),(ex,ey+47,X,Y+38)],c,w)
    oval(X,Y+26,71,70,rad(X-12,Y-12,92,'41534a','253636','0b1c28'))
    for i in range(4):
        cur([(ex+8*i*r,ey+23),(ex+8*r,ey+3,X+16*r,Y+28)],'8b9477',2,.26)
def grab(t,left):
    # A dark pad and four flexed digits close over the bamboo. The pseudo-thumb faces them.
    oval(-24,17,35,27,'13252e')
    cur([(-48,27),(-63,18,-55,-6,-36,-8)],'344541',22)
    for j in range(4):
        x=-31+23*j; y=-7-5*sin(pi*j/3)
        with move(x,y,rot=7*j-14):
            oval(0,0,16,29,rad(-4,-20,43,'3c5350','213139','11232f'))
            cur([(-8,-13),(-8,-20,1,-25,10,-13)],'879981',1.83,.72)
            poly([(-4,-19),(0,-32,11,-28,5,-12),(2,-19,0,-20,-4,-19)],'cbbb8b')
            cur([(-5,7),(4,15,10,11)],'374945',2,.58)
    fur(0,19,59,38,7,'65705c',26)
def lunch(t):
    g=snap(t);feed=feeding(t)
    X,Y,R=stick(t)
    for i in (-1,1):paw(t,i)
    with move(*grip(t,1),rot=12+5*osc(t*.83)):
        line(0,-181,0,172,'344d1f',24)
        line(-2,-183,-2,172,'80972e',18)
        line(-6,-184,-6,170,'dce260',4)
        oval(0,-181,11,4,'f5e884')
        for j in (-134,-26,62):
            rect(-14,j,28,7,'597429',1,3)
            line(-9,j,9,j,'efdf86',2)
        for i in range(3):leaf(5,-128,1.73,9-38*i,'739439' if i else '507832')
        grab(t,False)
    with move(X,Y,rot=R):
        offset=12*feed
        start=-510+offset
        last=14+g*2
        poly([(start,-15),(last-41,-11),(last,-7),(last,6),(last-50,10),(start,14)],vert(-14,13,'345b23','9fb938','97ba38','426124'))
        line(start,-8,last-15,-6,'faed86',3,.85)
        for k in range(4):
            x=-479+119*k+offset
            cur([(x,-13),(x+5,0,x,12)],'41622d',7)
            cur([(x+4,-11),(x+8,0,x+4,10)],'dae983',3.6)
        for j in range(4):
            leaf(start+75-j*15,-5,1.35+.26*j,94+j*32+3*osc(t,j),'5c852c' if j%2 else '92a336')
        with move(-248+offset,0):grab(t,True)
        for j in range(5):
            line(last-28,-8+3*j,last+1-3*abs(j-2),-6+2*j,'ffda6c' if j%2 else 'ecf780',2.1)
        oval(last-3,0,5,7,'f7cf7a')
    with move(*nod(t)[:2],rot=nod(t)[2]):
        poly([(-49,20),(-29,27,6,26,37,20),(19,33,-6,36,-49,20)],'241b1d')
        for j in range(5):
            with move(-17+8*j,28+.6*cos(2*j),rot=3*j-6):
                poly([(-4,-1),(4,-1),(3,4+1.5*g),(1,5,-4,5,-4,-1)],'f2dfb2')
        for d in (-1,1):
            with move(d*24,26,d,1):
                poly([(-5,0),(5,-2),(6,5,1,10,-2,10)],'fff6cd')
        cur([(-24,56-g*15),(-3,72-15*g,24,49-9*g)],'3d2721',4)
    for j,a in enumerate(bites):
        for k in range(3):
            q=clamp((t-a-.022*k)/.45)
            if 0<q<1:
                px,py,_=stick(a)
                with move(px+(k-1.25)*72*q,py+282*q*q-23*sin(q*pi),rot=90*k+q*540):
                    oval(0,0,2+2*k,4+1.5*k,'d9ce5f',1-q*q)
def panda(t):
    dark='152632';black='0a1b25'
    g=snap(t)
    turn=-8+2.65*cos(3*t)+8*ease(t,20.13,21)
    with move(473+26*osc(t*.62),806+4*osc(t),1,rot=-3):
        oval(-6,473,428,94,'152b28',.6)
        poly([(-273,399),(-283,115,-228,-53,24,-33),(250,-16,295,236,220,430),(-8,535,-196,474,-273,399)],lin(-214,214,176,400,'182632','3a4a44','19222c'))
        oval(-5,330,223,185,rad(-40,294,267,'ffebbe','ebddbf','909e8a'))
        for i in (-1,1):
            with move(i*214,398,1,rot=33*i+4*osc(t,i)):
                oval(0,0,116,158,vert(-164,126,'344c4b',black,'202f35'))
                oval(-12,26,62,79,'344047')
                for k in range(4):oval(-61+k*37,-87-12*cos(k-1.6),13,23,'425054')
        for a,b,c,d in ls[:93]:
            X=360*a-180;Y=224+b*279
            if X*X/223**2+(Y-330)**2/185**2<1:line(X,Y,X+4*c,Y+8+6*d,'d5ba87',2.54,.35)
        oval(0,120,182,63,'0b1d20',.51,blur=22)
        with move(*nod(t)[:2],rot=nod(t)[2]):

            for i in [-1,1]:
                with move(168*i,-252,1,rot=21*i+10*i*pulse(t,19.32,19.81,20.06)):
                    fur(0,0,76,88,14,"6b7769")
                    oval(0,0,76,88,rad(-25,-54,129,'394341','14222a','1b2c2c'))
                    oval(0,5,43,48,black)
                    cur([(-73,-6),(-69,-76,-23,-94,22,-80)],'b0b178',5,.76)
            shape=[(-241,-98),(-212,-277,-126,-319,0,-319),(139,-317,203,-249,232,-128),(303,38,160,110,8,111),(-157,110,-289,45,-241,-98)]
            for j in range(2):
                fur(0,-95,243,188,16,'fbecc2',108)
            poly(shape,rad(-55,-233,363,'fffdde','fff2d1','e4ddba','a4ad96'))
            with clip(path(shape)):
                for a,b,c,d in sp[:170]:
                    x=540*a-270; y=-319+420*b
                    line(x,y,x+(a-.5)*15,y+7+10*d,white if c>.44 else '9ca586',1+c*3,.37)
                for i in [-1,1]:
                    with move(113*i,-116,i,1,rot=4*i):
                        poly([(-48,-26),(-27,-83,52,-63,74,2),(96,71,28,92,-18,38),(-35,23,-64,-3,-48,-26)],lin(-27,-58,47,63,'334644','0b191f','233135'))
                        oval(-9,0,24,27,'0b1218')
                        blink=pulse(t,19.26,19.36,19.53)+pulse(t,21.14,21.26,21.45)
                        with move(-7,-8,1,1-.94*blink):
                            dot(0,0,20,'967044')
                            with move(-1+3*osc(t*.7),2*osc(t,2)):
                                dot(0,0,17,'0e191d');dot(-7,-9,6,white);dot(5,3,3,'cebd9d')
                        cur([(-41,-22),(-25,-42,6,-46,22,-34)],'739479',2.5,.52)
            oval(-4,-24,103,85,rad(-21,-55,119,'fffae2','f3e2be','cbc2a8'))
            poly([(-47,-57),(-47,-83,45,-86,45,-59),(41,-42,14,-35,3,-23),(-13,-27,-47,-40,-47,-57)],vert(-83,-22,'394348','091b26'))
            oval(-22,-64,14,4,'9aa695',.57)
            with move(0,13+g*4):
                oval(0,25,45,30-g*19,black)
                oval(4,38-g*10,24,9-6*g,'bf5842')
                cur([(-50,-4),(-26,23,-7,20,0,9),(13,21,40,15,50,-5)],black,5)
                line(0,-39,0,7,black,5)
            for i in range(3):
                for d in [-1,1]:dot(d*(27+i*12),-12+6*(i%2),2.2,'9e905e')
        lunch(t)
def grove(t):
    field(vert(0,1600,'8fa449','ded579','457347','223d36'))
    for i in range(9):
        a,b,c,d=sp[i]
        stalk(996*a-61,1556,.69+.18*c,t,24*b-12,'48824c','9fb44b')
    glow(335,348,880,'fff4a6',.82)
    for a,b,c,d in sp[:56]:
        dot(a*910,b*876,8+38*c,white,.16*d)
    for i in range(12):
        patch(i*114-99,1401+137*osc(.1,i),110,('1d522e','427138','b9bd4e'),i*7)
    with move(450,751,1+.16*ease(t,17.78,23)):
        with move(-450,-800):panda(t)
    v=sway(t)
    for i in range(2):
        stalk(118*i-52+v*.31,1662,1.47,t,8+10*i+v*.103,'18503b','517528',wind=2*i)
        stalk(1066-i*116-v*.39,1698,1.5,t,-18-v*.086,'224b32','64813b',wind=2*i+3)
    for i in range(8):
        a,b,c,d=ls[88+i]
        with move(450,495,1,rot=-33+i*7+osc(t*2)*7):
            leaf(34+101*c-1.49*v,-140-105*a,4+i*.36,14+28*b,'13503d' if i%2 else '287348')
    if t<18.8:
        with move(-567*ease(t,17.41,18.43),0):
            twig(1000,t,.71,-450)
            for j in range(8):
                leaf(556+23*j,913-7*j,1.77+.17*j,56*(-1)**j+3*osc(t,j),'305830' if j%2 else '81a833')
            perched(171,981,1.35,t,head=5-25*pulse(t,16.83,17.21,17.86))
    if t>=16:
        for i in range(11):
            a,b,c,d=gr[i+16]
            leaf(1035*a-80,1541-234*b,2.9+2*c,-100+102*d,'124634')
    spot(t)
    label(t,17.64,23,'成都大熊猫繁育研究基地','竹 林')
