[![听见千岛湖。水面上白鹭飞过红帆，水面下鱼群穿过狮城牌坊。点击查看清音版](docs/qiandao-banner.jpg)](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.1.0)

<p align="center">
  <strong>千岛湖 · 60 秒</strong>　<a href="https://github.com/wifecooky/hear-hangzhou/releases/download/v1.1.0/qiandao-clear-1080p.mp4">清音版 1080p</a>　·　<a href="https://github.com/wifecooky/hear-hangzhou/releases/download/v1.1.0/qiandao-clear-720p.mp4">轻量 720p</a><br>
  <strong>杭州 · 44 秒</strong>　<a href="https://github.com/wifecooky/hear-hangzhou/releases/download/v1.0.0/hear-hangzhou-water.mp4">一滴水版</a>　·　<a href="https://github.com/wifecooky/hear-hangzhou/releases/download/v1.0.0/hear-hangzhou-voice.mp4">单人旁白版</a>
</p>

# 听见杭州 · Hear Hangzhou

[听一滴水](assets/drop.wav)，只要 0.85 秒。把它的尾音拉长，再变换音高，就能听到两部动画里熟悉的旋律。

[本地渲染](#本地渲染)　·　[千岛湖源码](src/qiandao/)　·　[杭州源码](src/)　·　[视频号封面](#视频号封面)　·　[千岛湖横版](docs/qiandao-cover.jpg)　·　[杭州封面](docs/cover.jpg)

## 听见千岛湖 · 水下狮城篇

开头先留一刻安静。到第 32 帧，水滴碰到湖面，第一声才响起。全片无旁白，高清版和轻量版共用同一条 48 kHz 立体声清音音轨。

| 时间 | 跟着水滴看 |
| --- | --- |
| 0–15 秒 | 从梅峰俯瞰群岛。游船从眼前开过，镜头跟着船尾的涟漪潜入水下 |
| 15–27 秒 | 一尾银色的鱼穿过石牌坊，狮城的街巷慢慢显现 |
| 27–36 秒 | 水线退去，新安江水电站露出坝顶。水位上升，山谷成湖，山峰成岛 |
| 36–53 秒 | 骑行者掠过树荫，树干后面驶出一艘帆船。白鹭飞向天屿的夕照 |
| 53–60 秒 | 岛上的灯一盏盏亮起。第 58 秒，又听见了开头的水滴 |

水下牌坊和电站的造型参考了[狮城探访记录](https://www.qdhnews.com.cn/content/content_8394726.html)与[电站实景](https://zjnews.zjol.com.cn/202007/t20200709_12122589_1.shtml)。[1959 年蓄水](https://hznews.hangzhou.com.cn/wghz/content/2019-02/15/content_7146919.htm)的过程用程序生成的地形动画示意。

[清音版发行页](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.1.0)　·　[两份 MP4 的 SHA-256 校验值](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.1.0/SHA256SUMS)

### 视频号封面

<p align="center">
  <a href="docs/qiandao-channels-3x4.jpg"><img src="docs/qiandao-channels-3x4.jpg" width="33.75%" alt="视频号个人主页封面，红帆在上，题字居中，狮城牌坊在下"></a>
  <a href="docs/qiandao-channels-4x3.jpg"><img src="docs/qiandao-channels-4x3.jpg" width="60%" alt="视频号分享封面，题字与水下牌坊左右相对，水面上是群岛和红帆"></a>
</p>

<p align="center">
  <a href="docs/qiandao-channels-3x4.jpg">个人主页 · 3∶4 · 1080 × 1440</a>　·　<a href="docs/qiandao-channels-4x3.jpg">分享卡片 · 4∶3 · 1440 × 1080</a>
</p>

两张封面和正片共用一套绘图代码。竖版把题字放在红帆与牌坊之间，横版把题字移到左侧，让鱼群游过石门。点击图片可查看原图，也可以在[封面源码](src/qiandao/cover.py)中调整构图。

## 听见杭州 · 从西湖到钱塘江

[![听见杭州。夜色中的三潭印月与一轮满月，点击查看杭州精修版](docs/cover.jpg)](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.0.0)

一滴水在西湖搭了一程手划船，到龙井村泡开一杯春天。穿过拱宸桥时，它还轻声细语。到了钱塘江，终于忍不住喊了一嗓子。

杭州两版均为 1080p。一滴水版无旁白，单人旁白版由一位女声以水滴的口吻讲述，配有中文字幕。

[读十句旁白](assets/voice/lines.txt)　·　[杭州精修版发行页](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.0.0)　·　[两份 MP4 的 SHA-256 校验值](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.0.0/SHA256SUMS)

<details>
<summary>展开杭州分镜，看看采茶、过桥和白鹭滑翔的动作细节</summary>

![从左上起依次为西湖、龙井村、拱宸桥和钱塘江的正片画面](docs/scenes.jpg)

| 时间 | 镜头 | 可以留意的细节 |
| --- | --- | --- |
| 00–08 秒 | 水滴、西湖 | 第 32 帧，水滴落下。涟漪向外推开，远处的雷峰塔显出来 |
| 08–17 秒 | 曲院风荷、龙井村 | 采茶人拇指和食指合拢，提起茶芽，再把它交到另一只手里 |
| 17–27 秒 | 西湖龙井、拱宸桥 | 一杯茶转入运河。行人上桥、下桥时，着地的脚跟着桥面坡度走 |
| 27–36 秒 | 钱塘江、钱江新城 | 两只白鹭错开振翅，翼尖比腕部慢半拍，然后顺着潮头滑翔 |
| 36–44 秒 | 三潭印月 | 灯影和月色落在水上，片头的涟漪又回来了 |

</details>

## 从一滴水到配乐

千岛湖篇先[分离水滴的共鸣](src/qiandao/drop.py)，再把它写成[旋律与和声](src/qiandao/score.py)。[清音混音](src/qiandao/mix.py)只在画面有动作时点入气泡和车铃，保留水下的回声，去掉了持续的风声与摩擦声。

杭州篇的[音乐脚本](src/music.py)先合成一声 0.85 秒的水滴。把这段声音按不同速度回放，就有了高低不同的音符。取出尾音里的小片段，平滑地交叠，短音就能延展成长音。把水滴起音时的细碎声拉长、叠加，便成了钱塘潮。

[混音脚本](src/soundmix.py)在同一条配乐上制作两个版本。旁白版会在每句话开始前压低配乐，句子结束后再慢慢恢复。字幕时间也从这十段音频中计算。

## 本地渲染

两部动画的正片均为 24 帧 / 秒，采用 H.264 视频和 AAC 立体声。仓库内包含渲染所需的字体与声音素材，装好依赖后可离线渲染。下载成片请用上方的 MP4 链接。

在 macOS Apple Silicon、Python 3.12、Clang 和 FFmpeg 9.0.2 上验证。需要 C++17 编译器、Make、FFmpeg 和 ffprobe，FFmpeg 需包含 `libx264`、`libx264rgb` 与 AAC 编码器。建议留出至少 4 GB 可用空间。

```sh
git clone https://github.com/wifecooky/hear-hangzhou.git
cd hear-hangzhou
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 千岛湖清音版

```sh
make qiandao-preview
make qiandao-cover
make -j 4 qiandao
make qiandao-verify
```

- `make qiandao-preview` 在 `outputs/qiandao/` 下生成 11 张关键帧。
- 单独运行 `make qiandao-cover` 即可在 `outputs/` 生成首页横幅、16∶9 封面和两张视频号封面。个人主页用 `qiandao-channels-3x4.jpg`，分享卡片用 `qiandao-channels-4x3.jpg`。
- 只想听混音可运行 `make qiandao-sound`，打开 `build/qiandao/mix.wav`。
- `make -j 4 qiandao` 从分镜和混音导出 `outputs/听见千岛湖-水下狮城篇-60秒清音版.mp4` 和 `outputs/听见千岛湖-水下狮城篇-清音轻量版.mp4`。
- `make qiandao-verify` 逐帧解码两版各 1,440 帧，检查分辨率、时长、黑帧、停帧、开场静音、两次水滴的时间和两版音轨的一致性。

### 杭州精修版

```sh
make check
make preview
make -j 4 render
make verify
```

- `make check` 检查脚步滑移和茶芽交接位置。`make preview` 在 `outputs/` 生成九张关键帧。
- `make -j 4 render` 在 `outputs/` 导出 `听见杭州-一滴水版-精修.mp4` 和 `听见杭州-单人旁白版-精修.mp4`。
- `make verify` 解码两版各 1,056 帧，检查音画时长、采样率、首次落水时间、音轨相关性、异常黑帧和停帧。抽帧总览在 `build/verify/`。

两部片都会复用 `build/` 中未改动的分镜。内存紧张时可把 `-j 4` 改成 `-j 2`。编译器、字体和编码器会影响本地生成的文件，发行页的 SHA-256 用于核对直接下载的 MP4。

## 源码导览

| 想调整 | 源码入口 |
| --- | --- |
| 千岛湖的鱼群、牌坊、水电站和骑行 | [scenes.py](src/qiandao/scenes.py) 中的 `guide`、`arch`、`headworks` 和 `cyclist` |
| 群岛地形与蓄水过程 | [terrain.cpp](src/qiandao/terrain.cpp) 和 [reservoir.cpp](src/qiandao/reservoir.cpp) |
| 千岛湖的切点、水线和树干转场 | [timeline.py](src/qiandao/timeline.py)、[render.py](src/qiandao/render.py) 和 [transitions.cpp](src/qiandao/transitions.cpp) |
| 千岛湖的横幅、封面和成片导出 | [cover.py](src/qiandao/cover.py) 和 [export.py](src/qiandao/export.py) |
| 白鹭振翅、采茶动作、桥上行人 | [film.py](src/film.py) 中的 `wing_pose`、`picker`、`stepfoot` 和 `walker` |
| 水面倒影、纸张颗粒、转场 | [fx.cpp](src/fx.cpp) 中的 `liquid`、`printgrain` 和 `join` |
| 九段分镜的切点与重叠帧 | [build.py](src/build.py) 中的 `T` 和 `pads` |
| 地名、题字、字幕与成片编码 | [finish.py](src/finish.py) 中的 `places`、`typ`、`captions` 和 `encode` |

## 声音与字体

单人旁白使用 `zh-CN-XiaoxiaoNeural` 合成。仓库包含渲染所需的十段单声道 WAV。若想试录新台词，可另行安装 `edge-tts` 后运行 `python src/record.py`。这一步会将 [lines.txt](assets/voice/lines.txt) 中的台词发送给在线语音服务，试听文件保存在 `build/voice-takes/`，不会覆盖原录音。

书法题字使用 [马善政毛笔楷书](assets/fonts/MaShanZheng-OFL.txt)，中文地名和字幕使用 [Noto Serif SC](assets/fonts/NotoSerifSC-OFL.txt)。两款字体随附 SIL Open Font License 1.1。英文小标题优先使用 macOS 自带的 Didot，找不到时使用 Noto Serif SC。不同平台的字形和编码结果可能略有差异。
