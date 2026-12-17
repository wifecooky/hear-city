# 听见一座城 · hear-city

从一句旅行愿望、一种当地声音，做到分镜预演、独立音轨、画面精修、成片校验和视频号素材。适用于本系列的无旁白动画项目。

**日常使用**

> 用 $hear-city 做《听见苏州》。主角是清晨推开木窗的人，从桥洞里传来的船声开始。先做故事和动态分镜，给我看开场与结尾怎么呼应。

> 用 $hear-city 检查这两版 MP4，确认画面一致，找出需要回听的时间点。先别重渲。

**手机竖屏**

> 用 $hear-city --portrait 做《听见重庆》。保留过江版的节奏和声音，先看手机竖屏动态分镜。

`--portrait` 等同于 `--aspect 9:16`。默认横屏。竖版支持 1080 × 1920 母片、720 × 1280 轻量版、9:16 海报和两张视频号封面。已有横版项目也可[单独渲染竖版](references/commands.md#选择画幅)，原有分镜与母片会保留。

**文件入口**

- [技能说明](SKILL.md)与[导演笔记](references/directing.md)
- [安装依赖、跑示例和使用脚本](references/commands.md)
- [动作与转场检查](references/commands.md#动作与转场检查)逐帧核对朝向、接触、鞋底穿阶和匹配转场。
- [局部重渲复查](references/commands.md#局部重渲复查)找出计划外的画面变化，导出接缝前后的新旧原速与半速片段。
- [景德镇分镜](examples/film.json)与[示范绘图代码](examples/porcelain.py)

**移到另一台电脑**

将本目录整体放到 `~/.agents/skills/hear-city/`，确认 `SKILL.md` 直接在该目录下。按执行手册准备依赖。可在新会话中用 `$hear-city` 明确调用。[Codex 技能目录说明](https://developers.openai.com/codex/skills/)

脚本不含上次使用的账号、登录信息或 Suno 原曲。每座城市单独取材、绘制和编排。景德镇示例用于检查分镜节奏，尚未精修。
