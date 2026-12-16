# 听见苏州 · 行舟入画

一把素绢扇串起平江河与夏日园林。姑娘画了荷花和石桥，却把桥下的位置空着。她放下扇子，早晨从窗缝里看见的那条船摇进了画里。

[下载正片和 22 秒预览](https://github.com/wifecooky/hear-hangzhou/releases/tag/v1.7.0)　·　[十段分镜与声音时间表](film.json)　·　[配乐 Prompt](../../README.md#苏州配乐-prompt)　·　[视频号封面](../../README.md#苏州视频号封面)

![木窗外的晨舟、平江路上的姑娘、扇面与园窗、荷塘、画扇和暮色中的水巷](../../docs/suzhou-scenes.jpg)

## 从窗缝到扇面

| 成片位置 | 动作设计 | 主要文件 |
| --- | --- | --- |
| 0–11 秒 | 从窗缝就能看见远船。船头过桥后顺河道转向，船篷逐渐转出侧面。以船身上的支点求出橹叶的入水位置。 | [航线](course.py) · [船与船夫](skiff.py) · [倒影与尾波](canal.cpp) |
| 11–17 秒 | 支撑脚从脚跟过渡到前掌，临停时步幅收短。掌心托住扇柄，手指从前面扣回，丝穗稍晚才停。 | [步态与腕部](walk.py) |
| 17–35 秒 | 园景先在绢面浮现。镜头从握点算出扇心，扇沿与园窗共用一条连续的推镜轨迹。越过曲桥，蜻蜓落在荷尖。 | [扇窗交接](aperture.py) · [园林](garden_detail.py) |
| 35–49 秒 | 画笔落在绢面上。提扇，让画中的桥拱对上窗外的石桥。 | [分层绘制与合成](art.py) |
| 49–66 秒 | 窗外的船补上扇中的空白，两岸逐窗亮灯，橹声回来。 | [沿河建筑](banks.py) · [水面](water.py) |

画面按 1920 × 1080、48 fps 逐帧绘制，共 3,168 帧。街巷与园林为取景构图而组合。正片采用 H.264 和 48 kHz 双声道 AAC，实测约 −15.98 LUFS、−1.89 dBTP。

## 本地生成

按[仓库环境说明](../../README.md#本地渲染)安装依赖，以下命令从仓库根目录运行。请保留整个仓库。渲染会调用仓库中的 [hear-city 脚本](../../skills/hear-city/scripts/)、共用字体、纸纹和声音处理代码。

```sh
make suzhou-proof        # 生成八个关键画面的拼图 build/suzhou/proof.jpg
make -j 4 suzhou         # 没有配乐时也能生成完整的 1080p 拟音版
make suzhou-verify       # 校验完整影片，将 JSON 报告放在对应的 MP4 旁边
```

[构建规则](targets.mk)将中间文件写入 `build/suzhou/`，将成片写入 `outputs/听见苏州-行舟入画/`。只需画面时用 `make -j 4 suzhou-picture`，只听拟音时用 `make suzhou-audio`。即使本地有配乐，`make suzhou-foley` 也会单独生成带画面的拟音版。该分轨保留混音前的电平，整体响度低于含音乐的成片。

## 视频号封面

从仓库根目录运行 `make suzhou-cover`，两张 JPEG 会写入 `outputs/听见苏州-行舟入画/`。无需先渲染正片或准备配乐。

| 用途与原图 | 尺寸 | 构图 |
| --- | --- | --- |
| [个人主页](../../docs/suzhou-channels-3x4.jpg) | 1080 × 1440 | 取第 60.38 秒的船位，向上留出题字和月亮，向下保留船影。 |
| [分享卡片](../../docs/suzhou-channels-4x3.jpg) | 1440 × 1080 | 取第 60.94 秒的船位，拉宽视野，让桥两侧的灯笼和窗格入画。 |

[cover.py](cover.py) 分别设定两张图的取景和题字位置，调用正片的[河街场景](art.py)、[水面倒影](canal.cpp)和[纸纹与暗角](../afterrain/print.cpp)重新绘制。

## 采样与拟音

[water.wav](../../assets/suzhou/water.wav) 来自 AugustSandberg 的 [Kayaking in calm weather](https://freesound.org/people/AugustSandberg/sounds/509323/)（CC0）。仓库已包含所需的 11 秒单声道片段。如需从[原录音的高音质预览](https://cdn.freesound.org/previews/509/509323_1934171-hq.mp3)重新截取，可在本地运行以下命令。

```sh
ffmpeg -v error -nostdin -i 509323-hq.mp3 -t 11 -ar 48000 -ac 1 -map_metadata -1 -c:a pcm_f32le assets/suzhou/water.wav
```

[foley.py](foley.py) 从 0.235、7.19、9.38 秒三个位置取水声，叠入木轴的撞击、受力和回弹。开头的橹声随船靠近渐强。脚步、鸟声和笔锋另行合成，第一声园鸟在 16.5 秒先于圆窗进入。[sound.py](sound.py) 按分镜的 36 个事件安排时间、声像和音量，输出 `build/suzhou/course.wav` 与 `cue-sheet.json`。

## 配乐与混音

配乐选用 Suno 生成的第二首[《听见苏州 · 一扇姑苏》](https://suno.com/song/22094ac3-1d75-4df2-8d6c-7712f4119e8a)。[suno-styles.txt](suno-styles.txt) 保留实际提交的完整 Styles。用相同提示词再次生成时，曲长和旋律可能变化。

- 有权使用这条 97.8 秒原曲时，可将它放在 `build/suzhou/Suno-B.m4a` 后运行 `make suzhou`。[arrange.py](arrange.py) 将原曲的 0–30.18 秒和 68.56–97.8 秒分别放在画面第 2.49 秒和第 35.68 秒，保留原速与自然尾音。
- 自备配乐可先对齐 66 秒的时间线，再运行 `make suzhou SUZHOU_SCORE=/path/to/score.wav`。此路径会跳过原曲剪辑，输出文件名包含 `custom`。
- [finish.py](finish.py) 调用 [mix.py](../../skills/hear-city/scripts/mix.py) 合成 1080p、720p 和前 22 秒预览。轻量版会重新编码，文件校验值可能随压制过程变化。发行页的 SHA-256 用于校验下载。

[Suno 免费方案](https://help.suno.com/en/articles/9601601)生成的配乐用于个人非商业分享。仓库不单独分发原曲，商业使用请另行取得授权或替换配乐。

## 动作复核

```sh
make suzhou-check
python skills/hear-city/scripts/continuity.py src/suzhou --tracks build/suzhou/previous.json
make -j 4 suzhou-review
```

[五项几何测试](../../tests/test_suzhou.py)核对支撑脚、握点、橹轴与水面、扇窗和过桥空间。[tracks.py](tracks.py) 从同一组绘图函数采样晨舟、岸边跟拍、提扇握点、扇窗和暮舟。第一条命令会严格核对本版轨迹。第二条用旧版的侧移与显隐曲线演示能检出的异常。第三条生成 `build/suzhou/review-*/`，内有各段的原速、半速视频和索引。前景遮挡、手指形状和转场观感仍需结合画面判断。
