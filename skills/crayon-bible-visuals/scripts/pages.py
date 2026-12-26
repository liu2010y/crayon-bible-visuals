#!/usr/bin/env python3
"""经文页 / 真理口令页 / 金句页（带拼音）模板，16:9 蜡笔风。

用法：
  python3 pages.py <spec.json> <输出目录> [--png]
  spec.json 是一个列表，每项一页：
  [
    {"id": "john316", "type": "verse", "ref": "约翰福音 3：16上", "lines": ["[神爱世人]"], "art": "globe-heart"},
    {"id": "rom323",  "type": "verse", "ref": "罗马书 3：23上", "lines": ["因为[世人]", "都[犯了罪]"], "art": "cloud-crowd"},
    {"id": "motto",   "type": "motto", "label": "真理口令", "lines": ["耶稣是", "神的儿子！"]},
    {"id": "g2",      "type": "explain", "ref": "诗篇 116篇17节", "head": "又要求告耶和华的名：",
       "lines": ["同时又继续向满有威严的神", "发出祷告和祈求。"], "pinyin": ["…", "…"], "art": "pray-kids", "foot": "第四课 金句视觉"},
    {"id": "eph17",   "type": "golden", "ref": "以弗所书 1章7节上",
       "lines": ["我们借这爱子的血得蒙救赎，", "过犯得以赦免。"],
       "pinyin": ["wǒ men jiè zhè ài zǐ de xiě dé méng jiù shú", "guò fàn dé yǐ shè miǎn"],
       "art": "healing"}
  ]
  - lines 里用 [方括号] 标出要标红的关键词。
  - verse 的 art 可选：globe-heart / sin-heart / cloud-crowd / cross-hearts / share-kids /
    jesus-bread / jesus-kid-pray / kid-point / healing / none（none 时文字居中）。
  - golden 的 pinyin 每行一串，用空格分隔，标点不写拼音；数量必须和汉字数一致。
    多音字要人工核对（例如 血 xiě/xuè、得 dé/de）。没给 pinyin 且装了 pypinyin 时会自动生成，但仍需核对。
  - explain 是金句的逐句讲解页：蓝色小标题 head + 带拼音的解释，art 是右下角小图：pray-kids / gift / jesus-kid / none。
  - 每页可加 "foot": "页脚小字"（课程名），用 | 分成两行；会放在左下角。
  - 每页可加 "bg": "#颜色" 改背景色。
  - 加 --png 会直接用 Chrome 出 1920x1080 的 PNG。
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit16 import (BLUE, FONT, INK, NAVY, RED, S, W, H, basket, heart, page, person, rays,  # noqa: E402
                   sparkle, tag, T)
for _s in (sys.stdout, sys.stderr):  # Windows 中文控制台默认 GBK，统一成 UTF-8 防止打印报错
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

PUNCT = '，。、；：！？,.;:!?“”‘’（）()《》—…'


# ---------- 插图库（画在左半边，中心约 x=120~140） ----------
def art_globe_heart():
    bg = rays(140, 140, 16, 70, 260, 0, 337.5, '#ffe2a0')
    g = (heart(140, 178, 7.2, '#f58fa0')
         + '<clipPath id="globeclip"><circle cx="140" cy="140" r="50"/></clipPath><circle cx="140" cy="140" r="50" fill="#8fd0ee"/>'
         + '<g clip-path="url(#globeclip)">'
         + S('M84 96 Q100 86 122 92 Q132 100 124 112 Q114 116 112 128 Q106 140 98 146 Q92 136 86 128 Q80 112 84 96 Z', '#9ccf7a')
         + S('M108 150 Q120 146 126 156 Q128 172 120 186 Q114 196 108 194 Q110 178 104 166 Q102 156 108 150 Z', '#9ccf7a')
         + S('M146 98 Q160 90 180 94 Q198 100 196 116 Q184 118 172 116 Q160 122 150 116 Q142 108 146 98 Z', '#9ccf7a')
         + S('M154 128 Q170 124 178 134 Q188 146 182 160 Q176 176 166 184 Q160 170 156 156 Q148 142 154 128 Z', '#9ccf7a')
         + '<path d="M96 110 q10 -4 18 0 M150 170 q10 -4 18 0 M128 132 q8 -3 14 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/></g>'
         + '<ellipse cx="122" cy="116" rx="12" ry="7" fill="#fff" opacity=".35" transform="rotate(-35 122 116)"/>'
         + f'<circle cx="140" cy="140" r="50" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    deco = heart(60, 60, 1.2) + heart(232, 228, 1) + heart(452, 238, 1.3) + sparkle(50, 230, 6) + sparkle(250, 60, 7)
    return bg, [g], deco, '#fff3d6'


def art_sin_heart():
    spots = ''.join(S(d, '#8d939e', 'opacity=".85"') for d in (
        'M98 128 Q108 116 120 124 Q124 138 110 140 Q96 140 98 128 Z',
        'M162 166 Q174 156 184 166 Q184 180 172 182 Q160 178 162 166 Z',
        'M112 176 Q120 168 130 174 Q132 186 122 188 Q110 186 112 176 Z',
        'M160 112 Q168 106 174 114 Q172 122 164 122 Q158 120 160 112 Z'))
    face = (f'<circle cx="122" cy="150" r="3.4" fill="{INK}"/><circle cx="146" cy="150" r="3.4" fill="{INK}"/>'
            f'<path d="M126 168 Q134 162 142 168" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    cloud = (S('M92 70 Q92 52 112 54 Q120 38 140 44 Q158 36 166 54 Q184 54 182 70 Z', '#b9c2cf')
             + ''.join(f'<path d="M{x} 78 l-4 10" stroke="#8fb3e0" stroke-width="3" stroke-linecap="round"/>' for x in (110, 130, 150, 170)))
    bg = '<ellipse cx="60" cy="240" rx="120" ry="40" fill="#dde5ef"/><ellipse cx="420" cy="250" rx="140" ry="36" fill="#dde5ef"/>'
    return bg, [heart(134, 182, 7.4, '#f7c6cf'), spots, face, cloud], '', '#e9eef5'


def art_cloud_crowd():
    bg = S('M-10 270 V226 Q120 210 250 224 Q360 236 490 222 V270 Z', '#d9dfe8')
    figs = []
    for i, (w, m) in enumerate([('neighM', 'hmm'), ('kid2', 'flat'), ('father', 'hmm'), ('kid', 'flat'), ('neighF', 'hmm')]):
        figs.append(person(34 + i * 43, 246 - (i % 2) * 4, .62, w, 'open', m, ('down', 'down'), brows='worried'))
    figs.append(S('M40 92 Q40 66 70 70 Q80 46 110 54 Q132 38 152 56 Q182 50 186 74 Q212 76 208 96 Z', '#a9b1bd')
                + ''.join(f'<path d="M{x} 104 l-4 11" stroke="#8fb3e0" stroke-width="3" stroke-linecap="round"/>' for x in (70, 100, 130, 160, 190)))
    return bg, figs, '', '#eef1f6'


def art_cross_hearts():
    def sh(x, y, s, col, spots=False):
        o = heart(x, y, s, col)
        if spots:
            for dx, dy, r in ((-8, -18, 5), (8, -12, 4.2), (-2, -4, 3.6)):
                o += f'<circle cx="{x+dx}" cy="{y+dy}" r="{r}" fill="#8d939e" stroke="{INK}" stroke-width="1"/>'
        return o
    bg = rays(118, 120, 14, 50, 240, 0, 334, '#ffe2a0') + S('M-10 270 V214 Q60 170 118 168 Q180 170 250 214 V270 Z', '#bfe0a0')
    cross = (S('M110 70 H126 V178 H110 Z', '#b07a4a') + S('M84 96 H152 V110 H84 Z', '#b07a4a')
             + '<path d="M114 80 V170 M90 103 H148" stroke="#8a5a32" stroke-width="1.2" opacity=".5"/>')
    arrow = ('<path d="M70 232 Q118 214 160 232" fill="none" stroke="#e9893a" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="7 5"/>'
             '<path d="M152 224 L162 233 L150 238" fill="none" stroke="#e9893a" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return bg, [cross, sh(44, 236, 2.4, '#f7c6cf', True), arrow, sh(192, 236, 2.8, '#f58fa0')], sparkle(214, 206, 7), '#fff1df'


def art_share_kids():
    bg = S('M0 222 Q120 206 250 220 T480 214 V270 H0 Z', '#bfe0a0')
    from kit16 import SKIN
    figs = [person(78, 246, .78, 'boy', 'happy', 'open', ('down', 'gesture')),
            person(208, 246, .78, 'girl', 'happy', 'smile', ('down', 'gesture'), flip=True),
            f'<ellipse cx="141" cy="192" rx="18" ry="10" fill="#e9b86a" stroke="{INK}" stroke-width="1.8"/>',
            f'<circle cx="120" cy="193" r="5.5" fill="{SKIN}" stroke="{INK}" stroke-width="2"/><circle cx="162" cy="194" r="5.5" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>',
            basket(48, 236, .7, 'five')]
    return bg, figs, heart(143, 120, 2.2) + heart(112, 98, 1) + heart(176, 96, 1.1), '#fff6dc'


def art_jesus_bread():
    bg = rays(122, 120, 14, 60, 240, 0, 334, '#ffe2a0') + S('M-10 270 V222 Q120 196 250 222 V270 Z', '#bfe0a0')
    figs = [person(122, 246, .9, 'jesus', 'open', 'smile', ('gesture', 'gesture')),
            person(36, 254, .56, 'boy', 'happy', 'open', ('down', 'up')),
            person(212, 254, .56, 'girl', 'happy', 'open', ('down', 'up'), flip=True),
            basket(160, 250, .62, 'five')]
    return bg, figs, heart(122, 80, 1.4) + sparkle(84, 88, 6) + sparkle(160, 88, 6), '#fff6dc'


def art_jesus_kid_pray():
    bg = rays(122, 130, 14, 60, 250, 0, 334, '#ffe2a0') + S('M-10 270 V222 Q120 200 250 222 T490 224 V270 Z', '#bfe0a0')
    figs = [person(96, 246, .85, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(62, -60)),
            person(170, 248, .8, 'kid', 'happy', 'smile', ('pray', 'pray'), pose='kneel', flip=True)]
    return bg, figs, heart(170, 120, 1.4) + heart(196, 100, .8) + sparkle(140, 96, 7), '#fff6dc'


def art_kid_point():
    """小孩站在右边指向左边的文字（口令页用）。"""
    figs = [person(395, 250, 1.0, 'kid', 'happy', 'open', ('down', 'point'), flip=True)]
    return S('M-10 270 V236 Q240 222 490 238 V270 Z', '#f6c79a'), figs, '', '#ffe6c8'


def art_healing():
    figs = [person(110, 246, .85, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(76, -122)),
            person(190, 246, .85, 'blind', 'closed', 'smile', ('down', 'down'), flip=True)]
    return S('M-10 270 V222 Q120 204 250 222 T490 224 V270 Z', '#ead39b'), figs, heart(150, 60, 1.3), '#fff6dc'


ART = {'globe-heart': art_globe_heart, 'sin-heart': art_sin_heart, 'cloud-crowd': art_cloud_crowd,
       'cross-hearts': art_cross_hearts, 'share-kids': art_share_kids, 'jesus-bread': art_jesus_bread,
       'jesus-kid-pray': art_jesus_kid_pray, 'kid-point': art_kid_point, 'healing': art_healing}


# ---------- 文字排版 ----------
def _plain(s):
    return re.sub(r'[\[\]]', '', s)


def _rich(s, base_col, hi=RED):
    return re.sub(r'\[([^\]]+)\]', lambda m: f'<tspan fill="{hi}">{m.group(1)}</tspan>', s)


def text_block(lines, cx, cy, width, col=NAVY, max_size=58):
    n = len(lines)
    longest = max(len(_plain(x)) for x in lines)
    size = min(max_size, {1: 58, 2: 40, 3: 32, 4: 27}.get(n, 23), width / max(longest, 1) / 1.02)
    gap = size * 1.38
    y0 = cy - gap * (n - 1) / 2 + size * .36
    o = ''
    for i, ln in enumerate(lines):
        o += (f'<text x="{cx}" y="{y0+i*gap:.1f}" text-anchor="middle" font-size="{size:.1f}" font-weight="900" fill="{col}" '
              f'stroke="#fff" stroke-width="{max(4, size*.1):.1f}" paint-order="stroke" font-family="{FONT}">{_rich(ln, col)}</text>')
    yb = y0 + (n - 1) * gap + size * .5
    return o, yb


def verse(spec):
    art = spec.get('art', 'none')
    if art in ART:
        bg, figs, deco, col = ART[art]()
        cx, width = 360, 210
    else:
        bg, figs, deco, col = rays(240, 300, 14, 120, 420, 180, 360, '#ffe58a'), [], sparkle(60, 230, 7) + sparkle(420, 60, 7), '#fff6dc'
        cx, width = 240, 420
    col = spec.get('bg', col)
    txt, yb = text_block(spec['lines'], cx, 140, width)
    deco += (tag(spec['ref']) + txt
             + f'<path d="M{cx-width/2+8} {yb+8:.0f} Q{cx} {yb+18:.0f} {cx+width/2-8} {yb+8:.0f}" fill="none" stroke="#e9893a" stroke-width="4" stroke-linecap="round"/>')
    return f'<rect width="{W}" height="{H}" fill="{col}"/>' + bg, figs, deco


def motto(spec):
    bg, figs, deco, col = art_kid_point()
    col = spec.get('bg', col)
    lines = spec['lines']
    longest = max(len(_plain(x)) for x in lines)
    size = min(56, 300 / longest / 1.06, 150 / len(lines))
    gap = size * 1.3
    y0 = 150 - gap * (len(lines) - 1) / 2 + size * .36
    big = (f'font-size="{size:.1f}" font-weight="900" fill="{RED}" stroke="#fff6a8" stroke-width="{size*.17:.1f}" '
           f'paint-order="stroke" letter-spacing="3" font-family="{FONT}"')
    txt = ''.join(f'<text x="190" y="{y0+i*gap:.1f}" text-anchor="middle" {big}>{_rich(ln, RED, "#b8322a")}</text>' for i, ln in enumerate(lines))
    deco = (tag(spec.get('label', '真理口令')) + txt + sparkle(330, 60, 9) + sparkle(56, 70, 7)
            + sparkle(40, 220, 6) + heart(320, 214, 1.1))
    return (f'<rect width="{W}" height="{H}" fill="{col}"/>' + rays(190, 128, 16, 80, 300, 0, 337.5, '#ffd9a8') + bg, figs, deco)


def _auto_pinyin(line):
    try:
        from pypinyin import pinyin
    except ImportError:
        sys.exit('金句页需要 pinyin 字段（或安装 pypinyin 自动生成）')
    return ' '.join(p[0] for ch in line if ch not in PUNCT for p in pinyin(ch))


def ruby(line, py, cx, y, size, col):
    chars = list(_plain(line))
    py = py.split()
    han = [c for c in chars if c not in PUNCT]
    if len(han) != len(py):
        sys.exit(f'拼音数量不对：「{line}」有 {len(han)} 个字，拼音 {len(py)} 个')
    step = size * 1.04
    x0 = cx - step * len(chars) / 2 + step / 2
    psize = min(size * .36, step * 1.75 / max(len(x) for x in py))  # 字小时拼音跟着缩，避免挤在一起
    o, k = [], 0
    for i, ch in enumerate(chars):
        x = x0 + i * step
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{size:.1f}" font-weight="900" fill="{col}" '
                 f'stroke="#fff" stroke-width="5" paint-order="stroke" font-family="{FONT}">{ch}</text>')
        if ch not in PUNCT:
            o.append(f'<text x="{x:.1f}" y="{y-size-3:.1f}" text-anchor="middle" font-size="{psize:.1f}" font-weight="700" '
                     f'fill="{INK}" font-family="Arial,Helvetica,sans-serif">{py[k]}</text>')
            k += 1
    return ''.join(o)


def golden(spec):
    lines = spec['lines']
    pys = spec.get('pinyin') or [_auto_pinyin(_plain(x)) for x in lines]
    n = len(lines)
    longest = max(len(_plain(x)) for x in lines)
    art = spec.get('art', 'none')
    size = min(30 if art in ART else 36, 440 / longest / 1.04)
    gap = size * 1.8
    top = 88 if art in ART else 135 - gap * (n - 1) / 2
    body = ''.join(ruby(ln, py, 240, top + i * gap, size, BLUE) for i, (ln, py) in enumerate(zip(lines, pys)))
    figs, deco = [], ''
    if art in ART:
        abg, afigs, _, acol = ART[art]()
        y0 = top + (n - 1) * gap + 22
        h = min(262 - y0, 110)
        w = h * 1.45
        x0 = 240 - w / 2
        sc = h / 270 * 1.35
        figs.append(f'<clipPath id="goldclip"><rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10"/></clipPath>'
                    f'<g clip-path="url(#goldclip)"><rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{acol}"/>'
                    f'<g transform="translate({240-150*sc:.1f} {y0+h-262*sc:.1f}) scale({sc:.3f})">{abg}{"".join(afigs)}</g></g>'
                    f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" fill="none" stroke="{INK}" stroke-width="2"/>')
        deco = sparkle(x0 - 20, y0 + 30, 6) + sparkle(x0 + w + 18, y0 + 20, 7) + heart(x0 + w + 26, y0 + h - 20, 1.1)
    col = spec.get('bg', '#fff1b8')
    bg = f'<rect width="{W}" height="{H}" fill="{col}"/>' + rays(240, 300, 14, 120, 400, 180, 360, '#ffe58a')
    return bg, figs, tag(spec['ref']) + body + deco


# ---------- 金句讲解页（右下角小图，y 不高于 190，避免碰到文字） ----------
def _mini_pray():
    return ([person(384, 258, .5, 'girl', 'closed', 'smile', ('pray', 'pray'), pose='kneel'),
             person(432, 258, .5, 'kid', 'closed', 'smile', ('pray', 'pray'), pose='kneel', flip=True)],
            heart(408, 186, 1) + sparkle(352, 212, 6) + sparkle(462, 206, 5))


def _mini_gift():
    gift = (S('M394 238 h30 v20 h-30 Z', '#f6a5c0') + S('M391 231 h36 v8 h-36 Z', '#f27b8f') + S('M406 231 h6 v27 h-6 Z', '#ffe07a')
            + S('M409 231 Q394 216 397 228 Z M409 231 Q424 216 421 228 Z', '#ffe07a'))
    return ([person(364, 258, .44, 'boy', 'happy', 'open', ('down', 'gesture')), gift],
            heart(409, 208, 1) + sparkle(444, 222, 6) + sparkle(328, 214, 5))


def _mini_jesus_kid():
    return ([person(400, 258, .44, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(52, -60)),
             person(440, 258, .34, 'girl', 'happy', 'smile', ('down', 'down'), flip=True)],
            heart(462, 198, .9) + sparkle(362, 212, 6))


MINI = {'pray-kids': _mini_pray, 'gift': _mini_gift, 'jesus-kid': _mini_jesus_kid, 'none': lambda: ([], '')}


def explain(spec):
    lines = spec['lines']
    pys = spec.get('pinyin') or [_auto_pinyin(_plain(x)) for x in lines]
    size = min(30, 420 / max(len(_plain(x)) for x in lines) / 1.04)
    body = ''.join(ruby(ln, py, 240, 124 + i * size * 1.8, size, '#a5502a') for i, (ln, py) in enumerate(zip(lines, pys)))
    head = spec['head']
    hw = len(head) * 22
    heading = (f'<text x="40" y="65" font-size="22" font-weight="900" fill="{BLUE}" stroke="#fff" stroke-width="5" paint-order="stroke" '
               f'letter-spacing="2" font-family="{FONT}">{head}</text>'
               f'<path d="M40 73 Q{40+hw/2} 80 {40+hw} 73" fill="none" stroke="#e9893a" stroke-width="3.5" stroke-linecap="round"/>')
    bg = (f'<rect width="{W}" height="{H}" fill="{spec.get("bg", "#fff1b8")}"/>' + rays(240, 300, 14, 120, 400, 180, 360, '#ffe58a')
          + S('M-10 270 V244 Q160 232 300 242 T490 240 V270 Z', '#bfe0a0'))
    figs, deco = MINI[spec.get('art', 'none')]()
    return bg, figs, tag(spec['ref']) + heading + body + deco


def with_foot(spec, scene):
    """页脚小字（spec['foot']），| 分行。"""
    bg, figs, deco = scene
    rows = spec['foot'].split('|') if spec.get('foot') else []
    return bg, figs, deco + ''.join(T(10, 266 - 9 * (len(rows) - 1 - i), t, 6.5, NAVY, anchor='start', weight=500) for i, t in enumerate(rows))


KIND = {'verse': verse, 'motto': motto, 'golden': golden, 'explain': explain}


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    specs = json.load(open(a[0], encoding='utf-8'))
    out = a[1]
    os.makedirs(out, exist_ok=True)
    for sp in specs:
        html = page('pg' + re.sub(r'\W', '', sp['id']), *with_foot(sp, KIND[sp['type']](sp)))
        path = os.path.join(out, sp['id'] + '.html')
        open(path, 'w', encoding='utf-8').write(html)
        print(path)
        if '--png' in a:
            import render
            print(render.png(path, os.path.join(out, sp['id'] + '.png')))


if __name__ == '__main__':
    main()
