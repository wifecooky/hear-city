# 听见哈尔滨 · 一江冰，一座城

[下载成片和校验值](https://github.com/wifecooky/hear-city/releases/tag/v1.11.0) · [逐镜分镜表](storyboard.md) · [配乐 Prompt](../../README.md#哈尔滨配乐-prompt) · [录音作者与用途](../../README.md#哈尔滨音效素材来源)

两位旅伴从明信片上认出松花江的头冰。晚上，他们在冰雪大世界门口看见那朵红花，又听见远处滑板蹭过冰面。镜头越过他们的肩膀，跟着红手套指向亮起来的滑道。

[游客视角选题](../../skills/hear-city/examples/harbin/游客视角.md)写出这趟旅行值得专程来的理由。[15 镜文旅自审表](../../skills/hear-city/examples/harbin/文旅自审.md)把旅伴的选择、当地体验和转场按秒排在一起。想试着改一镜，可以用[独立的策划文件](../../skills/hear-city/examples/harbin/film.json)按[示例步骤](../../README.md#用哈尔滨篇练习文旅自审)重新生成表格。正片仍使用本目录的 [film.json](film.json)。

## 本地复现

从仓库根目录运行。使用 Python 3.12、[固定版本依赖](../../requirements.txt)、Make、FFmpeg（含 libx264、AAC）和 ffprobe。绘图工具、字体、18 份拟音录音都在仓库里，构建过程离线运行。

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
make harbin-check
make harbin
```

- `make harbin-check` 生成每个镜头的中间帧和 43 条运动轨迹检查结果。见 `build/harbin/frame-*.jpg`、`tracks.json` 和 `motion.json`。
- `make harbin-sound` 只生成 `build/harbin/effects.wav`。提供原曲后还会生成剪辑配乐 `score.wav` 和混音 `mix.wav`。
- `make harbin` 包含前两步，逐镜渲染、封装两档视频并检查。默认同时处理 3 个镜头，内存有限时可用 `HARBIN_JOBS=1 make harbin`。
- `make harbin-mux` 保留已有的 `build/harbin/master.mp4`，重新生成声音并封装两档视频。改过画面或时间线时请运行 `make harbin`。

生成结果在 `outputs/harbin/`。1080p 和 720p 均为 72 秒、48 帧/秒，H.264，AAC 48 kHz 双声道。每个视频对应的质检报告在 `build/harbin/`。不同平台和编码器版本可能产生不同字节，发行页校验值用于核对下载文件。

### 视频号封面

安装 Python 依赖后，从仓库根目录运行 `make harbin-cover` 即可生成[两张封面](../../README.md#哈尔滨视频号封面)，无需渲染正片。[封面脚本](cover.py)把[入园时举起红手套的动作](lookout.py)放到片尾的[冰塔与摩天轮](icecity.py)前，两种画幅分别安排人物、烟花和片名的位置。

- [个人主页 · 1080 × 1440](../../docs/harbin-channels-3x4.jpg) 保存在 `outputs/harbin/harbin-channels-3x4.jpg`。
- [分享卡片 · 1440 × 1080](../../docs/harbin-channels-4x3.jpg) 保存在 `outputs/harbin/harbin-channels-4x3.jpg`。

### 不带配乐的版本

默认输出 `harbin-ice-effects-1080p48.mp4` 和 `harbin-ice-effects-720p48.mp4`，保留整片画面和独立拟音。拟音沿用混音时的电平，约 −24.75 LUFS，单听时质检报告会提示复听响度。可在 17 秒听掰油炸糕的脆响，20 秒听鸽群起飞，43 秒听第一辆滑板由远及近。

### 带配乐的版本

发行版剪自 Suno [《听见成都 · 留个座》A](https://suno.com/song/1f58c82f-5484-4053-b443-6f2cd0c3d068)，供个人非商业欣赏。独立原曲不随仓库分发。有权使用这份原曲时，将它放到 `build/harbin/Chengdu-A.m4a`。如已生成母片，运行 `make harbin-mux` 即可得到 `harbin-ice-1080p48.mp4` 和 `harbin-ice-720p48.mp4`。原曲需包含第 168.43 秒，提示词中写的时长是创作目标。

[配乐剪辑](score.py)保留了四个原曲入点和各段音量曲线。[拟音](foley.py)先生成两个版本，以便[混音](sound.py)只在 42.78 至 49.65 秒间替换入园段。弦乐退下，第二次看见红花时，先听见滑板的声音。

## 从镜头找代码

| 时间 | 内容 | 入口 |
| --- | --- | --- |
| 0–13.5 秒 | 松花江采冰、拉绳、红花退成一张明信片 | [冰面与明信片](harvest.py) · [采冰动作](hauling.py) |
| 13.5–19.5 秒 | 红专街早市、掰油炸糕 | [街景](town.py) · [手指、纸袋与热气](pastry.py) |
| 19.5–33 秒 | 索菲亚广场、中央大街与马迭尔冰棍 | [七只鸽子的起飞和收翼](pigeons.py) · [脚步](walk.py) · [建筑](places.py) |
| 33–43.5 秒 | 索道过江、入园与转头 | [轿厢](cross.py) · [帽子](hats.py) · [入口](festival.py) |
| 43.5–60 秒 | 越肩看滑道、乘滑板出发 | [远景](lookout.py) · [滑行动作](ride.py) · [速度曲线](runner.py) |
| 60–72 秒 | 广场拉远、摩天轮与烟花 | [统一机位](framing_park.py) · [全景](vista.py) · [烟花](pyro.py) |

[时间表](film.json)和[逐帧绘制入口](art.py)共用 48 帧时钟。[渲染器](movie.py)调用仓库内的 [hear-city 绘图脚本](../../skills/hear-city/scripts/)。[运动检查](checks.py)与[遮挡检查](overlap.py)采样动画坐标，覆盖拉绳、脚底支撑、帽子朝向、翼尖与帽顶的间距、滑道接触和建筑相对位置。检查结果不能替代观看成片。

[录音清单](sources/foley.json)包含每个音源的原始页面、授权标注、采样地址、仓库路径和 SHA-256。脚本会核对文件内容和实际用到的编号。三份录音与北京篇共享，其余在 [assets/harbin/field](../../assets/harbin/field/)。
