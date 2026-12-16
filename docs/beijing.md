# 听见北京 · 一声鸽哨

[返回首页](../README.md)　·　[安装依赖](../README.md#本地渲染)　·　[源码](../src/beijing/)　·　[试听鸽哨](beijing-whistle.wav)　·　[封面原图](beijing-cover.jpg)

**[下载飞行精修版 · 1080p · 48 fps](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.3.0/beijing-flight-48fps-1080p.mp4)**　·　[发行说明](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.3.0)　·　[SHA-256](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.3.0/SHA256SUMS)

60 秒，无旁白。开场让鸽哨从画面左边传来，鸽子过了一会儿才出现。到了傍晚，哨声渐弱。在第 52 秒，留意鸽子抓住木栏时的两下轻响。

![从左上起依次为清晨院落、前门电车、故宫角楼、景山俯瞰、什刹海和归巢](beijing-scenes.jpg)

## 先看一个镜头

在仓库根目录执行。检查动作、看静帧或试听声音都可以单独进行。

```sh
make beijing-check
make beijing-preview
make beijing-sound
make build/beijing/48/home.mp4
```

最后一条只渲染归巢这一段，打开 `build/beijing/48/home.mp4` 就能看动作。分镜缓存包含转场，没有音轨。把 `48` 换成 `24` 可以检查同一镜头的常规帧率版本，把 `home` 换成下表中的镜头名可以查看其他段落。

## 分镜时间表

时间从正片开头算起，单位为秒。表中是剪辑切点，叠化会在切点前开始。每个镜头的函数名也用作关键帧和缓存文件名。

| 起点 | 镜头 | 画面与声音 |
| ---: | --- | --- |
| 0.00 | `dawn` | 院落、银杏与晨光。第一声鸽哨在 0.195 秒进入 |
| 3.00 | `shadowpass` | 鸽影扫过红墙，远处的鸽群露出屋脊 |
| 6.21 | `axes` | 越过永定门，竹管音色接过旋律 |
| 10.79 | `qianmen` | 前门大街上，电车铃声穿过人群 |
| 15.79 | `guardians` | 飞鸽从脊兽旁掠过 |
| 20.00 | `palace` | 太和殿前的游客和台阶拉开远近层次 |
| 25.50 | `corner` | 角楼映入水中，水响在左右声道间交替 |
| 29.50 | `overlook` | 从景山俯瞰故宫，鸽群飞过重重屋顶 |
| 36.00 | `lake` | 什刹海的桥上有人走，船桨在桥下入水 |
| 41.50 | `alley` | 自行车穿过胡同，车铃响起 |
| 46.00 | `drum` | 钟鼓楼入暮，三下鼓声之后响起钟声 |
| 50.75 | `home` | 展尾减速、双脚着栏、重心下沉、收翅 |
| 55.00 | `title` | 月亮和灯火衬出片名，最后淡出至 60 秒 |

前四个镜头在 [morning.py](../src/beijing/morning.py)，中间四个在 [imperial.py](../src/beijing/imperial.py)，最后五个在 [evening.py](../src/beijing/evening.py)。[art.py](../src/beijing/art.py) 负责天空、树木和材质，[architecture.py](../src/beijing/architecture.py) 负责城门、殿宇和石阶。

[时间表](../src/beijing/timeline.py)用 24 fps 帧号记录切点 `cut`、转场两侧的帧数 `pad` 和关键帧 `key`。进入镜头的片段从 `cut - pad` 开始，由[渲染器](../src/beijing/render.py)处理与上一镜的衔接。`mode=None` 表示直接切换。48 fps 输出的第 `n` 帧在原时间表的 `n / 2` 处重新绘制，所以两版时长和声音相同。

## 调整动作

- **行走**　[walk.py](../src/beijing/walk.py) 的 `foot` 根据步幅和坡度确定脚跟与脚尖的位置，`pose` 计算膝盖、骨盆和上身的起伏。前门近景、游客与桥上行人分别从 `foreground`、`visitors`、`bridge_visitors` 进入。自行车脚踏与骑手双脚共用 [bike.py](../src/beijing/bike.py) 的曲柄角度。
- **飞行**　[pigeon.py](../src/beijing/pigeon.py) 的 `group` 安排队形，`fly` 让不同鸽子的振翅错开。[wing.py](../src/beijing/wing.py) 的 `geometry` 从肩部推算肘、腕和翼尖，`plumage` 沿骨架排布飞羽。调整翅形时可以对照 `axes` 和 `overlook` 两个镜头。
- **归巢**　[arrival.py](../src/beijing/arrival.py) 中的 `Arrival` 使用镜头内的秒数。第一只脚在 1.25 秒着栏，另一只脚晚 1/24 秒，对应正片的 52.000 和 52.042 秒。`contact` 抵消身体前移与镜头推近造成的位移，`fold` 控制收翅。如果改动落脚时间，一并核对 [foley.py](../src/beijing/foley.py) 中 51.995 和 52.039 秒的两次轻响。

[动作检查](../tests/check_beijing_motion.py)覆盖时间表、脚底滑移、鞋底穿地、翼尖和尾羽间距、两脚固定及收翅进度。无需上一次的成片。

## 分轨试听

运行 `make beijing-sound` 后，在 `build/beijing/audio/` 中可以单听每一层。前三条是加混响和总线处理之前的分轨。

| 文件 | 试听重点 | 修改入口 |
| --- | --- | --- |
| `music.wav` | 2.28 秒的拨弦如何接住哨声，再听电车过后弦乐怎样展开 | [Orchestra.compose](../src/beijing/orchestra.py) |
| `whistles.wav` | 三个共鸣音随气流改变强弱，声像跟随鸽子移动 | [Foley.whistle 与 birds](../src/beijing/foley.py) |
| `foley.wav` | 振翅、电车、划桨、自行车、钟鼓和落脚 | [Foley.details 与 flap](../src/beijing/foley.py) |
| `first-whistle.wav` | 单独调整过音量的开场 3 秒鸽哨 | [stems](../src/beijing/mix.py) |
| `mix.wav` | 48 kHz 立体声总混音，综合响度约 −17.3 LUFS | [mixdown](../src/beijing/mix.py) |

配乐与拟音由[本地合成代码](../src/beijing/synth.py)生成。编曲参考了[央视《故宫》作曲访谈](https://big5.cctv.com/gate/big5/www.cctv.cn/history/20050929/102485.shtml)，没有采样纪录片原声。混音时分别调整三个声部的音量、声像和空间感，让铃声、鼓点和落脚声有各自的位置。

## 导出与校验

v1.3.0 提供 48 fps 正片下载。将 MP4 和 `SHA256SUMS` 保存到同一目录后，在该目录运行 `shasum -a 256 -c SHA256SUMS` 即可校验下载文件。自行渲染也可生成 24 fps 版和两段动作预览。重新编码会影响文件校验值。

```sh
make -j 4 beijing
make beijing-verify
```

完整导出包括下表所有内容。若只想生成一部分，可以选择对应命令。所有成片都在 `outputs/`，三份正片的文件名以 `听见北京-一声鸽哨-60秒飞行精修版-` 开头。

| 命令 | 输出 |
| --- | --- |
| `make -j 4 beijing-24` | 24 fps 正片，后缀为 `1080p.mp4` 和 `720p.mp4`，各 1,440 帧 |
| `make -j 4 beijing-48` | 48 fps 正片，后缀为 `48fps-1080p.mp4`，共 2,880 帧 |
| `make -j 4 beijing-reels` | 先生成两种帧率的正片，再剪出 14 秒行走特写和 12 秒飞行与收翅预览，均为原速 |
| `make beijing-cover` | `听见北京-一声鸽哨-封面.jpg`，对应正片 58.375 秒 |

[导出脚本](../src/beijing/export.py)核对每段帧数后拼接，三份正片复用一次编码的 AAC 音轨。两段预览的剪辑点与裁切位置位于 `WALK_CUTS` 和 `FLIGHT_CUTS`，帧号以各自源视频的帧率计算。

[成片检查](../tests/verify_beijing.py)读取已经导出的五份 MP4，检查逐帧时间戳、时长、异常黑帧与停帧、声音采样数和三版正片的音轨一致性。若更新了画面或声音，需要同步文档示例时再运行 `make beijing-docs`，它会覆盖本页引用的六格分镜、封面和鸽哨试听文件。
