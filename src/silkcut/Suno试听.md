# 最忆是杭州 · Suno 试听

两首曲子都来自 Suno 同一轮生成。用 Advanced 模式选择 v6-mini，时长设为 1 分 12 秒，标题为《最忆是杭州 · 四季》。歌词留空，Weirdness 和 Style Influence 保持默认值 50，Max Mode 和 Personalize 关闭。两份混音共用同一条 48 kHz 立体声效果音轨，以及精修红伞和采茶动作后的 48 帧画面。

- [A 原曲](https://suno.com/song/0a293f08-bf89-4684-aedb-05d688975629) 的拨弦更清晰，末段慢慢收进钢琴。开头有几处带滑音的高音，混音时已压低。
- [B 原曲](https://suno.com/song/07941419-24e6-4e42-9912-195aa8446b9e) 的弦乐推进更明显。茶盏落下时让出注茶声，钱塘江上再展开。55 秒进入雪景时放轻弦乐，最后一和弦收得更轻。

[查看实际提交的 Styles 原文](../../README.md#suno-配乐-prompt)

## 本地重混

原曲由 Suno 官方下载功能取得，放在仓库已忽略的 `build/silkcut/suno/A.m4a` 和 `B.m4a` 中。实际长度分别约为 72.4 秒和 72.1 秒。完成画面和效果音渲染后，在仓库根目录运行以下命令。

```sh
make silkcut-mux
make silkcut-verify
```

程序保留原曲速度，按分镜调整音乐音量、片头高音和结尾衰减，混音目标为 −16 LUFS。每首导出纯配乐和混音 M4A，以及 1080p、720p 两份视频。原曲保持不变。

本次使用 Suno Free，成片仅供个人非商业试听。商业宣传前需要另行解决音乐授权。[Suno 免费方案说明](https://help.suno.com/en/articles/9601601)及[服务条款](https://suno.com/terms)。
