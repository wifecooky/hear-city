# 最忆是杭州 · 四季篇（无笛版）

[下载 1080p](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.0/hangzhou-seasons-48fps-1080p.mp4)　·　[下载 720p](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.0/hangzhou-seasons-48fps-720p.mp4)　·　[发行说明 v1.4.0](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.4.0)　·　[返回首页](../../README.md)

72 秒，48 fps，无旁白。开头和结尾是同一片湖面。人在不同的季节回到这里，听到的水声也变了。白居易《忆江南》串起镜头，春天的小河直街和冬天的断桥上都有一把红伞。

![西湖清晨、小河直街、龙井茶园、花港观鱼、曲院风荷、灵隐山月、钱塘江畔、断桥残雪和西湖夜色](../../docs/afterrain-scenes.jpg)

## 画面和声音

当前导出无笛版。钢琴和成对的短弦从西湖清晨一路呼应到月夜。小河直街的旋律沿用伞骨和雨点的节奏，花港观鱼的旋律从低处向上走。撤去竹笛和滑音独奏后，钱塘潮一段由中低音弦乐和鼓组托起。

| 时间 | 看什么 | 听什么 |
| --- | --- | --- |
| 0–5.5 秒 | 清晨的西湖、雷峰塔与手划船 | 一滴水之后，钢琴上行三个音，拨弦回应 |
| 5.5–16.5 秒 | 桂花纹油纸伞、小河直街、拱宸桥 | 伞骨撑开，木头与雨滴按 3＋3＋2 分组 |
| 16.5–24.75 秒 | 龙井茶垄、采茶、注水 | 茶山上的弦乐退下，水声随杯子渐满而升高 |
| 24.75–38 秒 | 花港观鱼、曲院风荷、西溪湿地 | 茶盏碰响，气泡向两侧散开，钢琴先弹一小节，短弦从右侧接入 |
| 38–44 秒 | 灵隐山月、桂花与檐铃 | 低钟之后是檐铃，倒数几下鼓点渐密，入潮前突然收声 |
| 44–55 秒 | 钱塘潮、白鹭、奥体中心与钱江新城 | 春雨的节奏由鼓组和低频重新奏出，烟花的回声略晚于画面 |
| 55–65 秒 | 断桥残雪、三潭印月 | 节拍停下，开头的几个音放慢，红伞再次出现 |
| 65–72 秒 | 再回西湖，月亮从远山上露出来 | 手划船的桨声回来，最后留下一滴水 |

动画以四季回忆为线索，景物、视角与烟花均为艺术化绘制。词句见[《忆江南》原文](https://zh.wikisource.org/wiki/Page%3A%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0586%E5%86%8A.djvu/579)。另参考了[灵隐赏桂](https://ent.people.com.cn/n1/2023/0921/c1012-40082006.html)和[杭州之门的双塔与连廊](https://www.zssia.cn/news/806.html)。

## 本地制作

请下载或克隆整个仓库，按[本地渲染说明](../../README.md#本地渲染)安装依赖，再在仓库根目录运行命令。四季篇会读取共享的绘图函数、字体、[水滴](../../assets/drop.wav)和[乐器合成代码](../beijing/orchestra.py)。

```sh
make afterrain-boards
make afterrain-preview
make -j 4 afterrain
make afterrain-verify
```

前两步可选。[动态分镜](boards.py)以每秒 8 帧预演剪辑，生成 `build/afterrain/check/timing.mp4`。同一目录中的 15 张彩色关键帧供检查构图。渲染正片时，[剪辑时间表](edit.py)指定转场起点，[渲染器](render.py)逐帧计算动作、叠化和光影。水下折射与光晕分别由 [pond.cpp](pond.cpp) 和 [print.cpp](print.cpp) 生成。

[导出脚本](export.py)会在 `outputs/` 下写入以下文件。

| 文件 | 内容 |
| --- | --- |
| `最忆是杭州-无笛版-1080p48.mp4` | 1920 × 1080，48 fps |
| `最忆是杭州-无笛版-720p48.mp4` | 1280 × 720，48 fps |
| `最忆是杭州-无笛版-配乐与拟音.m4a` | 从高清版直接复制的 48 kHz 立体声音轨 |
| `最忆是杭州-封面.jpg` | 西湖晨景与片名 |

发行页提供两个分辨率的 MP4 和 [SHA-256 校验值](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.0/SHA256SUMS)。本地生成后运行 [`make afterrain-verify`](verify.py)，检查两版的 3,456 帧画面、时间戳、音频采样与首尾静音，并比对解码后的两条音轨。

## 单独调整声音

运行 `make afterrain-sound`，在 `build/afterrain/audio/` 中分别试听配乐 `score.wav`、拟音 `foley.wav` 和总混音 `mix.wav`。在 [score.py](score.py) 里，`felt` 模拟钢琴，`silk_pair` 合成两根轻敲的短弦，`answer` 安排它们的应答。雨点、桨声、檐铃和烟花由 `foley` 编排。没有人声或现成歌曲、纪录片音轨采样。

只修改配乐时，重新运行 `make afterrain` 会复用已经渲染的镜头。两个视频共用同一条 AAC 音轨。
