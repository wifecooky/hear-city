# 听见北京 · 等一声鸽哨

[![景山向南望，鸽子停在故宫全景右侧](../../../docs/beijing-postcard.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.10.0)

[下载拟音精修版](https://github.com/wifecooky/hear-city/releases/tag/v1.10.0) · [视频号封面](#视频号封面) · [分镜表](storyboard.md) · [配乐 Prompt](../../../README.md#北京配乐-prompt) · [音效素材来源](../../../README.md#北京音效素材来源)

第一张照片，鸽子挡住了太和殿。第二张，旅人特意等它落进取景框。两张相纸直接取自第 21 秒和第 70 秒的动画场景。全片 80 秒，16 个镜头，横屏，无旁白。

## 本地制作

使用仓库根目录的 [Python 环境与系统依赖](../../../README.md#本地渲染)。在根目录运行以下命令。

```sh
make beijing-postcard-check
make beijing-postcard-sound
make beijing-postcard
```

- 第一条检查后退、举机和落栏的 18 条接触轨迹。两张样帧表在 `build/beijing-postcard/build/board0.jpg` 与 `board1.jpg`，封面在 `outputs/beijing-postcard/`。
- 第二条单独生成声音。打开 `build/beijing-postcard/audio/foley.wav` 听拟音，打开同目录的 `mix.wav` 听本次混音。
- 第三条完成渲染、封装和解码检查，前两条可按需跳过。影片写入 `outputs/beijing-postcard/`。报告在 `build/beijing-postcard/build/verify-48.json` 与 `verify-24.json`。独立拟音的响度低于带配乐的成片。

首次下载仓库就能离线生成有画面和拟音的两个版本。配乐由 Suno 生成，独立原曲不随仓库分发。已取得并可使用下列两首 A 曲时，放到对应位置即可按发行版剪辑。脚本只读取本地文件。

| 来源 | 路径 | 原长 | 提示词 |
| --- | --- | --- | --- |
| [千岛湖 A](https://suno.com/song/ade2e19a-f7c3-4742-94d9-f3f76c2787f8) | `build/lake48/suno/A.m4a` | 58.36 秒 | [Styles](sources/千岛湖-Styles.txt) |
| [杭州 A](https://suno.com/song/0a293f08-bf89-4684-aedb-05d688975629) | `build/silkcut/suno/A.m4a` | 72.40 秒 | [Styles](sources/杭州-Styles.txt) |

两首齐备时，脚本按 [score.py](score.py) 的时间点剪辑，生成文件名带 `foley` 的混音版。缺少任一首时，主片文件名带 `no-music`。另有一份 `effects-only` 文件只保留画面与独立拟音。已有两档无声母片时，运行 `make beijing-postcard-mux` 就能重混和封装。北京专属的[试听提示词](sources/Suno-Styles.txt)另存，未用于发行混音。

本地渲染时，编码器的线程调度和版本可能影响 MP4 字节。发行页的 SHA256SUMS 用于核对直接下载的附件。

## 源码导览

| 环节 | 入口 |
| --- | --- |
| 镜头顺序、时间与转场 | [film.json](film.json) · [shots.py](shots.py) |
| 肩肘腕、相机与围巾 | [traveller.py](traveller.py) |
| 街景、倒退、登山 | [walkabout.py](walkabout.py) |
| 主观取景、落栏、片尾两张相纸 | [album.py](album.py) · [落栏动作](../arrival.py) |
| 采样、声像、剪辑与混音 | [field.py](field.py) · [sync.py](sync.py) · [主要声响时间表](sources/foley.json) |
| 录音和元数据 | [六份 CC0 录音及对应 JSON](../../../assets/beijing/field/) · [水声](../../../assets/suzhou/water.wav) |
| 几何检查、样帧、并行渲染、短片 | [check.py](check.py) · [smoke.py](smoke.py) · [movie.py](movie.py) · [spots.sh](spots.sh) |

[构建脚本](build.sh)从旧北京篇复用建筑、行人、鸽子和拟音工具，从 [hear-city](../../../skills/hear-city/scripts/) 复用分镜编译与验片脚本。80 秒版使用独立的工作目录和时间线。原有的[60 秒飞行精修版](../../../docs/beijing.md)仍由 `make beijing` 生成。

## 视频号封面

从仓库根目录运行 `make beijing-postcard-cover`，即可单独生成[两张视频号封面](../../../README.md#北京视频号封面)。输出目录为 `outputs/beijing-postcard/`，无需下载正片或准备配乐。

| 用途 | 尺寸 | 输出文件 |
| --- | --- | --- |
| [个人主页](../../../docs/beijing-channels-3x4.jpg) | 1080 × 1440，3∶4 | `beijing-channels-3x4.jpg` |
| [分享卡片](../../../docs/beijing-channels-4x3.jpg) | 1440 × 1080，4∶3 | `beijing-channels-4x3.jpg` |

[封面脚本](cover.py) 复用[故宫全景](../imperial.py)和[鸽子落栏动作](../arrival.py)，按两种画幅分别安排远山、宫殿、栏杆和题字。主页封面沿中轴线展开屋脊，分享卡片把鸽子放大到右侧。两张图都用固定机位，保留尾羽上的金色鸽哨。

## 画面取材

故事压缩了地点之间的行程。路牌、栏杆和屋脊按插画构图绘制，鸽子重逢是虚构情节。

- [北京市政府的前门大街报道](https://www.beijing.gov.cn/ywdt/gqrd/202405/t20240529_3697671.html)为开场铛铛车提供依据。
- 屋脊的造型参考[故宫博物院的走兽条目](https://www.dpm.org.cn/lemmas/241413.html)，按远景简化。
- [景山公园介绍](https://japanese.beijing.gov.cn/beijinginfo/culture/beijingtownscape/parks/202401/t20240112_3534168.html)与[景山万春亭向南的视廊](https://csglw.beijing.gov.cn/sy/sycxfw/xxcx/zmxxcx/202504/P020250430532513216929.pdf#page=24)用于选择结尾的观察位置。
- [北京市人民政府公报](https://www.beijing.gov.cn/zhengce/zfgb/lsgb/201905/W020191127390474219974.pdf#page=17)收录北京鸽哨制作技艺。片中的鸽哨声由程序合成，尾羽上的金色哨子随羽毛张合。
