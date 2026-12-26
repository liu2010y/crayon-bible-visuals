# 蜡笔风圣经教学插图（crayon-bible-visuals）

给主日学同工用的 Claude Code 插件，主要做这几件事：

- **把圣经故事 PPT 改画风**：把写实、可能吓到小朋友的图片，重画成蜡笔/彩铅风格，生成一份新的 PPT。
- **插入经文类页面**：经文页、真理口令页、带拼音的金句页和金句讲解页，可以插到指定的页后面。
- **导出单张图片**：任意一页都能导出成 1920×1080 的图片。
- **做 A4 打印教具**：例如五饼二鱼，每张纸一个物品，合成一个 PDF。

画面规则是在实际教幼儿班的过程中总结出来的，比如不画大特写、不画凶的表情、对话框要指向说话的人。完整清单见 `skills/crayon-bible-visuals/references/design-rules.md`。

## 安装（只需一次）

### 1. 先装好这几样

| | Mac | Windows |
|---|---|---|
| Claude Code | https://claude.com/claude-code | 同左 |
| Python 3 | 系统自带或 `brew install python` | https://www.python.org/downloads/ （安装时勾选 “Add python.exe to PATH”） |
| Python 库 | `python3 -m pip install python-pptx pillow` | `python -m pip install python-pptx pillow` |
| 浏览器 | Google Chrome | Edge 自带即可，或装 Chrome |

### 2. 安装插件

**网页版 claude.ai**（不用装上面表格里的东西）：

1. 用电脑浏览器打开 https://claude.ai/customize ，进 Plugins，点 Add → Add marketplace → Add from a repository。
2. 填 `liu2010y/crayon-bible-visuals`，再安装里面的插件。
3. 在 Settings → Capabilities 里打开代码执行（Code execution and file creation）。
4. 新开对话，先说「检查一下蜡笔风插图的环境」。云端能不能出图取决于当时的环境，显示「环境就绪」再开始。

**Claude Code** 里输入：

```
/plugin install crayon-bible-visuals --marketplace liu2010y/crayon-bible-visuals
```

出现 `Add marketplace?` 时按 `y`，然后选择安装范围（直接按回车，默认是“用户”范围）。

也可以在系统终端里运行：

```
claude plugin install crayon-bible-visuals --marketplace liu2010y/crayon-bible-visuals
```

用桌面版 Claude 的话：点输入框旁边的 +，选 Plugins，再选 Add marketplace，填 `liu2010y/crayon-bible-visuals`，然后点 Add plugin。

如果是拿到了文件夹（没有走 GitHub），用下面两行代替：

```
claude plugin marketplace add <插件文件夹路径>
claude plugin install crayon-bible-visuals@crayon-bible-visuals
```

### 3. 检查环境

装好后对 Claude 说一句「检查一下蜡笔风插图的环境」，它会运行环境检查，并告诉你还缺什么。

## 怎么用

直接用中文说要做什么就行。也可以先输入 `/crayon-bible-visuals`，后面跟上要做的事：

- 「把 `D:\主日学\第五课.pptx` 改成蜡笔风」
- 「在第 3 页后面加一页经文：约翰福音 3:16 神爱世人」
- 「在第 5 页后面加一张真理口令：耶稣是神的儿子」
- 「第 9 页后面加金句，以弗所书 1 章 7 节上，要带拼音」
- 「把真理口令和金句导出成单独的图片」
- 「做 A4 打印用的五饼二鱼，五张饼两条鱼，每张不一样」

Claude 会在你的 PPT 旁边建一个「…_蜡笔风工作区」文件夹，里面放这一课的图和源码，之后想改哪一页都能接着改。新做的 PPT 会另存成新文件，不会覆盖原来的文件。

## 更新插件

```
claude plugin update crayon-bible-visuals@crayon-bible-visuals
```

## 文件结构

```
skills/crayon-bible-visuals/
├── SKILL.md            Claude 按这个流程工作
├── scripts/            画图库、出图、PPT 工具、经文页模板、A4 打印
├── references/         幼儿友好画面规则、画图 API 速查
└── examples/           第三、四、六课和风浪故事的场景，经文页 spec，五饼二鱼打印素材
```

## 许可证

代码和本仓库里自己画的插图用 [MIT 许可证](LICENSE)。

本仓库不包含、也不授权任何教材的原图、原 PPT 或教师本，它们的版权属于各自的权利人。用这个工具改编教材时，请自行确认有权使用和分享。
