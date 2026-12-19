"""The wrist and the fingers are drawn in the handle frame. The off-side
thumb, shaft and near fingers have distinct layers at the pinch."""
from math import sin,cos,radians
from ink import move,poly,clip,path,lin,vert,oval
def mark(points,c,width,opacity=1):
    poly(points,c,opacity,width)

def far_thumb(fan):
    # The thumb comes from the far side, behind the bamboo. Its pad remains
    # just above the point where the proximal index phalanx hides the shaft.
    with move(-.45 if fan else 2.45,1.2 if fan else -.4,1 if fan else 1.1,1):
        p=[(-15,-1),(-10,-5,-9.1,-10.4,-6.9,-13.3),
            (-4.6,-16.1,-3.5,-18.3,-.6,-18.2),
            (2.3,-18.14,2.1,-16.2,2.15,-13.5),
            (2.4,-8.4,1.2,-6,1.1,-2.6),(-9,4.5)]
        poly(p,lin(-6,-18,1,-7,'fff0ca','f7bd8d','bc6247'))
        mark(p[:4],'c97951',.52,.73)
        mark([(-6,-13.4),(-4.1,-13.4,-3.4,-12.6,-3.0,-11.8)],'a74c3d',.41,.48)
        mark([(-3.1,-16.4),(-2.4,-17.2,-1.9,-17.4,-1.4,-17.37)],'fff0c8',.7)
        if fan:
            poly([(-3,-13.3),(3,-14.6,7,-11,8,-7.8),(9,-1.5,7.4,5.4,4.6,8),(1,12,-2,11.5,-7,10)],vert(-14,12,'f4ac7c','b76142'))
def brush_hand(deg,fan,press):
    # The two wrist outlines follow the forearm all the way under the cuff.
    a=radians(deg)
    def w(u,v):return (-17+u*cos(a)-v*sin(a),6+u*sin(a)+v*cos(a))
    if fan:
        tips=[(-6,-11.5,-2.65,-12.9),
              (1.4,-14.5,6.6,-14.35,8.9,-12.06),
              (10.9,-10.4,10.55,-8.3,9.25,-7.05),
              (12.08,-5.49,11.75,-2.0,9.54,-.72),
              (11.05,1.3,9.4,4.4,7.64,5.16),
              (8.3,8.48,4.99,10.72,2.16,11.3),
              (-3.8,12.6,-5.4,12.85,-9.2,13.4)]
    else:
        tips=[(-8.24,-10.87,-2.62,-13.4),
              (-.26,-14.4,2.07,-15.04,3.83,-14.22),
              (5.71,-13.29,8.19-.7*press,-11.65,8.33-.7*press,-9.21+.28*press),
              (8.47-.7*press,-7.71,7.22-.59*press,-6.94,5.63-.34*press,-7.74+.31*press),
              (3.32,-8.98,1.96,-9.44,.34,-8.87),
              (-1.63,-8.2,-3.13,-6.61,-4.23,-5.08),
              (-.91,-6.77,1.46,-7.37,3.19-.38*press,-5.66-.68*press),
              (4.53-.49*press,-4.16-.68*press,5.54-.48*press,-1.12-.57*press,4.85-.52*press,.52-.32*press),
              (4.23,1.95,2.22,2.52,.96,1.53),
              (.22,1.01,-.59,.28,-1.4,.56),
              (.83,2.04,.34,5.02,-2.86,6.80),
              (-3.1,9.72,-6.69,11.57,-9.15,12.39)]
    back=[w(-22,-8.3),(*w(-11,-7.72),*w(-5,-6.76),*w(-2,-6.71)),
          (*w(1.7,-6.66),*tips[0])]
    outline=back+tips[1:]+[(-12.6,13.3,*w(-.7,6.93),*w(-4.,7.01)),(*w(-10,7.2),*w(-15,8.2),*w(-22,8.9))]
    poly(outline,lin(-8,-11,-2,13,'ffe6ba','ffce9c','f7b481','db875c'))
    with clip(path(outline)):
        oval(-9.4,-2.8,9.5,7.8,'ffdfb6',.55,blur=3.0)
        oval(8,4,6,17,'b35a44',.33,blur=3)
        # A single soft shadow where skin disappears into the silk.
        poly([w(-23,-20),w(-6.9,-16),w(-5.5,16),w(-23,21)],'91432b',.15)
        if fan:
            split=[
             [(-6,-5.6),(-3.1,-7.94,4.6,-9.4,9.25,-7.05)],
             [(-6.65,.14),(-2.2,-1.52,5.84,-1.42,9.54,-.72)],
             [(-9.33,6.15),(-4.77,5.64,2.74,5.6,7.64,5.16)]]
        else:
            split=[
             [(-9.0,-1.63),(-6.7,-3.38,-5.72,-4.69,-4.23,-5.08)],
             [(-10.58,3.8),(-7.58,2.4,-4.56,.05,-1.4,.56)],
             [(-11.4,8.25),(-8.38,7.64,-5.38,5.65,-2.86,6.80)]]
        for curve in split:
            end=curve[1]
            x,y=curve[0]
            with move(0,.64):
                mark(curve,'ffedc6',.46,.48)
            poly([(x,y),end,(end[4],end[5]+.47), (end[2],end[3]+.64,end[0],end[1]+.13,x,y)],'a54e37',.8)
        points=([(4.22,-12,8),(4.87,-5.84,3),(4,0,-5),(2.19,6.02,-9)] if fan else
                [(1.51,-13.51,12),(1.06-.31*press,-5.73-.5*press,26),(-4.51,1.65,16),(-6.01,7.83,-12)])
        for i,(x,y,r) in enumerate(points):
            with move(x,y,1 if (i<2 or fan) else .72,rot=r):
                mark([(-2.64,.16),(-1.9,-.47,-.38,-.54,.1,-.21)],'fff1c9',.64,.85)
                mark([(.85,.09),(.27,.68,.47,1.35,.72,1.61)],'be674b',.38,.53)
                if i<2:mark([(1.57,.36),(1.29,.91,1.39,1.35)],'bd6546',.34,.53)
        mark([(-15.5,2.43),(-12.74,.44,-11.72,-3.01,-7.3,-6.28)],'fff4ce',.63,.51)
        mark([(-15.31,6.65),(-12.68,6.2,-10.5,3.62,-8.42,1.52)],'c97152',.36,.27)
        if not fan:
            with move(6.61-.62*press,-9.76+.16*press,rot=41+12*press):
                oval(0,-.15,1.83,.78,'fff0db',.9)
            with move(4-.48*press,-1.32-.5*press,rot=77):
                oval(0,-.15,1.42,.60,'ffe9ce',.68)
    mark(outline[:3],'be724a',.53,.63)
    mark([outline[2][-2:]]+outline[3:5],'ffedc7',.56,.87)
    mark([outline[4][-2:]]+outline[5:],'974432',.51,.68)
