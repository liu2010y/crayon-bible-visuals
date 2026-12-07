# 蜡笔/彩铅风 SVG 插图核心库：角色、蜡笔滤镜、装饰、svg() 组装
# 坐标约定：person(x, y) 的 (x, y) 是脚底中心；s=1 时人物约 155 高（头顶到脚）。
# 所有文字统一用 FONT，Mac/Windows 都能显示中文。
INK = '#5a3d2b'
SKIN = '#f4c7a1'
FONT = 'PingFang SC,Hiragino Sans GB,Microsoft YaHei,Noto Sans SC,Noto Sans CJK SC,sans-serif'
CHAR = {
    'jesus':   dict(robe='#f7f2e8', hair='jesus', hc='#7a4a2a', beard='#7a4a2a', sash='#d9473b'),
    'blind':   dict(robe='#e0b55e', hair='scarf', hc='#f1e4c2', beard='#5b3a22', belt='#9a6b3a'),
    'father':  dict(robe='#b5524a', hair='scarf', hc='#e9edf2', beard='#c4c4c4'),
    'mother':  dict(robe='#6f93cc', hair='veil', hc='#eef2f7'),
    'pharA':   dict(robe='#f4f4f0', hair='hat', hc='#b8423c', beard='#4a3020', shawl='#c94a43'),
    'pharB':   dict(robe='#f3d566', hair='hat', hc='#3f7fb5', beard='#3a2a1c', shawl='#3f7fb5'),
    'discA':   dict(robe='#8fb3e0', hair='short', hc='#3b2a1e', beard='#3b2a1e'),
    'discB':   dict(robe='#a6cf8f', hair='short', hc='#8a5a32', beard=None),
    'neighF':  dict(robe='#f2a7b5', hair='veil', hc='#fbe3c4'),
    'neighM':  dict(robe='#9ccf9a', hair='scarf', hc='#c9e3f2', beard='#6b4a2e', belt='#5f8f5c'),
    # 小孩 / 人群
    'boy':  dict(robe='#f6c35c', hair='short', hc='#3b2a1e', beard=None),
    'kid':  dict(robe='#f39a4c', hair='short', hc='#3b2a1e', beard=None),
    'girl': dict(robe='#f2a7b5', hair='veil', hc='#fff3c4'),
    'kid2': dict(robe='#8fb3e0', hair='veil', hc='#fff3c4'),
    'sick': dict(robe='#c9b996', hair='scarf', hc='#ece4d2', beard='#8a7a6a'),
    'c1': dict(robe='#e98f6b', hair='scarf', hc='#fff3d6', beard='#6b4a2e'),
    'c2': dict(robe='#8fb3e0', hair='veil', hc='#f7d1dc'),
    'c3': dict(robe='#c7a0d8', hair='short', hc='#5b3a22', beard=None),
    'c4': dict(robe='#f3d566', hair='scarf', hc='#e2675b', beard='#3b2a1e'),
    'c5': dict(robe='#9ccf9a', hair='veil', hc='#fbe3c4'),
    'c6': dict(robe='#f2a7b5', hair='short', hc='#8a5a32', beard=None),
}


def defs(p, w=400, h=300):
    return (f'<filter id="{p}c" filterUnits="userSpaceOnUse" x="-50" y="-50" width="{w+100}" height="{h+100}">'
            '<feTurbulence baseFrequency=".85" numOctaves="2" seed="4" result="n"/>'
            '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.3 1.75" result="m"/>'
            '<feComposite in="SourceGraphic" in2="m" operator="in" result="t"/>'
            '<feTurbulence type="fractalNoise" baseFrequency=".045" seed="7" result="w"/>'
            '<feDisplacementMap in="t" in2="w" scale="3.5"/></filter>'
            f'<filter id="{p}tx"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="3" seed="9"/>'
            '<feColorMatrix type="saturate" values="0"/></filter>')


def S(d, fill, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="2" stroke-linejoin="round" {extra}/>'


def person(x, y, s=1, who='jesus', eyes='open', mouth='smile', arms=('down', 'down'),
           pose='stand', flip=False, brows=None, reach=None):
    c = CHAR[who]
    dk = {'stand': 0, 'kneel': 30, 'sit': 40}[pose]
    hy = -122 + dk
    o = []
    # 后发 / 头巾
    if c['hair'] == 'jesus':
        o.append(f'<ellipse cx="0" cy="{hy+8}" rx="35" ry="40" fill="{c["hc"]}" stroke="{INK}" stroke-width="2"/>')
    if c['hair'] == 'veil':
        o.append(S(f'M-37 {hy+44} Q-42 {hy-38} 0 {hy-40} Q42 {hy-38} 37 {hy+44} Z', c['hc']))
    # 身体
    w = 40 if pose == 'sit' else 34
    o.append(S(f'M-{w} 0 Q-{w-2} {-70+dk} 0 {-92+dk} Q{w-2} {-70+dk} {w} 0 Z', c['robe']))
    if c.get('sash'):
        o.append(S(f'M-22 {-78+dk} L-10 {-86+dk} L26 -2 L12 -2 Z', c['sash']))
    if c.get('belt'):
        o.append(S(f'M-31 {-44+dk*.6} Q0 {-38+dk*.6} 31 {-44+dk*.6} L32 {-36+dk*.6} Q0 {-30+dk*.6} -32 {-36+dk*.6} Z', c['belt']))
    if c.get('shawl'):
        for sx in (-24, 12):
            o.append(S(f'M{sx} {-86+dk} h12 V-8 h-12 Z', '#ffffff'))
            for k in range(3):
                o.append(f'<rect x="{sx}" y="{-36+k*9}" width="12" height="4" fill="{c["shawl"]}"/>')
    if pose == 'stand':
        for fx in (-14, 14):
            o.append(f'<ellipse cx="{fx}" cy="2" rx="10" ry="4.5" fill="#7a5238"/>')
    # 脸
    o.append(f'<circle cx="0" cy="{hy}" r="30" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>')
    if c.get('beard'):
        o.append(S(f'M-27 {hy+2} Q-25 {hy+42} 0 {hy+44} Q25 {hy+42} 27 {hy+2} Q16 {hy+33} 0 {hy+32} Q-16 {hy+33} -27 {hy+2} Z', c['beard']))
    # 前发 / 帽子
    h = c['hair']
    if h in ('jesus', 'short'):
        o.append(S(f'M-31 {hy-4} Q-30 {hy-36} 0 {hy-35} Q30 {hy-36} 31 {hy-4} Q17 {hy-22} 0 {hy-21} Q-17 {hy-22} -31 {hy-4} Z', c['hc']))
    if h == 'scarf':
        o.append(S(f'M-34 {hy+2} Q-33 {hy-42} 0 {hy-42} Q33 {hy-42} 34 {hy+2} Q19 {hy-20} 0 {hy-20} Q-19 {hy-20} -34 {hy+2} Z', c['hc']))
        o.append(f'<path d="M-30 {hy-14} Q0 {hy-30} 30 {hy-14}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 3"/>')
    if h == 'veil':
        o.append(S(f'M-31 {hy+4} Q-31 {hy-34} 0 {hy-34} Q31 {hy-34} 31 {hy+4} Q20 {hy-22} 0 {hy-22} Q-20 {hy-22} -31 {hy+4} Z', c['hc']))
    if h == 'hat':
        o.append(S(f'M-29 {hy-12} L-24 {hy-56} Q0 {hy-64} 24 {hy-56} L29 {hy-12} Q0 {hy-24} -29 {hy-12} Z', c['hc']))
        o.append(f'<path d="M-27 {hy-28} Q0 {hy-38} 27 {hy-28}" fill="none" stroke="#fff" stroke-width="4"/>')
    # 眉毛
    ey = hy - 2
    if brows == 'worried':
        o.append(f'<path d="M-16 {ey-9} L-5 {ey-13} M16 {ey-9} L5 {ey-13}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    if brows == 'frown':
        o.append(f'<path d="M-16 {ey-13} L-5 {ey-9} M16 {ey-13} L5 {ey-9}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    # 眼睛
    for ex in (-10, 10):
        if eyes == 'open':
            o.append(f'<circle cx="{ex}" cy="{ey}" r="3.4" fill="{INK}"/><circle cx="{ex+1.2}" cy="{ey-1.2}" r="1.1" fill="#fff"/>')
        elif eyes == 'closed':
            o.append(f'<path d="M{ex-5} {ey} Q{ex} {ey+4} {ex+5} {ey}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
        elif eyes == 'happy':
            o.append(f'<path d="M{ex-5} {ey+1} Q{ex} {ey-6} {ex+5} {ey+1}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
        elif eyes == 'wide':
            o.append(f'<circle cx="{ex}" cy="{ey}" r="4.6" fill="#fff" stroke="{INK}" stroke-width="1.6"/><circle cx="{ex}" cy="{ey}" r="2.4" fill="{INK}"/>')
    # 嘴
    m = hy + 13
    if mouth == 'smile':
        o.append(f'<path d="M-7 {m} Q0 {m+6} 7 {m}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif mouth == 'open':
        o.append(f'<path d="M-8 {m-1} Q0 {m+12} 8 {m-1} Z" fill="#b5544a" stroke="{INK}" stroke-width="1.8"/>')
    elif mouth == 'o':
        o.append(f'<ellipse cx="0" cy="{m+2}" rx="3.4" ry="4.2" fill="#b5544a" stroke="{INK}" stroke-width="1.5"/>')
    elif mouth == 'flat':
        o.append(f'<path d="M-6 {m+2} L6 {m+2}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif mouth == 'hmm':
        o.append(f'<path d="M-6 {m+3} Q0 {m-1} 6 {m+3}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    for cx in (-18, 18):
        o.append(f'<circle cx="{cx}" cy="{hy+8}" r="5" fill="#ff9e9e" opacity=".5"/>')
    # 手臂
    sh_y = -80 + dk
    P = {'down': (33, -38 + dk), 'up': (46, -150 + dk), 'gesture': (54, -66 + dk), 'point': (62, -100 + dk),
         'chin': (7, hy + 32), 'pray': (5, -74 + dk), 'fold': (-14, -60 + dk), 'walk': (40, -44 + dk),
         'rest': (24, -24 + dk)}
    for side, a in zip((-1, 1), arms):
        ex_, ey_ = reach if (a == 'reach' and side == 1) else P[a]
        ex_ *= side if a != 'reach' else 1
        sx = 24 * side
        cx_ = (sx + ex_) / 2 + 10 * side
        cy_ = (sh_y + ey_) / 2
        path = f'M{sx} {sh_y} Q{cx_} {cy_} {ex_} {ey_}'
        o.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>')
        o.append(f'<path d="{path}" fill="none" stroke="{c["robe"]}" stroke-width="12" stroke-linecap="round"/>')
        o.append(f'<circle cx="{ex_}" cy="{ey_}" r="6.5" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>')
    sx_ = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx_} {s})">{"".join(o)}</g>'


# ---------- 装饰（不加滤镜，保证清晰） ----------
def qmark(x, y, size=34, col='#e9893a'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="900" fill="{col}" stroke="#fff" stroke-width="1.5" paint-order="stroke" font-family="Arial Rounded MT Bold,Arial,sans-serif">?</text>'


def sparkle(x, y, r=9, col='#ffcf3a'):
    k = r * .32
    return f'<path d="M{x} {y-r} L{x+k} {y-k} L{x+r} {y} L{x+k} {y+k} L{x} {y+r} L{x-k} {y+k} L{x-r} {y} L{x-k} {y-k} Z" fill="{col}" stroke="#e8a93a" stroke-width="1.2"/>'


def heart(x, y, s=1, col='#f27b8f'):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 6 C-14 -4 -9 -16 0 -9 C9 -16 14 -4 0 6 Z" fill="{col}" stroke="#c94a5e" stroke-width="1.4"/>'


def bubble(x, y, w, h, text, tx, ty, fs=13):
    return (f'<path d="M{x+10} {y} H{x+w-10} Q{x+w} {y} {x+w} {y+10} V{y+h-10} Q{x+w} {y+h} {x+w-10} {y+h} '
            f'H{tx+8} L{tx} {ty} L{tx-4} {y+h} H{x+10} Q{x} {y+h} {x} {y+h-10} V{y+10} Q{x} {y} {x+10} {y} Z" '
            f'fill="#fff" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x+w/2}" y="{y+h/2+fs*.36}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{INK}" '
            f'font-family="{FONT}">{text}</text>')


def svg(p, bg, figs, deco='', w=400, h=300):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img"><defs>{defs(p, w, h)}</defs>'
            f'<rect width="{w}" height="{h}" fill="#fffaf0"/>'
            f'<g filter="url(#{p}c)">{bg}{"".join(figs)}</g>'
            f'<rect width="{w}" height="{h}" filter="url(#{p}tx)" opacity=".1" style="mix-blend-mode:multiply"/>{deco}</svg>')
