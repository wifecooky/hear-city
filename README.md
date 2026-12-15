# 听见杭州 · Hear Hangzhou

**一滴水，能有多响？**

它落在西湖，搭了一程手划船。在龙井村，它泡开一杯春天。穿过拱宸桥时，它还轻声细语。到了钱塘江，终于忍不住喊了一嗓子。

[![听见杭州。夜色中的三潭印月与一轮满月，点击打开精修版下载页](docs/cover.jpg)](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.0.0)

## 看正片

两版都是 44 秒、1920 × 1080、24 帧 / 秒，使用 H.264 视频和 48 kHz AAC 立体声。建议戴上耳机，先听一遍水滴，再看它怎样变成一座城的声音。

| 版本 | 声音设计 | 精修版下载 |
| --- | --- | --- |
| 一滴水版 | 无旁白。旋律、低音、浪涌都从同一滴水出发 | [MP4 · 113.6 MiB](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.0.0/hear-hangzhou-water.mp4) |
| 单人旁白版 | 一位女声以水滴的口吻讲述旅程，配中文字幕 | [MP4 · 112.8 MiB](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.0.0/hear-hangzhou-voice.mp4) |

[听原始水滴 · WAV](assets/drop.wav)　·　[读十句旁白](assets/voice/lines.txt)　·　[下载 SHA-256 校验文件](https://github.com/wifecooky/hear-hangzhou/releases/download/v1.0.0/SHA256SUMS)

## 沿着水声走

![从左上起依次为西湖、龙井村、拱宸桥和钱塘江的正片画面](docs/scenes.jpg)

| 时间 | 镜头 | 可以留意的细节 |
| --- | --- | --- |
| 00–08 秒 | 水滴、西湖 | 第 32 帧，水滴落下。涟漪向外推开，远处的雷峰塔显出来 |
| 08–17 秒 | 曲院风荷、龙井村 | 采茶人拇指和食指合拢，提起茶芽，再把它交到另一只手里 |
| 17–27 秒 | 西湖龙井、拱宸桥 | 一杯茶转入运河。行人上桥、下桥时，着地的脚跟着桥面坡度走 |
| 27–36 秒 | 钱塘江、钱江新城 | 两只白鹭错开振翅，翼尖比腕部慢半拍，然后顺着潮头滑翔 |
| 36–44 秒 | 三潭印月 | 灯影和月色落在水上，片头的涟漪又回来了 |

## 从一滴水到配乐

[音乐脚本](src/music.py)先合成一声 0.85 秒的水滴。把这段声音按不同速度回放，就有了高低不同的音符。取出尾音里的小片段，平滑地交叠，短音就能延展成长音。把水滴起音时的细碎声拉长、叠加，便成了钱塘潮。

[混音脚本](src/soundmix.py)在同一条配乐上制作两个版本。旁白版会在每句话开始前压低配乐，句子结束后再慢慢恢复。字幕时间也从这十段音频中计算。

## 本地渲染

在 macOS Apple Silicon、Python 3.12、Clang 和 FFmpeg 9.0.2 上验证。需要支持 C++17 的编译器、Make、FFmpeg 和 ffprobe，FFmpeg 需包含 `libx264`、`libx264rgb` 与 AAC 编码器。建议留出至少 4 GB 可用空间。

```sh
git clone https://github.com/wifecooky/hear-hangzhou.git
cd hear-hangzhou
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make check
make preview
```

打开 `outputs/` 即可浏览九张关键帧。依赖装好后，渲染全程可以离线完成。运行以下命令导出并检查两支正片。

```sh
make -j 4 render
make verify
```

- `outputs/听见杭州-一滴水版-精修.mp4` 和 `outputs/听见杭州-单人旁白版-精修.mp4` 是最终文件。
- `build/` 存放无损分镜、混音、字幕时间和本地编译的特效库。再次渲染时可复用分镜。内存紧张时可以用 `make -j 2 render`。
- `make check` 检查脚步滑移和茶芽交接位置。`make verify` 解码两版各 1,056 帧，检查音画时长、采样率、首次落水时间、音轨相关性、异常黑帧和停帧。抽帧总览保存在 `build/verify/`。

## 改一处，看看会发生什么

| 想调整 | 源码入口 |
| --- | --- |
| 白鹭振翅、采茶动作、桥上行人 | [film.py](src/film.py) 中的 `wing_pose`、`picker`、`stepfoot` 和 `walker` |
| 水面倒影、纸张颗粒、转场 | [fx.cpp](src/fx.cpp) 中的 `liquid`、`printgrain` 和 `join` |
| 九段分镜的切点与重叠帧 | [build.py](src/build.py) 中的 `T` 和 `pads` |
| 地名、题字、字幕与成片编码 | [finish.py](src/finish.py) 中的 `places`、`typ`、`captions` 和 `encode` |

## 声音与字体

单人旁白使用 `zh-CN-XiaoxiaoNeural` 合成。仓库包含渲染所需的十段单声道 WAV。若想试录新台词，可另行安装 `edge-tts` 后运行 `python src/record.py`。这一步会将 [lines.txt](assets/voice/lines.txt) 中的台词发送给在线语音服务，试听文件保存在 `build/voice-takes/`，不会覆盖原录音。

书法题字使用 [马善政毛笔楷书](assets/fonts/MaShanZheng-OFL.txt)，中文地名和字幕使用 [Noto Serif SC](assets/fonts/NotoSerifSC-OFL.txt)。两款字体随附 SIL Open Font License 1.1。英文小标题优先使用 macOS 自带的 Didot，找不到时使用 Noto Serif SC。不同平台的字形和编码结果可能略有差异。
