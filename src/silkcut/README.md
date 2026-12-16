# 最忆是杭州 · 四季篇

72 秒，48 fps，16 个镜头。两版共享画面和独立的立体声拟音。A 以拨弦为主，B 让弦乐在钱塘江上展开。可在[仓库首页](../../README.md#suno-配乐-prompt)查看完整 Prompt，在[试听记录](Suno试听.md)查看原曲链接、参数和授权说明。

## 从春雨到冬雪

| 时间 | 画面与声音 |
| --- | --- |
| 0–5.5 秒 | 西湖船桨划开晨光，水声渐远 |
| 5.5–16.5 秒 | 俯视的红伞转向侧面，孩子踏过雨巷，柳枝掠过石桥 |
| 16.5–24.75 秒 | 龙井村采下两次新芽，音乐压低，听茶水落进杯子 |
| 24.75–38 秒 | 杯沿过渡到鱼池，荷花、芦苇、飞鸟接力 |
| 38–55 秒 | 钟声响起，白鹭掠过钱塘江，潮头接烟花 |
| 55–72 秒 | 断桥又见红伞，月光和桨声带回开头的西湖 |

[picture.py](picture.py) 调度逐帧绘制和景深。[flow.cpp](flow.cpp) 控制转场前后景的显现顺序。[parasol.py](parasol.py) 让伞骨、花纹、水珠和伞穗随同一把伞转动，背景从石板路过渡到小河直街。改伞时需连同紧接着的石桥转场一起重绘。

## 雨巷精修版的视频号封面

[个人主页 · 3∶4](../../docs/hangzhou-channels-3x4.jpg)　·　[分享卡片 · 4∶3](../../docs/hangzhou-channels-4x3.jpg)　·　[系列封面对照](../../README.md#视频号封面)

竖版把雷峰塔放在船的上方，荷花从两角伸入画面。横版拉开湖心亭与雷峰塔的距离，给船桨留出水面。[cover.py](cover.py) 复用正片的西湖绘图代码，分别安排两幅画的题字、印章与景物。

在仓库根目录运行 `make silkcut-cover`，即可生成 `outputs/hangzhou-channels-3x4.jpg` 和 `outputs/hangzhou-channels-4x3.jpg`，无需准备视频或音频。

## 配乐与效果音

- [audition.py](audition.py) 分别处理 A、B 两首曲子。保留速度，压低开头较突出的高音，按绝对时间调节音量，和同一条效果音轨合成。
- [effects.py](effects.py) 沿用上一版的首尾桨声和夜景烟花。重做伞面、茶盏、浅水、振翅和冬雪，檐铃取自放慢的实录铃声。每个效果按画面的绝对时间落位。
- [music.py](music.py)、[players.py](players.py) 和 [mix.py](mix.py) 提供可独立运行的室内乐编曲。选这个版本时，按原音量对齐两条 WAV 分轨，相加可重建总混音。

## 龙井村采茶

[harvest.py](harvest.py) 绘制近处和远处采茶人的捏芽与托叶动作。用拇指和食指之间的接触点反推手腕、肘部位置，让手腕在收回时跟随前臂转动。两次采摘都由枝头同一枚芽转移到指间，再落入掌心。单独修改这段时重绘 `python3 -m silkcut.picture 4 5`，第 5 段包含茶园转茶盏时的画面。

## 从源码生成

依照[仓库说明](../../README.md#本地渲染)安装依赖。以下命令从仓库根目录运行。第一次下载乐器录音需要联网。

```sh
make silkcut-proof
make -j 4 silkcut-picture
make silkcut-audio
```

转场小样保存在 `build/silkcut/review/`。两个清晰度的无声母片位于 `build/silkcut/`，声音分轨位于 `build/silkcut/audio/`。单独改动镜头时，可在 `build/` 运行 `PYTHONPATH=../src python3 -m silkcut.picture 1 2 3` 重绘雨巷，再执行 `PYTHONPATH=../src python3 -m silkcut.export picture` 拼接。

准备好有权使用的原曲后，按[本地重混说明](Suno试听.md#本地重混)放置两份 M4A。以下命令导出正片，逐帧验证时长、时间戳和画面连续性，再检查两版的视频流与各自的混音。

```sh
make silkcut-mux
make silkcut-verify
```

完整构建可使用 `make -j 4 silkcut`。不依赖 Suno 的本地室内乐版用 `make -j 4 silkcut-chamber`。成片保存在 `outputs/`。

## 录音来源

[VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE/tree/440300901dfe9275fd84e0b7763af1f8443ae62e) 采用 CC0 1.0。录音为 Sam Gossner 和 Simon Dalzell，采样剪辑为 Elan Hickler / Soundemote。[samples.py](samples.py) 固定版本并逐个校验大小和 Git 对象哈希，缓存到 `build/silkcut/samples/`。这些录音用于本地室内乐编曲和部分拟音。
