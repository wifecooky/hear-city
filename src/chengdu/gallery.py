from pathlib import Path
from render import surface
from testsheet import save
from art import draw_portrait,perched
from ink import rect,text,move,clip,path,line,vert,dot
import sys
O=Path(sys.argv[2])
frames=[
(2.47,'01','00–06','草堂柳下，黄鹂对唱'),(7.53,'02','06–10','同伴飞去哪儿了？'),(12.7,'03','10–16','飞过雪山下的城'),(19.64,'04','16–23','竹林里是谁'),
(25.69,'05','23–28','跟着巷子里的脚步'),(31.39,'06','28–32','一把铜勺作画'),(34.44,'07','32–37','是你吗？'),(39.39,'08','37–42','一勺红油'),
(44.88,'09','42–46','公园里的黄昏'),(48.47,'10','46–51','带着糖画去听戏'),(52.28,'11','51–55','戏服上的双鸟'),(56.65,'12','55–59','红、青、金三次亮相'),
(60.07,'13','59–61','窗外传来回声'),(62.72,'14','61–65','追过屋檐'),(71.48,'15','65–74','等到那一声回答'),(79.32,'16','74–84','锦江上又成双')]
w,h=1600,3188
buf,surf=surface(w,h,1,Path(sys.argv[1]))
ivory='fff4d4';gold='ffd478';deep='102f33';muted='bcd6b4'
rect(0,0,w,h,vert(0,h,'103c36','173231','102435'))
text('听见成都',43,160,135,ivory,False,1,True)
line(628,67,628,169,'628272',2)
text('黄鹂相寻',687,111,69,gold,False,1,True)
text('跟着杜甫诗里的两只鸟，走过成都的一天。',692,174,31,ivory)
rect(1487,76,63,73,'c04329',1,5);text('蓉',1519,132,52,'fff4c8',True,1,True)
line(44,212,1556,212,'8baf92',2,.65)
for i,(t,n,tc,desc) in enumerate(frames):
    x=44+i%4*384;y=249+(i//4)*714
    with clip(path([(x,y),(x+360,y),(x+360,y+640),(x,y+640)])):
        with move(x,y,.4):draw_portrait({},None,0,t)
    rect(x,y,75,42,deep,.91);text(n,x+37,y+31,27,ivory,True)
    text(desc,x+1,y+681,27,ivory,False,1,False,245)
    text(tc,x+306,y+680,23,gold,True)
line(44,h-80,1556,h-80,muted,2,.55)
text('成都    /    黄鹂相寻版    ·    48 帧    ·    84 秒',44,h-33,27,ivory)
text('无旁白     ·     Suno 配乐与独立拟音',1122,h-33,27,ivory,False,1,False,431)
surf.getCanvas().flush()
save(buf,O/'听见成都-黄鹂相寻版-剧照.jpg')
