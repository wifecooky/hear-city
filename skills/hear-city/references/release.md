# Skill 打包与发行

## 本地检查

用 Python 3.12 标准库即可。从仓库根目录运行。若从独立开发目录维护 Skill，将 `S` 设为开发目录的 `scripts`，`--repo` 仍指向仓库。按当前版本设置 `OUT`，使用尚未创建的目录。

```sh
S="$PWD/skills/hear-city/scripts"
OUT="$PWD/outputs/hear-city-v2.3.0"
python3.12 "$S/release.py" build --repo "$PWD" --out "$OUT"
python3.12 "$S/release.py" check --repo "$PWD" --out "$OUT"
```

- `build` 从 `SKILL.md` 读取版本号，按允许的文件类型生成 `hear-city-v2.3.0.zip` 和 `SHA256SUMS`。压缩包内只有一个 `hear-city/` 目录。已有目录不会被覆盖。`check` 只核验已有包。
- 两个命令逐文件比对脚本所在的 Skill 目录、`~/.agents/skills/hear-city` 和仓库的 `skills/hear-city`。安装位置不同可传 `--installed`。遇到版本差异，先核对并合并改动。
- 脚本过滤缓存和临时输出，拒绝待打包的符号链接，检测常见私人路径和凭证。发布前还要人工复核文件清单、示例使用权与敏感信息。
- 本地检查包括仓库首页和 Skill 文档中的相对链接、图片和标题锚点。核验 ZIP 的 SHA-256、清单和每个文件后，从压缩包临时解压，复现[哈尔滨的两份表](commands.md#哈尔滨自审示例)与景德镇横竖两版的 3,120 帧时间线，并复核[东京风铃镜头的 90 帧采样](../examples/tokyo/README.md)。完整测试另在装好依赖的 Skill 目录运行 `python3.12 -m unittest discover -s tests -v`。

## 发布后核验

`release.py` 不会提交代码、打标签或上传文件。发布须有用户授权。影片和 Skill 的发行记录分开维护，保留最新影片的 Latest 标记。

1. 发布前记下最新影片的标签。`FILM_TAG="$(gh release view --repo wifecooky/hear-city --json tagName --jq .tagName)"`。复核它对应影片。
2. 确认仓库包含本次变更，发布标签 `hear-city-vX.Y.Z` 指向正确提交。为该标签创建单独的 GitHub Release，使用 `--verify-tag --latest=false`，附上这次生成的 ZIP 和 `SHA256SUMS`。核对 README 的安装说明、示例入口和下载链接。
3. 发布后使用同一份本地包联网复核。下面的命令只读取 GitHub，需安装并配置 GitHub CLI。

```sh
python3.12 "$S/release.py" verify-remote --repo "$PWD" --out "$OUT" \
  --github wifecooky/hear-city --film-tag "$FILM_TAG"
```

脚本先重复本地检查，再核对最新影片标签、下载指定版本的 ZIP 和校验表，逐字节比较，并用发行清单核对仓库首页中的本仓库发行页及附件链接。不抓取第三方页面，不下载影片。若失败，报告不一致项，保留本地包和已有发行记录供排查。
