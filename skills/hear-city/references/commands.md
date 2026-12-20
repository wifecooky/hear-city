# 执行手册

[五项审片与复现命令](audits.md)列出各阶段输入、阈值与报告含义。用[东京篇](../examples/tokyo/README.md)试跑多语种题字、风铃前景、花火音效和双封面。原有分镜确认命令不变。

## 环境与示例

只写分镜和生成配乐 Prompt 用 Python 标准库即可。渲染与混音需要 Python 3.12、NumPy、skia-python、FFmpeg 和 ffprobe（含 libx264、AAC、loudnorm）。下面以用户级安装为例。直接从 hear-city 仓库根目录运行时，把第一行改成 `K="$PWD/skills/hear-city"`。

```sh
K="$HOME/.agents/skills/hear-city"
S="$K/scripts"
python3.12 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r "$K/requirements.txt"
ffmpeg -version
ffprobe -version
```

第一次可以先跑 65 秒的横屏故事《燕子碗》。默认看有声的彩色动态分镜。先认出早餐碗上的燕子，再看它怎么从师傅笔下到游客手里。

```sh
P="$PWD/景德镇预演"
python3 "$S/story.py" init "$P" --example
python3 "$S/story.py" plan "$P"
python3 "$P/porcelain_guide.py"
python3 "$S/render.py" animatic "$P" --art "$P/porcelain_story.py" --audio "$P/build/guide.wav"
```

打开 `$P/build/animatic.mp4`。生成后停在[待确认](#分镜确认)。默认用系统中文字体。从仓库根目录运行时可追加 `--fonts "$PWD/assets/fonts"`。重新试片时跳过 init。横屏[绘图示例](../examples/porcelain_story.py)和[临时拟音](../examples/porcelain_guide.py)为原九镜时长设计，改故事时要同步改绘图和声音。该示例用合成瓷响、拉坯、窑火、木车和倒汤声判断节奏，未加旁白或 BGM。

原先的几何白模、带审片栏的时间卡与封面示例继续保留，用于内部测试。以下命令沿用同一帧表，调用另外一套简化绘图。输出包括 `whitebox.mp4`、`audition.mp4` 和封面图，旧示范音轨只用一声瓷响。

```sh
python3 "$S/cues.py" "$P"
python3 "$S/render.py" whitebox "$P" --art "$P/porcelain.py" --audio "$P/build/effects.wav"
python3 "$S/render.py" board "$P" --art "$P/porcelain.py"
python3 "$S/cues.py" "$P" --board
python3 "$S/render.py" covers "$P" --art "$P/porcelain.py"
```

## 选择画幅

新项目用 `--portrait` 或 `--aspect 9:16`。只在创建时指定，之后自动读取 `film.json` 的 `aspect`。横屏用 `--aspect 16:9`。旧项目未写该字段时默认横屏。两种画幅都支持 `--example` 和 `--city`。

```sh
P="$PWD/景德镇竖屏"
python3 "$S/story.py" init "$P" --example --portrait
python3 "$S/story.py" plan "$P"
python3 "$P/porcelain_guide.py"
python3 "$S/render.py" animatic "$P" --art "$P/porcelain.py"
python3 "$S/render.py" covers "$P" --art "$P/porcelain.py"
```

| 画幅 | 逻辑画布 | 动态分镜 | 高清母片 | `--lite` 轻量版 |
| --- | --- | --- | --- | --- |
| 16:9 | 1600 × 900 | 1280 × 720 | 1920 × 1080 | 1280 × 720 |
| 9:16 | 900 × 1600 | 720 × 1280 | 1080 × 1920 | 720 × 1280 |

**横版项目加做竖版**时，保留原来的 `film.json`，逐条命令传 `--portrait`。示例使用上面“环境与示例”的横版项目及新版绘图文件。旧版绘图代码需先适配[竖屏机位](directing.md#竖屏构图与复查)。

```sh
P="$PWD/景德镇预演"
python3 "$S/story.py" plan "$P" --portrait
python3 "$S/render.py" animatic "$P" --portrait --art "$K/examples/porcelain.py" --audio "$P/build/guide.wav"
python3 "$S/review.py" status "$P" --portrait
python3 "$S/render.py" covers "$P" --portrait --art "$K/examples/porcelain.py"
```

主画幅写入 `build/`，另一画幅写入 `build/9x16/` 或 `build/16x9/`，各自的 `animatic.mp4` 和 `review.json` 分别对应待看视频和确认记录。两种画幅分开确认。竖版示例采用简化构图。混音时使用对应目录的 `master.mp4` 和 `effects.wav`，用不同的 `--out` 目录保留两版。`mix.py` 自动识别画幅。`verify.py`、`continuity.py`、`recheck.py` 检查另一画幅时同样传入 `--portrait` 或 `--aspect 16:9`。

## 新城市

```sh
P="$PWD/新片"
python3 "$S/story.py" init "$P" --city "苏州" --title "听见苏州" --motif "清晨推开木窗的声音"
```

脚本会拒绝覆盖已有目录。新建后由创作者按实际城市填写 `film.json`，参考 [完整示例](../examples/film.json)。编辑已有项目时跳过 init。

### 游客视角选题

正式排镜头前，先在 `film.json` 回答四个问题。此时可以不填镜头、时长、动作和配乐。

| 先问自己 | 字段 | 哈尔滨篇的回答 |
| --- | --- | --- |
| 为什么值得专程去？ | `visitor.reason` | 想看江冰被砌成一座能走进去的城，再亲自滑一趟。 |
| 换座城市，哪个细节就讲不通了？ | `story.identity` | 松花江头冰上的红花，入夜又出现在冰城门口。 |
| 哪一幕让人想出发？ | `experience` | 看别人滑，随后从自己的鞋尖上方看见灯柱飞快退开。 |
| 初次来的人怎样看懂？ | `visitor.first_time` | 先听见滑板声，两人一起抬头，一只红手套指向了滑道。 |

```sh
python3 "$S/story.py" pitch "$P"
```

读 `build/游客视角.md`，缺项会提示补写。创作者自行判断故事是否值得展开。确定方向后再填镜头，`plan` 会重新读取这四项，手写计划也执行同样的检查。

### 补全镜头和行程

| 字段 | 填写方法 |
| --- | --- |
| city, title, motif, experience | 城市、片名、贯穿声音、游客想亲自体验什么 |
| story.logline | 用一句话写出人物为什么出发、怎样做出选择、结果如何 |
| story.identity | 地名和片名都藏起来，观众能凭哪些当地景物、声音和生活细节认出这座城市 |
| story.payoff | 最后哪个动作回应开头，途中有了什么改变 |
| visitor.highlight | 最希望游客亲历的镜头 ID，例如 `slide`。该镜须有 `visit`。短于两秒会提示原速复看，时长由创作者决定 |
| shots[].themes | 用列表标出有 `visit` 的代表镜头。可选自然风光、人文历史、特色美食、市井生活、参与体验。全片至少选一类，无需凑齐 |
| shots[].stop | 首镜交代地点、季节和时段。后续换地点、换季或换时段时再填，省略时沿用上一站 |
| aspect | 画幅，`16:9` 或 `9:16`。两种画幅共用镜头时长和声音事件 |
| fps, duration | 整数帧率与总秒数。镜头秒数之和须一致，总帧数须为整数 |
| shots | 有序镜头清单，可自由增删、重排。各镜 `id` 唯一，限字母数字、下划线和短横线 |
| shots[].why | 每镜写出这时为什么要看这里。首镜写吸引注意的事，后续镜头写推动行动或视线的原因 |
| shots[].visit | 在关键镜头写清游客可以在哪里体验什么。至少一处，其他镜头可留空或省略 |
| seconds, view, sound, cut | 镜头秒数、可见动作、听到的声音、衔接方式。最后一镜写如何收束。beat 可作为预演卡标题。关键动作可另记在 motion 字段中，变更时重新送看 |
| music, cue | music 填配乐整体方向，例如速度、节拍、调式、动机与禁用音色。cue 填该镜起点的音乐变化，留空即延续。建议用英文，程序添加秒数。没有 music 时省略 Styles |
| events | 可选音效列表。每个事件相对本镜开始计时，可提前或延后进入，最终必须完整落在片内 |

首镜的 `stop` 只需 `place`、`season`、`time`。时段依次为清晨、上午、中午、下午、傍晚、夜晚、深夜。新一站用 `from` 写上一站的 `place` 原文，`via` 写怎样到达或省略哪段路。倒叙、换日导致时段回退或季节改变时，用 `jump` 交代观众看得见的时间线索。哈尔滨入园镜头的相关字段如下。

```json
{
  "stop": {
    "from": "太阳岛方向的松花江索道",
    "place": "哈尔滨冰雪大世界",
    "season": "冬",
    "time": "夜晚",
    "via": "索道到太阳岛后另行前往园区。以天色交代省略的路程。"
  }
}
```

脚本只核对已填写的行程。对照画面检查有没有漏填的转场，结合地图和运营资料核实方向、所需时间、开放季节及参与条件。把来源、日期和疑问写进 `sources/记录.md`。

```sh
python3 "$S/story.py" plan "$P"
python3 "$S/render.py" board "$P"
```

帧边界按累计秒数统一取整，首帧包含、尾帧不含。`build/分镜.md` 便于审阅，`timeline.json` 供渲染器使用，`Suno-Styles.txt` 是时间对齐的草案。改稿后重新 plan，并重新生成受影响的画面与声音。实际使用的 Prompt、生成参数、素材来源与授权写在 `sources/记录.md`，避免被草案覆盖。脚本不会提交 Suno 请求。

## 文旅自审

先写一句故事和旅行愿望。想好哪一次体验最值得给游客看，再按情节调整镜头。初始九镜只是起点。[哈尔滨篇](directing.md#哈尔滨篇)中的一个例子如下。

```json
{
  "id": "look",
  "seconds": 6,
  "why": "认出明信片上的红花后，旅伴听到滑板声，想看是谁滑了下来。",
  "visit": "在冰雪大世界看滑板从亮灯的冰滑梯上冲下来。",
  "view": "越过两人肩膀看滑板从高处掠过，红手套指向滑道。",
  "sound": "滑行声由远及近，弦乐重新进入。",
  "cut": "跟着滑板向右，切到红衣旅人也坐上了滑板。"
}
```

`story.py plan` 把故事写入 `build/分镜.md`，同时生成 `build/文旅自审.md`。内置渲染器开始绘制完整分镜前和登记外部工具生成的分镜时也会刷新自审表。只想复核故事时可以单独运行以下命令。

```sh
python3 "$S/review.py" audit "$P"
```

表中列出[六个看片问题](directing.md#六项文旅自审)、体验出现的秒数、逐镜动机和首尾画面。先对照计划改故事，生成分镜后再遮住片名、关掉解说静音看一次，最后开声复看。创作者把具体改法写在 `sources/记录.md`，自动生成的表会被刷新。追加画幅时带上 `--portrait` 或 `--aspect`，输出目录按画幅分开。

新模板缺少故事要点、镜头动机或整片没有一处游客体验时，先修 `film.json`。相邻动机重复，或动机与本镜画面、当地体验、上一镜剪法雷同时，会提示复看。脚本不会给故事打分，也不会替用户确认。仅换音乐、做封面、查成片或测试局部动作无需补写整片故事。

## 哈尔滨自审示例

用 [15 镜策划](../examples/harbin/film.json)复现[游客视角](../examples/harbin/游客视角.md)和[文旅自审](../examples/harbin/文旅自审.md)。只需要 Python 3.12 标准库，`K` 和 `S` 沿用[环境与示例](#环境与示例)。

```sh
D="$K/examples/harbin"
P="$(mktemp -d)"
cp "$D/film.json" "$P/film.json"
python3 "$S/story.py" pitch "$P"
python3 "$S/story.py" plan "$P"
cmp "$P/build/游客视角.md" "$D/游客视角.md"
cmp "$P/build/文旅自审.md" "$D/文旅自审.md"
```

两次 `cmp` 都无输出表示与示例一致。试着把工作副本中 `gate` 镜头的 `stop.from` 改成「中央大街」，再运行 `plan`，看看它能不能发现漏掉的过江段。

## 复现旧工程

仅复现 v2.2.0 或更早版本的原项目时，给 `story.py plan`、`review.py audit`、整片 `render.py animatic`、`review.py submit` 分别加 `--legacy`。例如 `python3 "$S/story.py" plan "$P" --legacy`。项目已有故事字段时仍检查原先的动机和体验。更早的项目保留原画面与剪点。原始输入无需改写。

新片和重制默认完整自审。删除故事字段不会自动开启兼容模式。已有 `visitor`、`stop` 或 `themes` 的项目不能用 `--legacy`。重制旧片时按[新城市模板](#新城市)补齐材料，重新给用户看全片。两种流程都保留分镜确认。

## 分镜确认

**先给用户看整片。** 按目标画幅画出能辨认的城市、人物与关键动作。用环境声和跟动作同步的临时拟音把故事连起来。音乐可以后定。已编排 `events` 的项目可先用 `python3 "$S/cues.py" "$P"` 生成 `effects.wav`。完整分镜依次选用显式 `--audio`、当前画幅输出目录里的 `guide.wav` 或 `effects.wav`。

```sh
python3 "$S/render.py" animatic "$P" --art "$P/art.py"
python3 "$S/review.py" status "$P"
```

生成整片会登记新的待确认版本，打印视频路径和版本号。助手在对话里直接给出可播放的 MP4、版本号、故事线和关键时间点，说明临时声音。请用户一起看故事是否让人想去、镜头能否接上、动作是否自然。**到这里停下，等待用户反馈。** 白模、时间卡、骨架、静帧、片段和技术检查都不能替代这次看片。

**收到反馈后再分两种情况处理。**

- 要改故事、镜头或动作时，先运行 `python3 "$S/review.py" revise "$P"` 撤销原记录，更新分镜及对应绘图，再送看完整新版本。只改了绘图代码里的走位也一样。只同意部分内容时不执行 `approve`。
- 用户看片后明确同意当前版的故事、镜头和动作，例如“这版 OK，可以精渲”，由助手用**用户实际看到的版本号**记录。用户不必自己运行命令。以下命令与出分镜分开执行，不要自动读取最新版本号代签。

```sh
python3 "$S/review.py" approve "$P" --version "$SEEN_VERSION" --story --shots --motion
```

**确认后精渲。** `style` 和 `master` 在载入绘图前检查本画幅记录，`--shot` 和 `--cache` 也会检查。改配乐、音效事件、样帧位置可沿用原确认。重新生成整片分镜会重新进入待确认状态。`review.json` 与分镜 MP4 请一起保留。

```sh
python3 "$S/render.py" style "$P" --art "$P/art.py"
python3 "$S/render.py" master "$P" --art "$P/art.py"
```

外部引擎把成片等长的预览导出到对应画幅的 `animatic.mp4`，用 `python3 "$S/review.py" submit "$P"` 登记。内置渲染器自动登记，无需重复操作。外部精渲命令前执行 `python3 "$S/review.py" require "$P"`，检查失败就停止。所有命令对追加画幅都须传相同的 `--portrait` 或 `--aspect`。

脚本检查画幅、时长、画面变化、明显色彩与可听声音，视频格式为短边 720 或 1080 的 H.264，48 kHz AAC 双声道。记录关联 `film.json` 的视觉内容和视频校验值。脚本无法判断叙事质量、识别所有绘图代码改动或读取用户对话，需由助手核对本次反馈并如实记录。

## 分镜、白模、动作与样帧

先按 [v2.0 动作复用手册](rig.md) 为 `art.py` 增加绘制函数。新阶段共享 `film.json` 的帧表和 `--shot` 选镜方式。竖屏优先调用带 `_portrait` 后缀的函数。动态分镜、白模与骨架使用独立入口，缺少相应函数时会提示补画。

| 模式 | 绘制函数 | 48 fps 项目的默认输出 |
| --- | --- | --- |
| `animatic` | `draw_animatic(plan,row,u,t)` | 看片用的彩色动态分镜，短边 720，24 fps。整片需有声，`--shot` 可单独无声试片。竖屏可实现 `draw_animatic_portrait` |
| `whitebox` | `draw_whitebox(plan,row,u,t)` | 短边 360，12 fps。可用 `--audio` 同步临时声音 |
| `rig` | `draw_rig(plan,row,u,t)` | 短边 720，48 fps。自行画接触点、骨架和特写 |
| `style` | `draw(plan,row,u,t)` | 短边 1080，每镜一张 PNG。可在镜头填写 `"style_at": [0,0.5,1]`，按本镜首末帧之间的位置采样 |
| `master` | `draw(plan,row,u,t)` | 短边 1080，48 fps，无声 MP4 |

白模沿整片时轴抽样，不强制把极短镜头延长。使用非 48 帧的项目时，预演按原帧率的整数分频抽帧。只有一两帧的快切单独查原帧。分镜和白模临时声音输入是从整片零点开始的本地音轨，选镜后自动取对应段，过短补静音、过长截断。正片仍用独立分轨混音。

## 画面、封面与音效

没有绘图代码的 board 是动态时间卡。用本城的绘图代码替换时间卡，见 [porcelain.py](../examples/porcelain.py)。只有显式传入 `--art` 才执行对应的本地 Python 文件，先确认其内容。

- `draw(plan, row, u, t)` 每帧调用一次。从 `plan["canvas"]` 取逻辑宽高，`plan["aspect"]` 取画幅。竖屏优先调用同签名的 `draw_portrait`，没有该函数时使用 `draw`。`row["id"]` 标识镜头，u 为镜内进度 0–1，t 为全片绝对秒数。`ink` 提供图形、文字、图层变换和裁剪。横屏预演的审片栏占上方 87、下方 168，竖屏占上方 110、下方 320 个逻辑单位。正式母片没有审片栏。旧画面写死横屏坐标时，需重排主体、运镜和转场，脚本不会自动改构图。
- 需要连续跨镜动作时，以 t 驱动同一主体的位姿，两镜接续同一条路径。转场占用已有镜头的帧，别额外拼上转场时长。`--shot 镜头id` 可单独看任一镜，文件名带该 id。
- `cover(plan,w,h)` 按传入的实际像素宽高独立构图。两种画幅都输出 `profile.jpg` 和 `share.jpg`。竖屏项目再绘制一张 `portrait.jpg`（1080 × 1920）。
- 将短音效放在 `audio/`。例如在镜头内填 `"events": [{"file":"bell.wav","at":-0.18,"pan":-0.2,"db":-4,"speed":1}]`。at 以秒表示，负数可让声音跨镜先到。pan 从左 −1 到右 1，db 调整音量，speed 同时改变音高和时长。准备好单独裁切和淡出的样本。事件若超出片长或合成超峰，先修节奏和电平。也可直接用自行制作的 48 kHz 效果音整轨。

```sh
python3 "$S/render.py" board "$P" --art "$P/art.py"
python3 "$S/cues.py" "$P" --board
python3 "$S/render.py" covers "$P" --art "$P/art.py"
```

`build/` 是可再生成的工作文件夹。默认 48 fps 项目的 `board` 时间卡和 `audition.mp4` 为 12 fps，`animatic` 为 24 fps，母片为 48 fps。`master.mp4` 只有画面。已有绘制引擎时也可直接使用其母片，无需迁移图形代码。

## 动作与转场检查

把需要连续的动作单独采样。每条轨迹使用项目原始帧率和绝对帧号，`first` 从零开始，每行对应一帧，至少三帧。镜头切换时，若坐标系变化，分成两段检查。`match` 要覆盖接缝两边。用项目实际的运动、相机和显隐函数生成采样，避免拿理想轨迹代替渲染输入。

| kind | samples 每行 | 检查内容 |
| --- | --- | --- |
| `travel` | `[中心x, 中心y, 前端x, 前端y, 后端x, 后端y, 可见比例]` | 在同一运动平面比较前进方向和位移，扣除相机平移，修正透视缩短。检查侧滑、反向、突现和位置跳变。 |
| `match` | `[屏幕中心x, 屏幕中心y, 半径, 旧内容可见量, 新内容可见量]` | 检查中心、半径和显隐接续。持续推近时设 `expand: true`，额外检查停顿和反向缩小。 |
| `contact` | `[接触点x, 接触点y, 对应锚点x, 对应锚点y]` | 在同一坐标系核对脚底和地面、手和扇柄等。仅对本应贴合的区间采样。 |
| `clearance` | `[最小净距]` | 正值表示悬空，零表示贴合，负值表示穿入。按左右脚分别记录完整步态。允许穿入的深度 `tolerance` 默认 0，单位与场景相同。 |

可见量取 0 到 1，纯色过渡层不算新内容。下面是最小格式示例，真实项目要覆盖整个动作。长镜头中的方向变化、进出画和遮挡都值得单独复看。

```json
{"fps":48,"tracks":[
  {"kind":"travel","name":"船出桥","first":0,"samples":[[0,0,2,0,-2,0,0.6],[1,0,3,0,-1,0,0.8],[2,0,4,0,0,0,1]]},
  {"kind":"match","name":"扇接圆窗","first":47,"expand":true,"samples":[[800,410,210,0.8,0.3],[800,410,212,0.6,0.5],[800,410,214,0.4,0.7]]},
  {"kind":"contact","name":"握点","first":24,"tolerance":1,"samples":[[31,60,31,60],[32,60,32,60],[33,60,33,60]]},
  {"kind":"clearance","name":"右鞋底","first":32,"tolerance":0.1,"samples":[[2.7],[0.6],[0]]}
]}
```

**下阶**。支撑期用 `contact` 比较受力点和固定踏面。另用 `clearance` 检查摆动腿与支撑腿。把脚跟、前掌和翘起的鞋尖按当帧姿势变换到楼梯侧面的坐标系，y 向下，扣除相机运动。`tread_clearance` 沿鞋底折线检查每个踏面交界处。踏面按 x 递增传入，区间连续且覆盖鞋底。以下示例中两个端点都悬空，中段却穿入 3 个单位。

```python
from continuity import tread_clearance

sole = [(5, 8), (15, 18)]
treads = [(0, 10, 10), (10, 20, 20)]  # 左界、右界、踏面 y
sample = [tread_clearance(sole, treads)]  # [-3.0]
```

**对位转场**。用 `match` 记录整体推拉和显隐。若两个轮廓需要贴合，在两者确实应重合的连续帧另取两组 `contact`，分别检查屏幕中心和同侧边缘。两组点来自各自的实际绘制变换。直接切或刻意错位时，按[导演笔记](directing.md#逐镜核对动作逻辑)复看视线和去向。

```sh
T="$P/build/continuity.json"
python3 "$S/continuity.py" "$P" --tracks "$T" --report "$P/build/motion-v01.json"
# VIDEO 指向与本次采样对应的本地母片或成片。
python3 "$S/continuity.py" "$P" --tracks "$T" --video "$VIDEO" --clips "$P/build/review-v01"
# 最终校验使用带声音的成片。
python3 "$S/verify.py" "$VIDEO" --project "$P" --tracks "$T" --report "$P/build/final-v01.json"
```

`review` 标出各项偏差最大的一帧、秒数和建议复看原因。默认提示后继续，使用 `--strict` 时有提醒以状态码 2 退出。修正后重新采样，用新目录和报告名复检。`--clips` 为每个区间前后各留约半秒，输出无声原速与半速片段，保留源帧，方便看遮挡和运动。另用原片听声音。

默认角度偏差 `max_angle` 为 30 度，`contact` 的 `tolerance` 为 2 个坐标单位。中心和半径的步长变化阈值 `max_accel`、`max_scale_accel` 为 3 和 2，单帧可见量变化 `max_reveal` 为 0.22，按 48 帧基准折算。`max_gap` 为 0.42，表示新旧内容可见量之和至少为 0.58。持续推近的 `max_pause` 为 0.32 秒，`max_reverse` 为每帧 0.3 个单位。按镜头意图逐条配置。这些是复看起点，不能替代美术或表演判断。

检查结果只覆盖实际提供的采样。`--tracks` 不从 MP4 识别物体，省略时 `verify.py` 明示 `not_sampled`。如拍摄实景或只有视频，按[导演笔记](directing.md#逐镜核对动作逻辑)核对连续帧。

## 局部重渲复查

保留上次确认的母片和生成它的源码。确定改动覆盖哪些分镜 `id`，特别检查同一个绘制函数是否跨过切点。分段缓存要包含实际用到的参数、遮罩和共享依赖。时间线、尺寸和帧率保持一致时，用 [recheck.py](../scripts/recheck.py) 对比两个本地版本。可用无声母片，也可用带声成片。这里只比较画面。

```sh
# 示例使用重庆篇的 steps 镜头。替换为当前 film.json 中的 id。
python3 "$S/recheck.py" "$P" "$BEFORE" "$AFTER" --shot steps \
  --clips "$P/build/cuts-v02" --report "$P/build/recheck-v02.json"
```

- `--shot` 可重复。对照分镜逐帧比较解码后的画面，`differences` 记录各镜头发生变化的帧数和首末帧号。`review` 提示计划外的变化和指定修改却没有变化的镜头。`--strict` 遇到提示返回 2。省略 `--shot` 和 `--clips` 可查整片复现差异。
- `--clips` 在新目录的 `before/` 和 `after/` 中分别导出改动两端的无声原速、半速片段。每个切点前后各约一秒，共用的切点只导出一次。先原速看视线和动作，半速查遮挡和错位，再回到原片听声音。若铺垫更长，另用 `continuity.py --clips` 导出完整轨迹区间。
- 重新压缩也会改变解码像素。出现意外差异时，用相同帧号比较两版编码前的绘图输出，核对跨镜参数和缓存。原始绘图一致时记录为编码差异。只改配乐用 `verify.py --other`。若时间线已改，按对应动作重新对齐，避免把后续所有帧当成误改。

## 对齐与混音

先按乐句编辑曲子，给关键拟音留出空间，完成尾奏，导出与母片等长的音轨。原曲短时重排或续写，不整首硬拉长。以下命令会锁定同一条效果音、分别调音乐总增益，编码一条 AAC 供该版高清与轻量视频共用。只做一个版本时省略 `--b`。用新的输出目录保存每次导出。

```sh
D="$P/exports/v01"
python3 "$S/mix.py" --picture "$P/build/master.mp4" --fx "$P/build/effects.wav" \
  --a "$P/audio/A-edited.wav" --b "$P/audio/B-edited.wav" --lite --out "$D"
python3 "$S/verify.py" "$D/A-1080p48.mp4" --other "$D/B-1080p48.mp4" \
  --project "$P" --report "$D/质检.json"
```

已有两版成片时，只需带 `--other` 和 `--seconds 65 --fps 48` 做同清晰度对比。单片省略 `--other`。报告路径须未占用。媒体工具检查 16:9 或 9:16、H.264、yuv420p、方形像素、无旋转标记、短边 1080 或 720、整数恒定帧率、音画起点与逐帧时间戳、48 kHz AAC 双声道。对比要求两版画面码流相同、解码的声音不同。重新编码的视觉相同影片也可能因码流不同而无法通过此项。

文件名的 `1080p` 与 `720p` 按短边标注，竖版沿用 `A-1080p48.mp4` 和 `A-720p48.mp4`。`mix.json` 记载画幅和编码前电平，`verify.py` 测成片电平。若统一增益无法兼顾峰值和响度，请回到分轨调整动态。`review` 中的黑场、停帧、首尾电平和响度提示都需要人工判断。脚本不能听出电子感或看出手指错位。

## 视频号备料

```sh
python3 "$S/pack.py" --video "$D/B-1080p48.mp4" \
  --profile "$P/build/profile.jpg" --share "$P/build/share.jpg" \
  --title "听见苏州" --seconds 65 --out "$P/待发布-v01"
```

示例里的片名和 B 版只用于演示，按本次选版替换。可选 `--mention "核验过的官方号"` 可重复，`--usage "本次音乐使用范围"` 可记录授权。已指定预约时间才传 `--when "年-月-日 时:分"`，例如格式 `YYYY-MM-DD HH:MM`。默认 `--zone Asia/Shanghai --display-zone Asia/Tokyo`，可自定义。拒绝过去时间及夏令时跳过或重复的时刻。换算不代表已确认平台时区。

横屏和竖屏都可以打包。用 `--poster "$P/build/portrait.jpg"` 可另附 9:16 海报，主页和分享图仍分别传 `--profile` 和 `--share`。输出含一条短边 1080 的 MP4、两张或三张 JPEG、文案、发布核对单、质检 JSON 和 SHA256SUMS。可在输出目录运行 `shasum -a 256 -c SHA256SUMS`。核对单是本地文件。脚本不会操作浏览器、发布、预约或推送 GitHub。

## 自测

在技能目录运行 `python3 -B -m unittest discover -s tests -v`。使用临时目录、合成短音轨和横竖屏测试片，无需任何线上账号。
