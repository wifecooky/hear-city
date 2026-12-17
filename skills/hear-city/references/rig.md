# 从白模到手部特写

## 十八秒试片

[动作样例](../examples/gestures/)取自两城原工程的运动函数。可在离线环境重放，场景用简化造型。原场景的复核另见下方。先按[环境说明](commands.md#环境与示例)准备 Python、FFmpeg 和中文字体，在工作区运行以下命令。

```sh
K="$HOME/.agents/skills/hear-city"
S="$K/scripts"
D="$K/examples/gestures"
P="$PWD/两城动作试片"
mkdir -p "$P"
cp "$D/film.json" "$P/film.json"
python3 "$S/story.py" plan "$P"
PYTHONPATH="$S" python3 -B "$D/audit.py" --report "$P/build/check.json"
python3 "$S/render.py" whitebox "$P" --art "$D/study.py" --cache "$P/cache"
python3 "$S/render.py" rig "$P" --art "$D/study.py"
python3 "$S/render.py" style "$P" --art "$D/study.py"
ffmpeg -v error -n -i "$P/build/rig.mp4" -an -vf 'setpts=2*PTS' -r 24 -c:v libx264 -crf 16 "$P/build/rig-slow.mp4"
```

看 `build/whitebox.mp4` 的动作幅度、`rig.mp4` 的手腕和指位、`rig-slow.mp4` 的换向、`style-*.png` 的肤色与袖口。只查一段时在 render 命令末尾加 `--shot sugar` 等。加 `--portrait` 将采用另一套排版，文件写到 `build/9x16/`。缺中文字体时给 render 命令追加 `--fonts` 和字体目录。

| 试片秒数 | 镜头 | 取样范围，末帧不含 | 复用与检查 |
| --- | --- | --- | --- |
| 0–5 | `sugar` 成都 | 32–37 秒 | 拇指在后，食指轻捏，停稳时微收指。看竹签能否从两侧露出 |
| 5–10 | `tea` 成都 | 46–51 秒 | 握住扇柄，随手腕摆动，青绿绣袖随肘弯折 |
| 10–14 | `silk` 苏州 | 12–16 秒 | 沿用握扇的骨架，换橙色袖口与苏州扇柄尺寸，边走边抬扇 |
| 14–18 | `oar` 苏州 | 7.75–11.75 秒 | 远手握橹、近手牵绳。核对转向时的两个握点、前后遮挡及卷袖 |

48 fps，共 864 帧，双手分别计共 1,056 个手部姿态。试片用于比较动作，四段不构成同一条旅行路线。轨迹只记录肩点、握点、方向、道具中心等几何量，不含人物画面、原曲或账号数据。

## 接入新镜头

在新项目的 `art.py` 中，先用本城的动作决定肩点、受力位置和柄的朝向，再求手腕和肘。角色坐标以右为正 x、下为正 y，长度均为逻辑单位。画好整个人以后，再在外层应用跟拍、缩放或竖屏构图。避免每帧把屏幕坐标当成肢体长度。

```python
from math import sin
import costume
from handrig import Handle, solve
from ink import line, oval, move

def wave(t, stage):
    r = 9 * sin(4.4 * t)
    handle = Handle.upright((106, 8 + 3 * sin(2 * t)), r, 2.8, 50, 19)
    arm = solve((0, 0), handle, kind="wrap", lengths=(81, 84))
    def fan():
        line(*handle.top, *handle.bottom, "744122", 2 * handle.radius)
        with move(*handle.center, rot=handle.angle):
            oval(0, -75, 40, 41, "ced5d6" if stage == "whitebox" else "fbd899")
    if stage == "whitebox":
        fan()
        costume.block(arm)
    else:
        costume.dressed(arm, fan, costume.APRICOT)
        if stage == "rig":
            costume.skeleton(arm)
```

外层从 `draw_whitebox`、`draw_rig`、`draw` 传入对应阶段。在演员肩膀的位置用 `with move(x, y, zoom)` 调用 `wave(t, stage)`。实际使用时换成本地样式的扇子、扇坠与非匀速动画。整段关键动作和样帧共用这套时间函数。

- [handrig.py](../scripts/handrig.py) 的 `Handle(top,bottom,radius,station)` 按两端点和从 top 沿轴量出的握点距离定位。已有握点时用 `Handle.upright(center,angle,radius,above,below)`，零度竖直，正角度顺时针。半径取绘制宽度的一半。柄端留出手指空间。
- `solve` 是平面两段逆运动学。每手有腕和五指共 21 个点，z 用于区分掌前与掌后。手型是参数化的 2.5D 绘制模板。细签用 `pinch`，团扇用 `wrap`，粗柄用 `power`。握力 `pressure` 取 0–1，`scale` 控手的大小，`lengths` 控两段臂长。`side` 和 `bend` 分别决定手的朝向与肘的弯曲方向。镜头中保持同一解，避免转向时肘部跳边。超出可达范围时调整肩、道具或身体姿态。
- `solve_scull((远肩,近肩), shaft, guide)` 接受橹柄 Handle 和牵绳点。橹柄从上端指向支点。用 `far.handle.center` 连接绳头，从 `near.handle.bottom` 续到船上的绳脚。两手先画远侧拇指，再画道具，最后由远到近画手和袖。见 [poses.py](../examples/gestures/poses.py) 和 [study.py](../examples/gestures/study.py)。
- [costume.py](../scripts/costume.py) 用 `JADE`、`APRICOT` 和 `RIVER` 示范长袖、绣纹、卷袖。改色可用 `dataclasses.replace` 生成新的 Robe。腕部两条线沿前臂伸到袖内。换成宽大戏服、明显翻掌、握拳松开或交接道具时需单独设计轮廓、遮挡和接触区间。当前模板不含任意视角的三维手、全身布料模拟或自动碰撞求解。

## 检查范围

- 取道具**实际绘图**所用的轴线与握点，用 `errors(arm, drawn_handle)` 检查拇指与食指的接触、轴向滑移和两段臂长。独立重建的扇柄来自扇面中心和角度，橹柄来自船体投影。把求解输入原样传回无法检出美术层另加的偏移。
- [audit.py](../examples/gestures/audit.py) 在透明画布单画近侧手和衣袖，逐帧检查食指、中指、腕部和袖口交界的覆盖。可用 `--video` 在指定原速试片右上特写检查编码后的两处指位。颜色范围和布局仅适用这组试片。其他肤色、机位或道具要重新选取可见区域。半速检查肘、手指、绳子和袖口的自然程度，机器报告不能判断表演是否好看。
- [ink.py](../scripts/ink.py) 对调用 `ink.text` 的字逐个查字形，优先保留指定字体，缺字尝试另一个字体。都缺时报告字符和 Unicode 编号。字体目录中可放 `NotoSerifSC-Medium.otf` 和 `MaShanZheng-Regular.ttf`。检查尚未出现过的题字要主动采样该帧。

## 分层复用

在有独立图层的项目实现 `draw_layers(cache,mode,plan,row,u,t,n)` 后传 `--cache "$P/cache"`。被调用时优先于普通绘制函数，按 mode 分开画白模、骨架与彩色。按从后到前顺序调用 `cache.paint(name,frame,inputs,draw,sources=...)`。回调从根坐标开始画透明图，变换放在回调内部。示例见 [study.py](../examples/gestures/study.py)。

- 静止背景用 `frame=None`，动态层用实际帧或镜内帧。把镜头、机位、画幅相关的构图值、动作、遮罩和跨镜时钟等会改变该层的参数放进可 JSON 序列化的 `inputs`。只改半秒，就只改变这半秒的输入。
- [layercache.py](../scripts/layercache.py) 用模式、帧率、尺寸、入口脚本、渲染脚本、字体目录中的字库及显式依赖的内容计算缓存键。将手型、景物等分到独立文件，分别传入各层的 `sources`。修改公共入口会使所有层失效。文件依赖在每次进程第一次读取时取摘要，修改后重新启动渲染命令。
- 缓存为无损 PNG，占用额外磁盘。依赖前一层像素的水面、反射或混合效果要归到同一层，或显式传入上游依赖。合成与视频编码仍需执行。核对命中计数和 [recheck.py](commands.md#局部重渲复查) 的结果，必要时使用新缓存目录对照。

## 用原场景复核

只有在本地有对应版本、已审阅并能运行的原工程时才需要这一步。成都使用含 `tourist.py`、`life.py` 的手部精修工程，苏州使用含 `walk.py`、`skiff.py` 和已构建水面库的行舟入画工程。将 `C`、`Z` 分别设为这两个源码目录，`F` 设为上述字体目录。脚本加载项目 Python 文件与其本机依赖，使用临时副本替换握姿绘制，保留原工程。若原文件结构已变，先适配 [on_set.py](../examples/gestures/on_set.py) 中的替换范围。

```sh
export PYTHONPATH="$S"
python3 -B "$D/capture.py" chengdu "$C" "$P/recapture"
python3 -B "$D/capture.py" suzhou "$Z" "$P/recapture"
for name in sugar tea silk oar; do
  cmp "$P/recapture/$name.jsonl" "$D/$name.jsonl"
done
for name in sugar tea; do
  python3 -B "$D/on_set.py" "$name" "$C" "$P/scene" --fonts "$F"
done
for name in silk oar; do
  python3 -B "$D/on_set.py" "$name" "$Z" "$P/scene" --fonts "$F"
done
printf "file '%s.mp4'\n" sugar tea silk oar > "$P/scene/list.txt"
ffmpeg -v error -n -f concat -safe 0 -i "$P/scene/list.txt" -c copy -movflags +faststart "$P/scene/actions.mp4"
python3 -B "$D/audit.py" --video "$P/scene/actions.mp4" --report "$P/scene/report.json"
```

左窗是原工程的局部跟拍，右上以同一动作放大重绘握点，右下分开展示手臂和手指。船舱经过镜头时会部分遮住左窗船夫。试片只验动作和接缝，未渲染整部影片的水面特效、母版调色和音轨。
