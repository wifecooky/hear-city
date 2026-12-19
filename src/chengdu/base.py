"""留个座 · 原生竖幅彩色动态分镜。帧内坐标 900 × 1600。"""
from math import sin,cos,pi,sqrt,atan2,degrees
from random import Random
import ink as ik
from ink import path,draw,line,rect,oval,dot,poly,glow,move,clip,text,vert,lin,rad,clamp,mix,smooth,lerp
import skia as sk
from contextlib import contextmanager
I='11252c'; D='17373a'; cream='fff4ce'; white='fffbe6'; gold='ffc46a'; coral='e95133'
def ease(t,a,b):return smooth((t-a)/(b-a))
def pulse(t,a,b,c):return ease(t,a,b)*(1-ease(t,b,c))
def osc(t,phase=0):return sin(t*1.69+phase)
def field(c):rect(-1000,-1500,3000,5100,c)
def cur(pts,c,w=2,a=1):poly(pts,c,a,w)
def rod(x,y,X,Y,c,w=9):line(x,y,X,Y,c,w)
@contextmanager
def layer(a):
    ik.C.saveLayerAlpha(None,round(clamp(a)*255))
    yield
    ik.C.restore()
def seed(n):
    g=Random(n);return [(g.random(),g.random(),g.random(),g.random()) for _ in range(235)]
sp=seed(17);ls=seed(23);gr=seed(77)
def flower(x,y,s=1,c=cream,r=0,tip='eba337'):
    with move(x,y,s,rot=r):
        for i in range(6):
            with move(rot=60*i):
                oval(0,-11,6.7,11,c)
                line(0,-11,0,-4,tip,1.2,.51)
        dot(0,0,5,tip);dot(-1,-2,1.8,white)
def leaf(x,y,s,r,c):
    with move(x,y,s,rot=r):
        poly([(0,0),(12,-16,39,-15,61,-2),(29,11,11,14,0,0)],c)
        if s>1.25:cur([(3,0),(21,-4,48,-3)],cream,1,.35)
def fringe(x,y,s,t,shade='144742',bright='518050',k=6,l=1):
    with move(x,y,s,rot=osc(t*.65,x)*2):
        for i in range(k):
            a,b,c,d=ls[i+int(x)%80]
            L=l*(130+b*270);X=a*385;z=sin(t*1.38+a*8)*17+19
            cur([(X,-11),(X-15+z, L*.46,X+z,L)],shade,2.3)
            for j in range(2,10):
                q=j/10
                leaf(X-14*q+q*q*14+z*q,L*q,.7+.59*d-.37*q,91+(-1)**j*(24+10*a)+8*osc(t*1.52,q*3+a*11),bright if j%3==1 else shade)
def lantern(x,y,s,t,n=0,d=0):
    with move(x,y,s,rot=osc(t*.73,x)*2.9):
        line(0,-330,0,-55,'652624',3);rect(-24,-78,48,31,'622324',1,5)
        line(-23,-69,23,-69,gold,3)
        glow(0,0,160,'ff8234',.08+.57*n)
        oval(0,0,60,69,rad(-14,-19,89,mix('ff8b48','fff7a6',n),mix('e63e26','ff9025',n),mix('96172a','ef3320',n)))
        for i in [-1,-.53,.53,1]:
            cur([(i*14,-66),(i*68,-36,i*68,36,i*14,66)],'a3251e',1.6,.57)
        rect(-20,65,40,14,'792527',1,3);line(-19,69,19,69,gold,2)
        if d:text('茶',0,16,47,'951e19',True,.8,True)
        with move(0,79,1,rot=3*osc(t*1.5,x)):
            line(0,0,0,18,gold,3);dot(0,16,5,gold)
            for i in range(-3,4):line(0,20,i*2,60-abs(i),coral if i%2 else 'f7a33a',2.7)
def foliage(t,n=0,height=530):
    for j in range(3):
        base=['baca77','649254','205b49'][j]; light=['f1d174','97bc61','659746'][j]
        dark=['396374','184956','12303d'][j]
        for k,(a,b,c,d) in enumerate(sp[33*j:33*j+33]):
            X=-205+a*1320;Y=height+j*75-213*b;R=38+d*127
            dot(X,Y,R,mix(mix(base,light,c),dark,n))
            for z in range(4):
                x=X+sin(k*2+z)*R*.96;y=Y-cos(k*2+z)*R*.96
                dot(x,y,R*(.11+c*.14),mix(light,dark,n),.59)
def dust(t,n=0):
    for k,(x,y,r,z) in enumerate(gr[:38]):
        X=x*960-30+13*sin(t+z*19);Y=(y*1642-t*(7+22*z))%1642
        dot(X,Y,1+r*3.1,'fff1a7',(.25+.54*n)*(.72+.28*cos(z*120+t*1.8)))
        if r>.74:glow(X,Y,14,'ffac45',.47*n)
# 青花盖碗与铜壶
blue='214e81';azure='357799';pearl='e8f4da'
def table(y,t,n=0):
    rect(-550,y,2000,1900,vert(y,y+580,mix('cb8049','965537',n),mix('9d492d','56252a',n),mix('612d28','261c25',n)))
    for i in range(9):
        Y=y+i*(53+i*6)
        line(-600,Y,1400,Y,'371c1e',4,.57)
        line(-600,Y+5,1400,Y+5,'ffdb7e',2,.26)
    for a,b,c,d in gr[:83]:
        x=a*1250-125;Y=y+849*b
        cur([(x,Y),(x+c*124,Y-4*d,x+251*c,Y+1)],cream if b>.6 else '4a2025',1+2*d,.148)
    for a,b,c,d in sp[:22]:
        oval(-20+a*960,y+b*485,16+153*d,12*c,gold,.13)
def lid(t,x,y,scale=1,angle=0):
    with move(x,y,scale,rot=angle):
        oval(0,9,251,82,'20191f',.32)
        oval(0,0,257,83,lin(-247,0,249,0,white,pearl,'95bbb3',blue))
        oval(0,-3,252,81,blue,1,5)
        poly([(-249,-7),(-218,-86,-99,-128,3,-128),(146,-128,233,-68,249,-7),(230,83,-219,89,-249,-7)],lin(-210,-54,197,78,white,'deebd9','6796a6'))
        oval(0,-33,212,74,blue,.89,3)
        oval(0,-47,176,65,blue,.86,3)
        for i in range(14):
            a=i*(2*pi/14)
            x1=193*cos(a);y1=-40+71*sin(a)
            with move(x1,y1,1,.62):
                flower(0,0,.72,blue,i*51,pearl)
        oval(0,-97,92,38,blue,.86,4)
        oval(0,-129,60,33,'84a2a3')
        poly([(-46,-116),(-45,-137,-71,-162),(-61,-180,65,-183,71,-162),(45,-134,46,-116),(44,-94,-38,-94,-46,-116)],lin(-72,0,70,0,'bbcbb9',white,'6597a0'))
        oval(0,-161,72,27,white);oval(0,-162,59,19,blue)
        oval(0,-158,52,14,lin(0,-177,0,-145,'284c67','9ec8bc'))
        line(-37,-112,1,-108,blue,3,.85)
        oval(-141,-85,35,6,white,.78)
def bowl(t,x,y,s=1,p=1,cover=None,impact=None,steam=1):
    with move(x,y,s):
        oval(36,267,322,120,'341821',.59)
        oval(-5,241,311,119,'487386')
        oval(-5,229,311,117,lin(-287,0,290,0,'86b9af',white,pearl,'9bbcb0'))
        for w in (301,282,238,145):oval(-5,228,w,w*.366,blue,.92,4)
        oval(23,235,195,61,blue,.36)
        oval(0,238,118,40,blue)
        rect(-116,183,232,43,pearl)
        oval(0,228,116,40,lin(-120,0,120,0,pearl,'8cb6bc'))
        oval(0,215,118,38,blue,.8,6)
        outer=[(-296,0),(-267,39,-241,188,-114,223),(-61,242,61,242,125,215),(241,182,268,37,296,0)]
        poly(outer,lin(-259,84,265,93,'77acac','f9f7d9','d9ece0','67949f'))
        with clip(path(outer)):
            for i in range(-4,5):
                X=i*62;Y=174-X*X*.00105
                with move(X,Y,1,.84,rot=-X*.124):
                    cur([(-42,8),(-29,-11,9,26,32,-13)],blue,4)
                    leaf(-23,3,.37,207,blue)
                    flower(1,-9,.93,blue,i*33,white)
            for a in [39,45,114,201,209]:
                oval(0,0,296 if a<195 else 230,a,blue,.97,4)
        oval(0,0,299,118,'2e647d')
        oval(0,-4,297,117,white)
        oval(0,-4,284,107,lin(-177,-84,237,103,'8bb3ab','ecf4d9','a3c8bf'))
        oval(0,-4,281,104,blue,.82,3)
        with clip(path([(-281,-4),(-281,-142,281,-142,281,-4),(281,134,-281,134,-281,-4)])):
            ty=84-71*p
            oval(0,ty,284,105,lin(-70,-80,47,85,'7d521b','e59a2c','ffe18a'))
            oval(0,ty,280,100,'fff5ab',.83,4)
            wave=clamp((t-22.5)*.5) if impact else .24
            with clip(path([(-277,ty),(-277,ty-135,277,ty-135,277,ty),(277,ty+131,-277,ty+131,-277,ty)])):
                for j,(a,b,c,d) in enumerate(ls[:24]):
                    phi=a*6.28+t*.23+wave*2.6
                    X=cos(phi)*(110+153*b);Y=ty+sin(phi)*(95*b)
                    leaf(X,Y,.44*c+.22,cos(phi)*24+14,'967221' if j%2 else '777729')
                for i in range(8):
                    phi=i*.796+t*.19+wave*2.1
                    with move(cos(phi)*(157+i*8),ty+sin(phi)*(48+12*(i%3)),1,.65):
                        flower(0,0,.78+(i%3)*.21,white,phi*114)
                if impact:
                    ax,ay,force=impact
                    for j in range(4):
                        q=(t*1.69+j*.25)%1
                        oval(ax,ay,185*q,73*q,white,force*(1-q),3)
                    dot(ax,ay,15,white,force*.95)
                oval(-139,ty+32,47,4,white,.84)
        if cover is not None:lid(t,*cover)
        if steam>0:
            for j in range(4):
                ph=(t*.35+j*.25)%1;X=-156+96*j+25*osc(t,j);Y=-46-ph*356
                cur([(X,Y),(X+44,Y-71,X-53,Y-98,X+12,Y-151)],white,6+ph*7,sin(ph*pi)*.27*steam)
def defocus(t,n=0):
    field(vert(0,1560,mix('123e39','091b2b',n),mix('8ea357','30435a',n),mix('f9d285','cd6036',n)))
    for a,b,c,d in gr[:66]:
        r=17+104*c
        X=1100*a-100+26*osc(t*.5,b*23)
        Y=b*1260-85
        dot(X,Y,r,cream if d>.23 else coral,.035+.21*d)
        dot(X,Y,r,white,.08,1.8)
def kettle(t):
    q=ease(t,21.08,22.26)-ease(t,26.67,27.96)
    return 1101-585*q+12*sin(t*3.2),240+221*q+18*osc(t)
def jet(t):
    x,y=kettle(t);p=ease(t,22.5,26.5)
    return x,y,429+12*osc(t,1),990-71*p
def porcelain(t,pour):
    defocus(t)
    with move(450,845,1+.12*(ease(t,21,28) if pour else t/4)):
        with move(-450,-845):
            table(723,t)
            for k in range(2):lantern(95+k*740,312-k*220,.9+k*.42,t,.16)
            if not pour:
                q=.19*ease(t,0,.45)+.81*ease(t,.8,1.53)
                lift=pulse(t,.49,.92,1.53)
                Y=-9-52*lift-41*q;X=-7-98*q
                bowl(t,456,866,1.26,1,(X,Y,1,-12*q-3*lift))
                # A finger from behind the rim settles the lid.
                with move(456+X*1.26,866+Y*1.26-187,1.17,rot=-12*q):
                    with move(-ease(t,1.7,2.55)*785,-ease(t,1.7,2.55)*255):
                        # Oblique palm with a bent index, two curled fingers behind.
                        with move(4,6,1.15,rot=14):
                            poly([(-290,-91),(-293,-107,-250,-105,-226,-76),(-183,-52,-145,-58,-115,-16),(-102,-4,-112,19,-138,7),(-192,-22,-202,-21,-242,-24),(-284,-32,-324,-30,-420,-17)],'c16b43')
                            poly([(-650,-170),(-336,-187),(-285,-192,-261,-174,-205,-160),(-165,-149,-111,-126,-86,-112),(-55,-95,-39,-69,-16,-43),(-5,-31,22,-19,19,-5),(16,14,-9,10,-27,1),(-59,-12,-87,-52,-104,-57),(-162,-82,-211,-55,-265,-54),(-313,-52,-335,-84,-372,-84),(-649,-87)],lin(-184,-151,-240,-34,'ffce93','f9ac76','d87546'))
                            cur([(-105,-56),(-100,-81,-88,-87,-61,-90)],'bd5b37',2,.61)
                            cur([(-69,-29),(-67,-40,-56,-49,-44,-49)],'bd5b37',2,.57)
                            poly([(-26,-40),(-7,-31,17,-21,11,-10),(-1,-4,-19,-17,-30,-25)],'ffdfad')
                            poly([(-312,-108),(-261,-135,-211,-116,-164,-96),(-128,-81,-106,-48,-95,-26),(-89,-11,-112,-4,-124,-12),(-144,-27,-154,-48,-183,-52),(-220,-53,-263,-44,-282,-80)],lin(-180,-105,-198,-31,'ee965a','cd6b4c'))
                            cur([(-283,-110),(-209,-140,-155,-95,-146,-78)],'ffe3ac',3,.38)
                            for i in range(3):line(-339+i*12,-173,-344+i*12,-79,'1f795e' if i==1 else '8cb969',13)
                glow(312+367*ease(t,.07,1.8),979-ease(t,.07,1.8)*31,64,'fffdd9',.73)
            else:
                p=ease(t,22.5,26.5);X,Y,A,B=jet(t);f=ease(t,22.55,22.83)-ease(t,25.91,26.28)
                bowl(t,450,906,1,p,None,(A-450,B-906,clamp(f+.35*pulse(t,26,26.4,27.2))),p)
                lid(t,966,1251,.84,-20)
                with move(X,Y,1,rot=osc(t)*2):
                    poly([(0,5),(91,-138,323,-141,632,-436),(694,-318),(485,-154,161,-89,22,26)],lin(60,-137,103,27,'854023','f49c42','fff5ac','b26029','803527'))
                    cur([(5,-1),(109,-137,343,-151,632,-421)],'ffde80',6)
                    line(34,-35,63,-2,'86431d',8);line(39,-41,69,-9,gold,4)
                    line(-3,-4,26,27,'f6ba54',16);line(-3,1,22,26,'8e4226',9)
                def stream(v):return (lerp(X+7,A,v)+sin(v*pi)*(-40+4*sin(v*17-t*33)),lerp(Y+16,B,v**1.49))
                start=ease(t,25.98,26.245);end=ease(t,22.33,22.66)
                if start<end:
                    pts=[stream(lerp(start,end,i/40)) for i in range(41)]
                    cur(pts,'fecc68',11+6*f,.8);cur(pts,white,5+2*f)
                    for i in range(10):
                        u=(t*2.6+i/10)%1
                        if start<u<end:
                            x,y=stream(u);oval(x-5,y,3,10+u*8,white,.78)
                for when in (26.38,26.67,27.09):
                    q=(t-when+.263)/.263
                    if 0<q<1:
                        x,y=stream(q);oval(x,y,5,11,white)
                for i in range(8):
                    z=(t*3.24+i*.18)%1
                    dot(A+(i-3.55)*31*z,B-sin(z*pi)*(35+11*i),5-z*3,white,f*(1-z))
    dust(t)
    if not pour:
        v=ease(t,2.18,2.72)
        for x in (104,796):
            for y in (412,1134):
                cur([(x+(66 if x<450 else -66),y),(x,y),(x,y+(64 if y<800 else -64))],white,5,v)
        rect(405,736,91,91,'4bc997',.19*v,7)
        for x in (405,496):line(x,736,x,827,'b8ffb3',3,v)
        rect(0,0,900,1600,I,ease(t,3.77,3.89))
# 人物 · 目光、颈肩、手随道具分别绑定
tan='f4ad78';skin='ffd39b';hair='202231'
def person(t,old=False,look=0,nod=0,smile=1,turn=0):
    dark='1b5269' if old else 'bd5b21';lit='438a98' if old else 'ffc339'
    H='778280' if old else hair
    # silhouette behind shoulders
    if not old:
        poly([(-127,-12),(-167,61,-107,142,-170,189),(-35,233,118,205,155,164),(117,112,154,-23,108,-83)],hair)
    tall=820 if 4<=t<9 else 610
    poly([(-199,tall),(-182,367,-234,204,-109,171),(-72,162,-44,147,-42,120),(34,112),(51,152,63,159,116,174),(223,207,170,389,212,tall)],lin(-183,208,130,465,lit,lit,dark))
    poly([(-51,78),(-50,143,-54,153,-75,174),(-44,230,51,226,79,173),(48,149,46,137,44,85)],vert(98,193,'bc5b42',tan))
    cur([(-91,166),(-70,241,80,232,91,165)],cream,9)
    for j in range(3):
        y=256+j*76
        line(-26+turn*152,y,36+turn*152,y,cream,4,1-turn);oval(12+turn*152,y,9,6,gold,1-turn)
        if old:
            for i in range(5):flower(-136+i*61,y-25+(i%2)*25,.34,'85b6b2',0,'25617a')
    poly([(-200,582),(-189,382,-178,329,-154,299),(-136,471,-72,521,-8,617)],dark,.34)
    with move(look*6,8*nod+3*sin(t*2),1,rot=nod*6+look*4):
        if old:
            dot(-65,-138,61,H);cur([(-108,-160),(-98,-212,-23,-192,-32,-143)],'c5c8ac',6)
            line(-137,-134,-71,-155,gold,6)
        oval(0,-31,141,148,H)
        for e in [-1,1]:
            oval(115*e,23,21,30,tan);dot(120*e,47,6,white)
            if old:oval(120*e,57,6,12,gold)
        with move(look*15,0,1-.054*abs(look),1):
            poly([(-116,-57),(-104,-118,72,-148,112,-74),(130,25,86,121,8,137),(-24,142,-107,90,-114,14)],lin(-80,87,89,-62,'e99367' if old else 'ffa97a',skin,'ffe3ab'))
            for i in [-1,1]:
                x=i*50+look*17;h=i*look*4
                with move(x,h,1-i*look*.15,1):
                    cur([(-19,-41),(2,-51,22,-40)],H,5)
                    if old:
                        oval(0,2,38,32,'87422d',.91,3.1)
                        cur([(-22,3),(1,-14-6*smile,18,1)],'36252a',4.8)
                        line(22*i,12,30*i,14,'b5664e',2)
                    else:
                        blink=max(pulse((t+.15)%3.37,.1,.184,.26),clamp(smile-1)*.9)
                        cur([(-16,1),(0,-13-10*blink,20,-5),(24,-5,26,-9)],hair,4)
                        oval(look*6,-.3,8.4,11*(1-blink),hair)
                        dot(look*6+3,-3,2.7*(1-blink),white)
                    oval(9*i,36,22,10,'ec6346',.37)
                    for j in range(3):dot(7*i+j*5,32+(j%2)*5,1.21,'9b503b',.61)
            if old:cur([(-12+look*17,1),(look*17,-9,12+look*17,1)],'7f462e',3)
            with move(look*23,0):
                cur([(0,18),(6,31,-3,34)],'d2744d',3)
                cur([(-16,64),(2,67+17*smile,19,60)],'a63c2e',4.6)
                if smile>1.08:poly([(-14,66),(1,74,17,63),(0,67+(smile-1)*34,-14,66)],'bd4530')
        if old:
            poly([(-128,14),(-157,-161,28,-208,110,-115),(145,-84,142,-24,117,10),(58,-6,39,-85,20,-101),(-37,-30,-94,-40,-128,14)],H)
            for i in range(5):
                cur([(-108+i*9,-35-i*20),(-81+i*26,-35-i*30,8+i*14,-109,5+i*16,-149+i*7)],'d4d6bc',4,.82)
        else:
            poly([(-129,51),(-142,-87,-132,-182,16,-169),(124,-162,166,-66,124,55),(101,24,104,-54,76,-76),(59,-56,69,-54,72,-49),(37,-77,42,-89,22,-104),(7,-64,-64,-35,-130,-46),(-92,-46,-94,35,-118,86)],hair)
            cur([(-120,-71),(-89,-145,-22,-165,24,-141)],'4b4045',12,.9)
            cur([(-95,-75),(-61,-108,-28,-96,-6,-142)],'5d4544',3)
            cur([(-89,-57),(-99,6,-88,22,-78,35)],hair,4)
            with move(-111,-73,1,rot=3*osc(t)):
                flower(0,0,1.39,'eb4d29',18,'ffe8a6')
                flower(-4,32,.61,'fff2bc')
                line(-3,29,-3,75,gold,2);dot(-3,76,4,gold)
        if turn>0:
            with clip(path([(-130,-21),(-120,-182,118,-184,128,-47),(145,81,98,118,153,154),(80,202,-113,204,-151,155),(-116,93,-152,35,-130,-21)])):
                x=lerp(-192,235,turn)
                poly([(-185,-165),(x,-171),(x-153,28,x+12,156),(x+28,203),(-202,218)],hair)
                cur([(x-40,-127),(x-118,31,x-59,116)],'523f42',5,.55)
def cam(x,y,sc=1,rot=0):
    with move(x,y,sc,rot=rot):
        rect(-147,-74,294,159,'131c27',1,18);rect(-145,-74,290,42,'d3d0aa',1,9)
        rect(-127,-91,45,18,'242738',1,8);rect(92,-93,25,21,'c74029',1,6)
        poly([(-57,-63),(-38,-99),(41,-99),(63,-64)],'d5ceb3')
        rect(-138,-35,55,112,'382e30',1,8)
        rect(65,-66,50,19,I,1,3);rect(75,-63,25,11,white)
        for i in range(6):line(-128+i*7,-26,-128+i*7,72,'7a5245',2)
        for r,c in [(84,'d8cfb0'),(78,I),(69,'425557'),(63,'101322'),(48,'627a76'),(45,I),(32,'111b27')]:dot(0,2,r,c)
        dot(2,4,25,rad(7,-12,39,'456869','101623'))
        oval(-16,-13,11,7,'9adcba');dot(7,-22,4,white)
        cur([(34,17),(24,42,-8,41)],'e49559',4)
        dot(122,-56,5,coral)
def camera_pose(t,sit=False):
    if sit:
        q=ease(t,28.22,29.6)
        return 487-124*q,895+260*q,1.01,-8+8*q
    q=ease(t,4.35,5.57)
    return 437-86*q+8*osc(t),569+463*q+8*osc(t,.2),1.45,-8*q+2*osc(t)
def hold(t,sit=False):
    X,Y,s,r=camera_pose(t,sit)
    q=ease(t,29.62,30.39) if sit else 0
    for i in (-1,1):
        if not sit:
            cur([(444+182*i,849),(427+443*i,1327,X+135*i,Y)],'502d25',24)
            cur([(444+182*i,849),(427+443*i,1327,X+135*i,Y)],'cb6839',7)
    if not sit:
        for i in (-1,1):
            with move(X,Y,s,rot=r):
                with move(i*150,0,i,1):
                    line(111,411,31,257-265*ease(t,4.33,5.57),tan,76)
                    line(31,257-265*ease(t,4.33,5.57),69,332-130*ease(t,4.33,5.57),'ec932b',110)
    cam(X,Y,s,r)
    for i in (-1,1):
        with move(X,Y,s,rot=r):
            with move(i*150,0,i,1):
                xx=61+q*86; yy=47-145*q
                line(xx,yy,119 if not sit else 110+i*86,415 if not sit else -212,tan,61)
                with move(q*102,-133*q,1,rot=32*q):
                    oval(19,6,38,58,tan)
                    for j in range(4):
                        with move(-13+j*2,-39+21*j,rot=-9+4*j):
                            line(-20+(j==3)*15,0,34,0,'ca6949',22);line(-20+(j==3)*15,-2,34,-2,skin,19)
                            oval(-12+(j==3)*15,-3,7,5,'ffe1b5')
def guest(t):
    defocus(t)
    glow(700,376,739,'ffe897',.43)
    fringe(-100,-63,1.23,t)
    lantern(831,287,.93,t,.1)
    q=ease(t,5.87,7.37)
    with move(450+29*q,600-32*q,1.75-.13*ease(t,4,9)):
        person(t,False,q,-.69*q,.19+.88*q)
    hold(t)
    dust(t)
    rect(0,0,900,1600,I,1-ease(t,4,4.17))
# 竹椅：同一出镜姿态，白天和夜里由两个人来拉。
def pole(x,y,X,Y,w=23):
    line(x,y,X,Y,'67321f',w+5);line(x,y,X,Y,'ce8637',w)
    line(x-3,y-4,X-3,Y-4,'ffda77',w*.25)
    for a in (.12,.85):
        u=lerp(x,X,a);v=lerp(y,Y,a)
        with move(u,v,rot=degrees(atan2(Y-y,X-x))):
            line(0,-w*.51,0,w*.51,'914425',3)
            line(3,-w*.51,3,w*.51,'ffd974',2)
def chair(x,y,s=1):
    with move(x,y,s):
        oval(12,611,252,60,I,.46)
        for i in (-1,1):
            pole(i*146,-6,i*154,538,25)
            pole(i*182,299,i*202,618,25)
            pole(i*150,433,i*194,487,17)
        pole(-181,511,188,511,17);pole(-141,240,141,240,15)
        for i in range(9):pole(-116+i*29,28,-110+i*28,224,12)
        pole(-149,39,149,39,20)
        pole(-149,216,149,216,22)
        pole(-156,0,156,0,29)
        poly([(-147,272),(147,272),(191,399),(-191,399)],'9b512a')
        for j in range(13):pole(-143+j*24,281,-176+j*29,390,18)
        pole(-192,399,192,399,25)
        for i in (-1,1):
            pole(i*150,147,i*180,262,22)
            pole(i*180,262,i*181,403,21)
            pole(i*145,275,i*180,393,18)
def handhold(x,y,q,old):
    with move(x,y,1,rot=-12*q):
        poly([(-49,-39),(-15,-55,34,-40,43,-17),(51,14,8,30,-9,19),(-35,5,-46,2,-49,-9)],tan)
        for k in range(4):
            with move(-18+16*k,-20-5*sin(k*1.17),1,rot=-6+3*k+q*15):
                L=35+sin(k*1.25)*4-6*(k==3)
                line(0,0,1+q*14,L,'bc5c3b',19);line(0,-3,1+q*14,L-2,skin,16)
                oval(1+q*14,L-6,4,6,'ffe7bc')
        line(-30,-17,-24,8,'da8855',14)
        if old:
            line(-50,-28,-40,3,'6b944e',11);line(-44,-29,-34,4,'bcd273',6)
def slide(t):
    start=53 if t>=50 else 15
    v=t-start
    u=ease(v,1.71,2.86)
    return 538+87*u,648+108*u-10*sin(u*pi),.903+.203*u
def handpose(t):
    v=t-(53 if t>=50 else 15)
    a=ease(v,.38,1.28);b=ease(v,3.36,4.42)
    X,Y,s=slide(t)
    return lerp(364,X-65*s,a)-151*b,lerp(834,Y,a)-61*sin(a*pi)+64*b-71*sin(b*pi),1-a+b
def chair_scene(t,n):
    v=t-(53 if n else 15)
    X,Y,s=slide(t)
    left=228+41*pulse(v,.35,1.35,3.9)
    if n:
        gaze=.82-.94*ease(t,52.18,52.99)+.9*pulse(v,.6,1.62,3.56)
        tilt=-.48+.86*pulse(v,.2,1.85,3.53)+.35*pulse(v,4,4.47,5.13);happy=1.77-.95*ease(t,52.32,53)+.68*ease(v,2.93,3.47)
    else:
        gaze=.25+.67*pulse(v,.43,1.66,3.45)
        tilt=.74*pulse(v,.25,1.55,3.22)+.65*pulse(v,3.34,3.79,4.33);happy=.55+.76*ease(v,2.53,3.43)
    y=444+27*pulse(v,.45,1.65,3.13)
    chair(177,592,1.07)
    with move(left,y,1.07):
        person(t,not n,gaze,tilt,happy)
    oval(213,1486,131,22,I,.38)
    line(215,1157,169,1472,I,65)
    line(154,1464,195,1475,'271e22',60)
    line(263,1148,270,1434,I,67)
    line(261,1436,304,1436,'352325',53)
    poly([(45,790),(4,813,28,1110,63,1357),(268,1389,361,1345,345,997),(319,906,247,915,222,881)],'15424e' if not n else '954632')
    chair(X,Y,s)
    hx,hy,b=handpose(t)
    elbow=(left+108+17*b+51*ease(v,1.69,2.86),781+65*b+42*ease(v,1.6,2.85))
    line(left+126,y+235,*elbow,tan,81)
    line(left+116,y+233,elbow[0]-7,elbow[1]-42,'ef9e30' if n else '37748a',117)
    line(elbow[0]-49,elbow[1]-32,elbow[0]+40,elbow[1]-53,cream,8)
    ex,ey=elbow
    dx,dy=hx-33-ex,hy-12-ey
    with move(ex,ey,rot=degrees(atan2(dy,dx))):
        r=sqrt(dx*dx+dy*dy)
        poly([(-2,-35),(r*.43,-42,r*.78,-20,r,-23),(r+19,-21,r+20,20,r,23),(r*.34,32,r*.16,38,-4,33),(-46,27,-42,-31,-2,-35)],lin(0,-29,0,32,'fbd09a',tan,'e79161'))
        cur([(3,-24),(r*.26,-33,r*.74,-16,r-4,-17)],skin,6,.83)
    handhold(hx,hy,b,not n)
    line(left-137,y+250,64,896,tan,66)
    line(left-135,y+236,54,801,'ed9a23' if n else '326a83',108)
    line(69,896,154,940,tan,54)
    poly([(-800,900),(269,905),(336,1117),(336,1162),(-625,1162)],'4d2423')
    rect(217,1162,66,583,'512a23')
    with clip(path([(-900,887),(269,887),(336,1117),(-625,1117)])):
        table(885,t,n)
    bowl(t,117,891,.377,1,(-32,-6,1,-7))
    if n:cam(180,1041,.57,4)
def at_chair(t,n):
    with clip(path([(-220,0),(1150,0),(1150,1800),(-220,1800)])):
        chair_scene(t,n)
# 临湖木构 · 牌匾与廊灯
def roof(x,y,s,n):
    with move(x,y,s):
        for i in range(8):
            q=i/7
            X=339+203*q;Y=-164+150*q
            pts=[(-X,Y-87*q),(-291,Y+13,0,Y),(291,Y+13,X,Y-87*q)]
            cur(pts,mix('204748','101d31',n),33)
            cur(pts,mix('577971','395071',n),4)
        for j in range(-21,22):
            a=j/21
            cur([(333*a,-168),(369*a,-69-10*a*a,536*a,-13-87*a**6)],'213336',4)
        pts=[(-549,-115),(-406,29,406,29,549,-115)]
        cur(pts,'2e2428',39);cur(pts,mix('f7a54d','f0903b',n),6)
        for i in (-1,1):
            cur([(i*278,-169),(388*i,-155,430*i,-225)],I,15)
            cur([(i*449,-49),(i*545,-97,i*571,-178),(i*585,-145,i*563,-87)],D,11)
            dot(i*570,-177,8,gold)
def house(x,y,s,t,n,plaque=True):
    with move(x,y,s):
        rect(-463,-28,926,396,'531f22')
        rect(-439,15,878,310,lin(0,15,0,325,I,mix('255848','782a1d',n)))
        for j in range(9):
            X=-424+j*97
            rect(X,76,74,171,vert(76,245,mix('31716a','f47825',n),mix('bad088','ffe688',n)))
            for a in range(4):rect(X+a*22,76,5,171,'481f26')
            for a in range(5):rect(X,76+a*37,74,4,'481f26')
        for i in [-410,-222,220,410]:
            rect(i-17,6,34,347,lin(i-17,0,i+17,0,'712022','b94023','57201c'))
            rect(i-27,316,54,45,D)
            rect(i-29,4,58,47,'b54c26')
            line(i-28,47,i+28,47,'f5a447',4)
        for a in range(-400,401,100):rect(a,246,9,90,'6d3124')
        line(-447,247,447,247,'ac4424',9)
        rect(-468,347,936,27,'815130')
        rect(-483,374,966,25,'422d28')
        for j in [-326,319]:
            lantern(j,128,.83,t,n,1)
        roof(0,0,1,n)
        if plaque:
            rect(-205,-35,410,123,'8d4629',1,8)
            rect(-201,-31,402,115,'e9a34f',1,6)
            rect(-195,-25,390,103,'173331',1,4)
            for i in (-1,1):dot(i*181,25,5,gold)
            text('鹤鸣茶社',0,52,80,'ffe49a',True,1,True)
def ground(t,n):
    rect(-1160,861,3260,1416,vert(861,1624,mix('ccbd86','76423a',n),mix('607965','153439',n)))
    for i in range(8):
        y=898+i**2*19;line(-1000,y,2050,y,I,3,.28)
        line(-1000,y+3,2050,y+3,cream,3,.12)
        for j in range(-3,5):
            x=450+(j-.5*(i%2))*(150+42*i)
            line(x,y,x+(x-450)*.15,898+(i+1)**2*19,I,3,.34)
    for a,b,c,d in ls[:56]:oval(-100+a*1125,b*790+890,18+d*93,4+17*c,'ffe280',.22*d)
def garden(t,n=0):
    field(vert(-62,915,mix('88c9b1','092438',n),mix('ffdd8b','31788a',n)))
    glow(435,226,498,gold,.38)
    foliage(t,n,392)
    ground(t,n)
    house(460,532,1.045,t,n)
    for i in (-1,1):
        with move(450+505*i,1147,i,1):
            cur([(73,52),(53,-159,-26,-311,-18,-628),(-21,-859,-153,-1043,-406,-1250)],'163f35' if not n else I,131)
            cur([(-53,-639),(-60,-893,-286,-829,-408,-1082)],I,53,.89)
    for a,b,c,d in gr[:25]:
        dot(-140+1194*a,160*b-20,57+176*d,mix('1c4e38','0b2531',n))
def patron(x,y,s,t,j=0):
    with move(x,y,s):
        for i in (-1,1):
            pole(i*110,186,i*127,478,19)
            line(i*66,244,i*77,454,I,69)
            line(i*77,454,i*97,458,'301f27',37)
        pole(-113,291,113,291,22)
        pole(-114,372,114,372,15)
        q=8*osc(t*.47,j)
        with move(q,3*sin(t+j),.75):
            poly([(-130,369),(-184,99,-91,100,-47,72),(130,47,117,187,135,393)],['213b47','b95132','eac16a','31757a'][j%4])
            oval(0,-4,87,99,'dc955e')
            poly([(-89,0),(-120,-122,49,-144,83,-64),(99,-40,84,-7,62,8),(53,-70,-10,-21,-89,0)],I)
            cur([(-35,5),(-24,-4,-14,4)],I,6);cur([(14,4),(29,-5,39,4)],I,6)
            cur([(-15,41),(-1,55,15,40)],'843129',4)
            line(-104,156,-97,270,'bd7d54',40)
            line(99,148,81,244,'be815a',46)
            line(-94,264,-27,246,tan,37)
            if j%2:
                with move(65,204,1,rot=28*sin(t*5+j)):
                    line(0,16,0,-95,'ce873d',12)
                    oval(0,-151,84,85,'efd68f')
                    for i in range(-6,7):line(0,-66,i*13,-159-55*cos(i/4),'c49a60',4)
                    oval(0,-151,84,84,'915d32',1,5)
                dot(59,206,27,tan)
def wide(t):
    q=ease(t,9,15)
    with move(450-120*q,800-103*q,.87+.46*q):
        with move(-450,-800):
            garden(t)
            for i in range(6):patron(-80+i*211,786+(i%2)*49,.38,t,i)
            for x in (0,710):
                rect(x-210,936,327,26,'592b23')
                rect(x-25,951,17,155,'483228')
                bowl(t,x-57,914,.102)
            with move(351,753,.445):at_chair(t,0)
            for i in range(3):patron(-161+i*191,1110+(i%2)*161,.67,t,i+1)
            patron(1018,1060,1.03,t,5)
            for xx in (41,1104):
                rect(xx-120,1336,229,201,'673729')
                oval(xx,1322,157,46,'c07940');bowl(t,xx,1279,.15)
            for i in range(3):patron(i*534-89,1501+(i%2)*152,1.34,t,i*2)
            lantern(61,308,1.15,t)
            lantern(893,246,1.13,t)
    fringe(-165-275*q,-90,1.52,t)
    fringe(498+214*q,-111,1.44,t,'1d503b','82a850',7)
    dust(t)
def invite(t,n):
    v=t-(53 if n else 15)
    with move(450-19*ease(v,0,3),799,1.03+.078*ease(v,0,4.8)):
        with move(-450,-800):
            garden(t,n)
            for i in [0,1,2]:patron(472+i*196,711,.41,t,i)
            lantern(657,240,1.12,t,n,1)
            fringe(-111,-40,1.2,t,'234935','637c39')
            at_chair(t,n)
    if n:rect(0,0,900,1600,'7a2421',.12)
    dust(t,n)
# 从茶桌到湖心 · 日暮
def boat_pose(t):
    return 176+(t-33)*71,985+5*sin(2.59*(t-33))
def boat(t):
    X,Y=boat_pose(t)
    with move(X,Y,.77,rot=1.01*osc(t*1.5)):
        oval(-18,16,208,21,I,.31)
        for j in range(6):
            q=(t*.68+j*.173)%1
            cur([(-114-q*277,26+q*27),(-105,21,114,14)],cream,3,(1-q)*.51)
        for i in [-1,1]:
            with move(i*62,-95,1,rot=7*osc(t*1.55,i)):
                poly([(-26,62),(-32,0,19,-12,26,60)],'f09436' if i<0 else 'ecb568')
                dot(2,-10,18,'8b472b');oval(3,-21,37,7,'ffc765')
                poly([(-31,-22),(1,-38),(35,-22)],'f4be59')
        poly([(-172,-58),(-114,-26,125,-25,177,-68),(167,-27,143,-2,90,0),(-111,0),(-154,-9,-172,-58)],'50242b')
        cur([(-172,-58),(-114,-26,125,-25,177,-68)],'d47734',7)
        cur([(-144,-25),(-96,-11,66,-9,148,-33)],gold,2)
        u=(t-33.74)/2.43*2*pi
        x=-85+91*cos(u);y=-4+37*sin(u)
        line(-42,-66,x,y,'713722',7);line(-42,-66,x,y,gold,2)
        line(x+(x+42)*.08,y+7,x+(x+42)*.29,y+24,'733923',13)
        line(-68,-75,-47,-65,tan,11)
        if sin(u)>0:
            oval(x,y+14,22,5,'ffecc4',sin(u)*.79,3)
            oval(x,29,52,9,'ffecc4',sin(u)*.61,2)
def lake(t,n,far=False):
    field(vert(-115,870,mix('35acaf','0c223d',n),mix('fde997','3d7391',n),mix('f98a43','e58f65',n)))
    glow(564,423,668,'ffac45',.85*(1-n));dot(567,386+227*n,106,'fff5b6',.99*(1-n))
    for a,b,c,d in gr[:45]:
        dot(950*a,695*b,1.3+c*2.3,cream,n*d)
        oval(900*a-84+t*1.9,712*b,12+90*d,2+8*c,cream,(1-n)*.32)
    foliage(t,.36+.64*n,658)
    rect(-256,743,1430,869,vert(743,1670,mix('69a98c','274d65',n),mix('26948d','173c54',n),mix('10434c','091c31',n)))
    for x in (-242,235,705,1171):
        house(x,572,.462,t,n,False)
        for j in [x-150,x+147]:
            v=ease(n,.21+(.11*sin(j)),.68+(.17*sin(j)))
            glow(j,665,124,'ff7824',v*.58)
            for k,(a,b,c,d) in enumerate(ls[:43]):
                Y=754+514*b
                w=12+45*c
                X=j+sin(Y*.09-t*2)*16+(a-.5)*(86+62*b)
                line(X-w/2,Y,X+w/2,Y,gold if c>.5 else 'ff6c27',3+4*d,v*(1-b)**1.4*(.4+.55*c))
    for i in range(-1,10):
        x=78+i*109
        v=ease(n,.12+i*.058,.32+i*.058)
        with clip(path([(x-75,593),(x+75,593),(x+75,830),(x-75,830)])):
            lantern(x,645,.385,t,v)
        glow(x,645,77,'ff953a',.79*v)
    for a,b,c,d in sp:
        Y=756+860*b
        X=1032*a-69+25*osc(t*.91,c*35)
        r=6+67*c*b
        line(X-r,Y,X+r,Y,mix('c6ecd0','80b9cc',n),2.2+d*4,.08+.33*d)
        if c<.32:line(X,Y+15,X+2*r,Y+15,I,4,.31)
    for a,b,c,d in gr[:102]:
        X=571+(a-.5)*(147+314*b)+sin(t*1.9+c*94)*28
        Y=751+686*b
        oval(X,Y,32*c+3,1+d*4,cream,(1-n)*(.45+.41*osc(t*2,c*31)))
    if not far:boat(t)
def sit(t):
    lake(t,0,True)
    # She turns out of frame. Camera remains at the front edge of the table.
    q=ease(t,30.37,32.86)
    with move(534-468*q,543+45*q,1.46,rot=-7*q):
        person(t,False,.32+.68*q,-.48,.93,ease(t,30.36,31.76))
    tableY=1085+167*ease(t,31,33)
    table(tableY,t)
    X,Y,s,r=camera_pose(t,True)
    Y+=167*ease(t,31,33)
    release=ease(t,29.7,30.44)
    fold=ease(t,30.42,31.38)
    def sit_arm(i):
        sx=534-468*q+188*i
        sy=868+45*q
        wx=X+i*180+release*(77*i+56)
        wy=Y+5+i*r*2-178*release
        wx=lerp(wx,534-468*q+231*i,fold)
        wy=lerp(wy,tableY+114,fold)
        ex=320 if i<0 else 777
        ex+=-334*q+i*76+(-75 if i<0 else -67)
        ey=1017+47*osc(t*.8)
        if i<0:ex-=4
        if i>0:ex+=15
        ex=lerp(ex,534-468*q+211*i,fold)
        ey=lerp(ey,tableY+43,fold)
        line(sx,sy,ex,ey,tan,86)
        line(sx,sy-11,lerp(sx,ex,.48),lerp(sy,ey,.48),'f1a227',143)
        line(ex,ey,wx,wy,tan,61)
        line(ex-2,ey-16,wx,wy-13,'ffd29a',14)
        return wx,wy
    # As the fingers disengage both elbows fold into the edge of the table.
    stop=tableY+440*(1-ease(t,30.32,30.47))
    part=path([(-100,0),(1090,0),(1090,stop),(-100,stop)])
    with clip(part):hands=[sit_arm(i) for i in (-1,1)]
    cam(X,Y,s,r)
    if t<31.4:
        with clip(part):
            for i,(x,y) in zip((-1,1),hands):
                with move(x,y,-i*.86,.86,rot=-4-i*45*release):
                    oval(0,0,40,49,tan)
                    for j in range(4):
                        L=[58,71,64,46][j]
                        line(0,-33+20*j,L,-27+20*j,'bd7045',21)
                        line(0,-35+20*j,L,-29+20*j,skin,17)
                        oval(L-6,-30+20*j,7,4,'ffebbd')
    bowl(t,738,1220+167*ease(t,31,33),.445,1,(-87,-20,1,-8))
    fringe(645+110*q,-37,.94,t)
    dust(t)
def crossing(t):
    u=ease(t,33,41);n=ease(t,34.07,39.81)
    with move(462-26*u,831,1.05+.076*u):
        with move(-450,-800):
            lake(t,n)
            fringe(-182-86*u,-120,1.62,t,mix('214837',I,n),mix('546733','345445',n),6,1.21)
            fringe(625+95*u,-103,1.44,t,mix('204435',I,n),mix('658940','3a6a55',n))
            for i in range(24):
                a,b,c,d=ls[i]
                with move(a*1571-316,1420+293*b,1,rot=18*osc(t*.31,a*51)):
                    oval(0,0,112,36,mix('154f43','102533',n))
                    cur([(-81,-13),(5,-6,79,1)],'9dae66',2,.35)
    dust(t,n)
# 川剧 · 以原创对称纹样做三张分镜脸谱
def mask(t,form):
    base=['ce241d','007972','ea8a19'][form]
    bright=['ff5133','2fc287','ffde55'][form]
    blk='20182c';paper='fff1bd'
    oval(0,10,141,171,blk)
    poly([(-129,-10),(-130,-194,132,-194,129,-10),(126,107,50,166,3,171),(-53,162,-121,110,-129,-10)],vert(-116,175,bright,base,base))
    # Painted cheek planes, lacquered brow, and the upper lid at each accent.
    with clip(path([(-129,-10),(-130,-194,132,-194,129,-10),(126,107,50,166,3,171),(-53,162,-121,110,-129,-10)])):
        rect(-150,-181,300,368,lin(-129,0,129,0,('5e0817',.48),('ffbe61',.05),('fffeae',.21),('640823',.55)))
    for d in [-1,1]:
        with move(0,0,d,1):
            cur([(7,169),(70,148,127,74,128,-4)],gold,2,.8)
            cur([(12,71),(3,69,9,16,5,-21)],bright,4,.79)
            poly([(8,-6),(26,-50,79,-13,112,-95),(155,2,66,67,100,105),(57,96,58,47,28,39),(15,28,17,12,8,-6)],blk)
            poly([(12,-23),(51,-74,70,-47,100,-115),(103,-65,79,-44,12,-23)],paper)
            cur([(19,-65),(55,-74,75,-68,90,-110)],gold,4)
            poly([(28,3),(47,-7,77,-10,101,-39),(93,-11,78,12,44,12)],paper)
            eye=58+3*d*silkpass(t)
            dot(eye,-2,12,'81402a');dot(eye,-2,10,'100e1d');dot(eye-5,-5,3.72,'ffffff')
            lid=.95*pulse(t,44.21,44.304,44.425)+.78*pulse(t,46.22,46.34,46.45)
            poly([(26,1),(51,-13,69,-14,103,-41),(93,-34+27*lid,64,-9+32*lid,29,5)],blk)
            cur([(26,1),(58,-14,78,-19,104,-41)],'a58850',1.8,.78)
            cur([(43,17),(73,35,99,-5,104,-14)],gold,1.7,.74)
            for j in range(3):
                dot(112-6*j,21+8*j,2.5-.32*j,paper,.9)

            cur([(111,12),(52,60,99,84,115,48)],paper,5)
            cur([(32,30),(79,61,40,97,77,116)],paper,6)
            cur([(25,46),(67,68,32,94,67,132)],blk,6)
            poly([(16,85),(9,67,31,61,41,86),(30,80,12,101,16,85)],blk)
            cur([(14,71),(43,10,14,22,18,-18)],paper,4)
            cur([(6,142),(19,131,40,153,57,127)],blk,7)
            if form==1:
                poly([(6,6),(23,-48,21,-81,61,-116),(0,-101,0,-91)],paper)
                cur([(78,99),(102,75,125,29,125,-5)],gold,4)
            if form==2:
                poly([(7,-44),(68,-101,14,-82,78,-135),(25,-139,0,-104,0,-78)],'a62122')
                cur([(20,91),(76,97,17,124,53,133)],'9f282b',5)
    poly([(-38,113),(-9,102,12,102,38,113),(12,136,-19,136,-38,113)],blk)
    cur([(-24,116),(0,111,24,116)],paper,4)
    # Painted into the brow. The gold strokes connect to the existing
    # eyebrows rather than sitting inside a separate badge.
    if form==0:
        # A tapered flame with two outer tongues.
        for r in (-1,1):
            with move(0,0,r,1):
                poly([(0,-33),(6,-67,41,-57,46,-117),(32,-93,11,-98,0,-81)],'5d1330')
                poly([(5,-48),(12,-72,36,-65,42,-109),(31,-78,14,-92,5,-48)],'ffcd54')
                cur([(18,-62),(37,-79,56,-60,73,-102)],'ffdf7d',2.8)
        poly([(0,-47),(-26,-74,-8,-93,9,-116),(-1,-91,24,-78,0,-47)],'210f22')
        poly([(0,-52),(-14,-72,-4,-85,4,-95),(1,-73,12,-80,0,-52)],'fdb438')
    elif form==1:
        # A twin cloud curl branching naturally into the green brow.
        for r in (-1,1):
            with move(0,0,r,1):
                cur([(0,-48),(4,-70,35,-55,40,-78),(44,-101,13,-105,14,-84),(15,-73,30,-72,29,-84)],'113e39',9.4)
                cur([(0,-48),(4,-70,35,-55,40,-78),(44,-101,13,-105,14,-84),(15,-73,30,-72,29,-84)],'fcba32',4.4)
        poly([(0,-46),(-15,-64,-5,-89,0,-97),(5,-89,15,-64,0,-46)],'12332e')
        cur([(0,-58),(0,-84)],gold,3)
    else:
        # Three feather strokes meeting the bridge of the nose.
        for r in (-1,1):
            with move(0,0,r,1):
                poly([(4,-69),(12,-92,23,-73,35,-100),(32,-73,15,-85,4,-69)],'ffcd56')
                poly([(4,-79),(13,-108,25,-91,34,-114),(28,-95,17,-102,4,-79)],'ffdd7b')
        poly([(0,-62),(-8,-83,-4,-97,0,-107),(4,-97,8,-83,0,-62)],'ffe699')
def plume(t,side):
    with move(95*side,-196,side,1,rot=side*5*osc(t*2)):
        pts=[]
        for j in range(43):
            q=j/42;z=1.5*osc(t*1.4-q)
            X=11+452*q+182*sin(q*pi)+39*q*osc(t*2.3-q)
            Y=-316*sin(q*pi)+360*q**3+q*81*osc(t*2.3-q)+q*70*side*snaphead(t-.22*q)
            pts.append((X,Y))
        cur(pts,I,18);cur(pts,gold,8)
        for i in range(41):line(*pts[i],*pts[i+1],white if i%2 else '48202e',11)
def crown(t):
    for d in [-1,1]:
        plume(t,d)
        with move(0,0,d,1):
            poly([(6,-183),(167,-277),(137,-58),(83,-113)],I)
            cur([(154,-275),(117,-165,130,-78)],gold,7)
            for i in range(6):
                x=106+26*i
                y=-158-13*i+13*osc(t*1.4-i*.4)
                line(99,-122,x,y,gold,6)
                dot(x,y,24,'82242a');flower(x,y,1.4,'ed4028',i*12)
            line(144,-73,174,95,gold,7)
            for j in range(5):
                xx=154+j*6;yy=-68+j*29
                dot(xx,yy,11,'be622a');dot(xx,yy,9,rad(xx-3,yy-5,13,'ffffff','fff0b6','c37a40'))
            with move(177,63,1,rot=14*d*snaphead(t-.14)+8*osc(t*1.68,d*.7)):
                dot(0,0,12,gold);dot(-3,-3,5,cream)
                for j in range(-4,5):
                    cur([(0,5),(j*3,39,11*osc(t*2.11)+j*5,80,11*osc(t*2.05)+j*5,123-3*abs(j))],'ed361d' if j%2 else 'ffb632',5.6)
                rect(-10,7,20,9,gold)

    poly([(-144,-135),(-137,-235),(-47,-255),(0,-336),(44,-254),(135,-241),(145,-133),(67,-110,-53,-118,-144,-135)],'123b44')
    for k in range(-4,5):
        x=k*33;y=-196-45*cos(k*.51)
        cur([(x,-126),(x*.95,y),(x*.71,y-56)],gold,9)
        dot(x,y,17,gold);dot(x,y,12,coral if k%2 else '258b90')
        dot(x-4,y-4,5,cream)
        cur([(x+13,y-9),(x+25,y-32,x+12,y-57)],gold,2.4)
        for z in range(3):dot(x+4,y+23+11*z,3.8,white)
        a=pulse((.6*t-.096*k)%3,0,.12,.35)
        glow(x,y,38,'ffcb7a',a*.68)
        line(x-21*a,y,x+21*a,y,white,1.6,a)
        line(x,y-28*a,x,y+28*a,white,1.4,a)
        flower(x*1.02,-154,.68,white)
    cur([(-147,-132),(-39,-116,38,-115,147,-132)],gold,10)
    dot(0,-305,43,'b3251c');flower(0,-300,1.94,'ff4725')
    dot(0,-209,43,cream);dot(0,-209,37,'aa1720');flower(0,-209,1.14,gold)
def silkpass(t):
    return (1.02*pulse(t,42.19,42.9,44.15)-.83*pulse(t,44.18,44.92,46.11)+
            .23*osc(t*1.4)*(1-ease(t,46.25,47.15))-.48*pulse(t,46.2,47.64,48.22)
            +.40*pulse(t,48.21,48.68,50.31)-.29*pulse(t,50.31,50.68,51.19))
def snaphead(t):
    return sum(d*(pulse(t,u-.49,u-.163,u)-.86*pulse(t,u,u+.152,u+.425)) for u,d in ((48.208,1),(50.31,-1)))
def switch(t):
    if abs(t-48.208)<.42:return (t-48.208)/.42,1
    if abs(t-50.31)<.42:return (t-50.31)/.42,-1
    return 1,0
def swath(t):
    q,sg=switch(t)
    return q*1240,sg
def curtain(t):
    p=ease(t,41,42.31)
    for s in (-1,1):
        with move(450,0,s,1):
            X=410*p-30
            poly([(X-67,0),(X+132,228,X+210,634,X-8,1580),(X-6,1780),(815,1803),(813,-17)],lin(X,0,X+343,0,'e04323','82122a','af1921','4d1225'))
            for j in range(6):
                cur([(X-54+j*64,0),(X+118+j*54,330,X+212+j*52,717,X+2+j*55,1670)],gold if j==0 else '400e1c',16 if not j else 31,.94 if not j else .32)
def opera(t):
    field(rad(450,627,961,'e55d27','8e1829','300f23','140f20'))
    for k in range(14):
        with move(450,669,1,rot=k*360/14):
            poly([(-185,-1103),(0,-96),(71,-1080)],'ed9425',.23)
    dot(450,667,379,'feaf3d',.68,5)
    dot(450,667,364,'ffbd48',.68,2)
    for j in [-1,1]:
        lantern(450+321*j,259,1.1,t,1)
        with move(450,1329,j,1):
            for k in range(7):rect(120*k,-122,42,261,'371327')
            rect(-14,-83,712,14,gold);rect(0,0,747,374,'481129')
            for k in range(8):rect(0,k*k*7,770,6,'e65a25')
    u=ease(t,41.23,46.95);close=ease(t,46.35,47.73)
    f=silkpass(t)
    a=.872+.114*u+.519*close+.091*pulse(t,50.15,50.57,51.87)
    b,d=switch(t);sl=(sin((b+1)*pi)*d if d else 0)
    hold=ease(t,50.53,50.84)
    bow=29*ease(t,50.94,51.61)+31*(pulse(t,47.65,48.12,48.52)+pulse(t,49.8,50.27,50.59))
    a-=.24*ease(t,50.85,51.69)
    for side in (-1,1):
        X=450+side*(327+21*sin(t*1.3))
        poly([(X-31,-180),(X+85,-179),(525+244*side,1560),(450-365*side,1421)],vert(0,1491,('ffe384',.16),('fd7226',0)))
    with move(450+113*f*(1-close)+37*sl,729+24*sin(4*t)*(1-hold)+39*close+bow,a,rot=2.5*f+2.5*sl):
        from performance import actor
        actor(t)
    curtain(t)
    # The opaque fabric crosses the whole face before either palette change.
    X,sg=swath(t)
    if sg:
        with move(450,720,sg,1):
            with move(X,0,1,rot=-9-7*sin(t*9)):
                poly([(-341,-1275),(306,-1345),(501,-606,435,148,372,1176),(-468,1257),(-364,662,-506,-513,-341,-1275)],lin(-409,0,459,0,'5b0c29','f04426','93242d','e54523','75102a'))
                for i in range(6):cur([(-344+138*i,-1243),(-325+113*i,113,-399+165*i,1127)],gold if i in (0,5) else '711123',17 if i in (0,5) else 54,.83 if i in (0,5) else .28)
                for i in range(5):
                    u=-54+97*cos(i*2);v=-670+i*326
                    with move(u,v,rot=19*i):
                        cur([(-135,-78),(-17,-114,56,-65,98,18),(133,89,161,41,156,19),(142,7,113,4,125,30)],gold,4,.9)
                        cur([(-169,-88),(-33,-101,41,-43,76,36)],gold,2.3,.75)
                        for j in range(11):
                            dot(101*cos(j*.61),102*sin(j*.61),4,cream,.84)
                        flower(0,0,3.58,gold,i*47,'b72d1c')
                        flower(0,0,2.42,'c8321d',i*47+29,gold)
                        flower(0,0,1.48,cream,i*47)

    # Warm key light over the jet-black velvet wings.
    for i in (-1,1):glow(450+496*i,741+107*sin(t*1.4),362,'fb531e',.26)
    rect(-950,-900,2800,3500,rad(450,672,1035,('120920',0),('110a1f',.02),('190f20',.72)))
    dust(t,1)
def endframe(t):
    down=ease(t,59,60.93)
    dolly=ease(t,59,65.45)
    with move(450,821+107*down,1+.036*dolly):
        with move(-450,-800):
            lake(t,1,True)
            rect(-110,-400,1270,996,vert(26,589,('06182d',.99),('0c2940',.82),('112b3a',.15)))
            glow(449,495,577,'2d8785',.25)
            for a,b,c,d in sp[:57]:dot(a*954,b*535,1+c*1.65,cream,.36+.27*sin(t+a*125))
            dot(478,236,66,'fff4c6',.97);glow(478,235,139,'ffcd77',.37)
            for i in [-1,1]:
                lantern(450+393*i,333+79*i,1.29 if i>0 else .93,t,1,1)
                fringe(815 if i>0 else -265,-141,1.17,t,'11383f','366634',6)
    table(997+111*down,t,1)
    for k in [0,1]:
        base=60.64+1.11*k
        q=ease(t,base-.66,base)
        x=(200 if not k else 678)+(-1 if not k else 1)*184*(1-q)
        y=1046+94*down+k*95-20*pulse(t,base-.65,base-.28,base)
        bowl(t,x,y,.614+.07*k,1,(-82+122*k,-5-pulse(t,base-.38,base-.25,base)*34,1,-9+17*k))
        # Two hands pass saucers in from opposite sides.
        direction=1 if k==0 else -1
        with move(x,y,direction,1):
            with move(-183-221*ease(t,base+.03,base+.54),148):
                poly([(-276,-43),(-135,-39,-68,-46,-30,-12),(1,-8,34,-8,27,14),(24,29,1,29,-24,26),(-92,42,-129,43,-285,26)],lin(0,-50,0,44,skin,'f69c61','b94731'))
                for i in range(3):
                    line(-87,-22+21*i,32-10*i,-1+14*i,'b9563a',18)
                    line(-87,-24+21*i,32-10*i,-4+14*i,tan,16)
                    oval(23-10*i,-6+14*i,8,4,skin)
                line(-52,-27,2,-35,skin,23)
    glow(16,1451,545,'ffb431',.28)
    dust(t,1)
    if t>61.14:
        for i,c in enumerate('听见成都'):
            a=ease(t,61.16+i*.175,62.03+i*.175)
            X=198+i*149;Y=620+18*(1-a)+(-9 if i==3 else i*4)
            with move(X,Y,1,rot=[-5,2,-3,1][i]):
                text(c,5,7,169,I,True,a*.72,True)
                text(c,0,0,169,'fff4c4',True,a,True)
        a=ease(t,62.29,62.97)
        with move(752,578,1,rot=5):
            rect(-25,-26,51,53,'cf3721',a,4)
            text('蓉',0,15,41,cream,True,a,True)
    rect(0,0,900,1600,'0b1d26',ease(t,66.63,68))
def draw_portrait(plan,row,u,t):
    if t<4:porcelain(t,False)
    elif t<9:guest(t)
    elif t<15:wide(t)
    elif t<21:invite(t,0)
    elif t<28:porcelain(t,True)
    elif t<33:sit(t)
    elif t<41:crossing(t)
    elif t<52:opera(t)
    elif t<59:invite(t,1)
    else:endframe(t)
