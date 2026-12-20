# 听见一座城 · Hear City

杭州的[一滴水](assets/drop.wav)、千岛湖的浪花、北京的[一声鸽哨](docs/beijing-whistle.wav)、苏州平江河上的木橹、重庆二十二层的一声到站铃、成都草堂里的一问一答、哈尔滨松花江上的两声凿冰、南京渡轮上的一声汽笛、东京四季里的四次快门。每部动画从一种声音出发。这里收录成片、逐帧绘图源码、拟音、配乐提示词和视频号封面。

**制作下一座城市**　[下载 Skill v2.3.0](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.3.0/hear-city-v2.3.0.zip)　·　[使用方法](#hear-city-使用方法)　·　[东京审片示例](#用东京篇练习审片)　·　[哈尔滨文旅自审](#用哈尔滨篇练习文旅自审)　·　[成都与苏州动作验证](#成都与苏州动作验证)　·　[手机竖屏](#制作手机竖屏版)　·　[全部脚本](skills/hear-city/scripts/)

| 作品 | 时长 | 版本与入口 |
| --- | --- | --- |
| [听见东京 · 四季漫游](#听见东京--四季漫游) | 72 秒 | 终审精修版 · [1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/tokyo-four-seasons-1080p48.mp4) · [720p48](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/tokyo-four-seasons-720p48.mp4) · [封面](#东京视频号封面) · [源码](src/tokyo/) · [配乐](#东京配乐-prompt) · [拟音](#东京音效素材来源) |
| [听见成都 · 黄鹂相寻](#听见成都--黄鹂相寻) | 84 秒 | 手部精修版 · 竖屏 · [1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.13.0/chengdu-orioles-1080p48.mp4) · [720p48](https://github.com/wifecooky/hear-city/releases/download/v1.13.0/chengdu-orioles-720p48.mp4) · [封面](#成都视频号封面) · [源码](src/chengdu/) · [配乐](#成都配乐-prompt) · [拟音](#成都音效素材来源) |
| [听见南京 · 一城入书](#听见南京--一城入书) | 76 秒 | 燕子归书完整版 · [1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.12.0/nanjing-swallow-1080p48.mp4) · [封面](#南京视频号封面) · [源码](src/nanjing/) · [配乐](#南京配乐-prompt) · [拟音](#南京音效素材来源) |
| [听见哈尔滨 · 一江冰，一座城](#听见哈尔滨--一江冰一座城) | 72 秒 | 精修完整版 · [1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.11.0/harbin-ice-1080p48.mp4) · [720p48](https://github.com/wifecooky/hear-city/releases/download/v1.11.0/harbin-ice-720p48.mp4) · [封面](#哈尔滨视频号封面) · [源码](src/harbin/) · [配乐](#哈尔滨配乐-prompt) · [拟音](#哈尔滨音效素材来源) |
| [听见北京 · 等一声鸽哨](#听见北京--等一声鸽哨) | 80 秒 | 拟音精修版 · [18 秒试看](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-foley-18s.mp4) · [1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-foley-1080p48.mp4) · [720p24](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-foley-720p24.mp4) · [封面](#北京视频号封面) · [源码](src/beijing/postcard/) |
| [听见重庆 · 过江竖屏](#听见重庆--过江竖屏) | 75 秒 | 9∶16 · 48 fps · [1080 × 1920](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/chongqing-river-portrait-48fps-1080x1920.mp4) · [720 × 1280](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/chongqing-river-portrait-48fps-720x1280.mp4) · [封面](docs/chongqing-portrait-9x16.jpg) · [源码](src/chongqing/portrait/) |
| [听见重庆 · 过江精修](#听见重庆--过江精修) | 75 秒 | 无旁白 · 48 fps · [前 28 秒](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-preview.mp4) · [1080p](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-1080p.mp4) · [720p](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-720p.mp4) · [源码](src/chongqing/) |
| [听见苏州 · 行舟入画](#听见苏州--行舟入画) | 66 秒 | 无旁白 · 48 fps · [前 22 秒](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/suzhou-fan-suno-48fps-preview.mp4) · [1080p](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/suzhou-fan-suno-48fps-1080p.mp4) · [720p](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/suzhou-fan-suno-48fps-720p.mp4) · [源码](src/suzhou/) |
| [听见千岛湖 · 月夜精修](src/lake48/) | 65 秒 | Suno 双配乐 · 48 fps · [A · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-a-48fps-1080p.mp4) · [B · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-b-48fps-1080p.mp4) · [片尾预览与轻量版](#听见千岛湖--月夜精修) |
| [最忆是杭州](src/silkcut/) | 72 秒 | Suno 双配乐 · 48 fps · [A · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/hangzhou-suno-a-48fps-1080p.mp4) · [B · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/hangzhou-suno-b-48fps-1080p.mp4) · [轻量版与配乐说明](#最忆是杭州--四季篇) |
| [听见北京 · 一声鸽哨](docs/beijing.md) | 60 秒 | 飞行精修版 · 无旁白 · [1080p · 48 fps](https://github.com/wifecooky/hear-city/releases/download/v1.3.0/beijing-flight-48fps-1080p.mp4) |
| [听见千岛湖](docs/qiandao-cover.jpg) | 60 秒 | 水滴拟音版 · [1080p](https://github.com/wifecooky/hear-city/releases/download/v1.2.0/qiandao-foley-1080p.mp4) · [720p](https://github.com/wifecooky/hear-city/releases/download/v1.2.0/qiandao-foley-720p.mp4) |
| 听见千岛湖 | 60 秒 | 清音版 · [1080p](https://github.com/wifecooky/hear-city/releases/download/v1.1.0/qiandao-clear-1080p.mp4) · [720p](https://github.com/wifecooky/hear-city/releases/download/v1.1.0/qiandao-clear-720p.mp4) |
| [听见杭州](docs/cover.jpg) | 44 秒 | 1080p · [一滴水版](https://github.com/wifecooky/hear-city/releases/download/v1.0.0/hear-hangzhou-water.mp4) · [单人旁白版](https://github.com/wifecooky/hear-city/releases/download/v1.0.0/hear-hangzhou-voice.mp4) |

[东京配乐 Prompt](#东京配乐-prompt)　·　[东京音效素材来源](#东京音效素材来源)　·　[成都配乐 Prompt](#成都配乐-prompt)　·　[成都音效素材来源](#成都音效素材来源)　·　[南京配乐 Prompt](#南京配乐-prompt)　·　[南京音效素材来源](#南京音效素材来源)　·　[北京配乐 Prompt](#北京配乐-prompt)　·　[北京音效素材来源](#北京音效素材来源)　·　[视频号封面](#视频号封面)　·　[本地渲染](#本地渲染)　·　[源码导览](#源码导览)　·　[重庆配乐 Prompt](#重庆配乐-prompt)　·　[苏州配乐 Prompt](#苏州配乐-prompt)　·　[千岛湖配乐 Prompt](#千岛湖配乐-prompt)　·　[杭州四季分镜与配乐](src/silkcut/README.md)　·　[北京飞行版分镜与动作](docs/beijing.md)　·　[千岛湖音效设计](#水滴拟音版的音效设计)　·　[声音设计 Prompt](#声音设计-prompt)

## 听见东京 · 四季漫游

[![隅田川夏夜，女孩举起金鱼团扇，取景框里恰好有晴空塔和一朵花火](docs/tokyo-four-seasons.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.14.0)

**终审精修版 · 72 秒 · 横屏 · 48 帧/秒 · 无旁白**　[1920 × 1080](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/tokyo-four-seasons-1080p48.mp4) · [1280 × 720](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/tokyo-four-seasons-720p48.mp4) · [发行页 v1.14.0](https://github.com/wifecooky/hear-city/releases/tag/v1.14.0) · [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/SHA256SUMS)

春天，两个朋友在千鸟渊划船。到了目黑川，拿相机的姑娘等一片樱花落在朋友头发上，按下了快门。夏天，她拍下隅田川的花火。秋天，她们从涩谷坐上黄色的银座线，去神宫外苑看银杏。

冬夜的六本木，朋友把红手机递过来。原来这三个季节里，举着相机的她也一直在朋友的镜头里。**第四张，终于是合照。**

[视频号封面](#东京视频号封面) · [21 镜分镜表](src/tokyo/storyboard.md) · [绘图与声音源码](src/tokyo/) · [本地渲染](#东京四季漫游终审精修版) · [音画同步检查](src/tokyo/proof/geometry48.json) · [用东京篇练习审片](#用东京篇练习审片)

### 东京配乐 Prompt

Suno《听见东京 · 四季合影》，Advanced 模式，模型 `v6-mini`，歌词留空。正片选用 [B 版](https://suno.com/song/095879d2-e74a-4671-b440-a27d2f940a69)。以下是实际提交的英文提示词，时间分段描述的是创作意图。剪辑时从 173.72 秒原曲中取四段乐句，保留原速，让开头的桨声先响。

~~~text
Instrumental through-composed original score for a 72-second hand-drawn Tokyo travel film, two friends photographing each other through four seasons. Acoustic chamber waltz, 120 bpm in 3/4, 48 bars. Intimate, airy, romantic, bright major sixths and ninths. A small three-note motif passed between two players. 0–13s spring rowing under cherry blossoms, soft felt piano and pizzicato cello. 13–21s Asakusa, lilting nylon guitar, a fleeting koto touch, leave air for glass. 21–31s Sumida fireworks, real bowed strings blossom. 31–45s quick Shibuya steps, jazz bass and delicate brushes. 45–56s blue winter lights, luminous warm quartet. 56–62s pull back, guitar answers the opening piano as photos are revealed. 62–68s melody together, one tender resolution. Final chord rings naturally to 72s. No vocals, choir, flute, synth, electronic drums, sound effects or field recordings.
~~~

| 影片入点 | 原曲区间 | 画面 |
| --- | --- | --- |
| 0.43 秒 | 0.00–31.91 秒 | 千鸟渊的船桨、目黑川的落花和隅田川的花火 |
| 30.90 秒 | 85.35–101.82 秒 | 涩谷脚步、银座线与外苑银杏 |
| 46.78 秒 | 136.93–146.74 秒 | 丸之内的暖窗转入六本木的灯海 |
| 55.64 秒 | 155.53–171.89 秒 | 手机里的照片、合影与「再见东京」 |

[原始 Prompt 与 A、B 曲目链接](src/tokyo/sources/Tokyo-Suno.txt) · [剪辑与音量记录](src/tokyo/sources/music-edit.json) · [配乐合成](src/tokyo/soundtrack.py)。本片为个人制作的非官方文旅短片，供非商业分享。仓库保留配乐剪辑方法，Suno 原曲单独保存在本地。

### 东京音效素材来源

全片有 **106 条声音事件**，包含现场录音、合成拟音、回声和余音。下表列出使用的 11 份 [CC0](https://creativecommons.org/publicdomain/zero/1.0/) 录音，其中划桨水声沿用苏州篇的截取片段。浅草寺和涩谷两份录音标明了东京的采录地点，其余声音按画面选配。

| 声音 | 录音作者与 Freesound 编号 | 在片中的处理 |
| --- | --- | --- |
| 机械相机 | [khenshom · 516486](https://freesound.org/people/khenshom/sounds/516486/) | 拨轮与快门分开截取，四次快门分别对齐 12.250、29.875、43.125 和 66.000 秒 |
| 翻纸 | [pierreluclandry · 840192](https://freesound.org/people/pierreluclandry/sounds/840192/) | 花瓣拂过、相纸落定、翻看照片 |
| 近处划桨 | [AugustSandberg · 509323](https://freesound.org/people/AugustSandberg/sounds/509323/) | 取水声叠上木轴摩擦和桨柄轻响 |
| 水面 | [Alex_hears_things · 352356](https://freesound.org/people/Alex_hears_things/sounds/352356/) | 千鸟渊与隅田川用不同片段和声像 |
| 春鸟 | [JazzyBay · 435054](https://freesound.org/people/JazzyBay/sounds/435054/) | 樱枝间的燕子声 |
| 浅草寺 | [Clément_Baudet · 840740](https://freesound.org/people/Cl%C3%A9ment_Baudet/sounds/840740/) | 雷门到五重塔一段的环境声 |
| 滋响 | [Kinoton · 351277](https://freesound.org/people/Kinoton/sounds/351277/) | 剪取煎炸声，配人形烧出模 |
| 玻璃风铃 | [ayustat2001 · 501168](https://freesound.org/people/ayustat2001/sounds/501168/) | 金鱼风铃、冬夜相册与片尾余音 |
| 花火 | [loganzsound · 774236](https://freesound.org/people/loganzsound/sounds/774236/) | 八次绽放分别调整音高和远近，拆出两岸回声与散落的余星 |
| 涩谷路口 | [Heigh-hoo · 31791](https://freesound.org/people/Heigh-hoo/sounds/31791/) | 过街人潮，另取片段铺在冬夜街头 |
| 踩落叶 | [Alex_hears_things · 636833](https://freesound.org/people/Alex_hears_things/sounds/636833/) | 银杏大道的脚步、落叶触桌与相册回忆 |

[苏州篇](src/suzhou/foley.py)的桨声和衣袖声、重庆篇的木屐脚步、铜模、杯碟和列车拟音都由[合成脚本](src/tokyo/samples.py)重建。花火升空声与自拍倒数由程序生成。花火比亮光晚 315–367 毫秒响起，最后一束的余音在快门前收低。

[录音文件、许可和 SHA-256](src/tokyo/sources/foley.json) · [106 条声音时间表](src/tokyo/sources/sound48.json) · [拟音与声像处理](src/tokyo/foley.py)

## 听见成都 · 黄鹂相寻

**手部精修版 · 84 秒 · 9∶16 竖屏 · 48 帧/秒 · 无旁白**　[1080 × 1920](https://github.com/wifecooky/hear-city/releases/download/v1.13.0/chengdu-orioles-1080p48.mp4) · [720 × 1280](https://github.com/wifecooky/hear-city/releases/download/v1.13.0/chengdu-orioles-720p48.mp4) · [发行页 v1.13.0](https://github.com/wifecooky/hear-city/releases/tag/v1.13.0) · [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.13.0/SHA256SUMS)

杜甫草堂的柳枝上，两只黄鹂一唱一和。第三回，右边那根枝条空了。留下的黄鹂循着竹林里的脆响和宽窄巷子的脚步声，竟在一把铜勺下找到了同伴。它连叫两声，那只晶亮的糖鸟一动不动。

姑娘举着糖画到人民公园喝茶、看川剧。最后一声锣响过，她放下团扇，黄鹂又对着糖鸟叫了两声。这回，窗外有了回答。跟它飞过屋檐，就到了华灯初上的锦江。

[![成都十六幅剧照，从草堂对唱、熊猫吃竹和街头糖画，到茶社变脸和锦江重逢](docs/chengdu-orioles.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.13.0)

**看手，也听鸟。** 第 32–37 秒，姑娘用拇指、食指和中指捏住细竹签。到了茶座，四指换成环握扇柄。第 59.68 秒，近处的两声短鸣响起。第 60.56 秒，留意右声道里第一次隔窗传来的应答。

[视频号封面](#成都视频号封面) · [握签近景](docs/chengdu-grip.jpg) · [17 镜分镜表](src/chengdu/storyboard.md) · [画面与声音源码](src/chengdu/) · [本地渲染](#成都黄鹂相寻手部精修版)

### 成都配乐 Prompt

配乐选用 Suno [《听见成都 · 留个座》A 版](https://suno.com/song/1f58c82f-5484-4053-b443-6f2cd0c3d068)。Advanced 模式，v6-mini，Lyrics 留空，Max Mode 关闭，Weirdness 和 Style Influence 各 50，Variety 为 Normal。

<details>
<summary>展开查看 Suno Styles 原文</summary>

~~~text
Original 66-second instrumental travel film miniature, summer in a Chengdu lakeside teahouse. Warm F major, lilting 4/4 at 96 BPM. A curious upward two-note question on bright yangqin, a beat of air, answered by round, woody zhongruan plucks. 0-14s sparse and smiling. 14-29s playful offbeat pizzicato cello, nylon guitar and upright bass in a relaxed acoustic swing, lots of room between attacks. 29-39s a sudden hush then luminous legato chamber strings open out over the lake. 39-49s a brief Sichuan opera flourish, crisp syncopated woodblocks, agile plucked strings, one exhilarating stop. 49-59s return to a small intimate ensemble with the two notes traded between players. 59-66s warm resolved major-sixth chord rings out into stillness. Live players, natural dynamics, airy, inviting, sly delight. No voices, humming, spoken words, flute, synth pads, electronic drums, sound effects or field recordings.
~~~

</details>

提示词写的是最初设想的 **66 秒**。Suno 实际生成了 **171.60 秒**，最终成片为 **84 秒**。从同一首曲子里取三段，让黄鹂先开口，也让观众在锣声散去后听清窗外的回应。[提示词文件](src/chengdu/sources/Suno-Styles.txt) · [剪辑与音量曲线](src/chengdu/scorecut.py)

| 片中时间（秒） | 原曲时间（秒） | 画面与声音 |
| --- | --- | --- |
| 2.38–59.00 | 0.00–56.62 | 两只黄鹂对唱后配乐进入，第三声呼唤时压低音量。川剧最后一锣过后，音乐淡出。 |
| 60.96–66.93 | 148.69–154.66 | 窗外的回答引出拨弦。镜头跟着黄鹂越过屋檐，落枝时拨弦渐弱。 |
| 68.41–84.00 | 156.01–171.60 | 同伴飞回，尾奏伴着安顺廊桥的灯影收住。 |

成片供个人非商业欣赏。仓库保留剪辑和混音程序，独立 Suno 原曲未随源码分发。

### 成都音效素材来源

成都篇的 **23 种音效、131 次触发**全部由 [sound.py](src/chengdu/sound.py) 使用 NumPy、SciPy 在本地合成。采样率 48 kHz，随机种子为 351。没有使用外部音效库、实地录音或鸟鸣采样。黄鹂的问答是为故事设计的两组音型。Suno 只负责配乐。

| 声音 | 次数 | 合成方法和音效名 |
| --- | ---: | --- |
| 黄鹂呼唤、回答与窗外远鸣 | 16 | `ask`、`answer` 用音高滑动、谐波和短延迟做出一问一答。`far-answer` 对应答低通滤波，再叠加延迟。 |
| 拍翼与枝叶 | 29 | `wing0`、`wing1`、`wing2` 对应不同长度的下拍。`flap` 连续拍翼，`leaves` 叠加细碎的滤波噪声。 |
| 啃竹、木栏与脚步 | 24 | `crunch` 用密集的短脉冲表现竹节碎裂。`wood` 和 `step` 分别强调木质共鸣和脚落地的低频。 |
| 盖碗、勺碰碗沿与水声 | 11 | `china`、`tap` 模拟瓷器与轻敲，`lastdrop`、`water`、`hot` 由变调脉冲和分频噪声合成。 |
| 衣袖、团扇、鼓板与锣声 | 46 | `silk` 模拟布料拂动，`drum`、`ban`、`gong` 用衰减振荡合成。锣声与两组自制脉冲响应卷积，得到 `hall0`、`hall1` 两路余响。 |
| 划水与锦江水声 | 5 | `oar` 用低频水声叠加细小的水滴脉冲，随船的位置调整左右声道。 |

[逐镜音效时间、音量、声像和速度](src/chengdu/film.json) · [分轨合成](skills/hear-city/scripts/cues.py) · [取材与声音记录](src/chengdu/sources/记录.md)

## 听见南京 · 一城入书

[![月下的秦淮河上，一艘画舫驶过双龙大照壁，岸边灯影映在水里](docs/nanjing-swallow.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.12.0)

**燕子归书完整版 · 76 秒 · 1920 × 1080 · 48 帧/秒 · 无旁白**　[下载 MP4](https://github.com/wifecooky/hear-city/releases/download/v1.12.0/nanjing-swallow-1080p48.mp4) · [发行页 v1.12.0](https://github.com/wifecooky/hear-city/releases/tag/v1.12.0) · [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.12.0/SHA256SUMS)

渡轮一声汽笛，女孩翻开的《乌衣巷》里少了一个“燕”字。她从中山码头追着燕影上岸，在钟山的梧桐树下踩过落叶，又登上明城墙，把眼前的桥和塔画进书里。到秦淮河边，她接过一把剪刀，发现这一趟南京，刚好能剪进一枚书签。

留意 **60.38、61.39、62.37 秒**的三声合剪。红纸展开，左页留住一座城。右页的燕子收翅落墨，“旧时王谢堂前燕”终于齐了，下一行才浮出“飞入寻常百姓家”。

[视频号封面](#南京视频号封面) · [17 镜分镜表](src/nanjing/storyboard.md) · [游客视角](src/nanjing/游客视角.md) · [文旅自审](src/nanjing/文旅自审.md) · [绘图与混音源码](src/nanjing/) · [本地渲染](#南京燕子归书完整版)

### 南京配乐 Prompt

南京篇使用 Suno 专门生成的 [《听见南京 · 一城入书》A](https://suno.com/song/b1103316-3e97-4fdb-b4c5-dd3e7469faa7)。使用 Advanced 模式、v6-mini，Lyrics 留空。下面是生成时实际填写的 [Styles 原文](src/nanjing/sources/Suno-Styles.txt)。

~~~text
Instrumental only. Original 76-second through-composed orchestral miniature for Nanjing, an autumn travel film. Bright G major, flowing 6/8, dotted quarter 78, a dancing Jiangnan silk-string ensemble with a rich acoustic string orchestra. A four-note rising pipa figure, G A D B, like a swallow taking flight from an open book. Sparse at first over resonant cello, into a nimble pizzicato walking rhythm. At 16s sun bursts through golden plane trees in a soaring legato violin melody. Broaden over rolling yangqin and bowed bass for the city wall and lake. Around 40s a hush, then a graceful guzheng and viola dialogue across the Qinhuai River at dusk. At 56s leave space between three clipped plucks for cutting red paper. At 63s the opening figure returns triumphantly in full strings, warm resolved cadence around 72s and natural concert hall decay. Joy, wonder, real musicians. No vocals, speech, choir, flutes, synth, drums, sound effects or trailer hits.
~~~

原曲约 194.68 秒。按实际乐句选取四段，时间以秒计，交叠处包含淡入淡出。[配乐剪辑源码](src/nanjing/score.py) · [混音源码](src/nanjing/sound.py)

| 原曲选段（约） | 片中起点 | 画面和声音 |
| --- | --- | --- |
| 0.00–19.88 | 1.60 | 先听汽笛和江水，再让拨弦跟着燕子飞出书页。 |
| 39.18–60.89 | 18.15 | 弦乐穿过梧桐树冠，延续到台城翻书。 |
| 148.80–167.76 | 38.53 | 38.53–39.86 秒两段弦乐交接。新乐句降半音，陪女孩过文德桥、入乌衣巷。 |
| 180.36–194.67 | 62.57 | 第三剪后恢复原速原调，红纸展开。片名出现，弦乐渐弱，留下船尾水声。 |

成片供个人非商业欣赏。独立 Suno 原曲未随仓库分发，缺少原曲也能离线生成全片画面与拟音。

### 南京音效素材来源

全片共 141 处拟音和环境声。以下 8 份 Freesound 录音经过选段、变速、滤波和声像处理，配合动画使用，均非南京现场采录。[文件来源与 SHA-256](src/nanjing/sources/foley.json) · [逐声编排](src/nanjing/foley.py)

| 画面与用途 | 原始录音 | 作者 | 授权 |
| --- | --- | --- | --- |
| 片头轮渡的汽笛 | [ferryhorn.WAV](https://freesound.org/people/EricBuechel/sounds/682496/) | EricBuechel | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| 长江、玄武湖和秦淮河的水面与船尾波 | [Gentle small waves lapping on shore.wav](https://freesound.org/people/Alex_hears_things/sounds/352356/) | Alex_hears_things | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| 燕子第一次离开书页时的短鸣 | [Swallows.mp3](https://freesound.org/people/JazzyBay/sounds/435054/) | JazzyBay | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| 出书、过桥、入巷，以及归书时的两次振翅 | [Wing Flap 2.wav](https://freesound.org/people/_stubb/sounds/389633/) | _stubb | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| 翻书、展开剪纸和纸屑落下 | [Turning a page in a book](https://freesound.org/people/pierreluclandry/sounds/840192/) | pierreluclandry | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| 码头、街巷与夜市的人声底色 | [huinan_market_street.wav](https://freesound.org/people/rasfrecci_w_donna/sounds/347020/) | rasfrecci_w_donna | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| 梧桐叶、石象路脚步与收步 | [Footsteps on crunchy leaves.wav](https://freesound.org/people/Alex_hears_things/sounds/636833/) | Alex_hears_things | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| 远处剪刀和持剪近景的三次合刃 | [scissors_cut_4.wav](https://freesound.org/people/StarTowerStudio/sounds/426823/) | StarTowerStudio | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |

片头的 [ferryhorn.WAV](https://freesound.org/people/EricBuechel/sounds/682496/) 由 EricBuechel 录制，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。节选原声 14.17–17.85 秒，以 1.005 倍速播放，加入 115–2290 Hz 带通滤波、淡入淡出和声像移动。视频的 comment 字段也保留了署名与来源。

另有 18 个[程序合成音效](src/nanjing/synth.py)。车轮、车辆、列车、脚步、瓷碗与船行声来自重庆篇的合成程序，落墨声沿用苏州篇的笔刷和木质轻击。燕啼只在出书时响一次。归书时，两下振翅从左向右掠过，约 68.19 秒的落墨声对准“燕”字。

## 听见哈尔滨 · 一江冰，一座城

[![冰塔、雪花摩天轮和烟花映在冰面上，片名《听见哈尔滨》](docs/harbin-ice.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.11.0)

“冰雪大世界，亮灯见！”松花江上，刚出水的头冰系上了红花。镜头一退，原来是旅伴手里的一张明信片。两个人赶红专街早市，掰开一块冒着热气的油炸糕，跟着鸽群逛到中央大街。傍晚坐索道过江，进园又看见那朵红花。这回，远处滑板擦过冰面的声音把他们引上了冰滑梯。

**精修完整版 · 72 秒 · 横屏 · 无旁白**　[1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.11.0/harbin-ice-1080p48.mp4) · [720p48](https://github.com/wifecooky/hear-city/releases/download/v1.11.0/harbin-ice-720p48.mp4) · [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.11.0/SHA256SUMS) · [发行页 v1.11.0](https://github.com/wifecooky/hear-city/releases/tag/v1.11.0)

[15 镜分镜表](src/harbin/storyboard.md) · [游客视角选题](skills/hear-city/examples/harbin/游客视角.md) · [文旅自审示例](skills/hear-city/examples/harbin/文旅自审.md) · [视频号封面](#哈尔滨视频号封面) · [逐帧绘图与混音源码](src/harbin/) · [本地渲染](#哈尔滨精修完整版)

### 哈尔滨配乐 Prompt

发行版使用 Suno [《听见成都 · 留个座》A](https://suno.com/song/1f58c82f-5484-4053-b443-6f2cd0c3d068)，为哈尔滨重新剪成四段。开头先听两声凿冰。入园时弦乐让出一小段空白，滑板声从左边传来，红手套顺着声音指向滑道。[分段剪辑与音量曲线](src/harbin/score.py) · [混音](src/harbin/sound.py)

| 片中时间 | 原曲入点 | 画面 |
| --- | --- | --- |
| 1.82–31.54 秒 | 0 秒 | 头冰出水、早市、白鸽与阳台琴手 |
| 30.87–43.97 秒 | 54.52 秒 | 冰棍轻碰，索道越过松花江 |
| 45.05–67.51 秒 | 100.51 秒 | 远望滑道、出发、滑进冰城夜景 |
| 66.38–72.00 秒 | 162.81 秒 | 烟花、片名和弦乐尾音 |

原曲的 Suno 设置为 Advanced、v6-mini，Lyrics 留空，Max Mode 关闭，Weirdness 和 Style Influence 均为 50，Variety 为 Normal。提示词里的 66 秒是原先的创作目标，实际生成的曲子更长。另为哈尔滨写了一版冬日圆舞曲提示词，生成的[试听 A](https://suno.com/song/331a058e-84aa-4a18-a26e-cf2d74f40dd8) 和[试听 B](https://suno.com/song/aff3849b-e451-4382-81ad-384b1940cf78) 均未用于本次发行。

<details>
<summary>成片配乐 · 成都 A 的 Styles 原文</summary>

[查看提示词文件](src/harbin/sources/Chengdu-A-Styles.txt)

```text
Original 66-second instrumental travel film miniature, summer in a Chengdu lakeside teahouse. Warm F major, lilting 4/4 at 96 BPM. A curious upward two-note question on bright yangqin, a beat of air, answered by round, woody zhongruan plucks. 0-14s sparse and smiling. 14-29s playful offbeat pizzicato cello, nylon guitar and upright bass in a relaxed acoustic swing, lots of room between attacks. 29-39s a sudden hush then luminous legato chamber strings open out over the lake. 39-49s a brief Sichuan opera flourish, crisp syncopated woodblocks, agile plucked strings, one exhilarating stop. 49-59s return to a small intimate ensemble with the two notes traded between players. 59-66s warm resolved major-sixth chord rings out into stillness. Live players, natural dynamics, airy, inviting, sly delight. No voices, humming, spoken words, flute, synth pads, electronic drums, sound effects or field recordings.
```

</details>

<details>
<summary>哈尔滨冬日圆舞曲 · 试听 A、B 的 Styles 原文</summary>

[查看提示词文件](src/harbin/sources/Harbin-Styles.txt)

```text
Original 72-second instrumental for a Harbin winter travel film, buoyant acoustic waltz in D major, 120 bpm in 3/4, 48 bars. Warm human timing, real concert hall, close acoustic details and an expansive, joyful orchestral payoff. Begin sparsely, an open beat for ice cutting, low cello and two dry pizzicato accents. At 0:06 a sparkling three-note glockenspiel call over felt piano. Nimble pizzicato strings bounce through a breakfast market. At 0:21 a street violin takes up the tune, playful and lyrical. At 0:33 soaring bowed strings and harp lift us over a broad, frozen river at sunset. Hush at 0:43. Bring back the three glockenspiel notes at 0:45 as the lights come on. A rush down an ice slide at 0:51 with lively spiccato and rolling strings. At 1:00 a luminous panorama, full melody in warm strings. Land on a generous final chord at 1:09 and let it bloom away for three seconds. No vocals, narration, choir, synths, drum kit, flute, melancholy or sound effects.
```

</details>

成片配乐由 Suno 免费方案生成，供个人非商业欣赏。仓库未附独立原曲。参见 [Suno 免费方案说明](https://help.suno.com/en/articles/9601601)。

### 哈尔滨音效素材来源

下列 18 份录音来自 Freesound，原始页面均标注 [CC0](https://creativecommons.org/publicdomain/zero/1.0/)。这些录音经过剪辑、变速、滤波和声像处理，用于动画拟音。早市、索道和冰雪大世界的环境声均由素材组合而成，未在哈尔滨现场采录。

[逐条来源与文件校验值](src/harbin/sources/foley.json) · [拟音代码](src/harbin/foley.py) · [哈尔滨录音目录](assets/harbin/field/) · [与北京篇共享的录音](assets/beijing/field/)

| 声音 | 录音作者与原始页面 | 片中处理 |
| --- | --- | --- |
| 凿冰 | ecfike · [Ice Hit 1.wav](https://freesound.org/people/ecfike/sounds/177222/) | 两次冰镩落点。另截短促的起音，配给两根冰棍轻碰 |
| 冰裂 | wwstudioswastaken · [ice_cracking_01.flac](https://freesound.org/people/wwstudioswastaken/sounds/624163/) | 叠在凿击下方。加快一段细裂声，配给油炸糕的酥壳 |
| 破冰 | DogOmlet · [Icy Water - Cracking and Break through](https://freesound.org/people/DogOmlet/sounds/209818/) | 放慢冰面破开的水声，接到江上采冰 |
| 近处水花 | morganveilleux · [water splash- small](https://freesound.org/people/morganveilleux/sounds/390005/) | 贴近头冰下沿，接出水动作 |
| 水花尾声 | vero.marengere · [Water Splash in Lake 05.wav](https://freesound.org/people/vero.marengere/sounds/524524/) | 降低速度和亮度，留在右侧 |
| 木滑道、冰滑梯 | ilmari_freesound · [2024-01-01-plastic-toy-sled-pulled-002](https://freesound.org/people/ilmari_freesound/sounds/718116/) | 分段剪出采冰拖动、三辆滑板经过及第一视角的持续摩擦声 |
| 红绸与明信片 | pierreluclandry · [Turning a page in a book](https://freesound.org/people/pierreluclandry/sounds/840192/) | 用翻页声表现轻薄材料的摩擦 |
| 市集与游客 | rasfrecci_w_donna · [huinan_market_street.wav](https://freesound.org/people/rasfrecci_w_donna/sounds/347020/) | 不同片段分别铺在采冰人群、早点摊、老街和入园处 |
| 油锅底声 | Kinoton · [Frying Fat](https://freesound.org/people/Kinoton/sounds/351277/) | 从明信片放下前开始，渐渐靠近摊位 |
| 油锅近声 | colorsCrimsonTears · [Frying](https://freesound.org/people/colorsCrimsonTears/sounds/547519/) | 加一层较短的炸响，接掰糕动作 |
| 雪地脚步 | SoundsLikeYukon · [Two people walking on snow](https://freesound.org/people/SoundsLikeYukon/sounds/721936/) | 按两位旅人的落脚帧分别触发。另取短音补充掰糕与碰冰棍的触感 |
| 鸽群起飞 | 5ro4 · [pigeons flying wings noise.wav](https://freesound.org/people/5ro4/sounds/701283/) | 20.07 秒和 20.94 秒分两次起，声像由左向右 |
| 近处拍翅 | _stubb · [Wing Flap 2.wav](https://freesound.org/people/_stubb/sounds/389633/) | 补四次振翅，另取较轻的气流声配合滑道灯柱掠过 |
| 索道滚轮 | 5ro4 · [cage with wheels rolling.wav](https://freesound.org/people/5ro4/sounds/701274/) | 压低推车声的高频，铺在轿厢下方 |
| 索道机械声 | yottasounds · [rolling cart 002.wav](https://freesound.org/people/yottasounds/sounds/232136/) | 另一组车轮录音放慢后接入，补充低频滚动 |
| 冰上刮擦 | Rehanjo · [Skates on Ice.wav](https://freesound.org/people/Rehanjo/sounds/593623/) | 在滑板经过近处时叠入短促的冰刀声 |
| 滑行减速 | Magdaadga · [Sliding on a frozen asphalt road.wav](https://freesound.org/people/Magdaadga/sounds/420392/) | 用冰面摩擦的尾音接广场全景 |
| 烟花 | loganzsound · [fireworks](https://freesound.org/people/loganzsound/sounds/774236/) | 根据四次绽放的位置分配左右声道，延后主响并补远处回声 |

## 听见北京 · 等一声鸽哨

[![《听见北京》拟音精修版。景山万春亭前，一只带着金色鸽哨的鸽子落在栏杆上，身后是金色的故宫全景。](docs/beijing-postcard.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.10.0)

她想把整座故宫拍进一张照片。退了几步，取景框里还是只有太和殿。一按快门，鸽子又抢了镜。她循着哨声登上景山，终于能拍下全景了。这回，她却放下了相机，等那只鸽子回来。

**拟音精修版 · 80 秒 · 无旁白**　[18 秒试看](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-foley-18s.mp4) · [1080p48](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-foley-1080p48.mp4) · [720p24](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-foley-720p24.mp4) · [单听拟音，带画面](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/beijing-postcard-effects-only-720p24.mp4) · [校验值](https://github.com/wifecooky/hear-city/releases/download/v1.10.0/SHA256SUMS)

18 秒试看保留了铛铛车、第一次抢镜和鸽子落栏后的第二声快门。完整版共 16 个镜头，1080p 版为 48 fps，720p 轻量版为 24 fps。[视频号封面](#北京视频号封面) · [分镜和生成源码](src/beijing/postcard/) · [本地渲染](#北京拟音精修版) · [发行页 v1.10.0](https://github.com/wifecooky/hear-city/releases/tag/v1.10.0) · [另看 60 秒飞行精修版](#听见北京--一声鸽哨)

### 北京配乐 Prompt

成片由两首 Suno 器乐曲剪辑而成，选用[《听见千岛湖 · 山水之间》A](https://suno.com/song/ade2e19a-f7c3-4742-94d9-f3f76c2787f8) 和 [《最忆是杭州 · 四季》A](https://suno.com/song/0a293f08-bf89-4684-aedb-05d688975629)。开头先听见电车，第一次按下快门时音乐暂退。镜头越过红柱，弦乐伴着万千屋顶展开，最后由钢琴收住。

| 成片时间 | 原曲起点 | 画面与声音 |
| --- | --- | --- |
| 1.91–20.84 秒 | 千岛湖 A，0 秒 | 拨弦跟着举机与倒退，在鸽子抢镜前淡出 |
| 25.89–64.75 秒 | 千岛湖 A，17.23 秒 | 飞越屋脊，登上景山，等鸽哨再响 |
| 63.83–79.84 秒 | 杭州 A，56.41 秒 | 大提琴接入钢琴，留出落栏与第二次快门的空间 |

三组提示词均用 Suno Advanced、v6-mini，Lyrics 留空，Weirdness 和 Style Influence 均为 50，关闭 Max Mode 和 Personalize。千岛湖和杭州分别指定 60 秒和 72 秒。北京另以自动时长生成了[试听 A](https://suno.com/song/bfa3788e-d66c-462e-a554-66d8db1a7ced) 和[试听 B](https://suno.com/song/d6f58c7e-406f-422c-8694-ba3d6e3b6591)，这两首未用于发行视频。[提示词文件](src/beijing/postcard/sources/) · [配乐剪辑代码](src/beijing/postcard/score.py)

<details>
<summary>千岛湖 A · 入片配乐 · 展开 Styles 原文</summary>

```text
Instrumental only. A 60-second original acoustic nature documentary score for Qiandao Lake, China. Joyful sense of discovery, clear D major pentatonic, lilting 6/8, breathing tempos. Begin at once with a memorable A D B A F# call on bright plucked Chinese ruan, answered by warm piano. At 5s the camera flies above emerald islands, flowing harp and buoyant cellos. At 14s dive underwater, thin to felt piano and low bowed strings, a gentle echo of a sunken city, curious and luminous. At 25s break into daylight with one deep live drum and an ascending string line. At 34s playful pizzicato and hand percussion for cycling. At 39s unfurl a glorious soaring violin melody over red sails. Breathe at 44s, one expansive golden sunset at 49s. At 54s reprise the opening on soft piano, resolve by 58s with natural decay. Real players and wood. No voices, humming, choir, flutes, dizi, synths, beats, electronic pads, trailer hits, field recordings or effects.
```

</details>
<details>
<summary>杭州 A · 入片尾奏 · 展开 Styles 原文</summary>

```text
Instrumental only, original 72-second acoustic score for a joyful four-season journey through Hangzhou. Luminous G major, Chinese pentatonic melody, a lilting 6/8 boat rhythm, human rubato. Start immediately with a memorable rising four-note D G A B motif on soft upright piano, answered by delicate silk-string pipa and a few pearly yangqin notes. At 6s, playful pizzicato cello and violins skip with the footsteps. Open to sunlit hills at 16s. Thin out to two quiet notes at 21s for tea. At 25s the strings carry a lyrical, expansive summer melody. Take a breath at 38s. One exhilarating orchestral crest from 44 to 55s with live skin drums and sweeping bowed strings. A clean pause as snow falls at 55s. Slower solo piano reprise with warm cello, resolve by 69s and let the room decay. Natural wood, intimate real players. No voices, singing, choir, flutes, dizi, synths, electronic beats, trailer hits, sound effects or field recordings.
```

</details>
<details>
<summary>《听见北京 · 等一声鸽哨》· 试听曲，未入片 · 展开 Styles 原文</summary>

```text
Original instrumental score for an animated autumn travel film in Beijing, about 80 seconds. Warm, playful and full of discovery. Live chamber ensemble with human timing, D major, lilting 4/4 around 96 BPM. A bright plucked liuqin makes a short three-note call and muted pizzicato strings answer. A young traveller backs up to fit the Forbidden City into her camera; a cheeky pigeon steals the picture. Leave little rests for two shutter clicks. A nimble yangqin and soft hand percussion quicken up winding stone steps. Around 48 seconds, pull back the curtain for ONE luminous sweeping major-key string melody with warm cello and acoustic piano as a sea of golden palace roofs opens up. Let the music fall to a hush. Repeat the first three notes tenderly with the full ensemble and resolve to a long warm chord with a quiet natural tail. Breath and room between phrases. No vocals, no choir, no speech, no flute, no synths, no heavy drums, no sound effects.
```

</details>

### 北京音效素材来源

下列七份录音来自 Freesound，均标注为 [CC0](https://creativecommons.org/publicdomain/zero/1.0/)，用来为动画拟音。铛铛车声取自历史电车录音，并非前门现场采录。[新增录音和来源文件](assets/beijing/field/) · [采样剪辑](src/beijing/postcard/field.py) · [拟音时间表](src/beijing/postcard/sources/foley.json)

| 声音 | 录音作者与原始页面 | 片中处理 |
| --- | --- | --- |
| 前门铛铛车 | craigsmith · [G50-01-Trolley Street Scene.wav](https://freesound.org/people/craigsmith/sounds/437592/) | 双铃分别在 0.680 和 1.063 秒响起。另剪车轮声，让它随车向画面右侧靠近。 |
| 老式胶片单反 | khenshom · [Old SLR film camera film advance lever and shutter button click](https://freesound.org/people/khenshom/sounds/516486/) | 第 21 秒和第 70 秒各用同一台相机的一次真实快门，第二次稍轻。 |
| 鸽子扑翼 | 5ro4 · [pigeons flying wings noise.wav](https://freesound.org/people/5ro4/sounds/701283/) | 截取四段短促的翅声，跟随画面里向下拍翼的时刻。 |
| 衣料与扇风 | _stubb · [Wing Flap 2.wav](https://freesound.org/people/_stubb/sounds/389633/) | 用外套抖动的低频补足近景的风声，也用在举机和放下相机时。 |
| 石面脚步 | SecureSubset · [Footsteps - Stone, Rock, Concrete, Cement](https://freesound.org/people/SecureSubset/sounds/813622/) | 从六次落脚中选取片段，按鞋底接地和登阶节奏排列。 |
| 纸页 | pierreluclandry · [Turning a page in a book](https://freesound.org/people/pierreluclandry/sounds/840192/) | 取翻页声的轻擦部分，配合两张相纸先后滑入手记。 |
| 筒子河水声 | AugustSandberg · [Kayaking in calm weather](https://freesound.org/people/AugustSandberg/sounds/509323/) | 沿用[苏州篇水声片段](assets/suzhou/water.wav)，在角楼倒影镜头中分两次进入。 |

[鸽哨与爪尖触木声](src/beijing/foley.py)由程序合成。哨声随飞行方向移动，在鸽子落下前收住。两只脚相隔两帧触木，等翅膀折好后才响起第二声快门。[混音代码](src/beijing/postcard/sync.py)记录了声像、音量和淡入淡出。成片供个人非商业欣赏，仓库不附独立 Suno 原曲。

## 听见重庆 · 过江竖屏

从电梯里看出去，天桥和桥下的街道同时入画。镜头跟着单轨驶出李子坝，沿石阶落到姑娘脚边。等车窗外最后一户人家的阳台退开，红色索道、斜拉桥和游船从上到下排在江面上。

| [竖屏封面原图](docs/chongqing-portrait-9x16.jpg) | 手机观看 · 9∶16 |
| :---: | :--- |
| [<img src="docs/chongqing-portrait-9x16.jpg" width="243" alt="《听见重庆》竖屏封面，红色索道车厢掠过夕阳，桥下游船驶入金色倒影">](docs/chongqing-portrait-9x16.jpg) | **[高清全片 · 1080 × 1920](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/chongqing-river-portrait-48fps-1080x1920.mp4)**　200.2 MiB<br><br>**[轻量全片 · 720 × 1280](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/chongqing-river-portrait-48fps-720x1280.mp4)**　45.8 MiB<br><br>两版均为 75 秒、48 fps、3,600 帧，无旁白。11 段画面按竖屏重新构图，沿用[横版](#听见重庆--过江精修)的 51 个拟音事件和 [Suno B 配乐](#重庆配乐-prompt)，供个人非商业欣赏。<br><br>[生成源码](src/chongqing/portrait/) · [封面绘制](src/chongqing/portrait/poster.py) · [本地渲染](#重庆过江竖屏版)<br>[发行页](https://github.com/wifecooky/hear-city/releases/tag/v1.9.0) · [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.9.0/SHA256SUMS) |

## 视频号封面

每部片子为个人主页和分享卡片分别构图。点击封面可以查看原图。

| 作品与生成源码 | 个人主页 · 3∶4 <br>1080 × 1440 | 分享卡片 · 4∶3 <br>1440 × 1080 |
| :--- | :---: | :---: |
| <a name="杭州视频号封面"></a>**[最忆是杭州](#最忆是杭州--四季篇)**<br>雨巷精修版<br><br>[封面源码](src/silkcut/cover.py)<br>`make silkcut-cover` | [<img src="docs/hangzhou-channels-3x4.jpg" width="216" alt="西湖晨光中，雷峰塔与游船上下呼应，近处荷花初绽">](docs/hangzhou-channels-3x4.jpg) | [<img src="docs/hangzhou-channels-4x3.jpg" width="384" alt="柳枝下的西湖，摇橹船从湖心亭与雷峰塔之间划过">](docs/hangzhou-channels-4x3.jpg) |
| <a name="千岛湖视频号封面"></a>**[听见千岛湖](#听见千岛湖--月夜精修)**<br>月夜精修版<br><br>[封面源码](src/qiandao/cover.py)<br>`make lake48-cover` | [<img src="docs/qiandao-channels-3x4.jpg" width="216" alt="红帆与白鹭掠过水面，湖底露出狮城牌坊">](docs/qiandao-channels-3x4.jpg) | [<img src="docs/qiandao-channels-4x3.jpg" width="384" alt="湖面上是群岛和红帆，水下的鱼群游过石门">](docs/qiandao-channels-4x3.jpg) |
| <a name="苏州视频号封面"></a>**[听见苏州](#听见苏州--行舟入画)**<br>行舟入画版<br><br>[封面源码](src/suzhou/cover.py)<br>`make suzhou-cover` | [<img src="docs/suzhou-channels-3x4.jpg" width="216" alt="月亮升上石桥，摇橹船和灯影映在平江河上">](docs/suzhou-channels-3x4.jpg) | [<img src="docs/suzhou-channels-4x3.jpg" width="384" alt="柳枝垂在两岸的民居前，摇橹船从桥下驶出">](docs/suzhou-channels-4x3.jpg) |
| <a name="重庆视频号封面"></a>**[听见重庆](#听见重庆--过江精修)**<br>过江精修版<br><br>[封面源码](src/chongqing/cover.py)<br>`make chongqing-cover` | [<img src="docs/chongqing-channels-3x4.jpg" width="216" alt="红色长江索道车厢悬在江面上方，游船驶过落日的倒影">](docs/chongqing-channels-3x4.jpg) | [<img src="docs/chongqing-channels-4x3.jpg" width="384" alt="夕阳下，红色索道车厢、斜拉桥和两岸楼群在江上展开">](docs/chongqing-channels-4x3.jpg) |
| <a name="成都视频号封面"></a>**[听见成都](#听见成都--黄鹂相寻)**<br>黄鹂相寻手部精修版<br><br>[封面源码](src/chengdu/cover.py)<br>`make chengdu-cover` | [<img src="docs/chengdu-channels-3x4.jpg" width="216" alt="月下的安顺廊桥映在锦江上，画舫驶过，两只黄鹂在柳枝上相对而立">](docs/chengdu-channels-3x4.jpg) | [<img src="docs/chengdu-channels-4x3.jpg" width="384" alt="姑娘举起一只糖画鸟，面前的两只黄鹂在灯火映照的安顺廊桥前重逢">](docs/chengdu-channels-4x3.jpg) |
| <a name="北京视频号封面"></a>**[听见北京](#听见北京--等一声鸽哨)**<br>拟音精修版<br><br>[封面源码](src/beijing/postcard/cover.py)<br>`make beijing-postcard-cover` | [<img src="docs/beijing-channels-3x4.jpg" width="216" alt="从景山向南望，故宫金色屋脊沿中轴线铺开，一只带鸽哨的鸽子停在木栏上">](docs/beijing-channels-3x4.jpg) | [<img src="docs/beijing-channels-4x3.jpg" width="384" alt="远山和故宫映在金色天光里，右侧的鸽子收起双翅，尾羽上挂着金色鸽哨">](docs/beijing-channels-4x3.jpg) |
| <a name="哈尔滨视频号封面"></a>**[听见哈尔滨](#听见哈尔滨--一江冰一座城)**<br>精修完整版<br><br>[封面源码](src/harbin/cover.py)<br>`make harbin-cover` | [<img src="docs/harbin-channels-3x4.jpg" width="216" alt="女孩举起红手套，和旅伴一起望向亮灯的冰塔">](docs/harbin-channels-3x4.jpg) | [<img src="docs/harbin-channels-4x3.jpg" width="384" alt="两位旅伴面前，冰塔与雪花摩天轮映在冰面上，烟花在夜空绽放">](docs/harbin-channels-4x3.jpg) |
| <a name="南京视频号封面"></a>**[听见南京](#听见南京--一城入书)**<br>燕子归书完整版<br><br>[封面源码](src/nanjing/cover.py)<br>`make nanjing-cover` | [<img src="docs/nanjing-channels-3x4.jpg" width="216" alt="燕子掠过秦淮河上空的圆月，画舫前的书页上是金陵剪纸和《乌衣巷》">](docs/nanjing-channels-3x4.jpg) | [<img src="docs/nanjing-channels-4x3.jpg" width="384" alt="一只燕子迎着月光展翅，画舫驶过双龙大照壁，金色灯影映在秦淮河中">](docs/nanjing-channels-4x3.jpg) |
| <a name="东京视频号封面"></a>**[听见东京](#听见东京--四季漫游)**<br>四季漫游终审精修版<br><br>[封面源码](src/tokyo/cover.py)<br>`make tokyo-cover` | [<img src="docs/tokyo-channels-3x4.jpg" width="216" alt="东京塔和六本木灯海下，两位朋友靠在一起合影，前面排着目黑川、隅田川和神宫外苑的三张照片">](docs/tokyo-channels-3x4.jpg) | [<img src="docs/tokyo-channels-4x3.jpg" width="384" alt="隅田川花火在晴空塔旁绽放，身穿红色浴衣的女孩手持金鱼团扇">](docs/tokyo-channels-4x3.jpg) |

按[本地渲染说明](#本地渲染)准备环境后，在仓库根目录运行 `make channels-covers` 即可生成表中全部十八张图，无需正片或配乐。单独生成某一组时，运行作品名下的命令即可。

封面以 JPEG 格式输出。杭州和千岛湖放在 `outputs/` 下，其他各篇按下表分目录保存。

| 作品 | 输出目录 | 作品 | 输出目录 |
| --- | --- | --- | --- |
| 苏州 | `outputs/听见苏州-行舟入画/` | 重庆 | `outputs/听见重庆-过江精修版/` |
| 成都 | `outputs/chengdu/` | 北京 | `outputs/beijing-postcard/` |
| 哈尔滨 | `outputs/harbin/` | 南京 | `outputs/nanjing/` |
| 东京 | `outputs/tokyo/` |  |  |

千岛湖月夜精修版沿用了水下狮城篇的红帆与牌坊构图。

## 听见重庆 · 过江精修

[![《听见重庆》片尾。红衣姑娘站在南滨路，隔江看渝中半岛的灯火。点击进入视频下载页](docs/chongqing.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.8.0)

电梯停在二十二层。门外有街，往栏杆下一看，还有一条街。跟着红衣姑娘坐单轨、下梯坎，听九宫格火锅沸腾。傍晚，索道车厢掠过最后一户人家的阳台，整条江铺到眼前。夜里站在南滨路，船笛又把开场的两个音带了回来。

**75 秒 · 48 fps · 3,600 帧 · 无旁白**　[开场到九宫格 · 28 秒](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-preview.mp4)　·　[1080p 原片](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-1080p.mp4)　·　[720p 全片](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/chongqing-river-suno-48fps-720p.mp4)　·　[SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.8.0/SHA256SUMS)

| 时间 | 画面与声音 | 生成源码 |
| --- | --- | --- |
| 0–16 秒 | 第一秒只听到站铃和电梯门。列车从李子坝站驶出，在第一节车厢里能找到红衣姑娘。 | [山城街景](src/chongqing/streets.py) · [弯梁和列车](src/chongqing/railway.py) |
| 16–32.5 秒 | 鞋底依次落上石阶。近处灯笼的圆弧接到铜锅边，九格红油各自翻滚。 | [步态与落脚](src/chongqing/traveller.py) · [食材和气泡](src/chongqing/hotpot.py) · [红油流动](src/chongqing/liquid.cpp) |
| 32.5–54.25 秒 | 热气散开，锅格换成车门。第 43.25 秒切到车外，弦乐跟着江面展开。 | [索道与车窗](src/chongqing/passage.py) · [逐帧渲染](src/chongqing/motion.py) |
| 54.25–75 秒 | 镜头从水中倒影抬起，洪崖洞逐层亮灯。游船带着视线回到南滨路。 | [两岸灯火](src/chongqing/evening.py) · [江面倒影](src/chongqing/river.cpp) |

[九幅画面](docs/chongqing-scenes.jpg)　·　[视频号封面](#重庆视频号封面)　·　[源码与制作说明](src/chongqing/)　·　[本地生成](#重庆过江精修版)　·　[51 个拟音事件](src/chongqing/film.json)　·　[11 组动作与转场检查](src/chongqing/tracks.py)

### 重庆配乐 Prompt

**《听见重庆 · 过江》** 由 Suno 生成。成片选用[同次生成的第二首 B](https://suno.com/song/7cadcaca-e898-46c0-95cd-4aadbea6be75)。使用 Advanced、v6-mini，目标时长 75 秒，Lyrics 留空。Weirdness 和 Style Influence 均为 50，Max Mode 与 Personalize 关闭，Variety 选 Normal。

以下是 [Styles 实际提交原文](src/chongqing/suno-styles.txt)，可直接复制。

```text
Instrumental only. Original 75-second travel film cue, Chongqing at golden hour. Playful vertical city unfolding into a vast river at dusk. Live acoustic orchestra, D major, 112 bpm, clear syncopated 4/4. Intimate dry room, real players, space for location sound. Begin small: two bright struck piano notes A D, a leaping cello pizzicato ostinato, double bass and a few wooden taps catch the rhythm of a passing train. At 14s nimble plucked strings and muted Sichuan percussion chase footsteps down stone steps. At 25s duck into a quiet, mischievous piano figure. At 36s hold a breath. At 40s a cable car clears the roofs: one breathtaking, joyous soaring theme on sweeping violins and rounded French horns. Keep it singing, warm, not bombastic. At 58s let the lights shimmer on piano and gentle bowed cellos. At 67s return to the opening two notes. Clear final cadence by 72s, let the room decay. No voices, choir, humming, flute, synths, pads, pop beats, risers, trailer hits or sound effects.
```

提示词里预计第 40 秒过江。生成后听到弦乐在原曲约 42.3 秒扬起，于是把约 74.77 秒的原曲整体后移 1 秒，画面在 43.25 秒切到江上。64.44 秒为船笛压低配乐，结尾让电梯铃的两个音轻轻回来。[配乐剪辑](src/chongqing/arrange.py)和[拟音合成](src/chongqing/sound.py)分别保留，方便换曲。

配乐使用 Suno Free，成片供个人非商业欣赏。仓库不分发独立原曲，缺少音乐文件也可生成完整拟音版。参见 [Suno 免费方案说明](https://help.suno.com/en/articles/9601601)。

## 听见苏州 · 行舟入画

[![听见苏州。灯火映在平江河上，摇橹船从石桥下驶向窗前。点击查看视频下载](docs/suzhou.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.7.0)

清晨推开木窗，船头一盏橘红的小灯从桥下露出来。姑娘沿平江路走，举起一把素绢扇。荷塘先映在扇上，扇沿渐渐接成园林的圆窗。傍晚，她在扇上画下石桥，唯独空出桥下那片水。扇子放低，早晨的船正好摇进画里。

**66 秒 · 48 fps · 3,168 帧 · 无旁白**　[看开场与扇窗转场 · 22 秒](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/suzhou-fan-suno-48fps-preview.mp4)　·　[1080p 全片](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/suzhou-fan-suno-48fps-1080p.mp4)　·　[720p 全片](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/suzhou-fan-suno-48fps-720p.mp4)　·　[校验值](https://github.com/wifecooky/hear-city/releases/download/v1.7.0/SHA256SUMS)

| 时间 | 留意画面和声音 | 源码 |
| --- | --- | --- |
| 0–11 秒 | 船在窗缝里由远及近，过桥后转出侧面。水纹从橹叶下散开。 | [航线与投影](src/suzhou/course.py) · [船身和船夫](src/suzhou/skiff.py) · [水面](src/suzhou/canal.cpp) |
| 11–22 秒 | 脚步收住，手腕带起扇子。园内的鸟声先到，镜头沿着同一个圆心推入。 | [步态与握扇](src/suzhou/walk.py) · [圆窗](src/suzhou/aperture.py) |
| 22–42 秒 | 红蜻蜓落到荷尖，荷花接到绢面。音乐让出一小段空隙，听得见笔锋。 | [园林](src/suzhou/garden_detail.py) · [场景与画扇](src/suzhou/art.py) |
| 42–66 秒 | 画中的桥拱对上窗外的石桥。沿岸亮灯，橹声再响。 | [民居与灯影](src/suzhou/banks.py) · [36 个拟音事件](src/suzhou/film.json) |

[分镜与生成源码](src/suzhou/)　·　[视频号封面](#苏州视频号封面)　·　[本地生成](#苏州行舟入画版)　·　[动作与转场检查](#检查动作与转场)

### 苏州配乐 Prompt

配乐《听见苏州 · 一扇姑苏》由 **Suno** 生成，使用 Advanced、v6-mini，Lyrics 留空。成片选用同次生成的[第二首](https://suno.com/song/22094ac3-1d75-4df2-8d6c-7712f4119e8a)。以下保留 [Styles 实际提交原文](src/suzhou/suno-styles.txt)。

```text
Original 66-second instrumental documentary score. Suzhou in summer. Joyful, intimate, acoustic Jiangnan chamber miniature, lilting 6/8, dotted quarter 84 bpm, G major pentatonic. Real close pipa and mellow sanxian trade a playful three note rising call with felt piano, small string quartet. Warm wood, expressive human phrasing, clear air between notes. No flute, sad solos, synth pads, pop beat, drums or epic trailer swells. 0.00s Two spaced pipa plucks, a breath, a soft answer. 5.00s A skipping sanxian pulse joins under the melody. 17.00s Light interlocking pizzicato opens into luminous bowed strings. 30.00s Leave a pocket of quiet, solo piano and one plucked reply. 42.00s The opening call returns, brighter, flowing counterpoint. 49.00s One warm string crest as the lantern boat appears. 57.00s Quiet pipa reprise, a complete soft cadence by 62s, four seconds of natural decay. Leave room for separately recorded effects. No voices, choir, narration, sound effects or field recordings.
```

[配乐剪辑](src/suzhou/arrange.py)从 97.8 秒原曲保留两段，原速、原调。画面第 2.49 秒起接入原曲 0–30.18 秒。第 35.68 秒从原曲 68.56 秒接到曲终，给荷尖上的蜻蜓和落笔声留出安静的几秒。重新生成的旋律和长度可能不同。

本片使用 Suno Free 配乐，供个人非商业欣赏。仓库保留提示词、剪辑和混音程序，独立原曲未随源码分发。参见 [Suno 免费方案说明](https://help.suno.com/en/articles/9601601)和[服务条款](https://suno.com/terms)。

## 听见千岛湖 · 月夜精修

[![听见千岛湖。月亮越过山脊，天屿大桥的灯光落在湖面上，游船正在返航。点击查看两版成片](docs/qiandao-moonlight.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.6.0)

清晨，白鹭贴着船舷飞过。跟着鱼群潜入水下狮城，再从新安江水电站回望群岛，才看清「水下有故城，湖上有千山」。最后 16.5 秒留给同一个镜头。太阳沉下去，桥灯一盏盏亮起来，早晨出发的游船披着月光回来。

**65 秒 · 48 fps · 无旁白**。两版共用 3,120 帧画面和同一条拟音。想先听区别，可以从 42 秒红帆掠过船头的地方开始。

| 配乐与原曲 | 听点 | 片尾 23 秒 | 高清全片 | 轻量全片 |
| --- | --- | --- | --- | --- |
| [A · 拨弦](https://suno.com/song/ade2e19a-f7c3-4742-94d9-f3f76c2787f8) | 开头的拨弦在月升时回来，和钢琴一问一答 | [预览 A](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-a-48fps-preview.mp4) | [A · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-a-48fps-1080p.mp4) | [A · 720p](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-a-48fps-720p.mp4) |
| [B · 弦乐](https://suno.com/song/970f88bb-f31d-4eaa-a9fe-087e51217c7a) | 弦乐随着红帆展开，等桥灯亮起，再让钢琴收尾 | [预览 B](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-b-48fps-preview.mp4) | [B · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-b-48fps-1080p.mp4) | [B · 720p](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/qiandao-moonlight-suno-b-48fps-720p.mp4) |

[分镜与声音设计](src/lake48/README.md)　·　[视频号封面](#千岛湖视频号封面)　·　[本地生成](#千岛湖月夜精修版)　·　[全部下载](https://github.com/wifecooky/hear-city/releases/tag/v1.6.0)　·　[SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.6.0/SHA256SUMS)

### 千岛湖配乐 Prompt

A、B 来自同一次 Suno 生成，使用 60 秒初剪的配乐。下方是提交到 **Styles** 的原文，保留了初剪的时间点。

| 设置 | 实际值 |
| --- | --- |
| 标题 | 听见千岛湖 · 山水之间 |
| 模式与模型 | Advanced · v6-mini |
| Duration / Lyrics | 1:00 / 留空 |
| Weirdness / Style Influence | 50 / 50 |
| Variety / Max Mode / Personalize | Normal / 关 / 关 |

```text
Instrumental only. A 60-second original acoustic nature documentary score for Qiandao Lake, China. Joyful sense of discovery, clear D major pentatonic, lilting 6/8, breathing tempos. Begin at once with a memorable A D B A F# call on bright plucked Chinese ruan, answered by warm piano. At 5s the camera flies above emerald islands, flowing harp and buoyant cellos. At 14s dive underwater, thin to felt piano and low bowed strings, a gentle echo of a sunken city, curious and luminous. At 25s break into daylight with one deep live drum and an ascending string line. At 34s playful pizzicato and hand percussion for cycling. At 39s unfurl a glorious soaring violin melody over red sails. Breathe at 44s, one expansive golden sunset at 49s. At 54s reprise the opening on soft piano, resolve by 58s with natural decay. Real players and wood. No voices, humming, choir, flutes, dizi, synths, beats, electronic pads, trailer hits, field recordings or effects.
```

**从 60 秒初剪到 65 秒成片**。A 原曲长 58.36 秒，B 长 59.88 秒。[混音程序](src/lake48/suno.py)保留原速，在第 14 秒潜入水下时交叠乐句。月升后，两版分别重现自己的开头，再用[钢琴与弦乐采样](src/silkcut/README.md#录音来源)续写尾奏。钢琴的升 F、E、D 三音逐渐放慢，最后一音延续到画面淡出。用同一 Prompt 重新生成时，旋律和时长可能不同。

两首原曲由 Suno Free 生成，成片供个人非商业欣赏。仓库未附独立原曲。商业宣传需另行取得音乐授权或换曲。详见 [Suno 免费方案说明](https://help.suno.com/en/articles/9601601)和[服务条款](https://suno.com/terms)。

## 最忆是杭州 · 四季篇

[![晨光照亮西湖与远处的雷峰塔，点击查看两版成片](docs/afterrain-cover.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.5.0)

春天，小河直街的石板路映着雨光。一把红伞从画面下方升起来，伞沿微微抬起，露出孩子的脚步。等这把伞再出现，断桥已经落了雪。

**72 秒 · 48 fps · 无旁白**。A、B 使用相同的画面和拟音。可以从 21.5 秒的龙井注水、44 秒的钱塘潮和 55 秒的雪景，对照听两首曲子的收放。

| 配乐 | 听点 | 高清 | 轻量 |
| --- | --- | --- | --- |
| [A · 拨弦](https://suno.com/song/0a293f08-bf89-4684-aedb-05d688975629) | 拨弦跟着脚步走，片尾留给钢琴 | [A · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/hangzhou-suno-a-48fps-1080p.mp4) | [A · 720p](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/hangzhou-suno-a-48fps-720p.mp4) |
| [B · 弦乐](https://suno.com/song/07941419-24e6-4e42-9912-195aa8446b9e) | 弦乐从茶山推向潮头，下雪时放轻 | [B · 1080p](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/hangzhou-suno-b-48fps-1080p.mp4) | [B · 720p](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/hangzhou-suno-b-48fps-720p.mp4) |

两首配乐由 Suno Free 生成，成片供个人非商业欣赏。商业宣传需另行取得音乐授权或换曲。详见 [Suno 免费方案说明](https://help.suno.com/en/articles/9601601)和[服务条款](https://suno.com/terms)。

[分镜与声音](src/silkcut/README.md)　·　[视频号封面](#杭州视频号封面)　·　[本地生成](#最忆是杭州双配乐版)　·　[SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.5.0/SHA256SUMS)　·　[历史版本](https://github.com/wifecooky/hear-city/releases/tag/v1.4.1)

### Suno 配乐 Prompt

两首曲子来自同一次生成。Suno Advanced 模式，模型 v6-mini，标题《最忆是杭州 · 四季》，时长 1 分 12 秒。歌词留空，Weirdness 和 Style Influence 均为 50，关闭 Max Mode 和 Personalize。以下是提交到 Styles 的原文。

```text
Instrumental only, original 72-second acoustic score for a joyful four-season journey through Hangzhou. Luminous G major, Chinese pentatonic melody, a lilting 6/8 boat rhythm, human rubato. Start immediately with a memorable rising four-note D G A B motif on soft upright piano, answered by delicate silk-string pipa and a few pearly yangqin notes. At 6s, playful pizzicato cello and violins skip with the footsteps. Open to sunlit hills at 16s. Thin out to two quiet notes at 21s for tea. At 25s the strings carry a lyrical, expansive summer melody. Take a breath at 38s. One exhilarating orchestral crest from 44 to 55s with live skin drums and sweeping bowed strings. A clean pause as snow falls at 55s. Slower solo piano reprise with warm cello, resolve by 69s and let the room decay. Natural wood, intimate real players. No voices, singing, choir, flutes, dizi, synths, electronic beats, trailer hits, sound effects or field recordings.
```

生成结果会有差异。两首原曲保留原速，由 [audition.py](src/silkcut/audition.py) 随画面调整音量，给脚步、注茶和潮水留出空间。[制作记录](src/silkcut/Suno试听.md)列出了实际曲长和混音步骤。

## 听见北京 · 一声鸽哨

[![听见北京。月光下，鸽群飞过亮起灯的钟鼓楼。点击查看 48 帧飞行精修版](docs/beijing-cover.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.3.0)

**[下载 48 帧正片 · 1080p · 261.5 MiB](https://github.com/wifecooky/hear-city/releases/download/v1.3.0/beijing-flight-48fps-1080p.mp4)**　·　[发行说明 v1.3.0](https://github.com/wifecooky/hear-city/releases/tag/v1.3.0)　·　[SHA-256 校验值](https://github.com/wifecooky/hear-city/releases/download/v1.3.0/SHA256SUMS)

先听见哨声，再看见鸽影掠过红墙。跟着鸽群越过前门的电车和故宫的屋脊，等什刹海的船灯亮起，回到院里的木栏上。

片尾可以从 **50.75 秒** 看起。鸽子展开尾羽减速，两脚先后抓住木栏，身体随之下沉，最后才把飞羽一层层收回。48 帧版会在两帧之间重新计算翅膀、脚爪和身体的姿态。

[听开场 3 秒的鸽哨](docs/beijing-whistle.wav)　·　[看六张分镜](docs/beijing-scenes.jpg)　·　[北京源码](src/beijing/)　·　[导出正片与动作预览](#北京飞行精修版)

## 听见千岛湖 · 水下狮城篇

[![听见千岛湖。水面上白鹭飞过红帆，水面下鱼群穿过狮城牌坊。点击查看水滴拟音版](docs/qiandao-banner.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.2.0)

水滴拟音版和清音版共用 60 秒画面，均无旁白。每版的 1080p 和 720p 共用一条 48 kHz 立体声音轨。

| 版本 | 适合听什么 | 下载校验 |
| --- | --- | --- |
| [水滴拟音版 · v1.2.0](https://github.com/wifecooky/hear-city/releases/tag/v1.2.0) | 跟着鱼群移动的气泡、石巷里的钟声、两辆车一前一后的铃声 | [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.2.0/SHA256SUMS) |
| [清音版 · v1.1.0](https://github.com/wifecooky/hear-city/releases/tag/v1.1.0) | 贯穿全片的水滴旋律，动作声更少，留白更多 | [SHA-256](https://github.com/wifecooky/hear-city/releases/download/v1.1.0/SHA256SUMS) |

### 水滴拟音版的音效设计

戴上耳机，可以从第 14 秒听到第 27 秒。镜头沉入水下，旋律的高音慢慢退去。气泡声跟着鱼从左移到右，石牌坊前的钟声向两侧散开。浮出水面时，先听到水花，接着才能听清大坝上方的和声。

<details>
<summary>展开 60 秒拟音时间表</summary>

| 时间 | 画面 | 声音怎样跟着画面走 |
| --- | --- | --- |
| 0–3.33 秒 | 水滴落下 | 开场留白。第 32 帧第一次撞击，约 0.74 秒后，弹起的水珠再次落下 |
| 3.33–14.67 秒 | 梅峰观岛、游船驶过 | 晨鸟从远处传来。船头移动时，碎浪的位置也跟着变 |
| 14.67–20 秒 | 镜头入水、鱼群游过 | 加速回放水滴做出上扬的气泡声，按鱼嘴的位置调整左右声道 |
| 20–26.67 秒 | 水下狮城 | 水滴的起音激发不同频率的共鸣，低音衰减得更慢，留下钟声般的余响 |
| 26.67–36 秒 | 新安江水电站、山谷成湖 | 坝下三次水流起伏，低音逐渐让位给弦乐和笛音般的和声 |
| 36–41.33 秒 | 环湖骑行 | 37.63 秒近处的车铃先响，39.38 秒远处的车铃回应。铃声随车把移动 |
| 41.33–53.33 秒 | 红帆、白鹭、天屿夕照 | 船浪向右，白鹭向左。只突出有力的下扑，落日时再让晨鸟的短鸣回来 |
| 53.33–60 秒 | 湖岸亮灯、片名浮现 | 乐声收细，58 秒的水滴落在偏右的位置，回应开场偏左的第一滴水 |

</details>

[拟音与编曲源码](src/qiandao/foley.py)将原有配乐、动作声和新增和声分轨处理。车铃与入水声响起时，配乐会短暂降低。两次水滴之间没有循环的风声或摩擦底噪。发行版实测综合响度为 −17.5 LUFS。

水下牌坊和电站的造型参考了[狮城探访记录](https://www.qdhnews.com.cn/content/content_8394726.html)与[电站实景](https://zjnews.zjol.com.cn/202007/t20200709_12122589_1.shtml)。[1959 年蓄水](https://hznews.hangzhou.com.cn/wghz/content/2019-02/15/content_7146919.htm)的过程用程序生成的地形动画示意。

### 声音设计 Prompt

这段提示词用于编曲和混音。豆包语音合成只收到了下表中的五组拟声词。

<details>
<summary>展开完整提示词</summary>

> 让观众闭上眼睛也能听出镜头在哪里。第一滴水碰到湖面前，留一段安静。涟漪向外推开，弦乐般的长音随群岛展开。晨鸟从远处掠过，船头的碎浪从左往右移动。
>
> 穿过水面时，把高音收起来，留下短促的气泡。让一条鱼带着这串声音游进狮城。牌坊显现，气泡渐远，一声低沉的钟鸣在石巷里多停一会儿。重新浮出水面时，先听见近处的水花，再让大坝的低音和远山的和声展开。
>
> 回到湖岸，先让近处的车铃响两声，再让远处的骑手回应。红帆升起时展开全片最宽的一句旋律。白鹭迎面掠过，只突出几次有力的振翅。夕照里重现清晨的鸟鸣。最后收掉乐声，让月光下的一圈涟漪回应开头。
>
> 全片只用同一滴水作为发声素材。保留声音之间的空隙。不要朗读、哼唱、循环风声、连续水声或持续高频沙沙声。

</details>

#### 豆包拟声词与参数

| 输入文本 | 音色 | `speed` | `pitch` | 节奏数据 | 在片中的用途 |
| --- | --- | ---: | ---: | --- | --- |
| 咕噜，咕噜噜…… | `chenwen` | -0.08 | -0.05 | `bubble` | 船边水珠、牌坊两侧的气泡、山谷蓄水 |
| 叮铃，叮铃铃。 | `qingche` | +0.11 | +0.03 | `bell` | 帆船索具轻碰的节奏 |
| 哗啦……哗，哗啦。 | `chenwen` | -0.12 | -0.06 | `wave` | 船头碎浪与坝下水流的起伏 |
| 啾，啾啾……啾。 | `qingche` | +0.09 | +0.05 | `bird` | 晨鸟与暮鸟的短鸣 |
| 扑棱、扑棱棱。 | `chenwen` | +0.05 | -0.04 | `wing` | 一次振翅里的几次轻重变化 |

[节奏提取脚本](src/qiandao/rhythm.py)每 5 毫秒计算一次声音强度，平滑后记录峰值。每组数据只保留相对第一峰的秒数和相对强度。例如「咕噜，咕噜噜……」的前两次峰值相隔 0.155 秒。船边的浪花把这段间隔缩到约 28 毫秒，再稍微错开每颗水珠的落点。两辆自行车的铃声单独按镜头定时。

离线渲染直接读取[五组节奏数据](assets/qiandao-rhythm.json)，所有音色都从[同一滴水](assets/drop.wav)生成。成片中没有豆包人声，复现时无需豆包客户端、账号或网络请求。

<details>
<summary>创作参考</summary>

[《航拍中国》第二季导演樊志远的访谈](https://m.thepaper.cn/yidian_promDetail.jsp?contid=3106310&from=yidian)谈到了飞行器入水时，怎样让观众通过声音感到空间的变化。本片将这个思路用在游船、鱼群与大坝之间的两次穿越水面。

[《蔚蓝之境》声音团队的制作介绍](https://shvfs.cn/site/newsDetail/973)讲到动物声、拟音和音乐的分层制作。本片让画面中的具体动作决定声源位置，再给音乐单独安排起伏。旋律与拟音都来自本项目，没有采样纪录片音轨。

</details>

[水下狮城篇与月夜精修版共用的两张视频号封面](#千岛湖视频号封面)　·　[封面源码](src/qiandao/cover.py)

## 听见杭州 · 从西湖到钱塘江

[![听见杭州。夜色中的三潭印月与一轮满月，点击查看杭州精修版](docs/cover.jpg)](https://github.com/wifecooky/hear-city/releases/tag/v1.0.0)

一滴水在西湖搭了一程手划船，到龙井村泡开一杯春天。穿过拱宸桥时，它还轻声细语。到了钱塘江，终于忍不住喊了一嗓子。

《听见杭州》两版均为 1080p。一滴水版无旁白，单人旁白版由一位女声以水滴的口吻讲述，配有中文字幕。

[读十句旁白](assets/voice/lines.txt)　·　[杭州精修版发行页](https://github.com/wifecooky/hear-city/releases/tag/v1.0.0)　·　[两份 MP4 的 SHA-256 校验值](https://github.com/wifecooky/hear-city/releases/download/v1.0.0/SHA256SUMS)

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

千岛湖水下狮城篇先[分离水滴的共鸣](src/qiandao/drop.py)，再把它写成[旋律与和声](src/qiandao/score.py)。[清音混音](src/qiandao/mix.py)只在画面有动作时点入气泡和车铃，保留水下的回声，去掉了持续的风声与摩擦声。

《听见杭州》的[音乐脚本](src/music.py)先合成一声 0.85 秒的水滴。把这段声音按不同速度回放，就有了高低不同的音符。取出尾音里的小片段，平滑地交叠，短音就能延展成长音。把水滴起音时的细碎声拉长、叠加，便成了钱塘潮。

[混音脚本](src/soundmix.py)在同一条配乐上制作两个版本。旁白版会在每句话开始前压低配乐，句子结束后再慢慢恢复。字幕时间也从这十段音频中计算。

## hear-city 使用方法

[hear-city v2.3.0](https://github.com/wifecooky/hear-city/releases/tag/hear-city-v2.3.0) 新增[五项检查与东京实测](#用东京篇练习审片)，从编排旅行节奏一直用到交付源码。支持跨季节、多次到访的故事，也可以只复查一段现有影片。

排镜头前，先从[游客视角](skills/hear-city/examples/harbin/游客视角.md)选题。什么值得专程来？什么只有这里能体验？哪一幕让人动心？初次来的人能看懂吗？再用一种当地声音引着人物出发。

| 制作阶段 | 新版怎么用 | 以《听见哈尔滨》为例 |
| --- | --- | --- |
| 选题 | [`story.py pitch`](skills/hear-city/references/commands.md#游客视角选题) 先生成 `游客视角.md`，镜头和时长可以后填 | 从江上采冰到走进冰城，观众会想亲自试什么？ |
| 编排 | `story.py plan` 生成分镜、时间线和 `文旅自审.md`，标出旅行体验、路线和最想亲历的一幕 | 用天色变化交代下索道后另行前往园区的路程 |
| 复看 | [`review.py audit`](skills/hear-city/references/commands.md#文旅自审) 单独刷新自审表，保留看片确认状态 | 连看红手套指向滑道、坐上滑板和第 52.5 秒转入第一人称 |

策划时和送看前，创作者按[六个问题](skills/hear-city/references/directing.md#六项文旅自审)检查故事性、城市辨识度、文旅价值、连贯性、吸引力和可理解性。[哈尔滨篇的 15 镜自审表](skills/hear-city/examples/harbin/文旅自审.md)把每个问题落到具体的镜头和秒数。

**先看整片有声彩色动态分镜，确认故事、镜头和动作后再精渲。** 新片、重制和换画幅都默认这样做。即使开头就要求 1080p、48 帧完整版，助手也会先交分镜，等你看片。

### 在 Codex 中使用

1. 下载 [hear-city-v2.3.0.zip](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.3.0/hear-city-v2.3.0.zip)（[SHA-256 校验表](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.3.0/SHA256SUMS)），解压后将 `hear-city` 文件夹放入 `~/.agents/skills/`。也可直接复制仓库的 [skills/hear-city](skills/hear-city/) 目录。两种方式都包含全部脚本、哈尔滨策划示例、东京验证输入和灯笼采样脚本。东京影片、绘图源码、字体和声音日志的获取方式见[东京审片示例](#用东京篇练习审片)。
2. 确认入口是 `~/.agents/skills/hear-city/SKILL.md`，按[执行手册](skills/hear-city/references/commands.md#环境与示例)准备 Python 3.12、FFmpeg、ffprobe 和绘图依赖。在新会话中调用 `$hear-city`。默认横屏，手机竖屏加 `--portrait`。

可以直接把这段话发给 Codex。选题四问和文旅自审由助手完成。

> 用 $hear-city --portrait 做《听见成都》。跟着拿糖画鸟的小姑娘循声找黄鹂，让我看完也想去成都的茶馆坐一下午。先从游客视角选题，核对行程，再给我看全片有声彩色动态分镜，标出最让人想去的那几秒。无旁白，配乐用 Suno，成片 1080p、48 帧。

第一轮就能看到全片的彩色场景、人物动作和转场，听到临时拟音。助手会附上分镜版本号和关键时间点。48 帧项目通常先用短边 720 像素、24 帧预演。白模和时间卡用于内部检查。

| 看片时关注什么 | 可以怎样反馈 |
| --- | --- |
| 故事能不能让人想去这座城 | “她为什么走进茶馆？让她先听到里面有人逗鸟。” |
| 镜头能否接上 | “第 18 秒切得急，让她先抬头，再切到树梢。” |
| 动作是否自然 | “黄鹂先落稳，再把翅膀收起来。” |

有修改意见就先改分镜，再看完整新版。三项都满意，回复 **“这版 OK，可以精渲”** 即可。助手会记录本版确认，随后按交付帧率试渲重点镜头，检查文字、动作和场景，再做全片精渲、混音与终审。横竖屏分别确认。只调整已确认画面的配乐、拟音，或单独做封面、验片时，无需重新确认分镜。

只想验证一个动作时，也可以直接指定试片范围。

> 用 $hear-city 把苏州的握扇动作换成成都茶馆的青绿绣袖。先看手腕特写、原速和半速，核对换向时扇柄有没有滑动。

[用脚本确认分镜](#用脚本确认分镜) · [查看技能说明](skills/hear-city/SKILL.md) · [脚本目录](skills/hear-city/scripts/) · [离线打包和校验](skills/hear-city/references/release.md)

### 用东京篇练习审片

[东京验证示例](skills/hear-city/examples/tokyo/README.md) · [实测报告与连续帧](docs/hear-city-2.3/tokyo/README.md) · [五项检查的输入格式](skills/hear-city/references/audits.md) · [对照终审片](#听见东京--四季漫游)

**前三次快门拍朋友，第四次两个人终于同框。** 同一台相机把四次旅行连起来。剪辑时，银座线换乘只用 1.625 秒，隅田川花火远景留了 6.5 秒，再切到朋友被照亮的脸。做其他城市时，可以先挑一个最想亲历的瞬间，把时间留给人物的期待、参与和反应。

想复查已有作品，可以把视频或工程交给 Codex，直接指定检查范围。

> 用 $hear-city 复查《听见东京》的终审片和源码。看“小舟町”有没有跟着灯笼走，树叶是否挡住晴空塔，四次快门和花火的声音是否对得上。给我看可疑时间点和前后帧，说明哪些是刻意保留的效果。

| 什么时候用 | 脚本 | 东京篇的例子 |
| --- | --- | --- |
| 编排与试渲 | [scene_check.py](skills/hear-city/scripts/scene_check.py) | 排出 21 镜时长，用 90 帧蒙版记录复核枝叶和地标的间距。另可传入角色、关节和店招采样。 |
| 地名和建筑题字定稿 | [typography.py](skills/hear-city/scripts/typography.py) | 分语种和用途查缺字。用灯笼上的文字轨迹查抖动，「小舟町」最大偏移约 0.39 像素。 |
| 试片与成片复看 | [frame_audit.py](skills/hear-city/scripts/frame_audit.py) | 按剪点查闪白、跳变、停帧和时间戳。终审片两处局部跳变经复看均为花火亮起。 |
| 拟音与混音 | [audio_audit.py](skills/hear-city/scripts/audio_audit.py) | 在 106 条声音事件中核对 15 个指定落点，计入快门样本的起音和花火的传播延迟。 |
| 源码交付 | [reproduce.py](skills/hear-city/scripts/reproduce.py) | 从 Git 提交导出干净副本，核对素材与文档，重建两张封面并逐字节比对。 |

**只用源码检查场景、字库和声音日志。** 按[本地渲染](#本地渲染)准备 Python 3.12 环境后，在仓库根目录运行，无需成片或 Suno 原曲。单独下载 Skill 的读者可以在解压目录用 `python3.12 hear-city/scripts/scene_check.py hear-city/examples/tokyo/scene.json` 先查看四条场景轨迹。

```sh
K="$PWD/skills/hear-city"
S="$K/scripts"
E="$K/examples/tokyo"
T="$PWD/src/tokyo"
D="$(mktemp -d)"
echo "$D"
python "$S/scene_check.py" "$E/scene.json" --project "$T" --report "$D/scene.json"
python "$S/typography.py" "$E/typography.json" --fonts assets/fonts --report "$D/fonts.json"
python "$S/audio_audit.py" "$T/sources/sound48.json" --seconds 72 \
  --sync "$E/sync.json" --report "$D/sync.json"
```

**有成片时再看逐帧结果。** 下载[东京 1080p48 终审片](https://github.com/wifecooky/hear-city/releases/download/v1.14.0/tokyo-four-seasons-1080p48.mp4)，按实际路径设置 `V`，在同一个终端继续运行。`lantern.py` 的取样位置只适用这版东京影片。

```sh
V="$HOME/Downloads/tokyo-four-seasons-1080p48.mp4"
python "$E/lantern.py" "$V" "$D/lantern.json"
python "$S/typography.py" "$D/lantern.json" --fonts assets/fonts --report "$D/tracking.json"
python "$S/frame_audit.py" "$V" --project "$T" --report "$D/frames.json"
```

打开 `frames.json` 的 `review`，先看 25.125 秒和 29.250 秒。下图每排中间是脚本标出的帧，左右各取相邻一帧。两处都能看到花火从亮点开始绽开。

[![隅田川花火远景与朋友近景的两组三帧对照](docs/hear-city-2.3/tokyo/check-jumps.jpg)](docs/hear-city-2.3/tokyo/README.md)

`--report` 拒绝覆盖旧报告，重跑请换新目录。`not_sampled` 表示缺少对应轨迹或分轨。用 `--strict` 可让待复看项返回退出码 2。最后按[东京示例](skills/hear-city/examples/tokyo/README.md#重建双封面)重建封面，用 `pack.py` 备料时还会得到一张[双封面缩略图](docs/hear-city-2.3/tokyo/cover-proof.png)，方便检查手机上的题字和主体。

### 用哈尔滨篇练习文旅自审

**[选题四问](skills/hear-city/examples/harbin/游客视角.md) · [在线读自审表](skills/hear-city/examples/harbin/文旅自审.md) · [查看策划输入](skills/hear-city/examples/harbin/film.json) · [对照成片](#听见哈尔滨--一江冰一座城)**

两位旅伴在园门口认出了明信片上的红花，约定已经兑现。为什么还要去滑冰梯？对照 40.5 到 60 秒的四个镜头，看一个声音如何把「来看看」变成「我也想试试」。

| 时间 | 画面和声音 | 策划时要回答的问题 |
| --- | --- | --- |
| 40.5–43.5 秒 | 红花留在入口全景里。滑板声从远处传来，两人抬头。 | 哪个声音让人物转向下一站？ |
| 43.5–49.5 秒 | 越过两人肩膀看滑板冲下来，红手套指向滑道。 | 没有解说，能看懂人物想做什么吗？ |
| 49.5–52.5 秒 | 红衣旅人坐上滑板，顺坡滑下。 | 前一镜的选择怎样变成行动？ |
| 52.5–60 秒 | 视角落到游客的鞋尖上方，灯柱从两边掠过。 | 哪一秒让观众感觉自己也在冰道上？ |

示例保留原片 72 秒、15 镜的时序，另加每镜动机和 10 处旅行体验。**复现两份表只需要 Python 3.12 标准库**，无需下载成片、安装绘图依赖或登录 Suno。下面的命令从仓库根目录运行。如果使用解压的安装包，在解压目录把第一行换成 `K="$PWD/hear-city"`。

```sh
K="$PWD/skills/hear-city"
S="$K/scripts"
D="$K/examples/harbin"
P="$(mktemp -d)"
cp "$D/film.json" "$P/film.json"
python3.12 "$S/story.py" pitch "$P"
python3.12 "$S/story.py" plan "$P"
cmp "$P/build/游客视角.md" "$D/游客视角.md"
cmp "$P/build/文旅自审.md" "$D/文旅自审.md"
```

打开终端打印的 `游客视角.md` 和 `文旅自审.md`。两次 `cmp` 都无输出表示与示例一致。留意过江和入园之间怎样交代路程，以及第 52.5 秒的第一人称滑行留出了多少时间。

游客视角选题初版见 [v2.2.1 发行页](https://github.com/wifecooky/hear-city/releases/tag/hear-city-v2.2.1)。旧版资料保留在 [v2.2.0 发行页](https://github.com/wifecooky/hear-city/releases/tag/hear-city-v2.2.0)，可下载[旧版 Skill](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.2.0/hear-city-v2.2.0.zip)、[旧版示例](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.2.0/harbin-audit.zip)与[当时的校验表](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.2.0/SHA256SUMS)。用新版脚本复现旧版示例时，将旧版 `film.json` 复制到新工作目录 `$P`，再运行 `python3.12 "$S/story.py" plan "$P" --legacy`。

**试着改一镜。** 在工作副本 `$P/film.json` 里清空 `look` 的 `why`，再运行 `plan`，脚本会指出缺少动机的镜头。补回旅伴听到滑板声后抬头的原因，再对照上一镜的剪法。只写出了镜头怎样切，观众仍可能看不懂为何去下一站。

### 成都与苏州动作验证

[![左侧为两城原场景，右侧为握点特写和骨架。点击下载 18 秒原速视频](docs/hear-city-2.0/actions.jpg)](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.0.0/hear-city-2.0-actions.mp4)

**[原速 · 18 秒 · 48 fps](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.0.0/hear-city-2.0-actions.mp4)**　·　[半速 · 36 秒 · 24 fps](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.0.0/hear-city-2.0-slow.mp4)　·　[骨架叠图](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.0.0/hear-city-2.0-rig.mp4)　·　[横屏白模](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.0.0/hear-city-2.0-whitebox.mp4)　·　[竖屏白模](https://github.com/wifecooky/hear-city/releases/download/hear-city-v2.0.0/hear-city-2.0-whitebox-portrait.mp4)

| 原速时段 | 场景 | 重点看哪里 |
| --- | --- | --- |
| 0–5 秒 | 成都拿糖画 | 拇指藏在竹签后，食指压在前面，抬腕时皮肤接入袖口 |
| 5–10 秒 | 成都茶馆摇团扇 | 扇面随腕部摆动，观察扇柄和手指的相对位置 |
| 10–14 秒 | 苏州沿河举扇 | 沿用同一握法，换橙色袖口和扇柄尺寸，检查从行走到举扇的衔接 |
| 14–18 秒 | 苏州摇橹 | 远手握橹，近手牵绳。船篷部分遮住人物时，看右上角特写 |

原速与半速保留同一组 864 帧，均为 1600 × 900 静音视频。按双手分别统计，共检查 1,056 个手部姿态。右上特写的 2,112 个指位采样通过本例的肤色检查。[逐镜结果](docs/hear-city-2.0/poses.json) · [分层缓存实测](docs/hear-city-2.0/cache.json) · [手臂与 21 点手部骨架](skills/hear-city/scripts/handrig.py) · [袖口与手型](skills/hear-city/scripts/costume.py)

### 用脚本复查四段动作

在 macOS 或 Linux 的 Bash、Zsh 下使用 Python 3.12、FFmpeg 和 ffprobe。已有仓库时从根目录开始，跳过前两行。脚本会在 `outputs` 下生成本地预览。

```sh
git clone https://github.com/wifecooky/hear-city.git
cd hear-city
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r skills/hear-city/requirements.txt

S="$PWD/skills/hear-city/scripts"
D="$PWD/skills/hear-city/examples/gestures"
P="$PWD/outputs/两城动作试片"
mkdir -p "$P"
cp "$D/film.json" "$P/film.json"
python "$S/story.py" plan "$P" --legacy
PYTHONPATH="$S" python -B "$D/audit.py" --report "$P/build/check.json"
python "$S/render.py" rig "$P" --art "$D/study.py" --fonts "$PWD/assets/fonts"
```

打开 `$P/build/rig.mp4` 检查动作。在渲染命令末尾加 `--shot oar` 只看摇橹，加 `--portrait` 查看竖屏排版。独立包使用[两城轨迹](skills/hear-city/examples/gestures/)重放简化场景。下载的原速与半速视频另外接入了两城原工程，复现左侧场景需要对应版本的绘图源码与本机依赖。如何接入新道具、换服饰和按层复用，见[动作复用手册](skills/hear-city/references/rig.md)。

### 用脚本跑通《听见景德镇》

《燕子碗》从早餐桌开始。镜头回到几天前，师傅拉坯、画燕子、烧窑、送瓷。到了瓷市，红衣游客接过观众认得的那只碗。回到街边粉店，汤勺再碰一次碗沿。

![《燕子碗》九镜分镜，从早餐碗上的青花燕子回到制瓷作坊，经过瓷市，再回到早餐桌](docs/hear-city-2.0/porcelain-story.jpg)

沿用上面的虚拟环境，在仓库根目录运行以下命令。首次创建项目时运行 `init`，重做分镜时跳过这一行。

```sh
S="$PWD/skills/hear-city/scripts"
P="$PWD/outputs/景德镇预演"
python "$S/story.py" init "$P" --example
python "$S/story.py" plan "$P"
python "$P/porcelain_guide.py"
python "$S/render.py" animatic "$P" --art "$P/porcelain_story.py" --audio "$P/build/guide.wav" --fonts "$PWD/assets/fonts"
```

打开 `$P/build/animatic.mp4`，横屏 65 秒，1280 × 720，24 fps。此时版本处于待确认状态。[分镜绘图](skills/hear-city/examples/porcelain_story.py)和[临时拟音](skills/hear-city/examples/porcelain_guide.py)为这九镜设计。片中没有旁白或 BGM。制作其他城市时为新故事重新安排场景与声音。原有的[几何草图](docs/hear-city-storyboard.jpg)、时间卡、封面和角色测试保留在[执行手册](skills/hear-city/references/commands.md)中。

### 开始自己的城市

沿用上面的虚拟环境和 `S`，另开一个项目目录。

```sh
P="$PWD/outputs/听见苏州"
python "$S/story.py" init "$P" --city "苏州" --motif "桥洞里传来的第一声桨响"
```

参照[景德镇示例](skills/hear-city/examples/film.json)或[哈尔滨示例](skills/hear-city/examples/harbin/film.json)填写 `$P/film.json`。先填 `visitor.reason`、`story.identity`、`experience` 和 `visitor.first_time`，回答[游客视角四问](skills/hear-city/references/commands.md#游客视角选题)。

```sh
python "$S/story.py" pitch "$P"
```

读 `build/游客视角.md`，想好哪一幕会让游客动心，再填镜头。九镜模板可以按故事增删，镜头总时长须与片长一致。完整字段见[策划模板](skills/hear-city/references/commands.md#新城市)。

| 写在哪里 | 写什么 |
| --- | --- |
| `experience`、`motif` | 观众想去哪里、做什么，哪一种当地声音贯穿旅程 |
| `story.logline`、`story.identity`、`story.payoff` | 一句话讲清出发、选择与结果，指出能认出这座城的细节，以及结尾怎样回应开头 |
| 每镜的 `why`、`view`、`sound`、`cut` | 为什么看这一镜，能看到和听到什么，怎样接到下一镜 |
| `visitor.highlight`、重点镜头的 `visit` | 用镜头 ID 指向最想亲历的一幕。在该镜写明游客能去哪儿做什么。短于两秒时会提醒原速复看 |
| 代表镜头的 `themes` | 在自然风光、人文历史、特色美食、市井生活、参与体验中选取与剧情相关的类别，至少选一类 |
| 首镜和地点、时段、季节变化时的 `stop` | 填 `place`、`season`、`time`，换站用 `from` 和 `via` 交代上一站及途中路程。时段回退或换季时用 `jump` 解释变化 |

```sh
python "$S/story.py" plan "$P"
python "$S/render.py" board "$P" --fonts "$PWD/assets/fonts"
```

先对照 `build/文旅自审.md` 看动机、当地体验和首尾是否成立。装好[脚本依赖](skills/hear-city/references/commands.md#环境与示例)后，单独运行 `python "$S/review.py" audit "$P"` 可刷新[自审表](skills/hear-city/references/commands.md#文旅自审)，不会改变确认状态。追加竖屏画幅时加 `--portrait`。

[自审脚本](skills/hear-city/scripts/travel.py)会指出新模板缺失的故事要点、逐镜动机或游客体验，遇到重复动机则提示复看。是否想去、是否看得懂，仍由创作者看片判断。新片与重制默认检查，复现旧版原项目时显式使用 [`--legacy`](skills/hear-city/references/commands.md#复现旧工程)。脚本只核对已填的行程，实际线路与开放条件须另查地图和运营资料。自审表会重新生成，看片笔记写在 `sources/记录.md`。

时间卡只用来排时长。参考[彩色分镜绘图](skills/hear-city/examples/porcelain_story.py)，在项目的 `art.py` 中实现 `draw_animatic`。将临时音轨放入 `build/guide.wav`，也可按镜头填写 `events`，用 `python "$S/cues.py" "$P"` 生成 `build/effects.wav`。显式传入 `--audio` 时优先使用指定音轨。

### 用脚本确认分镜

```sh
python "$S/render.py" animatic "$P" --art "$P/art.py" --fonts "$PWD/assets/fonts"
python "$S/review.py" status "$P"
```

把 `build/animatic.mp4` 和当前版本号一起交给看片人。**先停在这里。** `build/review.json` 保存本画幅的版本和状态。单镜试片、白模、时间卡和骨架预览不能代替整片确认。

- **有修改意见**时，先运行 `python "$S/review.py" revise "$P"`，再修改故事、运镜、剪点或动作。即使只改了绘图代码里的走位，也要重新生成并送看整片。
- **已明确确认三项**时，将 `SEEN_VERSION` 设为看片人实际看过并同意的版本号。助手在收到回复后执行下面的命令，不要把确认步骤写入自动渲染流程。

```sh
python "$S/review.py" approve "$P" --version "$SEEN_VERSION" --story --shots --motion
```

确认后可用 `render.py style` 查看样帧、`render.py master` 渲染母片。两者在加载画面代码前核对版本，视频被替换或分镜计划改变时会停止。自写引擎用 `review.py submit` 登记分镜，在精渲前调用 `review.py require` 检查。追加画幅时，以上命令也要带相同的 `--portrait` 或 `--aspect` 参数。详见[分镜确认手册](skills/hear-city/references/commands.md#分镜确认)和 [review.py](skills/hear-city/scripts/review.py)。

按[导演与审片笔记](skills/hear-city/references/directing.md)细化表演和转场，再按[执行手册](skills/hear-city/references/commands.md#画面封面与音效)制作拟音、合成 A/B 配乐、校验成片和打包视频号素材。脚本只在本地处理文件，Suno 生成和视频号发布需另行操作。

### 制作手机竖屏版

v2.3.0 沿用 `--portrait` 和 `--aspect 9:16`。新项目可为彩色分镜单独实现 `draw_animatic_portrait`。下方命令用原有景德镇几何示例演示双画幅和封面。

> 用 $hear-city --portrait 做《听见重庆》。从二十二层电梯门打开开始，跟着红衣姑娘坐索道过江。无旁白，先做 9:16 有声动态分镜。

| 选项 | 动态分镜 | 无声母片 | 混音时加 `--lite` |
| --- | --- | --- | --- |
| `--portrait` 或 `--aspect 9:16` | 720 × 1280 | 1080 × 1920 | 720 × 1280 |
| `--aspect 16:9`（新项目默认） | 1280 × 720 | 1920 × 1080 | 1280 × 720 |

**新建竖屏项目**只需在 `init` 时指定一次，选择会写入 `film.json` 的 `aspect`。按[上面的环境说明](#用脚本复查四段动作)安装依赖后，从仓库根目录运行以下示例。

```sh
S="$PWD/skills/hear-city/scripts"
P="$PWD/outputs/景德镇竖屏"
python "$S/story.py" init "$P" --example --portrait
python "$S/story.py" plan "$P"
python "$P/porcelain_guide.py"
python "$S/render.py" animatic "$P" --art "$P/porcelain.py" --fonts "$PWD/assets/fonts"
python "$S/render.py" covers "$P" --art "$P/porcelain.py" --fonts "$PWD/assets/fonts"
```

打开 `$P/build/animatic.mp4` 看有声彩色动态分镜。确认后可精渲 48 fps 无声母片。`portrait.jpg` 是独立的 9:16 海报，另有视频号主页图 `profile.jpg` 和分享图 `share.jpg`。创作新城市时，把 `--example` 换成 `--city "成都" --motif "茶碗轻碰碗盖"`，按[新城市流程](#开始自己的城市)填写分镜并绘制场景。

**已有横版加做竖版**时，跳过 `init`，给本次的分镜、渲染和试听命令都加上 `--portrait`。以下命令沿用前面的景德镇横版项目。竖版写入 `$P/build/9x16/`，原有 `film.json` 和横版文件保持不变。

```sh
P="$PWD/outputs/景德镇预演"
ART="$PWD/skills/hear-city/examples/porcelain.py"
python "$S/story.py" plan "$P" --portrait
python "$S/render.py" animatic "$P" --portrait --art "$ART" --audio "$P/build/guide.wav" --fonts "$PWD/assets/fonts"
python "$S/review.py" status "$P" --portrait
python "$S/render.py" covers "$P" --portrait --art "$ART" --fonts "$PWD/assets/fonts"
```

竖屏优先调用 [`draw_portrait`](skills/hear-city/examples/porcelain.py)，也可以在 `draw` 里读取 `plan["canvas"]`，按 900 × 1600 的逻辑画布重新安排人物、地标和运镜。旧代码若写死横屏坐标，需要先适配构图。混音时选用同一目录的 `master.mp4` 和 `effects.wav`，给竖版指定独立的 `--out` 目录。校验追加的竖版时用 `verify.py 影片.mp4 --project "$P" --portrait`。

[双画幅命令](skills/hear-city/references/commands.md#选择画幅) · [竖屏构图与检查](skills/hear-city/references/directing.md#竖屏构图与复查) · [混音和导出](skills/hear-city/references/commands.md#对齐与混音) · [视频号备料](skills/hear-city/references/commands.md#视频号备料) · [重庆竖版成片](#听见重庆--过江竖屏)

### 检查动作与转场

[hear-city v1.2.0](https://github.com/wifecooky/hear-city/releases/tag/hear-city-v1.2.0) 增加了鞋底穿阶检查和局部重渲对照。[continuity.py](skills/hear-city/scripts/continuity.py) 使用逐帧轨迹检查行进方向、接触、显隐和转场。以上下台阶为例，`contact` 检查承重脚是否滑动，`clearance` 沿鞋底折线检查脚跟和脚尖之间有没有碰到阶沿。只有 MP4 时，校验报告会把轨迹检查标成 `not_sampled`。详见[采样格式和示例](skills/hear-city/references/commands.md#动作与转场检查)。

**局部重渲后怎样看接缝**　假设只改了重庆篇的 `steps` 镜头，把修改前后的同尺寸、同时间线母片分别保存为 `build/before.mp4` 和 `build/after.mp4`，运行以下命令。

```sh
python skills/hear-city/scripts/recheck.py src/chongqing build/before.mp4 build/after.mp4 \
  --shot steps --clips build/steps-cuts --report build/steps-check.json
```

[recheck.py](skills/hear-city/scripts/recheck.py) 逐帧对比解码画面，标出计划外的变化，也会提示指定修改却没有变化的镜头。打开 `build/steps-cuts/` 下的 `before/` 和 `after/`，静音看单轨接梯坎、灯笼接锅沿。先原速看视线能否接上，再半速查遮挡。重新编码也可能改变像素，遇到差异可[复查编码前的绘图](skills/hear-city/references/commands.md#局部重渲复查)。

以苏州为例，旧版本的船身始终横着，街景退完后园景才出现。[轨迹脚本](src/suzhou/tracks.py)保留了这两组旧参数供回归测试。在仓库根目录运行以下命令，可以对照旧版和新版，再看关键镜头的原速、半速片段。

```sh
make suzhou-check
python skills/hear-city/scripts/continuity.py src/suzhou --tracks build/suzhou/previous.json
make -j 4 suzhou-review
```

## 本地渲染

画面可在本地渲染。正片使用 H.264 视频和 AAC 立体声。《听见东京》《听见成都》《听见南京》《听见哈尔滨》《听见重庆》《听见苏州》《听见千岛湖》月夜精修版和《最忆是杭州》为 48 fps，《听见北京》支持 24 和 48 fps，《听见杭州》和千岛湖水下狮城篇为 24 fps。成片保存在 `outputs/`，分镜和中间音轨保存在 `build/`。

[东京四季漫游终审精修版](#东京四季漫游终审精修版)　·　[成都黄鹂相寻手部精修版](#成都黄鹂相寻手部精修版)　·　[南京燕子归书完整版](#南京燕子归书完整版)　·　[哈尔滨精修完整版](#哈尔滨精修完整版)　·　[北京拟音精修版](#北京拟音精修版)　·　[重庆过江竖屏版](#重庆过江竖屏版)　·　[重庆过江精修版](#重庆过江精修版)　·　[苏州行舟入画版](#苏州行舟入画版)　·　[千岛湖月夜精修版](#千岛湖月夜精修版)　·　[最忆是杭州](#最忆是杭州双配乐版)　·　[北京](#北京飞行精修版)　·　[千岛湖水滴拟音版](#千岛湖水滴拟音版)　·　[千岛湖清音版](#千岛湖清音版)　·　[杭州](#杭州精修版)

在 macOS Apple Silicon、Python 3.12、Clang 和 FFmpeg 9.0.2 上验证。需要 C++17 编译器、Make、FFmpeg 和 ffprobe，FFmpeg 需包含 `libx264`、`libx264rgb` 与 AAC 编码器。建议留出至少 4 GB 可用空间。已有源码时，从仓库根目录创建虚拟环境即可。

```sh
git clone https://github.com/wifecooky/hear-city.git
cd hear-city
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 东京四季漫游终审精修版

~~~sh
make tokyo-cover    # 单独绘制视频号主页和分享卡片两张封面
make tokyo-check    # 检查 21 镜、船桨、步态、手部接触与声音时点
make tokyo-sound    # 重建 106 条声音事件，有本地原曲时同时混音
make tokyo          # 渲染并校验 1080p48 和 720p48 两版
~~~

默认可离线生成带拟音的完整影片。复现发行版配乐时，把有权使用的《四季合影》B 版原曲放到 `build/tokyo/Tokyo-B.m4a`。已有无声母片时，执行 `make tokyo-mux` 即可重做声音和封装。成片在 `outputs/tokyo/`。详见[东京篇制作说明](src/tokyo/)。

### 成都黄鹂相寻手部精修版

~~~sh
make chengdu-cover    # 单独绘制视频号主页和分享封面
make chengdu-check    # 字形、黄鹂对唱、38 条动作轨迹、川剧变脸遮挡和剧照
make chengdu-sound    # 合成 131 处拟音，提供本地原曲时也生成配乐和混音
make chengdu          # 从头渲染并验证 1080p48 与 720p48 两版
~~~

默认离线生成独立拟音版。要复现发行版的配乐，请将已有使用权限的《听见成都 · 留个座》A 版原曲放在 `build/chengdu/Chengdu-A.m4a`。保留静音母片时可以用 `make chengdu-mux` 只重做声音和封装。成片写入 `outputs/chengdu/`。详见[成都篇制作说明](src/chengdu/)。

### 南京燕子归书完整版

~~~sh
make nanjing-cover    # 单独绘制视频号主页和分享封面
make nanjing-check    # 17 张样帧、28 条动作轨迹、翼尖和文字遮挡检查
make nanjing-sound    # 单独生成拟音，提供本地原曲时也生成配乐和混音
make nanjing          # 检查、渲染、合成并验证 1080p48 和 720p48
~~~

无需联网即可生成拟音版。已有可使用的《一城入书》A 版原曲时，将它放在 `build/nanjing/Nanjing-A.m4a`。已有静音母片可用 `make nanjing-mux` 重新合成。成片写入 `outputs/nanjing/`。详见[南京篇制作说明](src/nanjing/)。

### 哈尔滨精修完整版

```sh
make harbin-cover   # 单独绘制个人主页和分享卡片两张封面
make harbin-check   # 15 张关键帧和 43 条动作轨迹检查
make harbin-sound   # 单独生成拟音，有原曲时也生成配乐剪辑和混音
make harbin         # 逐帧绘制、合成 1080p48 和 720p48、检查成片
```

视频保存在 `outputs/harbin/`。默认可离线生成完整拟音版。有权使用成都 A 原曲时，将其放在 `build/harbin/Chengdu-A.m4a`。已有母片可用 `make harbin-mux` 重新混音并导出两档成片。详见[哈尔滨制作说明](src/harbin/)。

### 北京拟音精修版

```sh
make beijing-postcard-cover    # 视频号主页和分享封面
make beijing-postcard-check    # 18 条接触轨迹、两张检查图和横屏剧照
make beijing-postcard-sound    # 生成拟音和混音，无需渲染画面
make beijing-postcard          # 生成两档完整影片、18 秒试看和独立拟音视频
```

结果写入 `outputs/beijing-postcard/`。没有原曲时可离线生成带拟音的全片。有权使用两首 Suno A 原曲时，分别放在 `build/lake48/suno/A.m4a` 和 `build/silkcut/suno/A.m4a`。已有无声母片时，可用 `make beijing-postcard-mux` 重新混音封装。详见[北京拟音精修版制作说明](src/beijing/postcard/)。

### 重庆过江竖屏版

```sh
make chongqing-portrait-cover   # 单独绘制 1080 × 1920 封面
make chongqing-portrait-proof   # 预览 15 个竖屏画面
make -j 4 chongqing-portrait    # 离线生成两种尺寸的拟音版
make chongqing-portrait-verify  # 核对两版画面、音轨和 7 组动作轨迹
```

成片和封面写入 `outputs/听见重庆-过江竖屏版/`。如需还原发行版声音，按[竖屏制作说明](src/chongqing/portrait/#沿用发行版声音)用 `CHONGQING_MIX` 指定横版完整 MP4。程序只读取其中的 AAC 音轨，画面由竖屏源码逐帧生成。

### 重庆过江精修版

```sh
make chongqing-cover     # 单独生成视频号主页与分享封面
make chongqing-proof     # 检查 11 组运动轨迹，输出 12 个关键画面
make -j 4 chongqing      # 逐帧渲染并合成，缺少配乐时输出拟音版
make chongqing-verify    # 核对帧数、时间戳、声音和动作
```

成片写入 `outputs/听见重庆-过江精修版/`。如有可使用的 Suno B 原曲，放在 `build/chongqing/Suno-B.m4a`。也可用 `make chongqing CHONGQING_SCORE=/path/to/score.wav` 混入自备的 75 秒配乐。[重庆制作说明](src/chongqing/README.md)列出了分轨、原速与半速审片命令。

### 苏州行舟入画版

```sh
make suzhou-cover        # 单独生成视频号主页与分享封面
make suzhou-proof        # 先检查 8 个关键画面
make -j 4 suzhou         # 渲染画面和 36 个拟音事件，有本地配乐时一并混音
make suzhou-verify       # 检查帧数、时间戳、音轨和动作轨迹
```

成片写入 `outputs/听见苏州-行舟入画/`。没有原曲时可离线生成 1080p 独立拟音版。已有可使用的 97.8 秒原曲时，放在 `build/suzhou/Suno-B.m4a`。也可用 `make suzhou SUZHOU_SCORE=/path/to/score.wav` 换成自备的 66 秒配乐。详见[苏州制作说明](src/suzhou/README.md)。

### 千岛湖月夜精修版

只需[视频号封面](#千岛湖视频号封面)时，运行 `make lake48-cover`。

先将有权使用的两首原曲分别放到 `build/lake48/suno/A.m4a` 和 `build/lake48/suno/B.m4a`。脚本在本地混音，首次运行会通过 curl 下载并校验 [CC0 乐器采样](src/silkcut/README.md#录音来源)。不会向 Suno 发起生成请求。

```sh
make -j 4 lake48
make lake48-verify
```

成片和片尾预览保存在 `outputs/听见千岛湖-月夜精修/`。没有原曲也可以执行 `make -j 4 lake48-chamber`，用本地室内乐生成同一画面的完整影片。只想调整配乐时，可保留母片和拟音，执行 `make lake48-mux`。更多步骤见[制作说明](src/lake48/README.md#本地制作)。

### 最忆是杭州双配乐版

只需雨巷精修版的[视频号封面](#杭州视频号封面)时，运行 `make silkcut-cover`。

先准备两段有权使用的原曲，分别保存为 `build/silkcut/suno/A.m4a`、`build/silkcut/suno/B.m4a`。本地混音程序读取 72 至 73 秒的音频，不会向 Suno 发起生成请求。仓库未附独立原曲。第一次制作拟音时需联网用 curl 下载 [CC0 乐器采样](src/silkcut/README.md#录音来源)。

```sh
make -j 4 silkcut-picture
make silkcut-audio
make silkcut-mux
make silkcut-verify
```

没有 Suno 音频时，可直接运行 `make -j 4 silkcut-chamber`，生成同一画面搭配本地编曲的完整影片。只看转场可运行 `make silkcut-proof`。

### 最忆是杭州水声精修版

从源码渲染整片并核对两份视频，在仓库根目录运行以下命令。

```sh
make -j 4 afterrain-water
make afterrain-water-verify
```

- `make afterrain-water` 先渲染无笛版，再复用画面生成水声精修版。两份 48 帧正片、首尾试听和单独的 M4A 音轨都保存在 `outputs/`。
- 已有 [v1.4.0 的两份 MP4](https://github.com/wifecooky/hear-city/releases/tag/v1.4.0) 时，将它们原名放进 `outputs/`，第一步改用 `make afterrain-water-remux`，即可跳过画面渲染。
- `make afterrain-water-sound` 单独生成配乐、拟音和总混音。分轨位于 `build/afterrain/quiet-lake/`。
- `make afterrain-water-verify` 逐帧检查两份成片的 3,456 帧画面与时间戳，比对音轨并解码试听片段。分镜预览及旧版命令见[四季篇制作说明](src/afterrain/README.md#本地制作)。

### 北京飞行精修版

先看分镜，再生成整片。只想检查动作时，运行 `make beijing-check` 即可。

```sh
make beijing-preview
make -j 4 beijing
make beijing-verify
```

- `make beijing-preview` 生成 13 张关键帧和片名封面。只要封面可运行 `make beijing-cover`。
- `make -j 4 beijing` 生成三份 60 秒正片、14 秒行走预览、12 秒飞行与收翅预览和封面。只需一种帧率时，选 `make -j 4 beijing-24` 或 `make -j 4 beijing-48`。
- `make beijing-sound` 单独合成配乐、鸽哨、环境拟音和总混音，保存在 `build/beijing/audio/`。
- `make beijing-verify` 在完整导出后运行，检查动作和五份视频，核对三份正片的音轨。详见[北京篇制作说明](docs/beijing.md)。

### 千岛湖水滴拟音版

在仓库根目录运行以下命令，即可从源码渲染两种分辨率的成片并验证。

```sh
make -j 4 qiandao-foley
make qiandao-foley-verify
```

- 两份视频在 `outputs/` 下，文件名分别以 `60秒水滴拟音版-1080p.mp4` 和 `60秒水滴拟音版-720p.mp4` 结尾。清音版使用独立的文件名。
- 只想调声音时，运行 `make qiandao-foley-sound`。在 `build/qiandao/foley/` 下可以听到总混音 `mix.wav`、原配乐底轨 `bed.wav`、动作拟音 `fx.wav` 和新增编曲 `arrangement.wav`。三条分轨在总音量调整前导出。
- 已有 [v1.1.0 的两份清音版 MP4](https://github.com/wifecooky/hear-city/releases/tag/v1.1.0) 时，可将 `qiandao-clear-1080p.mp4` 和 `qiandao-clear-720p.mp4` 原名放在 `outputs/` 下，运行 `make qiandao-foley-remux`。这也是 v1.2.0 的发行方式，直接复制原视频流，只替换音轨。
- `make qiandao-foley-verify` 解码两份成片，检查 1,440 帧画面、开场静音、首尾水滴同步和两版音轨一致性，并核对拟音分轨中气泡与车铃的左右位置。

<details>
<summary>可选实验 · 从自己的五段声音提取节奏</summary>

按[豆包拟声词与参数](#豆包拟声词与参数)中的节奏数据名准备 `wave.aac`、`bubble.aac`、`bird.aac`、`wing.aac`、`bell.aac`，放进 `build/takes/`。运行下面的命令，把结果与 [qiandao-rhythm.json](assets/qiandao-rhythm.json) 对照。命令只写入实验文件，不会改动默认节奏。

```sh
python3 src/qiandao/rhythm.py build/takes > build/experimental-rhythm.json
```

</details>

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

本地渲染会复用 `build/` 中未改动的分镜。内存紧张时可把 `-j 4` 改成 `-j 2`。编译器、字体和编码器会影响本地生成的文件，发行页的 SHA-256 用于核对直接下载的 MP4。

## 源码导览

[东京四季漫游终审精修版](src/tokyo/)　·　[成都黄鹂相寻手部精修版](src/chengdu/)　·　[南京燕子归书完整版](src/nanjing/)　·　[哈尔滨精修完整版](src/harbin/)　·　[北京拟音精修版](src/beijing/postcard/)　·　[苏州行舟入画版](src/suzhou/)　·　[千岛湖月夜精修版](src/lake48/)　·　[杭州四季篇](src/silkcut/)　·　[水声精修版](src/afterrain/)　·　[听见杭州与共享绘图代码](src/)　·　[千岛湖水下狮城篇](src/qiandao/)　·　[北京](src/beijing/)　·　[验证脚本](tests/)

| 想调整 | 源码入口 |
| --- | --- |
| 新城市的分镜、画面、音轨与交付 | [hear-city 技能说明](skills/hear-city/SKILL.md)、[脚本](skills/hear-city/scripts/) 和 [测试](skills/hear-city/tests/) |
| 东京的四季合影与环境声 | [船桨与倒影](src/tokyo/moat.py) · [相机与手机](src/tokyo/friends.py) · [风铃](src/tokyo/sumida.py) · [花火](src/tokyo/sparks.py) · [相册](src/tokyo/album.py) · [声音](src/tokyo/foley.py) · [封面](src/tokyo/cover.py) |
| 成都的握签、执扇与黄鹂相寻 | [手指与袖口](src/chengdu/grip.py) · [握签逐帧检查](src/chengdu/handcheck.py) · [黄鹂飞行](src/chengdu/birds.py) · [川剧动作](src/chengdu/performance.py) · [戏台到锦江](src/chengdu/passage.py) · [拟音](src/chengdu/sound.py) |
| 南京的持剪、归燕与秦淮倒影 | [手指与剪刀](src/nanjing/shears.py) · [燕子飞行](src/nanjing/swift.py) · [归书落墨](src/nanjing/homeflight.py) · [秦淮河](src/nanjing/qinhuai.cpp) · [动作检查](src/nanjing/motion.py) |
| 哈尔滨的采冰、鸽群、滑道与冰城夜景 | [采冰](src/harbin/hauling.py) · [鸽群](src/harbin/pigeons.py) · [滑道](src/harbin/ride.py) · [广场机位](src/harbin/framing_park.py) · [烟花](src/harbin/pyro.py) · [轨迹检查](src/harbin/checks.py) · [封面](src/harbin/cover.py) |
| 重庆竖屏的跟拍、构图和封面 | [李子坝与梯坎](src/chongqing/portrait/day9.py) · [灯笼与火锅](src/chongqing/portrait/supper.py) · [索道与江岸](src/chongqing/portrait/river9.py) · [逐帧绘制](src/chongqing/portrait/portrait.py) · [封面](src/chongqing/portrait/poster.py) |
| 重庆的梯坎、弯梁、索道与两江夜色 | [下阶](src/chongqing/traveller.py) · [列车](src/chongqing/railway.py) · [索道](src/chongqing/passage.py) · [楼灯](src/chongqing/evening.py) · [倒影](src/chongqing/river.cpp) · [混音](src/chongqing/finish.py) · [封面](src/chongqing/cover.py) |
| 苏州的船、扇窗、倒影与拟音 | [航线](src/suzhou/course.py) · [扇窗](src/suzhou/aperture.py) · [水面](src/suzhou/canal.cpp) · [拟音](src/suzhou/foley.py) · [配乐剪辑](src/suzhou/arrange.py) |
| 千岛湖月夜精修版的 12 段画面、白鹭与红帆 | [render.py](src/lake48/render.py) 和 [crossing.py](src/lake48/crossing.py) |
| 天屿大桥的日落、月升、灯影和游船返航 | [evening.py](src/lake48/evening.py) |
| 千岛湖的独立拟音、双配乐混音与钢琴尾奏 | [sound.py](src/lake48/sound.py) 和 [suno.py](src/lake48/suno.py) |
| 月夜精修版的母片、片尾预览和三音轨对照 | [master.py](src/lake48/master.py)、[excerpts.py](src/lake48/excerpts.py) 和 [compare.py](src/lake48/compare.py) |
| 《最忆是杭州》双配乐版的 16 个镜头、红伞和采茶动作 | [picture.py](src/silkcut/picture.py)、[parasol.py](src/silkcut/parasol.py)、[harvest.py](src/silkcut/harvest.py) 和 [flow.cpp](src/silkcut/flow.cpp) |
| 《最忆是杭州》双配乐版的音效、混音与检查 | [effects.py](src/silkcut/effects.py)、[audition.py](src/silkcut/audition.py) 和 [verify.py](src/silkcut/verify.py) |
| 水声精修版的 15 个镜头、转场与导出 | [edit.py](src/afterrain/edit.py)、[render.py](src/afterrain/render.py) 和 [export.py](src/afterrain/export.py) |
| 西湖月色、雨巷红伞、夏荷锦鲤与钱塘烟花 | [lake.py](src/afterrain/lake.py)、[canal.py](src/afterrain/canal.py)、[garden.py](src/afterrain/garden.py) 和 [river.py](src/afterrain/river.py) |
| 西湖桨声、首尾水波与试听片段 | [quiet_lake.py](src/afterrain/quiet_lake.py) 中的 `blade`、`lake` 和 `preview` |
| 无笛版的钢琴、短弦、拟音与混音 | [score.py](src/afterrain/score.py) 中的 `felt`、`silk_pair`、`foley` 和 `mix` |
| 北京拟音精修版的 16 个镜头、举机动作与两次定格 | [shots.py](src/beijing/postcard/shots.py)、[traveller.py](src/beijing/postcard/traveller.py) 和 [album.py](src/beijing/postcard/album.py) |
| 北京飞行精修版的 13 个镜头与两种帧率 | [timeline.py](src/beijing/timeline.py)、[render.py](src/beijing/render.py) 和 [export.py](src/beijing/export.py) |
| 前门、太和殿和桥上的行人 | [walk.py](src/beijing/walk.py) 中的 `foot`、`pose` 和 `figure` |
| 鸽群飞行、翼尖和归巢收翅 | [pigeon.py](src/beijing/pigeon.py)、[wing.py](src/beijing/wing.py) 和 [arrival.py](src/beijing/arrival.py) |
| 北京的配乐、鸽哨与环境拟音 | [orchestra.py](src/beijing/orchestra.py)、[foley.py](src/beijing/foley.py) 和 [mix.py](src/beijing/mix.py) |
| 千岛湖的鱼群、牌坊、水电站和骑行 | [scenes.py](src/qiandao/scenes.py) 中的 `guide`、`arch`、`headworks` 和 `cyclist` |
| 群岛地形与蓄水过程 | [terrain.cpp](src/qiandao/terrain.cpp) 和 [reservoir.cpp](src/qiandao/reservoir.cpp) |
| 千岛湖的切点、水线和树干转场 | [timeline.py](src/qiandao/timeline.py)、[render.py](src/qiandao/render.py) 和 [transitions.cpp](src/qiandao/transitions.cpp) |
| 千岛湖的气泡、车铃、振翅与和声 | [foley.py](src/qiandao/foley.py) 中的 `bubble`、`vibrate`、`wingbeat` 和 `line_note` |
| 五组拟声词的节奏 | [rhythm.py](src/qiandao/rhythm.py) 和 [qiandao-rhythm.json](assets/qiandao-rhythm.json) |
| 千岛湖的横幅、封面和成片导出 | [cover.py](src/qiandao/cover.py) 和 [export.py](src/qiandao/export.py) |
| 白鹭振翅、采茶动作、桥上行人 | [film.py](src/film.py) 中的 `wing_pose`、`picker`、`stepfoot` 和 `walker` |
| 水面倒影、纸张颗粒、转场 | [fx.cpp](src/fx.cpp) 中的 `liquid`、`printgrain` 和 `join` |
| 九段分镜的切点与重叠帧 | [build.py](src/build.py) 中的 `T` 和 `pads` |
| 地名、题字、字幕与成片编码 | [finish.py](src/finish.py) 中的 `places`、`typ`、`captions` 和 `encode` |

## 声音与字体

苏州水声底材节选自 AugustSandberg 的 [Kayaking in calm weather](https://freesound.org/people/AugustSandberg/sounds/509323/)（CC0）。[水声片段](assets/suzhou/water.wav)与合成的木轴声分开制作，详见[采样与拟音](src/suzhou/README.md#采样与拟音)。

单人旁白使用 `zh-CN-XiaoxiaoNeural` 合成。仓库包含渲染所需的十段单声道 WAV。若想试录新台词，可另行安装 `edge-tts` 后运行 `python src/record.py`。这一步会将 [lines.txt](assets/voice/lines.txt) 中的台词发送给在线语音服务，试听文件保存在 `build/voice-takes/`，不会覆盖原录音。

书法题字使用 [马善政毛笔楷书](assets/fonts/MaShanZheng-OFL.txt)，中文地名和字幕使用 [Noto Serif SC](assets/fonts/NotoSerifSC-OFL.txt)。东京浅草的匾额、灯笼和木牌使用 [Yuji Syuku](assets/fonts/Yuji-OFL.txt)。三款字体随附 SIL Open Font License 1.1。英文小标题优先使用 macOS 自带的 Didot，找不到时使用 Noto Serif SC。不同平台的字形和编码结果可能略有差异。
