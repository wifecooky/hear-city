# 听见南京 · 一城入书

[燕子归书完整版](https://github.com/wifecooky/hear-city/releases/tag/v1.12.0) · [视频号封面](#视频号封面) · [17 镜分镜表](storyboard.md) · [游客视角](游客视角.md) · [文旅自审](文旅自审.md) · [Suno 原始提示词](sources/Suno-Styles.txt) · [录音清单](sources/foley.json)

《乌衣巷》里的“燕”字飞出了书页，女孩循着它，从渡轮走到秦淮河畔的剪纸摊。她剪下三刀，把路上的江桥、梧桐和塔带回书里。画面将不同地点和行程时间压缩到 76 秒，深秋的墨燕来自诗句。

## 从源码生成影片

在仓库根目录按[公共环境说明](../../README.md#本地渲染)准备 Python 3.12、Make、C++17、FFmpeg 和 ffprobe。依赖版本见 [requirements.txt](../../requirements.txt)。运行时使用仓库里的 [hear-city 脚本](../../skills/hear-city/scripts/)，无需额外安装技能或登录服务。

~~~sh
make nanjing
~~~

默认并行渲染 3 个镜头，可通过 `NANJING_JOBS=2 make nanjing` 降低资源占用。首次运行会编译秦淮河倒影程序，按原时间线逐帧绘制并拼合 17 个镜头，再生成声音、封装和核验。临时文件位于 `build/nanjing/`，输出文件位于 `outputs/nanjing/`。

| 目标 | 结果 |
| --- | --- |
| `make nanjing-check` | 17 张关键帧、28 条动作轨迹、中山码头翼尖间距和归燕遮字检查 |
| `make nanjing-picture` | 从头渲染 3,648 帧，生成静音 `build/nanjing/master.mp4` |
| `make nanjing-sound` | 生成 `effects.wav` 和 `events.json`，有原曲时另存 `score.wav` 与 `mix.wav` |
| `make nanjing-mux` | 复用已有静音母片，重新生成声音并导出两档影片 |
| `make nanjing` | 完整流程，输出 1080p48 和 720p48、校验表及验证报告 |

- **直接运行**会生成 `nanjing-swallow-effects-1080p48.mp4` 和 `nanjing-swallow-effects-720p48.mp4`，含完整拟音，无旁白。
- **复现发行版混音**需要自行提供有权使用的 [《听见南京 · 一城入书》A](https://suno.com/song/b1103316-3e97-4fdb-b4c5-dd3e7469faa7) 原曲，约 194.68 秒的双声道 M4A。将文件放在 `build/nanjing/Nanjing-A.m4a` 后运行 `make nanjing`，已有母片则运行 `make nanjing-mux`。文件名前缀改为 `nanjing-swallow`。原曲不随仓库分发，使用同一提示词重新生成的音乐会有不同的乐句与节奏。
- **检查输出**可在 `outputs/nanjing/` 中运行 `shasum -a 256 -c nanjing-swallow-SHA256SUMS`。独立拟音版对应 `nanjing-swallow-effects-SHA256SUMS`。逐帧时间戳、音轨及动作检查结果保存在 `build/nanjing/*-verify.json`。不同平台的字体栅格化和编码器可能生成不同的文件校验值。

## 视频号封面

在仓库根目录运行 `make nanjing-cover`，即可单独绘制[两张封面](../../README.md#南京视频号封面)。命令会自动编译[秦淮河倒影模块](qinhuai.cpp)，无需正片或配乐。两张 JPEG 写入 `outputs/nanjing/`。

| 用途 | 尺寸 | 输出文件 |
| --- | --- | --- |
| [个人主页](../../docs/nanjing-channels-3x4.jpg) | 1080 × 1440，3∶4 | `nanjing-channels-3x4.jpg` |
| [分享卡片](../../docs/nanjing-channels-4x3.jpg) | 1440 × 1080，4∶3 | `nanjing-channels-4x3.jpg` |

[封面脚本](cover.py) 沿用片尾的“听见南京”题字和“金陵”印章。主页版把[红燕剪纸](paper.py)夹进摊开的[《乌衣巷》诗页](read.py)，画面上方的[燕子](swift.py)正掠过圆月。分享版将题字移到左侧，展开[双龙大照壁](gilding.py)和[画舫的倒影](river.py)。两张图都在各自的画幅上独立绘制。

## 镜头和表演

| 镜头 | 源码和检查 |
| --- | --- |
| 渡江、翻书和上岸 | [镜头调度](art.py)、[渡轮与码头](journey.py)、[书页](read.py)、[翼尖与建筑](pier_check.py) |
| 新街口、梧桐大道、石象路 | [街景](autumn.py)、[树干与行道树](plane.py)、[树冠落叶](canopy.py)、[人物](cast.py)、[头发与五官](traveller.py) |
| 明城墙到乌衣巷 | [远眺](vista.py)、[街巷与门洞](alley.py)、[入檐遮挡](occlusion.py)、[翅膀与尾羽](swift.py) |
| 59.50–63.50 秒 | [持剪](shears.py)将拇指和中指分别定位在上下指环内，食指靠在剪柄上。三次合剪都从纸上的切口反推剪刀位置。 |
| 63.50–70.00 秒 | [剪纸展开](paper.py)后，[墨燕](homeflight.py)从下方留白飞入，收翅落在“燕”字的位置。[轮廓检查](flight_check.py)逐帧比对鸟和已写诗句。 |
| 70.00–76.00 秒 | [双龙大照壁](gilding.py)、[画舫](river.py)、[水面倒影](qinhuai.cpp) |
| 渲染与检查 | [时间线](film.json)、[渲染器](movie.py)、[运动轨迹](motion.py)、[合成与验片](finish.py) |

## 声音和署名

[主 README](../../README.md#南京配乐-prompt) 列出四段配乐的切点和每份录音的原始页面。[film.json](film.json) 中的 music 是策划摘要，实际提交给 Suno 的文字保存在 [Suno-Styles.txt](sources/Suno-Styles.txt)。[score.py](score.py) 在台城翻书处保留上一句弦乐，让降半音的新乐句从 38.53 秒接入，第三剪后恢复原速原调。

[foley.py](foley.py) 校验 8 份 Freesound 录音，再按动作时钟编排 141 个声音事件。`events.json` 的每行依次记录起点、时长、用途、声像和文件名，时间单位为秒。音效提前量包含录音从起始到响度峰值的时间，故合刃的声音起点略早于 60.38、61.39、62.37 秒。

- **汽笛**由 EricBuechel 录制，原作 [ferryhorn.WAV](https://freesound.org/people/EricBuechel/sounds/682496/)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。使用 14.17–17.85 秒片段，调整速度、频带、声像和淡入淡出，混入片头。
- **其他 7 份录音**的原始页面标注 [CC0](https://creativecommons.org/publicdomain/zero/1.0/)。[录音清单](sources/foley.json) 保存原始链接、预览文件链接、处理方式和 SHA-256。翻页与振翅取自[北京篇](../../assets/beijing/field/)，市声取自[哈尔滨篇](../../assets/harbin/field/)，其余录音在[南京目录](../../assets/nanjing/field/)。
- **18 个自制音效**由 [synth.py](synth.py) 合成。沿用重庆早期版本的车轮、车辆、列车、石板脚步、瓷碗和船行声，以及苏州的落墨声。[随机数状态](sources/cue-states.json) 保存了每组开始时的 PCG64 状态，单独渲染南京时也能保留原来的音色。

影片供个人非商业欣赏。字体沿用仓库中的[马善政毛笔楷书](../../assets/fonts/MaShanZheng-OFL.txt)和 [Noto Serif SC](../../assets/fonts/NotoSerifSC-OFL.txt)。
