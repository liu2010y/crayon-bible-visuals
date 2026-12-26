# 画图 API 速查（scripts/crayon.py + scripts/kit16.py）

场景脚本开头：

```python
import os, sys
sys.path.insert(0, r'<skill 目录>/scripts')
from kit16 import *          # person, S, bubble, sparkle, heart, qmark, sky, street, temple, garden,
                             # pool, lake, plain, boat, basket, crowd, rays, T, tag, page, write_pages, CHAR ...
```

画布 480×270（16:9），导出 1920×1080。每个场景函数返回 `(bg, figs, deco)`：

- `bg`：背景字符串（会加蜡笔滤镜）
- `figs`：人物、道具的列表（会加蜡笔滤镜）
- `deco`：文字、对话框、星星、爱心（**不加滤镜**，保持清晰）

最后 `write_pages([(1,'标题',s1), (2,'…',s2)], '工作区/html')`。

## person(x, y, s=1, who, eyes, mouth, arms, pose, flip, brows, reach)

- `(x, y)`：脚底中心。s=1 时人物高约 155；全身站立中景常用 s=0.8–1.0，脚底 y≈240–250。
- `who`：CHAR 表里的角色名
  - 圣经人物：`jesus` 耶稣（白袍红带）、`blind` 瞎眼的人、`father` 爸爸、`mother` 妈妈、
    `pharA` / `pharB` 法利赛人、`discA` / `discB` 门徒、`neighM` / `neighF` 邻居、`sick` 病人
  - 小孩：`boy`、`kid`、`girl`、`kid2`
  - 人群：`c1`…`c6`
  - 新角色可以加：`CHAR['peter'] = dict(robe='#…', hair='short|scarf|veil|hat|jesus', hc='#发色/头巾色', beard='#胡子色'|None)`
    - 可选项：`sash`（斜带）、`belt`（腰带）、`shawl`（披肩条纹）
- `eyes`：`open` / `closed` / `happy`（笑眼）/ `wide`（惊讶）
- `mouth`：`smile` / `open`（开心张嘴）/ `o`（惊讶）/ `flat` / `hmm`
- `brows`：`None` / `worried`（担心）/ `frown`（皱眉，用来表示“不高兴”，代替凶的表情）
- `arms=(左, 右)`：`down` / `up` / `gesture` / `point` / `chin`（托腮）/ `pray` / `fold` / `walk` / `rest` / `reach`
  - `reach` 只用于右手，配合 `reach=(dx, dy)` 指定手的位置（相对脚底，向上为负），例如摸眼睛、扶人。
- `pose`：`stand` / `kneel` / `sit`
- `flip=True`：左右翻转（面朝左）。

## 背景（kit16）

| 函数 | 用途 |
|---|---|
| `sky(col, sun)` | 天空 |
| `street()` | 村庄街道 |
| `temple()` | 圣殿内景 |
| `garden()` | 草地和树 |
| `pool()` | 池子，放在 `sky()` 之后 |
| `lake(horizon, shore)` | 加利利湖 |
| `road(houses, sun)` | 村外的路，右上方有村子 |
| `sea_calm(horizon)` / `storm_sky()` | 平静的海 / 风暴天空（柔和灰蓝） |
| `waves(y, amp, wl, col)` | 一条波浪带，可叠几层；放在船后面和前面 |
| `plain(col, ground)` | 纯色背景加地面，用于经文页 |

## 道具和装饰

| 函数 | 说明 |
|---|---|
| `boat(x, y, s, sail)` | 船 |
| `boat_crew(x, y, s, people, jesus_at, jesus_kw, mast, sail)` | 船和船上的人，船身盖住下半身 |
| `tilt(内容, 角度, cx, cy)` | 倾斜（船在浪里摇） |
| `back(x, y, s, who)` | 走远的背影 |
| `ill(x, y, s, who, arms, flip, cheek)` | 病人（小创可贴 + 手臂绷带） |
| `wind(x, y)` / `zzz(x, y)` / `bird_fly(x, y)` | 风 / 睡觉 / 飞鸟 |
| `basket(x, y, s, fill='bread'\|'both'\|'five'\|None)` | 篮子 |
| `crowd(rows, seed, skip)` | 坐着的人群 |
| `rays(...)` | 光芒 |
| `S(path_d, fill)` | 带墨线的任意形状 |
| `heart(x, y, s)` | 爱心 |
| `sparkle(x, y, r)` | 星星 |
| `qmark(x, y, size)` | 问号 |
| `bubble(x, y, w, h, 文字, 尾巴x, 尾巴y, 字号)` | 对话框，尾巴要指向说话的人 |
| `bubble2(x, y, w, h, 第一行, 第二行, 尾巴x, 尾巴y, 字号)` | 两行对话框 |
| `T(x, y, 文字, size, col, outline='#fff')` | 文字 |
| `tag('罗马书 3：23上')` | 左上角出处标签 |

思考泡泡可以参考 `examples/lesson3_scenes.py` 第 10 页（两个小圆加一个椭圆）。

## 颜色

| 常量 | 用途 | 色值 |
|---|---|---|
| `INK` | 墨线 | `#5a3d2b` |
| `RED` | 关键词 | `#c2453a` |
| `BLUE` | 金句 | `#2f4f9c` |
| `NAVY` | 正文 | `#3d4a6b` |

## 经文、口令、金句页

- 不用自己画，直接用 `pages.py` 加 JSON spec，见 SKILL.md。
- 需要新插图时，在 `pages.py` 的 ART 里加一个 `art_xxx()`，返回 `(bg, figs, deco, 背景色)`。
- 插图画在左半边，中心 x≈120–140。
