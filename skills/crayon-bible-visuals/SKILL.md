---
name: crayon-bible-visuals
description: 主日学/儿童圣经课的蜡笔风（彩铅手绘）插图工具。用于：把圣经故事 PPT 里吓人或写实的图片改成幼儿友好的蜡笔风并生成新 pptx；在 PPT 指定位置插入经文页、真理口令页、金句页（带拼音）；把某页导出成单独图片；做 A4 打印用的教具素材（如五饼二鱼）合成 PDF。用户提到 蜡笔风、幼儿班、主日学 PPT、圣经故事视觉、金句视觉、经文页、真理口令、拼音金句、打印素材 时使用。
---

# 蜡笔风圣经教学插图

所有回复用简体中文。这套工具给主日学同工用，用户多半不是技术人员：说明要简单，少讲代码。

下文 `<SKILL>` 指本 skill 的目录（加载时显示的 Base directory）。
`PY` 指 Python 命令：Mac / Linux 用 `python3`，Windows 用 `python`；不行时试 `py`。

## 0. 第一次使用先检查环境

```
PY <SKILL>/scripts/check_env.py
```

缺什么按提示装：

- `PY -m pip install python-pptx pillow`
- 浏览器需要 Google Chrome 或 Microsoft Edge。Windows 一般自带 Edge。
- 如果找不到浏览器，设置环境变量 `CHROME_PATH`。

### 在 claude.ai 网页版 / 手机 App 里运行时

- 这里是云端 Linux，用不到用户电脑上的浏览器。`render.py` 会自动找云端自带的 Chromium（包括 Playwright 的）。
- 检查环境说找不到浏览器时，先试 `python3 -m playwright install chromium`；还不行就直接告诉用户「这个环境出不了图」，不要用别的画法凑合。
- 用 `fc-list :lang=zh` 确认有中文字体。没有时先试着安装 Noto Sans CJK；装不上就告诉用户文字会显示成方框，不要交付。
- 工作区建在当前可写的工作目录，不要写进 skill 目录或上传目录（可能只读）。
- 做完后把新 PPT 作为文件交给用户下载，并把工作区打包成 zip 一起给，下次想接着改时让用户再上传。

## 1. 建工作区（必须）

- 在用户的文件旁边建一个 `<课名>_蜡笔风工作区/` 文件夹。
- 这一课的所有东西都放在里面：场景脚本 `scenes.py`、`pages.json`、`plan.json`、`html/`、`png/`、原图 `orig/`。
- 不要放系统临时目录，那里会被清理掉，之后就没法再改了。

## 2. 读懂原 PPT

```
PY <SKILL>/scripts/pptx_tools.py info "原.pptx" --extract 工作区/orig
```

- 逐张看 `orig/` 里的原图，记下每页讲什么。
- 用 md5 判断这份 PPT 和以前做过的是不是同一套图。如果是，可以直接复用以前的场景。
- 对照 `<SKILL>/references/design-rules.md`，列出每页哪里可能吓到幼儿、准备怎么改。
- 页数多或改动大时，先用一句话逐页告诉用户打算怎么画，再开始画。

## 3. 画场景（16:9）

1. 写 `工作区/scenes.py`。
   - API 见 `<SKILL>/references/drawing-api.md`。
   - 完整范例：`<SKILL>/examples/lesson6_scenes.py`（14 页），`examples/lesson3_scenes.py`（11 页，每页附了“为什么这样画”的说明）、`examples/storm_scenes.py`（12 页，海、船、风暴、地图）、`examples/lesson4_scenes.py`（7 页，人多的场景、走远的背影）。
   - 基本写法：

     ```python
     import os, sys
     sys.path.insert(0, r'<SKILL>/scripts')
     from kit16 import *

     def s1():
         return street(), [person(150, 246, .9, 'jesus', 'open', 'smile', ('down', 'gesture'))], bubble(...)

     SCENES = [(1, '标题页', s1), ...]

     if __name__ == '__main__':
         write_pages(SCENES, sys.argv[1])
     ```

   - 每页一个函数，参照原图的内容和构图，但要遵守幼儿友好规则。
2. 出图并检查：

   ```
   PY 工作区/scenes.py 工作区/html
   PY <SKILL>/scripts/render.py pngs 工作区/html 工作区/png
   PY <SKILL>/scripts/render.py sheet 工作区/sheet.jpg 工作区/png/*.png --cols 4
   ```

3. **一定要用 Read 看 sheet.jpg**，逐页对照 design-rules.md 检查：
   - 有没有挡脸、挡人物；
   - 对话框尾巴有没有指向说话的人；
   - 数量对不对；
   - 有没有吓人的地方。
   发现问题就改了重出。看不清的页面单独看那张 PNG。

## 4. 经文页 / 真理口令页 / 金句页

写 `工作区/pages.json`（格式和可选插图见 `pages.py` 开头说明，完整例子在 `examples/lesson3_pages.json`）：

```json
[
  {"id": "rom323", "type": "verse", "ref": "罗马书 3：23上", "lines": ["因为[世人]", "都[犯了罪]"], "art": "cloud-crowd"},
  {"id": "motto", "type": "motto", "label": "真理口令", "lines": ["耶稣是", "神的儿子！"]},
  {"id": "eph17", "type": "golden", "ref": "以弗所书 1章7节上",
   "lines": ["我们借这爱子的血得蒙救赎，", "过犯得以赦免。"],
   "pinyin": ["wǒ men jiè zhè ài zǐ de xiě dé méng jiù shú", "guò fàn dé yǐ shè miǎn"], "art": "healing"}
]
```

金句通常是一套：第 1 页用 `golden`（整节经文），后面每页用 `explain`（小标题 `head` + 带拼音的解释）。
原图有课程名页脚时，用 `foot` 照抄下来。

```
PY <SKILL>/scripts/pages.py 工作区/pages.json 工作区/png --png
```

**经文规则**

- 以和合本为准。
- 用户给的经文有错字、漏字、只写了半句时：
  - 照用户的意思做；
  - 交付时明确指出和和合本的差别，请用户确认；
  - 只取半节时，出处加「上」或「下」。
- `[方括号]` 里的是关键词，会标红。
- 金句的拼音自己写，多音字逐个核对。

**插图**

- 现成插图：
  - `globe-heart`：神爱世人
  - `sin-heart`：罪
  - `cloud-crowd`：世人都犯了罪
  - `cross-hearts`：十字架、医治
  - `share-kids`：分享
  - `jesus-bread`：生命的粮
  - `jesus-kid-pray`：信主、得救
  - `healing`：医治
  - `none`：不配图，文字居中
- 主题都不合适时，在 `pages.py` 的 ART 里加一个新插图函数。

## 5. 生成 PPT

写 `工作区/plan.json`：

```json
{"source": "../原.pptx", "output": "../原_蜡笔风.pptx",
 "slides": [{"keep": 1, "image": "png/s1.png"}, {"keep": 2, "image": "png/s2.png"},
            {"new": "png/rom323.png"}, {"keep": 3}]}
```

```
PY <SKILL>/scripts/pptx_tools.py build 工作区/plan.json
```

- `keep`：保留原来的第几页。加了 `image` 就把这一页上最大的图换成新图。
- `new`：插入一页整页图。
- 页面顺序就是 slides 里的顺序，没写进去的原页会被删掉。
- 「在第 N 页后面加一页」：在原第 N 页那项后面放一个 `{"new": ...}`。
  - 页码按用户说话时看到的那一版来数。
  - 有歧义（比如用户说的是原来的第 N 页，还是插页后的第 N 页）时先问清楚。
- 已经有同名文件时，会自动另存为 `_2`、`_3`，不会覆盖。
- 原 PPT 末尾的空白页也要用 `keep` 保留；`keep` 会保留原来的切换和动画。
- 图片写进 PPT 时会转成 JPG，核对时比画面，不要比 md5。
- 生成后用 `pptx_tools.py info` 核对：总页数对不对，每一页是不是想要的那张图。

## 6. 其他产出

- **导出单张图片**：把 `工作区/png/xxx.png` 复制到用户要的位置，起一个看得懂的中文文件名，例如 `第三课_金句_以弗所书1章7节上.png`。
- **透明背景**：`render.py png in.html out.png --transparent`。
- **A4 打印素材**：
  1. 写 `工作区/items.py`，格式见 `examples/five_loaves_items.py`；
  2. 运行 `PY <SKILL>/scripts/printables.py 工作区/items.py 输出.pdf`；
  3. 一张纸画一个物品，同类物品之间要明显不同（规则见 design-rules.md 第三节）；
  4. 渲染每页检查后再交付。

## 7. 交付时告诉用户

- 输出文件的完整路径和页数。
- 每页做了什么。插入的页要说清在第几页。
- 需要用户确认的事：经文差异、自己做的取舍。
- 用户反馈“哪页不好”时，只改那一页，重出图、重建 PPT，然后另存新文件名。

## 用户常见的修改意见

| 用户说 | 怎么改 |
|---|---|
| 「像是多个小饼」 | 换成一个整体的外形 |
| 「烤的效果不明显」 | 加深焦色和烤痕，但不加火、烟、盘子 |
| 「地球像脸」 | 换陆地的画法 |
| 「创可贴挡住眼睛」 | 挪开创可贴 |

都要按意见改了以后重新出图，自己检查后再交付。
