"""成都场景 · 分层景深、湖岸、云与市景。"""
from dawn import *
from math import floor, radians,exp
def patch(x,y,r,cs,offset):
    h=gr[offset%160:]
    dot(x,y,r,cs[0])
    for i,(a,b,c,d) in enumerate(h[:18]):
        angle=i*2.4
        u=x+r*cos(angle)*(.68+a*.23);v=y+r*sin(angle)*(.62+b*.33)
        dot(u,v,r*(.09+.22*c),cs[1 if v<y else 0])
        if v<y:
            dot(u-6,v-r*.095,r*.089,cs[2],.62)
def green(t,y=502,night=0):
    colors=[('b5c466','e1d775','fce58b'),('518455','8dac54','d2cf5a'),('194e44','337853','88ab49')]
    for i,cols in enumerate(colors):
        C=[mix(c,'123644',night) for c in cols]
        for k,(a,b,c,d) in enumerate(gr[i*18:i*18+15]):
            patch(a*1590-302,y-202+b*310+i*111,87+c*102,C,k*7)
def willow(x,y,t,s=1,r=0,mood=0,gust=0):
    with move(x,y,s,rot=r):
        for i in range(11):
            a,b,c,d=ls[i+int(abs(x*.55))%55]
            X=319*a;h=275+426*b;am=28+149*d
            arr=[]
            for k in range(16):
                v=k/15;z=sin(t*1.23+3*c-v*4)
                dx=am*v*v*(.13+z*.44)+247*gust*v*v
                arr.append((X+dx,h*v))
            cur(arr,'204a39',2.6)
            for j in range(1,15):
                u,v=arr[j];A=degrees(atan2(arr[j+1][1]-v,arr[j+1][0]-u))
                C=['1e5d46','2d7547','81a746','539332'][(i+j//3)%4]
                if mood:C=mix(C,'132c3b',mood)
                with move(u,v,(.8+.6*d)*(1-.024*j),rot=A+(-1)**j*(24+18*a)+sin(t*2.4-j*.5)*8):
                    poly([(0,0),(15,-12,29,-12,73,0),(22,0,10,12,0,0)],C)
                    if j%4==0:cur([(0,0),(18,-5,45,-3)],'cfe47c',1,.72*(1-mood))
def limb(x,y,t,s=1,dir=1):
    with move(x,y,dir*s,s):
        for w,z in [(177,0),(62,2),(33,3)]:
            pts=[(-130+z*113,1378),(-136+z*115,513),(8+z*114,232,464+z*92,131)]
            cur(pts,'153a34',w)
            cur(pts,'355334',w*.64)
            cur(pts,'517037',w*.17)
        cur([(-42,579),(80,135,482,286,659,-50)],'173a36',66)
        for i in range(12):
            a,b,c,d=gr[i]
            patch(a*730-116,b*349-31,87+d*109,('154238','25604a','9bad47'),i*9)
def spot(t,n=0):
    for a,b,c,d in gr[:42]:
        X=a*1096-104+12*osc(t,c*53); Y=(1655*b-t*(11+d*18))%1655
        if c>.4:glow(X,Y,9+19*c,'ffdf75',.19+n*.18)
        dot(X,Y,1.33+2.7*c,cream,.54+.27*osc(t,a*3))
def label(t,start,end,title,tag='',x=78,y=1240):
    a=ease(t,start+.09,start+.61)-ease(t,end-.69,end-.14)
    if a<.001:return
    rect(0,y-240,900,613,vert(y-240,y+300,('081e25',0),('081e25',.62),('081e25',.14)),a)
    with move(x,y+(1-a)*17):
        rect(0,-113,42,42,'cc4325',a,3);text('蓉',21,-80,33,white,True,a,True)
        if tag:text(tag,59,-82,27,'ffe6b1',False,a,False,564)
        if '·' in title:
            # The brush face has no U+00B7. Centre the dot on the ink bounds.
            f=sk.Font(ik.fonts['brush'],67)
            runs=[word.strip() for word in title.split('·')]
            widths=[f.measureText(word) for word in runs]
            gap=36.
            z=min(1.,638/(sum(widths)+(len(runs)-1)*gap))
            with move(1,-1,z):
                x=0.
                for j,(word,width) in enumerate(zip(runs,widths)):
                    if j:
                        dot(x+gap*.5,-24.5,5.15,cream,a)
                        x+=gap
                    text(word,x,0,67,cream,False,a,True)
                    x+=width
        else:
            text(title,1,-1,67,cream,False,a,True,638)
def cottage(t):
    field(vert(-25,1230,'54b6ac','ffecaf','feb569'))
    glow(496,342,584,'fff6bf',.93);dot(496,380,122,'fff5cc')
    green(t,520)
    # 雨后茅檐，深檐木柱，草堂红墙与竹窗
    with move(475,1010,1.01):
        rect(-910,-89,1809,582,vert(-92,443,'883420','cc502c','983829'))
        rect(-419,-25,834,441,'4c2d23')
        rect(-160,6,320,400,'112d2b')
        for i in [-1,1]:
            with move(0,0,i,1):
                rect(196,21,167,323,vert(46,289,'273e36','a37b46'))
                for p in range(8):line(200+p*22,34,200+p*22,340,'3a3022',7)
                for p in range(11):line(198,43+p*28,363,43+p*28,'3a3022',6)
                for x in [173,406,547]:
                    rect(x-20,-103,40,530,lin(x-20,0,x+20,0,'662f23','9a552b','351f24'))
                    rect(x-28,386,56,62,'635841')
                lantern(476,75,.56,t)
        poly([(-543,-42),(-343,-324),(308,-324),(549,-46),(336,17,-272,35,-543,-42)],vert(-344,4,'9e652b','c09650','7a4b34'))
        for i in range(202):
            a,b,c,d=gr[i];x=(2*a-1)*516
            cur([(x*.62,-319+b*56),(x*.77,-139,x,-31+39*(1-abs(x)/535)+21*c)],'ffda73' if i%3 else '432925',2.9+5*d,.25+.3*b)
        line(-339,-323,313,-323,'674b35',16);line(-327,-332,324,-327,'cf9950',9)
        rect(-187,-45,374,97,'c79345',1,8);rect(-180,-39,360,85,'252c26',1,5)
        text('杜甫草堂',0,25,68,'ffe3a3',True,1,True)
        for i in range(4):
            rect(-586-71*i,422+43*i,1156+142*i,44,vert(422+43*i,466+43*i,'d4ac6b','836c4c','39453b'))
    for j in range(12):
        a,b,c,d=sp[j];patch(a*1240-170,1511+127*c,48+98*b,('194e41','48805a','80a644'),j+2)
    limb(-140,-287,t,1.46)
def start(t):
    w=gust(t)
    with move(*dawn_lens(t)):
        with move(-450,-800):
            cottage(t)
            rect(-200,-300,1400,1460,vert(150,1180,('ffdd86',.16),('fff9bc',.24),('a8b14b',.02)))
            willow(703,-180,t,1.24,1,0,w)
            willow(-181,-170,t,1.44,-4,0,w)
            morning_pair(t)
    if t<4.38:
        v=ease(t,3.64,4.38)
        rect(0,0,900,544,vert(0,524,('102f2a',.88),('0c302c',.67),('295132',0)),1-v)
        for i,c in enumerate('两个黄鹂鸣翠柳'):
            a=ease(t,.02+i*.145,.38+i*.145)-v
            text(c,163+i*95,311+9*(1-a),99,'fff7cf',True,a,True)
        text('杜甫  ·  绝句',675,378,28,'fff8cd',True,ease(t,1.17,1.76)-v)
    if w>.01:
        for i,(a,b,c,d) in enumerate(gr[:24]):
            x=(t*(723+548*d)+a*1740)%1830-550
            y=1590*b+82*cos(t*4+c*21)-76
            if 200<y<886 and b>.25:continue
            with layer(w):leaf(x,y,.91+1.87*c,t*139+i*9,('98b63a','447139','244e34')[i%3])
    spot(t)
    label(t,0,4.92,'成都 · 浣花溪','清 晨',y=1270)
    if 6.41<t<9.09:
        a=ease(t,6.41,6.89)-ease(t,8.57,9.09)
        rect(0,1028,900,620,vert(1028,1490,('112d28',0),('0c2427',.86)),a)
        text('同伴飞去哪儿了？',450,1306+8*(1-a),57,cream,True,a)
def highrise(x,y,w,h,k,n,fg=0,detail=0):
    with move(x,y):
        a,b,c,d=ls[k%180]
        front=mix('688d88' if fg else '91b0ad','132638',n)
        side=mix('325a64' if fg else '678d97','0a1930',n)
        light=mix('ffd395','ffb256',n)
        q=.23+.18*d
        poly([(0,0),(0,-h),(w*(1-q),-h-5),(w,-h+6),(w,0)],front)
        poly([(w*(1-q),-h-5),(w,-h+6),(w,0),((1-q)*w,0)],side)
        if not n:
            rect(0,-h,w*.13,h,gold,.72)
        else:line(0,-h,w*.72,-h-5,'6aa8a4',2,.91)
        if c>.49:
            rect(w*.24,-h-13,w*.48,14,side)
            line(w*.61,-h-8,w*.61,-h-42,side,2)
            dot(w*.61,-h-42,1.66,coral)
        if detail:
            rows=int(h/(11 if fg else 15))
            for j in range(rows):
                X=(a*29+j*14.36)%1;Y=-h+j*12+4
                if not n:
                    line(2,Y,w*.7,Y-1.8,side,3,.49)
                elif (j*k+11)%23<14:
                    rect(4+X*w*.19,Y,(.21+.17*sin(j*72))*w,3.1,light if (j*3+k)%6<3 else '42b9cf',.43+.44*X)
        elif n:
            for j in range(4):line(w*.12,-h+25+j*14,w*.61,-h+25+j*14,light,2,.51)
def mountains(t):
    v=(t-10)/6
    field(vert(0,1290,'2c8291','90cfc1','ffe49a','f99e68'))
    glow(681,314,601,'fff4b6',.64);dot(661,351,108,'fff3b8')
    for a,b,c,d in ls[:67]:
        oval(1200*a-v*66-146,b*710,17+c*161,1.5+d*8,cream,.15+d*.22)
    with move(-36*v,0):
        for z in range(2):
            color=['699792','60848c'][z]
            snow=['ebf8df','ffedd0'][z]
            for i,(cx,y,W) in enumerate([(28,508,358),(326,327,472),(588,561,379),(939,438,366)]):
                if z==1:cx-=146;y+=181
                H=875-y
                with move(cx,y):
                    L=[(-W,H),(-.66*W,.47*H),(-.55*W,.49*H),(-.28*W,.123*H),(-.233*W,.195*H),(0,0),(.234*W,.22*H),(.31*W,.18*H),(.52*W,.46*H),(.62*W,.418*H),(W,H)]
                    poly(L,color)
                    with clip(path(L)):
                        for a,b,c,d in sp[:29]:
                            j=(a-.5)*W*2
                            poly([(j,-37),(j+136*c,H*(.25+b*.86)),(j-57*d,H*.59),(j-78,0)],'1d586b',.12+.18*c)
                        poly([(-W,-100),(-.88*W,.62*H),(-.63*W,.5*H),(-.7*W,.69*H),(-.31*W,.324*H),(-.41*W,.55*H),(-.04*W,.11*H),(-.143*W,.38*H),(.041*W,.208*H),(.247*W,.42*H),(.167*W,.229*H),(.449*W,.42*H),(.38*W,.377*H),(.77*W,.601*H),(.94*W,.55*H),(W,-100)],snow)
                        poly([(0,0),(.27*W,.44*H),(.13*W,.31*H),(.27*W,.77*H),(.004*W,.192*H),(-.142*W,.38*H)],'819ba3')
                        poly([(-.28*W,.128*H),(-.48*W,.447*H),(-.31*W,.325*H),(-.32*W,.43*H),(.01*W,.006*H)],'fffbe7')
    rect(0,450,954,463,vert(450,874,('ffeacf',0),('ffdc94',.87)))
    for a,b,c,d in gr[:49]:
        oval(a*1260-124*v-143,451+333*b,63+194*c,1+7*d,'ffedbe',.22+.42*c)
    for j in range(3):
        y=937+j*116
        with move(-v*(60+j*69)):
            for i in range(32):
                a,b,c,d=sp[i+27*j]
                highrise(-96+i*43,y,47+26*d,64+(155+68*j)*a,i+j,0,j==2,j==2)
        rect(0,y-219,900,318,vert(y-219,y+22,('ffe8b7',0),('ffc386',.61)))
    # 一对收腰的玻璃塔，长条光影在立面上移动。
    with move(621-192*v,1140,1.09):
        for j in [-1,1]:
            with move(80*j,0,j,1):
                face=[(-59,0),(-38,-209,-90,-308,-84,-411),(12,-454,72,-435,87,-396),(82,-348,31,-269,61,0)]
                poly(face,lin(-65,-152,94,-144,'1b535d','81bbba','6a999a','325567'))
                with clip(path(face)):
                    for i in range(-10,11):
                        cur([(i*8,24),(i*2-20,-240,i*12,-460)],'ffe7b0',1,.57)
                    for h in range(64):cur([(-92,-422+h*7),(10,-458+h*7,96,-411+h*7)],'14394a',1.8,.51)
                    cur([(-45,-420),(-5,-427,21,-104,-4,0)],'ffce8d',23,.44)
                    cur([(-88,-403),(-11,-437,87,-393)],'ffebac',10)
    for j in range(10):patch(j*126-60,1288+51*sin(j),117,('144c46','397852','abbd53'),j+6)
    rect(0,1302,900,489,vert(1290,1623,'21534a','133d39','191c26'))
    rect(0,1310,900,480,vert(1310,1640,'4b9d8c','277267','13252c'))
    for i,(a,b,c,d) in enumerate(sp[:113]):
        Y=1310+293*b
        X=942*a+13*osc(t,c*12)
        line(X-44*d,Y,X+44*d,Y,cream if i%3 else I,1.5+3*c,.29)
    for j in range(-1,8):
        patch(j*123-166*v,1586+54*cos(j),112,('112e34','184338','578548'),j+23)
    for i in range(5):
        q=t-10; X=(-172+q*211-i*101);Y=463-34*i+28*osc(t,i)
        with move(X,Y,.86-i*.076,rot=-7):
            z=cos(10*t+i)
            poly([(-45,2),(-2,-3,14,-2,22,-11),(23,3,9,7,-27,6)],white)
            cur([(4,1),(26,1,12,-15,34,-13)],white,4);line(33,-13,50,-15,I,1.3)
            for j in [-1,1]:poly([(-7,5),(j*12,39*z-14,-37,64*z+j*8),(-33,47*z,-43,24*z,-14,0)],'d4e7d1' if j<0 else white)
    X,Y,H=ridgeflight(t);oriole(X,Y,H,t,fold=0,feet=0,pitch=ridge_angle(t),roll=.14*osc(t),bat=1-.68*pulse(t,11.74,12.46,13.23))
    label(t,10,16,'雪山下的成都','城 市 天 际 线')
def ridge_angle(t):
    # Keep the head stable through the wingbeat along the shallow dive.
    x0,y0,_=ridgeflight(t-.18)
    x1,y1,_=ridgeflight(t+.18)
    return degrees(atan2(y1-y0,x1-x0))
def ridgeflight(t):
    v=(t-10)/6
    return (-60+982*v-15*sin(2*pi*v)+198*ease(t,14.77,16),671-113*sin(v*3.14)+241*ease(t,13.04,16.36)+2.45*sin(t*19),.81+.41*sin(pi*v))
