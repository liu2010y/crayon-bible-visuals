# 16:9 场景工具包（viewBox 480x270，导出 1920x1080）
# 用法（场景脚本里）：
#   import sys; sys.path.insert(0, '<skill>/scripts'); from kit16 import *
#   def s1(): return bg, [人物...], 装饰
#   html = page('p1', *s1())          # 完整 HTML，交给 render.py 出图
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crayon as C  # noqa: E402

person, S, bubble, sparkle, heart, qmark = C.person, C.S, C.bubble, C.sparkle, C.heart, C.qmark
INK, SKIN, FONT, CHAR = C.INK, C.SKIN, C.FONT, C.CHAR
W, H = 480, 270
CROWD = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'neighF', 'neighM']
RED, BLUE, NAVY = '#c2453a', '#2f4f9c', '#3d4a6b'


# ---------- 背景 ----------
def sky(col='#cfe9f7', sun=(430, 44)):
    o = f'<rect width="{W}" height="{H}" fill="{col}"/>'
    if sun:
        o += f'<circle cx="{sun[0]}" cy="{sun[1]}" r="22" fill="#ffd45a" stroke="#e8a93a" stroke-width="2"/>'
    return o + '<ellipse cx="80" cy="38" rx="30" ry="10" fill="#fff"/><ellipse cx="250" cy="28" rx="24" ry="8" fill="#fff"/>'


def street(ground=208):
    """村庄街道：后面一排土房子，前面沙土地。人物脚底放在 y≈225–250。"""
    o = [sky()]
    for x, w, h, col in ((-20, 70, 90, '#e9c88f'), (60, 82, 110, '#f0d6a4'), (150, 72, 86, '#e9c88f'),
                         (300, 90, 104, '#f2dcb0'), (400, 76, 92, '#e9c88f')):
        y = ground - h
        o.append(S(f'M{x} {ground} V{y} H{x+w} V{ground} Z', col))
        o.append(S(f'M{x+w/2-10} {ground} V{y+h-30} Q{x+w/2} {y+h-41} {x+w/2+10} {y+h-30} V{ground} Z', '#a8774d'))
        o.append(S(f'M{x+11} {y+14} h15 v15 h-15 Z', '#7a5a3e'))
    o.append(S(f'M0 {ground-8} Q140 {ground-18} 250 {ground-8} T{W} {ground-12} V{H} H0 Z', '#ead39b'))
    return ''.join(o)


def temple(floor=206):
    """圣殿内景：柱子 + 拱门 + 石板地。"""
    o = [f'<rect width="{W}" height="{H}" fill="#f6e8cc"/>']
    o.append(S(f'M170 {floor} V108 Q240 46 310 108 V{floor} Z', '#cfe9f7'))
    for x in (14, 96, 348, 430):
        o.append(S(f'M{x} {floor+2} V54 h36 V{floor+2} Z', '#f0dcb2'))
        o.append(S(f'M{x-5} 54 h46 v-12 h-46 Z', '#e2c48f'))
    o.append(S(f'M0 {floor} H{W} V{H} H0 Z', '#e2c48f'))
    for x in range(0, 520, 46):
        o.append(f'<path d="M{x} {floor} L{x-18} {H}" stroke="{INK}" stroke-width="1" opacity=".35"/>')
    return ''.join(o)


def garden():
    """草地 + 树 + 小花。"""
    o = [sky('#d5eef9')]
    o.append(S(f'M0 172 Q120 136 240 166 T{W} 158 V{H} H0 Z', '#bfe0a0'))
    for x, r in ((36, 26), (110, 28), (372, 30), (446, 26)):
        o.append(S(f'M{x-5} 186 V146 h10 V186 Z', '#9a6b3a'))
        o.append(f'<circle cx="{x}" cy="136" r="{r}" fill="#86c27a" stroke="{INK}" stroke-width="2"/>')
    o.append(S(f'M0 204 Q240 192 {W} 206 V{H} H0 Z', '#a8d58a'))
    for x, y, col in ((26, 236, '#f6a5c0'), (130, 254, '#ffe07a'), (80, 260, '#f6a5c0'), (396, 244, '#f6a5c0'),
                      (340, 262, '#ffe07a'), (458, 256, '#ffe07a')):
        o.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}" stroke="{INK}" stroke-width="1.4"/>')
    return ''.join(o)


def pool(x0=250, x1=450, y=232):
    """沙地上的一汪池水（西罗亚池子之类），放在 sky() 之后。"""
    m = (x0 + x1) / 2
    return (S(f'M0 204 Q160 194 300 202 T{W} 198 V{H} H0 Z', '#ead39b') +
            S(f'M{x0} {y} Q{m} {y-20} {x1} {y-2} Q{m} {y+24} {x0} {y} Z', '#8fd0ee') +
            f'<path d="M{x0+25} {y} q11 -4 22 0 M{m-10} {y-6} q11 -4 22 0 M{x1-60} {y} q11 -4 22 0" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>')


def lake(horizon=118, shore=150, skycol='#cfe9f7', sun=(430, 44)):
    o = [sky(skycol, sun)]
    o.append(S(f'M0 {horizon} Q90 {horizon-30} 190 {horizon-6} T400 {horizon-14} T480 {horizon-4} V{horizon+6} H0 Z', '#a9c9a0'))
    o.append(S(f'M0 {horizon} H{W} V{shore+10} H0 Z', '#8fd0ee'))
    for x, y in ((60, horizon + 12), (200, horizon + 20), (330, horizon + 10), (420, horizon + 24)):
        o.append(f'<path d="M{x} {y} q10 -5 20 0" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>')
    o.append(S(f'M0 {shore} Q160 {shore-12} 300 {shore-2} T480 {shore-6} V{H} H0 Z', '#bfe0a0'))
    o.append(S(f'M0 {shore+60} Q240 {shore+46} 480 {shore+62} V{H} H0 Z', '#a8d58a'))
    for x, y, col in ((30, 252, '#f6a5c0'), (150, 262, '#ffe07a'), (420, 256, '#f6a5c0'), (330, 266, '#ffe07a')):
        o.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}" stroke="{INK}" stroke-width="1.4"/>')
    return ''.join(o)


def plain(col='#fff6dc', ground='#bfe0a0', gy=222):
    """纯色背景 + 一条地面，适合经文页、口令页。"""
    o = f'<rect width="{W}" height="{H}" fill="{col}"/>'
    if ground:
        o += S(f'M-10 {H} V{gy} Q120 {gy-20} 250 {gy} T490 {gy+2} V{H} Z', ground)
    return o


# ---------- 道具 ----------
def boat(x, y, s=1, sail=True):
    """注意：帆不要挡住船上的主要人物，必要时 sail=False 或把人物放在帆的另一侧。"""
    o = []
    if sail:
        m = x + 44 * s
        o.append(S(f'M{m} {y-12*s} V{y-120*s}', 'none', 'stroke-width="3"'))
        o.append(S(f'M{m+3*s} {y-116*s} Q{m+50*s} {y-70*s} {m+3*s} {y-28*s} Z', '#f7efd9'))
    o.append(S(f'M{x-78*s} {y-26*s} H{x+78*s} Q{x+66*s} {y+8*s} {x+40*s} {y+10*s} H{x-40*s} Q{x-66*s} {y+8*s} {x-78*s} {y-26*s} Z', '#b07a4a'))
    o.append(f'<path d="M{x-70*s} {y-14*s} H{x+70*s}" stroke="{INK}" stroke-width="1.4" opacity=".6"/>')
    return ''.join(o)


def basket(x, y, s=1, fill='bread'):
    """fill: 'bread' 4 个饼 / 'both' 饼+鱼 / 'five' 五饼二鱼 / None 空篮子"""
    o = []
    if fill in ('bread', 'both', 'five'):
        n = 5 if fill == 'five' else 4
        for k in range(n):
            bx = x + (k - (n - 1) / 2) * 11 * s
            o.append(f'<ellipse cx="{bx}" cy="{y-6*s}" rx="{8*s}" ry="{6*s}" fill="#e9b86a" stroke="{INK}" stroke-width="1.5"/>')
    if fill in ('both', 'five'):
        for dx in (-12, 10):
            fx, fy = x + dx * s, y - 13 * s
            o.append(f'<path d="M{fx-10*s} {fy} Q{fx} {fy-7*s} {fx+8*s} {fy} Q{fx} {fy+7*s} {fx-10*s} {fy} Z M{fx+8*s} {fy} L{fx+14*s} {fy-5*s} L{fx+14*s} {fy+5*s} Z" fill="#9fc3d8" stroke="{INK}" stroke-width="1.4"/>')
    o.append(S(f'M{x-28*s} {y-4*s} H{x+28*s} L{x+22*s} {y+16*s} Q{x} {y+22*s} {x-22*s} {y+16*s} Z', '#c08a4a'))
    o.append(f'<path d="M{x-24*s} {y+4*s} H{x+24*s} M{x-22*s} {y+11*s} H{x+22*s}" stroke="{INK}" stroke-width="1.1" opacity=".55"/>')
    return ''.join(o)


def crowd(rows, seed=1, eyes=('open', 'happy'), skip=()):
    """rows: [(y, s, x0, x1, n)]  坐着的人群；skip: [(xa, xb)] 留空的区间"""
    rnd = random.Random(seed)
    o = []
    for y, s, x0, x1, n in rows:
        for k in range(n):
            x = x0 + (x1 - x0) * (k + .5) / n + rnd.uniform(-6, 6)
            if any(a <= x <= b for a, b in skip):
                continue
            o.append(person(x, y + rnd.uniform(-3, 3), s, rnd.choice(CROWD), rnd.choice(eyes), 'smile',
                            ('rest', 'rest'), pose='sit', flip=rnd.random() < .5))
    return ''.join(o)


def rays(x, y, n=7, r0=30, r1=120, a0=200, a1=340, col='#ffe9a0'):
    o = []
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / (n - 1))
        o.append(f'<path d="M{x+r0*math.cos(a):.1f} {y+r0*math.sin(a):.1f} L{x+r1*math.cos(a):.1f} {y+r1*math.sin(a):.1f}" stroke="{col}" stroke-width="6" stroke-linecap="round" opacity=".8"/>')
    return ''.join(o)


# ---------- 文字 ----------
def T(x, y, text, size=13, col=INK, anchor='middle', weight=700, outline=None):
    st = f' stroke="{outline}" stroke-width="{max(3, size*.12):.1f}" paint-order="stroke"' if outline else ''
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{col}"{st} '
            f'font-family="{FONT}">{text}</text>')


def tag(text, x=0, y=10, w=None):
    """左上角黄色出处标签，例如 tag('罗马书 3：23上')"""
    w = w or (len(text) * 13 + 40)
    return (f'<path d="M{x} {y} H{x+w} L{x+w-14} {y+28} H{x} Z" fill="#f6c35c" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x+14}" y="{y+19}" font-size="13" font-weight="800" fill="{INK}" font-family="{FONT}">{text}</text>')


# ---------- 组装 ----------
def svg(p, bg, figs, deco=''):
    """p 是本页唯一前缀（滤镜 id 用），同一个 HTML 里多张图要不同。"""
    return C.svg(p, bg, figs, deco, W, H)


def page(p, bg, figs, deco=''):
    """返回 1920x1080 的完整 HTML 页面。"""
    return ('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;overflow:hidden">'
            '<div style="width:1920px;height:1080px">'
            + svg(p, bg, figs, deco).replace('<svg ', '<svg width="1920" height="1080" ', 1) + '</div></body></html>')


def write_pages(scenes, out_dir, prefix='s'):
    """scenes: [(编号, 标题, fn)]，fn() 返回 (bg, figs, deco)。写出 out_dir/<prefix><编号>.html"""
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for n, _title, fn in scenes:
        path = os.path.join(out_dir, f'{prefix}{n}.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(page(f'{prefix}{n}', *fn()))
        paths.append(path)
    return paths
