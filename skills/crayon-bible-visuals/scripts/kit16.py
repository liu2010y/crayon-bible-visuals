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


# ---------- 海、风浪、船上的人（第三课） ----------
def waves(y, amp=8, wl=60, col='#8fd0ee', foam=True, x0=-40, x1=520, phase=0):
    """一条波浪水带：从 y 往下填满。"""
    d = f'M{x0} {H+10} V{y}'
    x = x0 + phase
    d = f'M{x0} {H+10} L{x0} {y} L{x} {y}'
    crest = ''
    while x < x1:
        d += f' Q{x+wl/4} {y-amp} {x+wl/2} {y} T{x+wl} {y}'
        crest += f'M{x+wl*.12} {y-amp*.45} Q{x+wl/4} {y-amp*1.05} {x+wl*.4} {y-amp*.4} '
        x += wl
    d += f' L{x} {H+10} Z'
    o = S(d, col)
    if foam:
        o += f'<path d="{crest}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/>'
    return o


def sea_calm(horizon=150, skycol='#cfe9f7', sun=(420, 46)):
    o = sky(skycol, sun)
    o += S(f'M-10 {horizon} Q100 {horizon-26} 200 {horizon-4} T420 {horizon-10} T500 {horizon} V{horizon+4} H-10 Z', '#a9c9a0')
    o += S(f'M-10 {horizon} H490 V{H+10} H-10 Z', '#8fd0ee')
    for x, y in ((40, horizon + 20), (170, horizon + 34), (300, horizon + 18), (420, horizon + 40),
                 (90, horizon + 70), (380, horizon + 86), (240, horizon + 100)):
        o += f'<path d="M{x} {y} q10 -5 20 0 q10 5 20 0" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>'
    return o


def storm_sky(dark='#aab8c9'):
    o = f'<rect width="{W}" height="{H}" fill="{dark}"/>'
    for cx, cy, rx, ry, col in ((60, 30, 90, 34, '#c4cfdb'), (230, 20, 110, 32, '#bac6d3'), (410, 34, 100, 36, '#c4cfdb'),
                                (150, 62, 80, 22, '#cfd8e2'), (340, 64, 86, 24, '#cfd8e2')):
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    for k in range(26):  # 雨丝（浅色、细）
        x = (k * 37) % 500 - 10
        y = 70 + (k * 53) % 90
        o += f'<path d="M{x} {y} l-8 18" stroke="#eef4fa" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    return o


def wind(x, y, s=1):
    return (f'<path d="M{x} {y} q{30*s} -10 {60*s} 0 q{14*s} 6 {4*s} {14*s} M{x+10*s} {y+16*s} q{24*s} -8 {46*s} 0" '
            f'fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/>')


def big_boat(x, y, s=2.2, mast=None, sail=True, sail_col='#f7efd9'):
    """返回 (后景: 桅杆+帆, 船身)。人物画在两者之间，船身会盖住下半身。"""
    back = ''
    if mast is not None:
        back += S(f'M{mast} {y-12*s} V{y-150*s}', 'none', 'stroke-width="4"')
        if sail:
            back += S(f'M{mast+3} {y-146*s} Q{mast+60*s} {y-96*s} {mast+3} {y-44*s} Z', sail_col)
    hull = boat(x, y, s, sail=False)
    return back, hull


def tilt(content, a, cx, cy):
    return f'<g transform="rotate({a} {cx} {cy})">{content}</g>'


def zzz(x, y):
    return T(x, y, 'Z', 14, '#5fa8de', outline='#fff') + T(x + 12, y - 12, 'Z', 11, '#5fa8de', outline='#fff') + \
        T(x + 22, y - 22, 'z', 9, '#5fa8de', outline='#fff')


def bird_fly(x, y, s=1):
    return f'<path d="M{x-8*s} {y} q{4*s} -5 {8*s} 0 q{4*s} -5 {8*s} 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'


def boat_crew(x, y, s, people, jesus_at=None, jesus_kw=None, mast=None, sail=True):
    """船 + 船上的人。people: [(dx, who, eyes, mouth, arms, flip, brows)]"""
    back, hull = big_boat(x, y, s, mast, sail)
    o = [back]
    ps = .34 * s
    if jesus_at is not None:
        kw = dict(eyes='open', mouth='smile', arms=('down', 'gesture'))
        kw.update(jesus_kw or {})
        o.append(person(x + jesus_at * s, y - 14 * s, ps * kw.pop('scale', 1.0), 'jesus', **kw))
    for dx, who, eyes, mouth, arms, flip, brows in people:
        o.append(person(x + dx * s, y - 14 * s, ps, who, eyes, mouth, arms, flip=flip, brows=brows))
    o.append(hull)
    return ''.join(o)


# ---------- 村外的路、背影、病人、两行对话框（第四课） ----------
def road(houses=True, sun=(440, 40)):
    o = sky('#cfe9f7', sun) + S('M-10 132 Q80 100 190 124 T380 116 T500 126 V280 H-10 Z', '#bfe0a0')
    if houses:
        for x, w, h in ((352, 34, 24), (384, 30, 34), (412, 36, 26), (446, 40, 36)):
            o += S(f'M{x} 128 V{128-h} H{x+w} V128 Z', '#f0d6a4') + S(f'M{x+w/2-4} 128 v-11 h8 v11 Z', '#a8774d')
    for x, r in ((24, 17), (60, 13), (318, 13)):
        o += S(f'M{x-3} 136 V116 h6 V136 Z', '#9a6b3a') + f'<circle cx="{x}" cy="108" r="{r}" fill="#86c27a" stroke="{INK}" stroke-width="2"/>'
    o += S('M392 130 Q372 160 250 182 Q90 206 -10 214 V280 H490 V226 Q440 190 432 130 Z', '#f0dca6')
    for x, y, c in ((20, 184, '#f6a5c0'), (96, 172, '#ffe07a'), (466, 176, '#f6a5c0')):
        o += f'<circle cx="{x}" cy="{y}" r="4" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
    return o


def back(x, y, s, who):
    """背影：走远的人。"""
    c = CHAR[who]
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + '<ellipse cx="-13" cy="1" rx="10" ry="6" fill="#7a5238"/><ellipse cx="14" cy="-3" rx="10" ry="6" fill="#7a5238"/>'
            + S('M-34 0 Q-32 -70 0 -92 Q32 -70 34 0 Z', c['robe'])
            + ''.join(f'<path d="M{24*d} -78 Q{42*d} -60 {36*d} -40" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
                      f'<path d="M{24*d} -78 Q{42*d} -60 {36*d} -40" fill="none" stroke="{c["robe"]}" stroke-width="12" stroke-linecap="round"/>' for d in (-1, 1))
            + f'<circle cx="0" cy="-122" r="32" fill="{c["hc"]}" stroke="{INK}" stroke-width="2"/></g>')


def ill(x, y, s, who, arms, flip=False, cheek=1, **kw):
    """病人：手臂一圈小绷带 + 脸颊一块小创可贴（不挡眼睛和嘴）。"""
    o = person(x, y, s, who, 'open', 'hmm', arms, flip=flip, brows='worried', **kw)
    band = {'up': 'M36 -132 L52 -128', 'gesture': 'M38 -78 L46 -64', 'down': 'M28 -52 L43 -50'}[arms[1]]
    return o + (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
                f'<path d="{band}" stroke="{INK}" stroke-width="12"/><path d="{band}" stroke="#fffaf0" stroke-width="8.5"/>'
                f'<g transform="translate({19*cheek} -112) rotate({-25*cheek})"><rect x="-7" y="-3.5" width="14" height="7" rx="3.5" fill="#f7dcae" stroke="{INK}" stroke-width="1.5"/></g></g>')


def bubble2(x, y, w, h, l1, l2, tx, ty, fs=14):
    return (bubble(x, y, w, h, '', tx, ty, fs) + T(x + w / 2, y + h / 2 - fs * .3, l1, fs) + T(x + w / 2, y + h / 2 + fs * 1.05, l2, fs))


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
