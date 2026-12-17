# 听见重庆 · 过江精修版

[1080p 原片](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-1080p.mp4) · [720p 与前 28 秒预览](https://github.com/wifecooky/hear-city/releases/tag/v1.8.0) · [分镜和声音事件](film.json) · [Suno Prompt](suno-styles.txt) · [生成参数与剪辑说明](../../README.md#重庆配乐-prompt)

[手机竖屏版与 9∶16 封面](../../README.md#听见重庆--过江竖屏) · [竖屏生成源码和复现命令](portrait/)

![电梯、李子坝单轨、山城巷、灯笼、九宫格火锅、索道车门、过江、洪崖洞和南滨路](../../docs/chongqing-scenes.jpg)

全片 75 秒，共 3,600 帧。按 1600 × 900 的场景坐标逐帧绘制到 1920 × 1080 的画面，以 48 fps 输出 H.264 视频和 48 kHz 双声道 AAC。发布版实测响度 −16.2 LUFS，真峰值 −3.32 dBTP。

## 本地生成

从[仓库根目录准备环境](../../README.md#本地渲染)。保留仓库自带的 [hear-city 脚本](../../skills/hear-city/scripts/)、[字体](../../assets/fonts/)、[噪声函数](../noise.h)和[印刷调色代码](../afterrain/print.cpp)。生成过程无需联网。

```sh
make chongqing-proof     # 12 个画面拼成 build/chongqing/proof.jpg
make -j 4 chongqing      # 生成画面和拟音，本地有配乐时一并混音
make chongqing-verify    # 校验输出目录中的完整影片
```

[构建规则](targets.mk)将中间文件放在 `build/chongqing/`，影片及其 JSON 检查报告写到 `outputs/听见重庆-过江精修版/`。以下三种音频输入任选一种。

| 本地材料 | 命令与结果 |
| --- | --- |
| 无配乐 | `make -j 4 chongqing` 生成 1080p 拟音版。已有音乐文件时也可用 `make chongqing-foley` 单独输出。 |
| 可使用的 [Suno B 原曲](https://suno.com/song/7cadcaca-e898-46c0-95cd-4aadbea6be75) | 将约 74.77 秒的原始录音放到 `build/chongqing/Suno-B.m4a`，再运行 `make -j 4 chongqing`。生成 1080p、720p 和前 28 秒预览。 |
| 自备配乐 | 先将音乐对齐到 75 秒，再用 `make -j 4 chongqing CHONGQING_SCORE=/path/to/score.wav`。此选项优先，跳过原曲专用剪辑。 |

配乐由 Suno Free 生成，成片供个人非商业欣赏。仓库仅包含配乐提示词、剪辑和混音代码。[arrange.py](arrange.py) 保留原速，在片头留出 1 秒，最后 0.73 秒淡出。重新提交相同 Prompt 得到的乐句和时长可能不同。

## 视频号封面

从仓库根目录运行 `make chongqing-cover`。两张 JPEG 写入 `outputs/听见重庆-过江精修版/`，无需先生成母片或配乐。[并排看两张封面](../../README.md#重庆视频号封面)。

| 用途与原图 | 尺寸 | 构图 |
| --- | --- | --- |
| [个人主页](../../docs/chongqing-channels-3x4.jpg) | 1080 × 1440 | 放大红色车厢，题字放在缆绳上方，下方留出游船和落日倒影。 |
| [分享卡片](../../docs/chongqing-channels-4x3.jpg) | 1440 × 1080 | 车厢靠左，桥塔与落日分列右侧，江岸沿画幅铺开。 |

[cover.py](cover.py) 取第 46.31 秒的[索道姿态](passage.py)，为两个画幅分别安排车厢、日落、桥塔、游船和题字的位置。[江面反光](river.cpp)根据各自的岸景重新计算。

## 画面与声音怎样衔接

| 时间 | 关键动作 | 从哪里改 |
| --- | --- | --- |
| 0–16 秒 | 电梯门后露出天桥。单轨的前后转向架分别沿梁取样，两点决定每节车厢的俯仰。 | [街景](streets.py) · [弯梁](railway.py) |
| 16–25.5 秒 | 前脚掌承重时锁在踏面上，后脚跟抬起，脚尖越过边缘。膝盖由髋和踝的位置求出，脚步声按落脚时间放置。 | [关节和落脚时间](traveller.py) · [合成拟音](sound.py) |
| 25.5–36.5 秒 | 灯笼接成锅沿，九格红油分别流动，气泡破裂后留下一圈波纹。蒸汽中间的两道铜隔板对上红色车门。 | [镜头衔接](art.py) · [食材与气泡](hotpot.py) · [油面](liquid.cpp) |
| 36.5–54.25 秒 | 窗内外共用同一片江景。轮组随承载索转动，车厢绕吊点轻摆。俯看水面时先让船底退出画幅。 | [轿厢](passage.py) · [逐帧绘制和俯仰运镜](motion.py) |
| 54.25–75 秒 | 镜头循倒影抬起，檐灯、窗灯和步道依次点亮。游船在切镜前后保持航速和位置。 | [两岸灯火](evening.py) · [实时采样岸景](river.cpp) · [导出](finish.py) |

## 单独生成与检查

- `make chongqing-check` 从[动画函数](tracks.py)逐帧采样 11 组动作与转场，执行严格检查。轨迹在 `build/chongqing/continuity.json`。
- `make -j 4 chongqing-picture` 生成无声母片 `build/chongqing/master.mp4`。`make chongqing-review` 从母片导出原速和半速审片片段。
- `make chongqing-audio` 合成 51 个拟音事件，独立音轨写入 `build/chongqing/effects.wav`。与动作同步生成的时间表写入 `build/chongqing/film.json`，仓库中的 [film.json](film.json) 保留发布版时间表。
- `make chongqing-verify` 检查帧数、时间戳、音轨响度及动作轨迹。不同编码环境可能产生不同码流，下载校验请使用 [Release 的 SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/SHA256SUMS)。

## 取景与空间关系

- 电梯门外的天桥和下方车道借用[魁星楼广场的高差](https://ghzrzyj.cq.gov.cn/bsfw_186/dtfw/mzyt/201912/t20191226_3130461_wap.html)。电梯内外、车道和视角是为分镜设计的合成空间。
- [李子坝](https://www.cq.gov.cn/zjcq/cycq/jplyxl/dsy/dsjp/202608/t20260826_15982335.html)取单轨和建筑的穿越关系。[山城巷](https://zfcxjw.cq.gov.cn/zjzj/tszj/scbd/202211/t20221128_11339455.html)取依坡而下的街巷。小面店、猫和灯笼为原创场景。
- 过江从[长江索道](https://www.cq.gov.cn/zjcq/cycq/jplyxl/dsy/dsjp/202608/t20260826_15982338.html)出发。桥塔、楼间距离和光照经过构图处理。画面转到[嘉陵江畔的洪崖洞](https://whlyw.cq.gov.cn/zjwl/yzq/jqjd_1/202203/t20220304_10463056.html)时已经换了机位。最后回到[南滨路的夜景视角](https://cgj.cq.gov.cn/zwxx_173/bmdt/mtkd/202301/t20230120_11529680.html)，用游船的位置和航向衔接两处江岸。
