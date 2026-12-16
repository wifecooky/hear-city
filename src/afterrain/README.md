# 最忆是杭州 · 四季篇（水声精修版）

[首尾试听 · 12.75 秒](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.1/hangzhou-water-preview.mp4)　·　[下载 1080p](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.1/hangzhou-water-48fps-1080p.mp4)　·　[下载 720p](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.1/hangzhou-water-48fps-720p.mp4)　·　[发行说明 v1.4.1](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.4.1)　·　[返回首页](../../README.md)

72 秒，48 fps，无旁白。开头和结尾是同一片湖面。人在不同的季节回到这里，听到的水声也变了。白居易《忆江南》串起镜头，春天的小河直街和冬天的断桥上都有一把红伞。

![西湖清晨、小河直街、龙井茶园、花港观鱼、曲院风荷、灵隐山月、钱塘江畔、断桥残雪和西湖夜色](../../docs/afterrain-scenes.jpg)

## 画面和声音

这次只重做了片头和片尾的西湖水声。清晨的桨声比月夜稍近，三潭印月的远船只留下一点水响。画面和[无笛版 v1.4.0](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.4.0) 一致，第 6 至 60 秒的总混音保留了原版的每个采样。

[水声合成脚本](quiet_lake.py)里的 `blade` 用几组短促的水声模拟桨叶拨水。`lake` 根据[船夫的动作](../film.py)计算桨叶入水最深的时刻。清晨两次划桨约在第 1.14 和 3.41 秒，月夜约在第 66.32 和 68.96 秒。最后一圈月影散开时，没有额外的水滴声。

| 时间 | 看什么 | 听什么 |
| --- | --- | --- |
| 0–5.5 秒 | 清晨的西湖、雷峰塔与手划船 | 水面轻响，钢琴上行三个音，短弦回应 |
| 5.5–16.5 秒 | 桂花纹油纸伞、小河直街、拱宸桥 | 伞骨撑开，木头与雨滴按 3＋3＋2 分组 |
| 16.5–24.75 秒 | 龙井茶垄、采茶、注水 | 茶山上的弦乐退下，水声随杯子渐满而升高 |
| 24.75–38 秒 | 花港观鱼、曲院风荷、西溪湿地 | 茶盏碰响，气泡向两侧散开，钢琴先弹一小节，短弦从右侧接入 |
| 38–44 秒 | 灵隐山月、桂花与檐铃 | 低钟之后是檐铃，倒数几下鼓点渐密，入潮前突然收声 |
| 44–55 秒 | 钱塘潮、白鹭、奥体中心与钱江新城 | 春雨的节奏由鼓组和低频重新奏出，烟花的回声略晚于画面 |
| 55–65 秒 | 断桥残雪、三潭印月 | 节拍停下，开头的几个音放慢，红伞再次出现 |
| 65–72 秒 | 再回西湖，月亮从远山上露出来 | 两次轻柔的桨声过后，只剩琴音慢慢散去 |

动画以四季回忆为线索，景物、视角与烟花均为艺术化绘制。词句见[《忆江南》原文](https://zh.wikisource.org/wiki/Page%3A%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0586%E5%86%8A.djvu/579)。另参考了[灵隐赏桂](https://ent.people.com.cn/n1/2023/0921/c1012-40082006.html)和[杭州之门的双塔与连廊](https://www.zssia.cn/news/806.html)。

## 本地制作

请下载或克隆整个仓库，按[本地渲染说明](../../README.md#本地渲染)安装依赖。以下命令都在仓库根目录运行。四季篇会用到共享的绘图函数、字体、[水滴](../../assets/drop.wav)和[乐器合成代码](../beijing/orchestra.py)。

### 从头渲染

```sh
make -j 4 afterrain-water
make afterrain-water-verify
```

需要先看分镜时，可运行 `make afterrain-boards` 生成每秒 8 帧的[动态分镜](boards.py)，或运行 `make afterrain-preview` 生成 15 张彩色关键帧。文件保存在 `build/afterrain/check/`。渲染时，[剪辑时间表](edit.py)指定转场起点，[渲染器](render.py)逐帧计算动作与叠化。[pond.cpp](pond.cpp) 和 [print.cpp](print.cpp) 分别处理水下折射与光晕。

原来的 `make afterrain` 和 `make afterrain-verify` 仍可单独生成和验证 v1.4.0 无笛版。新版使用不同的文件名，两版可以共存。

### 复用旧版画面

v1.4.1 采用这种方式制作。将 [v1.4.0 高清版](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.0/hangzhou-seasons-48fps-1080p.mp4) 和 [轻量版](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.0/hangzhou-seasons-48fps-720p.mp4) 分别保存为 `outputs/hangzhou-seasons-48fps-1080p.mp4`、`outputs/hangzhou-seasons-48fps-720p.mp4`。

```sh
make afterrain-water-remux
make afterrain-water-verify
```

程序会从源码合成声音，直接复制两份视频的画面，并逐一比较复制前后的视频流校验值。两版共用同一条 48 kHz 立体声 AAC 音轨。

### 输出与校验

| `outputs/` 中的文件 | 内容 |
| --- | --- |
| `最忆是杭州-无笛版-水声精修-1080p48.mp4` | 1920 × 1080，48 fps |
| `最忆是杭州-无笛版-水声精修-720p48.mp4` | 1280 × 720，48 fps |
| `最忆是杭州-首尾水声试听.mp4` | 前 5.25 秒和最后 7.5 秒，接缝处淡入淡出 |
| `最忆是杭州-无笛版-水声精修.m4a` | 从高清版直接复制的音轨，供本地试听 |

发行页提供三份 MP4 和 [SHA-256 校验值](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.4.1/SHA256SUMS)。本地的[验证脚本](verify.py)会解码两份 72 秒正片，检查画面、时间戳、音频采样和首尾静音。[新版验证](quiet_lake.py)还会比对 M4A 音轨，检查试听片段的 612 帧画面和时长。

## 单独调整声音

运行 `make afterrain-water-sound` 后，可以在 `build/afterrain/quiet-lake/` 中分别试听配乐 `score.wav`、拟音 `foley.wav` 和总混音 `mix.wav`。原无笛版分轨使用 `make afterrain-sound` 生成，保存在 `build/afterrain/audio/`。

[score.py](score.py) 中的 `felt` 模拟钢琴，`silk_pair` 合成两根轻敲的短弦，`answer` 安排它们的应答。雨点、檐铃和烟花由 `foley` 编排。新版在混音前替换首尾的水声，保留中段配乐和拟音。影片没有人声，也没有采样现成歌曲或纪录片音轨。
