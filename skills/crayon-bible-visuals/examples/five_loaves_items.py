# 五饼二鱼 A4 打印素材（5 张饼 + 2 条烤鱼，每张都不一样）
# 生成：python3 <skill>/scripts/printables.py five_loaves_items.py 五饼二鱼_A4打印.pdf
# 每个函数返回一组 SVG 片段，画布 400x280（VIEW）。
# 经验：饼每张只画一个、外形和花纹要明显不同；烤鱼不要火、烟、盘子、配菜，只靠鱼本身表现"烤熟"
#      （金黄焦皮、深色烤痕或刀口、焦黑鱼鳍鱼尾、边缘焦色、油光、起泡点、灰白熟鱼眼）。
import math, random
import crayon as C
VIEW = (400, 280)
INK = C.INK
def P(d, fill, sw=3, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def E(cx, cy, rx, ry, fill, sw=3, rot=0, extra=''):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {cx} {cy})" {extra}/>'
def L(d, col, w=5, op=1):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'

def bread1():   # 圆形大麦饼，十字刻痕
    o = [E(200, 150, 150, 108, '#e2a85a'), E(196, 136, 118, 76, '#efc27e', 0)]
    o += [L('M120 112 Q200 150 280 118', '#b5773a', 7), L('M150 210 Q190 140 238 70', '#b5773a', 7)]
    rnd = random.Random(1)
    o += [f'<circle cx="{rnd.uniform(110,290):.0f}" cy="{rnd.uniform(90,200):.0f}" r="{rnd.uniform(2,4):.1f}" fill="#fff7e6"/>' for _ in range(26)]
    return o
def bread2():   # 长椭圆面包，斜切口
    o = [E(200, 150, 172, 86, '#d9964a'), E(196, 138, 140, 56, '#e8ae62', 0)]
    for k in range(4):
        x = 110 + k * 60
        o.append(E(x, 142, 30, 11, '#f6d7a0', 2.5, -35))
    return o
def bread3():   # 圆面包，放射状花朵刀口
    cx, cy = 200, 142
    o = [f'<circle cx="{cx}" cy="{cy+4}" r="122" fill="#c47c36" stroke="{INK}" stroke-width="3"/>',
         f'<circle cx="{cx}" cy="{cy}" r="102" fill="#e3a95e"/>']
    for k in range(8):
        a = math.radians(k * 45 + 22.5)
        x1, y1 = cx + 22 * math.cos(a), cy + 22 * math.sin(a)
        x2, y2 = cx + 92 * math.cos(a), cy + 92 * math.sin(a)
        mx, my = cx + 58 * math.cos(a + .12), cy + 58 * math.sin(a + .12)
        o.append(f'<path d="M{x1:.1f} {y1:.1f} Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="#f6d9a2" stroke-width="13" stroke-linecap="round"/>')
        o.append(L(f'M{x1:.1f} {y1:.1f} Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}', '#a8652a', 3.5))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#f6d9a2" stroke="#a8652a" stroke-width="3"/>')
    rnd = random.Random(31)
    for _ in range(40):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(30, 96)
        o.append(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="{rnd.uniform(1.5,3):.1f}" fill="#fff7e6" opacity=".9"/>')
    return o
def bread4():   # 圆面包，撒满芝麻
    o = [f'<circle cx="200" cy="146" r="122" fill="#c9843c" stroke="{INK}" stroke-width="3"/>',
         f'<circle cx="200" cy="140" r="100" fill="#e8b76a"/>', E(176, 110, 48, 26, '#f4d29a', 0, -20)]
    rnd = random.Random(4)
    for _ in range(46):
        a = rnd.uniform(0, 2 * math.pi); r = 96 * math.sqrt(rnd.random())
        o.append(E(200 + r * math.cos(a), 140 + r * math.sin(a), 4.5, 2.2, '#fff3d0', 1, rnd.uniform(0, 180)))
    return o
def bread5():   # 扁平饼，烤焦的小泡
    o = [P('M58 160 Q52 92 128 74 Q200 54 276 70 Q352 86 348 154 Q352 212 280 226 Q200 244 122 226 Q58 214 58 160 Z', '#f1cf8f'),
         P('M78 158 Q76 104 136 90 Q200 74 270 88 Q330 102 328 156 Q330 200 272 210 Q200 226 130 210 Q80 200 78 158 Z', 'none', 2, 'stroke-dasharray="6 6" opacity=".55"')]
    rnd = random.Random(5)
    for _ in range(16):
        x, y = rnd.uniform(100, 300), rnd.uniform(100, 200)
        o.append(E(x, y, rnd.uniform(6, 14), rnd.uniform(4, 9), '#c98a45', 0, rnd.uniform(0, 180), 'opacity=".75"'))
    return o
FISH1 = 'M40 140 Q90 62 200 66 Q290 70 316 140 Q290 210 200 214 Q90 218 40 140 Z'
FISH2 = 'M46 140 Q74 66 180 64 Q280 66 300 140 Q280 214 180 216 Q74 214 46 140 Z'
def cooked_eye(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="13" fill="#f4efe4" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="{y}" r="4.5" fill="#8a7a6a"/>')
def rim(path, cid):
    return f'<g clip-path="url(#{cid})"><path d="{path}" fill="none" stroke="#6b3412" stroke-width="26" opacity=".5"/></g>'
def grill(x0, x1, y0, y1, step=30, col='#3d1f0c', w=10):
    return ''.join(L(f'M{x} {y0} L{x-50} {y1}', col, w, .85) for x in range(x0, x1, step))
def blisters(seed, x0, x1, y0, y1, n=22):
    rnd = random.Random(seed)
    return ''.join(f'<ellipse cx="{rnd.uniform(x0,x1):.0f}" cy="{rnd.uniform(y0,y1):.0f}" rx="{rnd.uniform(3,6):.1f}" ry="{rnd.uniform(2,4):.1f}" fill="#f6cf8c" opacity=".7"/>' for _ in range(n))
def fish1():    # 烤鱼：金黄焦脆的鱼皮 + 斜向烤痕
    o = [P('M300 140 L372 90 Q358 140 372 190 Z', '#7e4219'),
         P('M140 80 Q186 44 236 76 Z', '#7e4219'),
         P(FISH1, '#d58a3e')]
    belly = '<path d="M50 168 Q170 222 310 156 L310 240 L30 240 Z" fill="#a85f24" opacity=".55"/>'
    shine = '<ellipse cx="190" cy="90" rx="84" ry="12" fill="#f6cd86" opacity=".75"/>'
    o += [f'<clipPath id="f1c"><path d="{FISH1}"/></clipPath><g clip-path="url(#f1c)">{belly}{shine}{blisters(7, 120, 300, 90, 200)}{grill(150, 350, 62, 220)}</g>',
          rim(FISH1, 'f1c'), P(FISH1, 'none'), P('M178 150 Q214 150 228 182 Q196 190 178 150 Z', '#7e4219', 2.5),
          cooked_eye(96, 124), L('M46 146 L64 150', INK, 3.5)]
    return o
def fish2():    # 烤鱼：鱼身划弧形刀口，刀口处烤得更焦
    o = [P('M290 140 L350 98 L336 140 L350 182 Z', '#6e3814'),
         P('M130 76 L150 52 L176 70 L198 48 L224 74 Z', '#6e3814'),
         P('M150 204 Q172 236 200 210 Z', '#6e3814'),
         P(FISH2, '#c97d36')]
    belly = '<path d="M56 166 Q170 220 300 156 L300 240 L30 240 Z" fill="#a85f24" opacity=".55"/>'
    shine = '<ellipse cx="186" cy="92" rx="76" ry="12" fill="#f6cd86" opacity=".75"/>'
    cuts = ''.join(f'<path d="M{x} 72 Q{x+20} 140 {x} 208" fill="none" stroke="#5a2c0e" stroke-width="15" opacity=".45" stroke-linecap="round"/>'
                   + L(f'M{x} 74 Q{x+16} 140 {x} 206', '#2e1608', 6, .9) for x in (150, 190, 230, 268))
    o += [f'<clipPath id="f2c"><path d="{FISH2}"/></clipPath><g clip-path="url(#f2c)">{belly}{shine}{blisters(9, 110, 290, 90, 200)}{cuts}</g>',
          rim(FISH2, 'f2c'), P(FISH2, 'none'), cooked_eye(100, 124), L('M52 148 L70 151', INK, 3.5)]
    return o

ITEMS = [('饼 1', bread1), ('饼 2', bread2), ('饼 3', bread3), ('饼 4', bread4), ('饼 5', bread5), ('鱼 1', fish1), ('鱼 2', fish2)]
