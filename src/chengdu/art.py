from passage import *
def draw_portrait(plan,row,u,t):
    if t<10:start(t)
    elif t<16:mountains(t)
    elif t<23:grove(t)
    elif t<28:alley(t)
    elif t<32:serve(t)
    elif t<37:falsebird(t)
    elif t<42:food(t)
    elif t<46:tearoom(t)
    elif t<51:audience(t)
    elif t<58.625:
        opera(41+(t-51)*11/8)
        if t<53.33:label(t,51,53.33,"川剧变脸","锣 鼓 开 场",x=67,y=1333)
    elif t<66:follow(t)
    else:night(t-6)
