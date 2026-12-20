# 五项检查与复现

沿用[执行手册](commands.md#环境与示例)里的 `K`、`S` 和项目目录 `P`。`V` 指本次要看的视频，`F` 是实际渲染用的字体目录。每次改版使用新的报告目录。五个脚本只做内部复核，均不改变分镜确认记录。

```sh
D="$P/build/审片-v1"
python3 "$S/scene_check.py" --project "$P" --report "$D/分镜.json"
python3 "$S/typography.py" "$P/labels.json" --fonts "$F" --report "$D/文字.json"
python3 "$S/scene_check.py" "$P/scene.json" --project "$P" --report "$D/场景.json"
python3 "$S/frame_audit.py" "$V" --project "$P" --report "$D/逐帧.json"
python3 "$S/audio_audit.py" "$P" --sync "$P/sync.json" --report "$D/声音.json"
python3 "$S/verify.py" "$V" --project "$P" --report "$D/成片.json"
```

五项新命令默认输出 JSON。`--report` 另存且拒绝覆盖。`review` 列出需复查的镜头或素材。输入无效或校验失败返回 2，正常生成报告返回 0，加 `--strict` 时有提示也返回 2。`ok` 只表示提供的采样没有触发这些规则。检查覆盖范围看各项计数和 `not_sampled`。帧号从 0 开始，`end` 不含该帧，时间为片内秒数。整片用全局帧号，截取的小样按小样起点重新编号。

## 节奏、场景与角色

分镜阶段先读 `scene_check.py --project` 的镜头表，按 `highlight` 看最想邀请游客参与的段落。四镜以上时长极接近会给提示。`season` 与 `place` 取自可选的 `stop`，不要给反应镜头强填地点。核对时间跨度和情感回报，允许有意的等节奏剪辑。

试渲时让绘制程序导出实测值。`scene.json` 可以只放下列一类。各轨 `samples` 从 `first` 开始逐帧连续，同一空间尺度下用实测误差设定 `limit`。示意数据如下。

```json
{
  "tracks": [
    {"kind":"join","name":"帽沿与头部","first":12,"limit":1,"samples":[[20,11,20,11],[22,11,22.3,11]]},
    {"kind":"step","name":"入画时的眼角","first":12,"limit":4,"samples":[[20,30],[22,30]]},
    {"kind":"clearance","name":"枝叶到地标","first":12,"limit":8,"samples":[17,15]},
    {"kind":"detached","name":"悬空叶片","first":12,"limit":2,"samples":[0,1]}
  ],
  "cast":[{"name":"蓝衣旅伴","reference":{"clip":"杏花"},"poses":[{"frame":12,"actual":{"clip":"杏花"}}]}],
  "street":[{"frame":12,"signs":[{"text":"書店","box":[20,5,15,40]},{"text":"花屋","box":[52,5,15,40]}]}]
}
```

`join` 比两端点像素距离，`step` 比相邻点移动量，快慢不同的动作分轨。`clearance` 报最窄间距，负数代表重叠。`detached` 报最大孤立面积。看板框按左上角和宽高填写。角色只列本段应稳定的属性，主动换装另设基准。动作接触、滑步和船向仍用 [continuity.py](../scripts/continuity.py)。脚本无法从视频自动识别人物、美感或树叶归属。

## 多语种题字

把实际绘制的字符串、字体相对文件名、语种和用途导出到 `labels.json`。同一语种同一用途以首次出现的字体为准。刻意区分匾额和店招时分开写用途。字库缺字时选能覆盖整段的字体再试渲，人工核对当地写法。

```json
{"labels":[{"lang":"ja","role":"浅草题字","text":"小舟町","font":"YujiSyuku-Regular.ttf","first":828,"positions":[[100,30,100,30],[101.2,30,101,30]],"tolerance":0.5}]}
```

`positions` 每帧填实际 x、y 和随摄影机、承载物一起变换后的目标 x、y，单位为输出像素。可用字形重心和预期重心，不要只看屏幕绝对位移。缺少轨迹时只查字库和字体一致性。见[东京灯笼实测](../examples/tokyo/README.md)。

## 逐帧审片

对有声分镜、重点试片和最终文件分别运行 `frame_audit.py`。有项目时按视频帧率换算剪点，同片长的低帧率预演也可用。局部试片例如 `python3 "$S/frame_audit.py" "$V" --cuts 48 96`。无切点表时整段按一镜检查。

脚本按顺序解码缩小的灰度帧。`timestamp` 标出时间间隔异常。`flash` 检查亮度突然上升至少 32 级且约 0.18 秒内回落的片段。`light_step` 和 `jump` 关注镜头内亮度断层、整体和局部异常位移。`hold` 提示约 0.45 秒以上的近静止画面。切点重置运动基线，仍保留跨切闪白与剪点亮度记录。逐帧查看标记点前后，保留有意的曝光和定格。手指、字形等微小细节仍需原尺寸连续帧。

## 空间声音

`audio_audit.py` 读取项目中各镜的 `events`，也接受独立日志。日志每条用 `{"at":1.84,"name":"快门","file":"click.wav","pan":0,"speed":1,"db":0}` 或 `[1.84,0.3,"快门",0,"click.wav"]`。项目中 `at` 为镜内时间，独立日志用片内时间。未命名时按文件名匹配。相同设置的同名短间隔声连续三次会提示复听，节拍器或倒计时可明确设置 `repeat_ok`。

```json
{
  "快门":{"tolerance":0.021,"targets":[{"action":2,"lead":0.16}]},
  "花火":{"targets":[{"action":8.5,"delay":0.32,"pan":-0.3}]}
}
```

按同名事件先后顺序填 `sync.json`。检查「落点 + 样本内起音偏移 lead」与「动作时刻 action + 预期传播延迟 delay」的差，默认容差 0.04 秒。可选 `pan` 从左 −1 到右 1，偏差超过 0.15 提示。移动声像仍需听轨迹。用实测或设计值填写延迟，不能照搬某个城市的花火秒数。

附上 `--effects fx.wav --music score.wav --music-gain-db 0.9` 可对比两条等长分轨，按实际混音增益替换 0.9。独立日志需另给 `--seconds`。以关键落点前 20 毫秒至后 100 毫秒为窗口比较均方根电平，拟音低于 −60 dBFS 或比配乐低 12 dB 以上时提示 `listen`。各声源可用 `min_margin_db` 调整。整条拟音轨包含环境声，电平差不能证明某个声音被盖住。按成片听一次，再分别静音两轨找原因。

## 双封面与公开源码

`render.py covers` 在编码前查透明像素。`pack.py` 按原尺寸检查 JPEG，另存 `复核/双封面缩略图.png`。主页缩到 180 × 240 看关系和地标，分享缩到 240 × 180 看一处体验。原尺寸看边缘、底色和题字。缩略图仅用于复核。

```sh
python3 "$S/reproduce.py" "$R" --readme README.md --readme src/tokyo/README.md \
  --require src/tokyo/sources/Tokyo-Suno.txt --sources src/tokyo/sources/foley.json \
  --checksums "$RELEASE/SHA256SUMS" --report "$D/复现.json"
```

`R` 为本地影片仓库，`RELEASE` 为解包后的本地发行目录。仅导出 Git HEAD，排除工作区修改、缓存和未跟踪文件。检查本地文档链接、必需文件、素材清单中每条 `source`、`license`、`file`、`sha256` 及发行目录内列出的文件。人工核实来源、作者、授权范围、剪辑记录和 README 的实际配乐 Prompt。校验表应来自已核实的发行版本。未访问外部链接或下载服务。

无 `--run` 时仅核对文件。需要重建时按[东京示例](../examples/tokyo/README.md)显式指定命令与比对对象。命令在临时副本中运行，没有系统沙箱，只运行已审阅的本地命令。报告分别说明下载文件是否匹配、哪些输出实际重建、哪些需要另备原曲。受线程和限码率影响的重编码另核时长、帧数、声轨和播放表现，不承诺逐字节一致。
