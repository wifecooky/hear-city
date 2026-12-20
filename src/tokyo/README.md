# 听见东京 · 四季漫游

[终审精修版 v1.14.0](https://github.com/wifecooky/hear-city/releases/tag/v1.14.0) · [视频号封面](#视频号封面) · [21 镜分镜表](storyboard.md) · [Suno 提示词](sources/Tokyo-Suno.txt) · [音效出处](sources/foley.json) · [返回系列](../../README.md)

两个朋友用一台相机和一部红手机，替对方留住东京的四季。最后一张，谁也不必站在镜头后面。个人制作的非官方文旅短片，无旁白，72 秒，1920 × 1080，48 帧/秒。

[![隅田川的第二次快门](../../docs/tokyo-four-seasons.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.14.0)

## 在本地生成

从[仓库根目录](../../README.md#本地渲染)安装 Python 依赖，准备好 Make、FFmpeg 和 ffprobe。东京篇使用仓库里的 `skills/hear-city/scripts/` 及其他城市的通用拟音函数，需保留仓库目录结构。画面和拟音都可以离线重建。

~~~sh
make tokyo-check      # 21 张镜头检查图、录音校验、动作和声音对时
make tokyo-picture    # 生成 21 段视频并拼接为 build/tokyo/master.mp4
make tokyo-sound      # 生成拟音，存在本地 Suno 原曲时同时生成配乐和混音
make tokyo            # 一次完成上述工作并导出两种分辨率
make tokyo-mux        # 保留已有 master.mp4，只重做声音、封装和校验
~~~

运行 `make tokyo` 即可完成全流程。默认同时渲染 3 个镜头，可用 `TOKYO_JOBS=2 make tokyo` 降低并发。运行时生成的文件只写入 `build/tokyo/` 和 `outputs/tokyo/`。

- **只有仓库源码时**，导出 `tokyo-four-seasons-foley-1080p48.mp4` 和 `tokyo-four-seasons-foley-720p48.mp4`。独立拟音保留混音前的电平，平均响度较低。
- **复现发行版时**，将有使用权限且保留原曲编号的 [Suno B 版](https://suno.com/song/095879d2-e74a-4671-b440-a27d2f940a69)放在 `build/tokyo/Tokyo-B.m4a`，运行 `make tokyo`，或在已有母片时运行 `make tokyo-mux`。成片名去掉 `-foley` 后缀。该目录由 Git 忽略。原曲长 173.72 秒，SHA-256 为 `7105b743d224ec874695c2f47a88c44427f5bd38f0d85bdc3ad860934fcead97`。

## 视频号封面

主页封面把春、夏、秋三张旅行照片排在冬夜合影前。分享卡片选了夏天的第二次快门，金鱼从檐下的风铃游到了女孩的团扇上。

| 个人主页 · 3∶4 · 1080 × 1440 | 分享卡片 · 4∶3 · 1440 × 1080 |
| :---: | :---: |
| [<img src="../../docs/tokyo-channels-3x4.jpg" width="216" alt="东京塔和六本木灯海下，两位朋友靠在一起合影，前面排着目黑川、隅田川和神宫外苑的三张照片">](../../docs/tokyo-channels-3x4.jpg) | [<img src="../../docs/tokyo-channels-4x3.jpg" width="384" alt="隅田川花火在晴空塔旁绽放，身穿红色浴衣的女孩手持金鱼团扇">](../../docs/tokyo-channels-4x3.jpg) |

在仓库根目录运行 `make tokyo-cover` 即可单独生成两张 JPEG。[cover.py](cover.py) 使用片中的人物、风景和题字字体，按两种画幅分别绘制，无需正片或原曲。输出文件为 `outputs/tokyo/tokyo-channels-3x4.jpg` 和 `outputs/tokyo/tokyo-channels-4x3.jpg`。

## 画面如何生成

[film.json](film.json) 记录每个镜头的旅行地点、动作和时长。[sequence.py](sequence.py) 把全片时间换算成各段的绘制时间。[movie.py](movie.py) 逐帧调用 [art.py](art.py)，以 1600 × 900 为构图坐标，在 1920 × 1080 画布上绘制 3,456 帧。改动镜头长度时需同步调整切点、拟音与检查区间。

| 季节 | 镜头和实现 |
| --- | --- |
| 春 | [千鸟渊](moat.py)用同一套船桨位置计算桨叶与入水波纹。水面的船、人和倒影共用时间。[目黑川](blossom.py)的落花带出第一声快门。 |
| 夏 | [雷门与人形烧](asakusa.py)的题字由[字形轮廓](lettering.py)绘出。[枝叶](kaede.py)避开晴空塔，[风铃](sumida.py)从暮色过渡到[花火](sparks.py)。 |
| 秋 | [涩谷路口](crossing.py)的人流按方向、步幅和速度分布。[银座线](orange.py)的车厢穿过前后两层拱梁，车身的黄色接到[神宫外苑的银杏](ochre.py)。 |
| 冬 | 从[丸之内站舍](station.py)切到[榉树坂灯海](keyaki.py)。[人物](friends.py)握持手机和相机的手跟随道具。[相册](album.py)揭示朋友拍下的另三个季节，第四张是合影。 |

浅草匾额、灯笼、铜模和木牌使用 [Yuji Syuku Regular](https://github.com/google/fonts/tree/main/ofl/yujisyuku)，随附[原始字体](../../assets/fonts/YujiSyuku-Regular.ttf)与 [SIL OFL 1.1](../../assets/fonts/Yuji-OFL.txt)。中文地名和题签沿用仓库的 Noto Serif SC 与 Ma Shan Zheng。

## 画面和声音如何对齐

[音效出处](sources/foley.json)列出 11 份 Freesound 录音、作者、许可、用途和文件校验值。[合成脚本](samples.py)复用[苏州的水声与木轴](../suzhou/foley.py)，并借助[南京篇整理的合成函数](../nanjing/synth.py)还原重庆早期工程里的脚步、铜模、杯碟和轨道声。铜模用到的[随机数状态](sources/latch-state.json)取自车厢门声之后，让这声短响能单独重建。

[foley.py](foley.py) 渲染 48 kHz 立体声。可以在[声音时间表](sources/sound48.json)里按名称或文件名搜索。每行依次为入点秒数、片段时长、用途、声像和声源。声像为负时偏左，为正时偏右，标为“移动”的轨迹见脚本。`oscillator` 用于升空声与自拍倒数。

- 快门素材含有短暂的机械预响。[check48.py](check48.py) 分别补偿 116 和 115 毫秒，对齐 12.250、29.875、43.125 和 66.000 秒的曝光时刻。
- 八束花火的爆响比亮光晚 315、341 或 367 毫秒。每束都有来自两侧的反射声和向外散开的余星。最后一束在第二次快门周围降低音量。
- [soundtrack.py](soundtrack.py) 保留原速，从 B 版取四段乐句，在风铃、脚步和快门等位置降低配乐音量。参见[剪辑与混音记录](sources/music-edit.json)和[原始提示词](sources/Tokyo-Suno.txt)。

## 如何校验

[动作检查结果](proof/geometry48.json)记录了 624 次手腕与握点位置检查、162 帧船桨运动、五次木屐落地、四次快门和八束花火的时间差。[导出脚本](finish.py)核对母片视频流与两版解码音轨，检查帧数、时长、响度和峰值。

在渲染本片的环境中，用干净的仓库副本和原曲重建的 1080p 文件与发行版逐字节一致。720p 使用六线程限码率 x264 重新压制，重复导出的文件校验值可能变化。两版共用同一条 AAC 音轨。核对下载的原始文件请使用发行页的 [SHA256SUMS](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/SHA256SUMS) 和[发行文件记录](proof/release.json)。

~~~sh
# 将两份 MP4 和 SHA256SUMS 下载到同一目录后，在该目录运行
shasum -a 256 -c SHA256SUMS
~~~
