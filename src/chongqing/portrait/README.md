# 听见重庆 · 过江竖屏版

[高清全片 · 1080 × 1920](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/chongqing-river-portrait-48fps-1080x1920.mp4) · [轻量全片 · 720 × 1280](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/chongqing-river-portrait-48fps-720x1280.mp4) · [封面原图](../../../docs/chongqing-portrait-9x16.jpg) · [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/SHA256SUMS)

[<img src="../../../docs/chongqing-portrait-9x16.jpg" width="243" alt="红色索道车厢从日落前经过，桥下游船驶入江面倒影">](../../../docs/chongqing-portrait-9x16.jpg)

全片 75 秒，48 fps，无旁白。沿用[横版分镜和声音事件](../film.json)的时间线，以 900 × 1600 为场景坐标，逐帧绘制 1080 × 1920 画面。轻量版由高清成片缩放，保留全部 3,600 帧和同一条 AAC 音轨。

## 本地生成

按[根目录说明](../../../README.md#本地渲染)准备环境，以下命令均在仓库根目录运行。画面、封面和拟音可以离线生成。

```sh
make chongqing-portrait-cover
make chongqing-portrait-proof
make -j 4 chongqing-portrait
make chongqing-portrait-verify
```

- 封面可独立生成。[poster.py](poster.py) 取第 45.03 秒的车厢姿态，将题字移到缆绳上方，单独安排桥、太阳、游船和倒影。原图为 `outputs/听见重庆-过江竖屏版/chongqing-portrait-9x16.jpg`。
- 预览图在 `build/chongqing/portrait/proof.jpg`。先看 15 幅小图，确认各段取景，再渲染全片。
- [构建规则](targets.mk)在 `build/chongqing/portrait/` 缓存 11 段无声画面，复用[原片的拟音程序](../sound.py)。默认导出两部文件名带 `-foley-` 的 MP4，和封面放在同一目录。

## 沿用发行版声音

使用 [v1.8.0 横版完整 720p](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-720p.mp4) 或 [1080p](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-1080p.mp4) 作为声音来源。以下载到本机的 720p 全片为例，按实际位置修改第一行。

```sh
mix="$HOME/Downloads/chongqing-river-suno-48fps-720p.mp4"
make -j 4 chongqing-portrait CHONGQING_MIX="$mix"
make chongqing-portrait-verify CHONGQING_MIX="$mix"
```

[合成程序](assemble.py)直接复制从零开始、时长 75 秒的 48 kHz 双声道 AAC 音轨。切换音轨时可复用已渲染的画面。带配乐的成片与拟音版分开保存。沿用 [Suno B 配乐与原片剪辑](../../../README.md#重庆配乐-prompt)，供个人非商业欣赏。仓库不分发独立原曲。

## 画面与检查

| 取景 | 生成源码 |
| --- | --- |
| 电梯开门后露出两层街道。跟拍单轨车头，转入梯坎时留足落脚空间。 | [day9.py](day9.py) |
| 灯笼的弧线接到铜锅边缘，热气散开后露出红色车门。 | [supper.py](supper.py) |
| 隔着车窗看楼房退开，索道从桥塔上方经过。洪崖洞切到南滨路时保持游船航向和位置。 | [river9.py](river9.py) |
| 车厢掠过阳台时，每帧取四次曝光样本，减轻近处栏杆闪动。 | [portrait.py](portrait.py) |

[检查程序](check.py)核对两部视频的尺寸、帧数、连续时间戳和音轨 SHA-256，逐帧检查缩略画面的未填充区域与异常暗帧。另检查支撑脚换重、两只鞋底、灯笼接锅沿、单轨、索道和游船共 7 组轨迹。结果写入 `build/chongqing/portrait/verification.json`。下载文件的校验值见发行页，不同编码环境下本地渲染结果可能有差异。
