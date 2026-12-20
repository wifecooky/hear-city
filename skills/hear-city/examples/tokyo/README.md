# 听见东京 · 四次快门

蓝衣女孩想给朋友拍齐东京四季。春天她们在千鸟渊划船，夏天花火照亮朋友的脸，秋天留下银杏。冬夜，手机里出现了蓝衣女孩自己的三张照片。原来朋友一直在拍她。第四声快门终于把两个人留在同一张照片里。

用同一台相机和另一部手机串起四次旅行。画面让观众先看懂谁在拍谁，再让他们和人物一起发现相册里的秘密。银座线换乘留 1.625 秒，隅田川花火远景留 6.5 秒，后接朋友的表情。片名用「听见东京」，离别时用「再见东京」。其他城市按当地体验选择主线，不固定四季或双人。

## 离线验证

沿用[环境配置](../../references/commands.md#环境与示例)，在含东京源码的 hear-city 仓库根目录运行。字体、声音日志和封面来自影片仓库，Skill 安装包只含示例清单。`scene.json` 是风铃镜头第 900 至 989 帧的蒙版测量记录。`sync.json` 依据快门、花火、自拍倒计时的画面时刻和拟音偏移编写。参见[字段说明](../../references/audits.md)。

```sh
R="$PWD"
T="$R/src/tokyo"
E="$K/examples/tokyo"
D="$R/build/东京复查-v1"
python3 "$S/scene_check.py" "$E/scene.json" --project "$T" --report "$D/场景.json"
python3 "$S/typography.py" "$E/typography.json" --fonts "$R/assets/fonts" --report "$D/文字.json"
python3 "$S/audio_audit.py" "$T/sources/sound48.json" --seconds 72 --sync "$E/sync.json" --report "$D/同步.json"
```

若本地已有 72 秒的 1080p48 终审片，把 `V` 指向该 MP4。`lantern.py` 针对这版剪辑和摄影机，解码两盏灯笼的深色字形，按运动轨迹消除镜头推拉，估算字心相对该字中位位置的偏移。其他影片换用相应的取样方式。

```sh
python3 "$E/lantern.py" "$V" "$D/字心.json"
python3 "$S/typography.py" "$D/字心.json" --fonts "$R/assets/fonts" --report "$D/跟踪.json"
python3 "$S/frame_audit.py" "$V" --project "$T" --report "$D/逐帧.json"
```

先看 12.250、29.875、43.125、66.000 秒四次快门，查有没有白闪和照片硬停。再看 25.125、29.250 秒花火刚亮起的前后几帧。局部变化大可能正是预期的花火。仅用声音日志能查 106 条事件中的 15 个指定落点，分轨电平另需本地音频。

## 重建双封面

以下命令在临时副本中只执行本地封面目标，逐字节比对仓库样图，无需配乐。`--run` 放在所有选项之后。需另查已下载的发行文件时，在它之前加 `--checksums "$RELEASE/SHA256SUMS"`。

```sh
python3 "$S/reproduce.py" "$R" --readme README.md --readme src/tokyo/README.md \
  --sources src/tokyo/sources/foley.json --require assets/fonts/Yuji-OFL.txt \
  --compare outputs/tokyo/tokyo-channels-3x4.jpg docs/tokyo-channels-3x4.jpg \
  --compare outputs/tokyo/tokyo-channels-4x3.jpg docs/tokyo-channels-4x3.jpg \
  --report "$D/双封面.json" --run make PYTHON="$(command -v python3)" tokyo-cover
```

完整配乐版需要另备有权使用的 Suno 原曲。校验 1080p 和 720p 的发行文件不表示已重新渲染影片。720p 采用多线程限码率压制，重复导出时文件哈希可能不同。
