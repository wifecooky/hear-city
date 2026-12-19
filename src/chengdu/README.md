# 听见成都 · 黄鹂相寻（手部精修版）

[发行页 v1.13.0](https://github.com/wifecooky/hear-city/releases/tag/v1.13.0) · [17 镜分镜表](storyboard.md) · [剧照](../../docs/chengdu-orioles.jpg) · [视频号封面](#视频号封面) · [握签近景](../../docs/chengdu-grip.jpg) · [Suno 提示词](sources/Suno-Styles.txt) · [取材与制作记录](sources/记录.md)

杜甫草堂里，两只黄鹂隔枝对唱。右边那只忽然飞走了。另一只追到宽窄巷子，错把姑娘举起的糖画当成了同伴。直到人民公园茶社散戏，久违的应答从窗外传来，把它引向锦江。

竖屏 9∶16，84 秒，48 帧/秒，共 4032 帧。两个发行文件共用一条立体声音轨，均无旁白。

## 本地生成

按[仓库的环境说明](../../README.md#本地渲染)准备 Python 3.12、Make、C++17 编译器、FFmpeg 和 ffprobe。字体从 [assets/fonts](../../assets/fonts/) 加载，绘图、拟音编排和校验直接使用[仓库内的脚本](../../skills/hear-city/scripts/)。安装依赖后即可离线运行，无需另装技能。

在仓库根目录执行以下命令，即可从头生成两个分辨率的完整影片。

~~~sh
make chengdu
~~~

默认生成仅含拟音的 `chengdu-orioles-effects-1080p48.mp4` 和 `chengdu-orioles-effects-720p48.mp4`，保存在 `outputs/chengdu/`。默认并行绘制 3 镜，需要减少占用时可运行 `CHENGDU_JOBS=1 make chengdu`。中间文件只写入已被 Git 忽略的 `build/chengdu/`。

### 还原发行版配乐

成片使用 Suno [《听见成都 · 留个座》A](https://suno.com/song/1f58c82f-5484-4053-b443-6f2cd0c3d068)，供个人非商业欣赏。独立原曲未随源码提供。若已获授权，可用同一版原曲复现发行混音。重新提交提示词会产生不同的演奏。

~~~sh
mkdir -p build/chengdu
cp /path/to/Suno-A.m4a build/chengdu/Chengdu-A.m4a
make chengdu-mux   # 已有静音母片时使用，首次制作可直接执行 make chengdu
~~~

原曲长 171.60 秒，SHA-256 为 `537bf9f518a004f8c5a6025b120b76fef2664c7d25e80c8d39ca64f0b0937b76`。[scorecut.py](scorecut.py) 剪出三段音乐，使用 [mix.balance](../../skills/hear-city/scripts/mix.py) 调整配乐和独立拟音的比例。输出为 `chengdu-orioles-1080p48.mp4` 与 `chengdu-orioles-720p48.mp4`。

### 校验下载与本地导出

[SHA256SUMS](https://github.com/wifecooky/hear-city/releases/download/v1.13.0/SHA256SUMS) 用于校验下载的两个发行文件。1080p 直接封装静音母片的视频流。720p 由同一母片缩小后用 6 线程、限码率的 x264 重新压制，相同环境多次导出也可能得到不同的文件校验值。两版共用同一条 AAC 音轨。可以对照 `proof/verify1080.json` 和 `proof/verify720.json` 中的帧数和音频校验值。

### 分步运行

下表中的路径均相对于 `build/chengdu/`。`film.json` 在工作目录里另存一份，重新编排声音不会覆盖源码。

| 命令 | 生成内容 |
| --- | --- |
| `make chengdu-check` | 编译戏台和水面模块，生成分镜、剧照、字形与动作报告。分镜在 `build/分镜.md`，剧照与报告在 `proof/`。 |
| `make chengdu-sound` | [sound.py](sound.py) 在本地合成音效，[cues.py](../../skills/hear-city/scripts/cues.py) 按 [film.json](film.json) 里的 131 次触发生成 `build/effects.wav`。有原曲时另存 `build/music.wav` 和 `build/mix.wav`。 |
| `make chengdu-picture` | [逐镜渲染](render_shots.py) 17 段画面，拼成 `build/master.mp4`，检查帧数和戏台到锦江的转场。 |
| `make chengdu-mux` | 复用静音母片，重做拟音、可选配乐、双分辨率封装和逐帧检查。 |
| `make chengdu` | 完整执行以上制作过程。 |

## 视频号封面

[主页封面](../../docs/chengdu-channels-3x4.jpg) 让两只黄鹂停在月下的柳枝上，画舫从安顺廊桥前驶过。[分享封面](../../docs/chengdu-channels-4x3.jpg) 把第 34.45 秒姑娘举起的糖画鸟和第 74.8 秒的锦江夜景画在一起，让糖鸟和一对黄鹂同框。

在仓库根目录执行 `make chengdu-cover`。[绘制脚本](cover.py) 复用[糖画与人物动作](life.py)、[黄鹂](birds.py)和[锦江夜景](night.py)，只需编译[水面模块](water.cpp)，无需正片或音轨。输出目录为 `outputs/chengdu/`。

| 用途 | 尺寸 | 输出文件 |
| --- | --- | --- |
| 个人主页 | 1080 × 1440，3∶4 | `chengdu-channels-3x4.jpg` |
| 分享卡片 | 1440 × 1080，4∶3 | `chengdu-channels-4x3.jpg` |

## 动作与画面

- [分镜与声音时间表](film.json) 由全片时钟驱动。[画面入口](art.py) 统一使用 900 × 1600 的设计坐标，直接在目标分辨率栅格化。
- [草堂开场](dawn.py) 为两只黄鹂安排两轮对唱，随后一只转身飞走，另一只跳向空位、呼唤、等候。开场的「同伴飞去哪儿了？」与糖画摊前的「是你吗？」彼此呼应。
- [黄鹂](birds.py) 和 [飞羽](remiges.py) 处理蹬枝、拍翼、伸足、触枝缓冲与折翼。[竹林](bamboo.py) 使用同一根竹节的局部坐标控制前掌和咬点。
- [人物](tourist.py) 将[手型](grip.py)分为两类。拇指从远侧按住细竹签，食指和中指从近侧托住，抬手时稍稍收紧。团扇的握柄更粗，四指环握。手背与手腕使用一条连续轮廓，跟随前臂进入袖口。[巷子、糖画及茶社](life.py) 根据脚步推进摄影机。
- [川剧动作](performance.py) 将三套原创脸谱画到三维脸部曲面上，红、青、金三张[脸谱](base.py)分别画有火纹、卷云纹和羽纹，头冠中央用青玉色花饰。这些图案为本片创作。[光照与遮挡](stage.cpp) 在 CPU 上逐三角形计算。两次换脸在第 56.24 秒和 57.77 秒，金脸亮相，演员俯身，镜头切回原来的茶座。
- [戏服](silk.py) 以一张曲面衔接左右两袖和胸前的云肩。肩、肘、腕控制上缘，金边和里衬的动作稍晚，胸前绣两只相对的黄鹂。
- [从戏台到锦江](passage.py) 先在第 46 秒交代团扇和糖鸟的位置。第 58.625 秒回到同一张茶桌，姑娘落扇，窗外有了回应。第 61.28 秒黄鹂蹬离栏杆，第 64.98 秒落到柳枝。等同伴飞来，画面重现茶桌前两只鸟相对的构图。
- [锦江](night.py) 让亮灯的桥和船参与 [倒影计算](water.cpp)，使用同一姿势绘制枝头的鸟与水中影。

## 复核细节

拟音版保留原混音中的音效电平。没有音乐时，静默会更长，整体响度也更低。校验报告可能提示复听响度，参考值 −16 LUFS 对应带配乐的完整混音。

- [字幕检查](typecheck_film.py) 逐字检查实际使用的两套字体。片头“成都·浣花溪”的间隔号由 [city.py](city.py) 绘制，避免毛笔字体缺字。
- [动作检查](audit.py) 核对开场鸟鸣与开喙时刻、脚掌落点、执扇和握签位置、熊猫咬点、起飞与落枝。川剧变脸时，在切换前后的帧替换被袖口遮住的脸谱，检查画面有无差异。
- [手部检查](handcheck.py) 解码 1080p 成片，从第 32 秒到第 37 秒逐帧读取 240 帧，检查手指是否压住竹签、签的两端是否可见、手腕与袖口是否脱开。结果在 `proof/pinch.json`。
- [渲染入口](build.sh) 调用 [verify.py](../../skills/hear-city/scripts/verify.py) 分别解码两版影片，输出 `proof/verify1080.json` 和 `proof/verify720.json`。
