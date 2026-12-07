# 示例：第三课《耶稣医治生来瞎眼的人》11 个故事场景
# 这一课最早按 4:3（400x300）设计，后来改成 16:9：画布用 533.33x300，人物整体右移 OX，两边补背景。
# 新课直接用 kit16（480x270）即可，这个文件主要参考“每页怎么改得不吓人”（见每个场景的说明文字）。
# 运行：python3 lesson3_scenes.py <输出目录>
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import crayon as C
from crayon import person, S, bubble, sparkle, heart, qmark, INK, FONT
W, H, OX = 533.33, 300, 66.67


def sky(col='#cfe9f7'):
    return (f'<rect width="{W}" height="{H}" fill="{col}"/>'
            f'<circle cx="{352+OX+40}" cy="48" r="22" fill="#ffd45a" stroke="#e8a93a" stroke-width="2"/>'
            '<ellipse cx="90" cy="42" rx="30" ry="11" fill="#fff"/><ellipse cx="270" cy="30" rx="22" ry="8" fill="#fff"/>'
            '<ellipse cx="380" cy="56" rx="20" ry="7" fill="#fff"/>')

def street():
    o = [sky()]
    for x, w, h, col in ((-20, 70, 100, '#e9c88f'), (10+OX, 90, 120, '#f0d6a4'), (110+OX, 80, 95, '#e9c88f'),
                         (290+OX, 100, 115, '#f2dcb0'), (470, 80, 98, '#e9c88f')):
        y = 230 - h
        o.append(S(f'M{x} 230 V{y} H{x+w} V230 Z', col))
        o.append(S(f'M{x+w/2-11} 230 V{y+h-34} Q{x+w/2} {y+h-46} {x+w/2+11} {y+h-34} V230 Z', '#a8774d'))
        o.append(S(f'M{x+12} {y+16} h16 v16 h-16 Z', '#7a5a3e'))
    o.append(S(f'M0 220 Q160 210 290 220 T{W} 216 V300 H0 Z', '#ead39b'))
    return ''.join(o)

def temple():
    o = [f'<rect width="{W}" height="{H}" fill="#f6e8cc"/>']
    o.append(S(f'M{120+OX} 230 V120 Q{200+OX} 50 {280+OX} 120 V230 Z', '#cfe9f7'))
    for x in (10, 30+OX+10, 330+OX-10, W-50):
        o.append(S(f'M{x} 232 V60 h40 V232 Z', '#f0dcb2'))
        o.append(S(f'M{x-6} 60 h52 v-14 h-52 Z', '#e2c48f'))
    o.append(S(f'M0 228 H{W} V300 H0 Z', '#e2c48f'))
    for x in range(0, 560, 50):
        o.append(f'<path d="M{x} 228 L{x-20} 300" stroke="{INK}" stroke-width="1" opacity=".35"/>')
    return ''.join(o)

def garden():
    o = [sky('#d5eef9')]
    o.append(S(f'M0 190 Q130 150 266 185 T{W} 175 V300 H0 Z', '#bfe0a0'))
    for x, r in ((40, 28), (50+OX+20, 30), (345+OX-10, 34), (W-40, 28)):
        o.append(S(f'M{x-6} 205 V160 h12 V205 Z', '#9a6b3a'))
        o.append(f'<circle cx="{x}" cy="150" r="{r}" fill="#86c27a" stroke="{INK}" stroke-width="2"/>')
    o.append(S(f'M0 225 Q266 212 {W} 228 V300 H0 Z', '#a8d58a'))
    for x, y, col in ((30, 262, '#f6a5c0'), (150, 282, '#ffe07a'), (90, 288, '#f6a5c0'), (440, 270, '#f6a5c0'),
                      (380, 290, '#ffe07a'), (505, 285, '#ffe07a')):
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
    return ''.join(o)

def pool():
    return (S(f'M0 225 Q180 214 340 222 T{W} 218 V300 H0 Z', '#ead39b') +
            S(f'M{190+OX} 258 Q{290+OX} 236 {392+OX} 256 Q{300+OX} 284 {190+OX} 258 Z', '#8fd0ee') +
            f'<path d="M{215+OX} 258 q12 -5 24 0 M{265+OX} 252 q12 -5 24 0 M{320+OX} 258 q12 -5 24 0" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>')


# ---------- 场景 ----------
def joy(title):
    figs = [person(92, 262, .85, 'neighF', 'wide', 'o', ('down', 'gesture')),
            person(312, 262, .9, 'neighM', 'wide', 'o', ('down', 'gesture'), flip=True),
            person(200, 268, 1.05, 'blind', 'happy', 'open', ('up', 'up'))]
    deco = sparkle(140, 98) + sparkle(262, 92, 11) + sparkle(250, 140, 6) + sparkle(150, 140, 6)
    if title:
        deco += ('<rect x="78" y="10" width="244" height="58" rx="14" fill="#fff" fill-opacity=".92" stroke="#5a3d2b" stroke-width="2"/>'
                 f'<text x="200" y="38" text-anchor="middle" font-size="21" font-weight="800" fill="#c2453a" font-family="{FONT}">耶稣医治生来瞎眼的人</text>'
                 f'<text x="200" y="58" text-anchor="middle" font-size="12" fill="#5a3d2b" font-family="{FONT}">约翰福音 9章 1–41节</text>')
    else:
        deco += bubble(250, 30, 120, 34, '我看见了！', 236, 78, 15)
    return street(), figs, deco


SCENES = [
    (1, '标题页：瞎子看见了，邻居们很惊讶', lambda: joy(True),
     '保留“大家围着他、他很开心”的构图；邻居从“围挤、夸张表情”改成“张嘴惊讶”，人物不再贴脸。'),
    (2, '耶稣和门徒走路时，看见一个生来瞎眼的人', lambda: (street(), [
        person(58, 250, .78, 'discB', 'open', 'smile', ('down', 'walk')),
        person(108, 254, .82, 'discA', 'open', 'hmm', ('down', 'chin')),
        person(170, 262, 1, 'jesus', 'open', 'smile', ('down', 'gesture')),
        person(318, 266, .95, 'blind', 'closed', 'flat', ('rest', 'rest'), pose='sit',
               flip=True) + '<ellipse cx="318" cy="268" rx="18" ry="6" fill="#a8774d" stroke="#5a3d2b" stroke-width="2"/>'],
        qmark(122, 120, 30)),
     '原图是耶稣和门徒的近景。补上了坐在路边的瞎子，故事一开始就能看出“看不见的人”在哪里。'),
    (3, '耶稣用泥抹在他的眼睛上', lambda: (street(), [
        person(255, 266, 1, 'blind', 'closed', 'smile', ('down', 'down'), flip=True),
        person(165, 266, 1, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(76, -122)),
        '<ellipse cx="248" cy="142" rx="6" ry="3" fill="#8a6a50" stroke="#5a3d2b" stroke-width="1"/>'],
        heart(205, 70, 1.3)),
     '保留“耶稣弯身摸眼睛”的关键动作；泥只画成一小点，瞎子在微笑，表现出“温柔、不痛”。'),
    (4, '他去西罗亚池子洗，就看见了', lambda: (sky() + pool(), [
        person(140, 262, 1.05, 'blind', 'happy', 'open', ('up', 'up'))],
        sparkle(90, 100, 12) + sparkle(195, 95, 10) + sparkle(110, 150, 6) + sparkle(185, 150, 7)
        + bubble(210, 60, 120, 34, '我看见了！', 196, 108, 15)
        + f'<text x="300" y="285" font-size="12" fill="#3b6f8f" font-family="{FONT}">西罗亚池子</text>'),
     '原图和第1页是同一张。这里换成“在池子边洗完、看见了”，故事更连贯（如果想和原来一样，可以直接用第1页的图）。'),
    (6, '邻居们议论：这不是那个瞎子吗？', lambda: (street(), [
        person(85, 262, .9, 'neighM', 'open', 'hmm', ('down', 'chin')),
        person(315, 262, .9, 'neighF', 'wide', 'o', ('gesture', 'down'), flip=True),
        person(200, 266, 1, 'blind', 'open', 'smile', ('down', 'gesture'))],
        qmark(70, 112, 36) + qmark(318, 108, 36) + bubble(215, 30, 120, 34, '是他吗？', 300, 108, 15)),
     '原图右边有一张占满半屏的侧脸，压迫感最强。改成三人全身中景，用问号表示“大家在议论”。'),
    (7, '法利赛人叫来他的父母问话', lambda: (temple(), [
        person(70, 262, .88, 'mother', 'open', 'hmm', ('pray', 'pray'), brows='worried'),
        person(135, 264, .92, 'father', 'open', 'hmm', ('down', 'down'), brows='worried'),
        person(255, 266, 1, 'pharA', 'open', 'flat', ('down', 'point'), brows='frown', flip=True),
        person(345, 262, .82, 'blind', 'open', 'smile', ('down', 'down'))],
        qmark(232, 92, 34)),
     '原图法利赛人横眉怒目、伸手指人。改成“皱眉+问号”，表现“他在问问题”，父母只是有点担心。'),
    (9, '父母说：他已经长大了，你们问他吧', lambda: (temple(), [
        person(255, 300, 1.25, 'mother', 'happy', 'smile', ('pray', 'pray')),
        person(150, 300, 1.32, 'father', 'open', 'open', ('gesture', 'gesture'))],
        bubble(36, 16, 230, 36, '他已经长大了，你们问他吧！', 120, 74, 14)),
     '原图是父母的大特写（皱纹、缺牙），最容易被说吓人。保留“近一点”的构图，但换成圆脸、笑眼，再加一个对话框。'),
    (10, '他想：耶稣是谁呢？', lambda: (temple(), [
        person(185, 270, 1.1, 'blind', 'open', 'smile', ('down', 'chin'))],
        '<circle cx="250" cy="96" r="5" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
        '<circle cx="264" cy="78" r="8" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
        '<ellipse cx="320" cy="50" rx="58" ry="32" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
        f'<text x="320" y="56" text-anchor="middle" font-size="15" font-weight="700" fill="#5a3d2b" font-family="{FONT}">耶稣是谁呢？</text>'),
     '原图是托腮的近景，前景有大块条纹衣服。改成全身托腮思考，加一个思考泡泡。'),
    (11, '法利赛人不高兴，把他赶了出去', lambda: (temple(), [
        person(85, 262, .92, 'pharB', 'open', 'hmm', ('fold', 'fold'), brows='frown'),
        person(165, 264, .95, 'pharA', 'open', 'flat', ('down', 'point'), brows='frown'),
        person(300, 266, .95, 'blind', 'open', 'smile', ('walk', 'down'), flip=True)],
        '<path d="M225 150 q22 -12 44 0" fill="none" stroke="#e9893a" stroke-width="4" stroke-linecap="round" marker-end=""/>'
        '<path d="M262 142 l8 8 l-11 3" fill="none" stroke="#e9893a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'),
     '原图两个人张嘴怒吼、指着赶人，是最吓人的一张。改成“抱手臂、皱眉”和“指向门口”；被赶的人依然平静微笑。'),
    (13, '耶稣找到他，和他说话', lambda: (garden(), [
        person(150, 268, 1, 'jesus', 'open', 'smile', ('down', 'gesture')),
        person(262, 268, 1, 'blind', 'happy', 'smile', ('down', 'down'), flip=True)],
        heart(206, 92, 1.4) + sparkle(180, 70, 7) + sparkle(236, 66, 7)),
     '原图本来就比较温和，主要是统一画风。'),
    (16, '他说：主啊，我信！就拜耶稣', lambda: (garden(), [
        person(150, 268, 1, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(66, -60)),
        person(260, 268, 1, 'blind', 'happy', 'smile', ('pray', 'pray'), pose='kneel', flip=True)],
        heart(262, 90, 1.5) + heart(292, 70, .9) + sparkle(230, 70, 8)),
     '原图是俯身跪拜的背影，偏暗。改成正面跪下、双手合十、笑眯眯，耶稣伸手扶他。'),
]

def render(n):
    for num, title, fn, note in SCENES:
        if num == n:
            bg, figs, deco = fn()
            p = f'w{n}'
            return (f'<svg viewBox="0 0 {W} {H}" width="1920" height="1080" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><defs>{C.defs(p, W, H)}</defs>'
                    f'<rect width="{W}" height="{H}" fill="#fffaf0"/>'
                    f'<g filter="url(#{p}c)">{bg}<g transform="translate({OX} 0)">{"".join(figs)}</g></g>'
                    f'<rect width="{W}" height="{H}" filter="url(#{p}tx)" opacity=".1" style="mix-blend-mode:multiply"/>'
                    f'<g transform="translate({OX} 0)">{deco}</g></svg>')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'html'
    os.makedirs(out, exist_ok=True)
    for num, *_ in SCENES:
        path = os.path.join(out, f's{num}.html')
        open(path, 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;overflow:hidden">' + render(num) + '</body></html>')
        print(path)
