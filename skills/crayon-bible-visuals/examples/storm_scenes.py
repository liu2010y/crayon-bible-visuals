# 示例：《耶稣给你平安》风浪故事 12 页（海、船、风暴、地图）
# 运行：python3 storm_scenes.py <输出目录>
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from kit16 import *  # noqa: F401,F403

DISC = ['discA', 'discB', 'c1', 'c4', 'c3', 'neighM']


# ---------- 场景 ----------
def s1():
    bg = sky('#d7ecf7', (430, 46)) + waves(168, 7, 70, '#8fd0ee') + waves(214, 9, 90, '#74c3e4')
    crew = boat_crew(330, 196, 1.15, [(-52, 'discA', 'happy', 'smile', ('down', 'down'), False, None),
                                      (-26, 'c4', 'open', 'smile', ('down', 'down'), False, None),
                                      (48, 'discB', 'happy', 'smile', ('down', 'down'), True, None)],
                      jesus_at=12, jesus_kw=dict(arms=('up', 'up'), eyes='happy', scale=1.08), mast=None)
    figs = [tilt(crew, -3, 330, 196)]
    deco = ('<rect x="14" y="12" width="204" height="116" rx="14" fill="#fff" fill-opacity=".93" stroke="#5a3d2b" stroke-width="2"/>'
            + T(116, 46, '耶稣给你平安', 24, '#2f6fb0', weight=800)
            + T(116, 70, '马太福音 8章23–27节', 11, weight=500) + T(116, 87, '马可福音 4章35–41节', 11, weight=500)
            + T(116, 104, '路加福音 8章22–25节', 11, weight=500)
            + rays(352, 104, 9, 46, 92, 200, 340) + sparkle(250, 120, 7) + sparkle(452, 116, 8) + heart(286, 96, 1.1))
    return bg, figs, deco


def s2():
    bg = sky('#cfe9f7', (160, 50)) + waves(120, 6, 60, '#8fd0ee') + waves(176, 10, 80, '#74c3e4')
    UP = 46  # 大礁石和小鸟往上抬，露出水面
    rock = (f'<g transform="translate(0 -{UP})">'
            + S('M250 330 Q250 250 268 220 Q300 170 340 150 Q370 136 400 146 Q456 150 480 182 V330 Z', '#c9b28d')
            + S('M338 186 Q366 176 388 192 Q366 202 338 186 Z', '#b39c78') + '</g>'
            + S('M190 270 Q196 232 236 222 Q270 216 292 240 L300 270 Z', '#d6c09a'))
    splash = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
                     for x, y, r in ((236, 206, 7), (222, 192, 5), (250, 188, 5), (208, 210, 4), (262, 200, 4)))
    bird = (f'<g transform="translate(372 {150 - UP})">'
            + S('M-22 -2 Q-26 -26 -2 -28 Q18 -28 22 -12 Q20 2 0 4 Z', '#9a7350')
            + S('M-22 -6 L-38 -2 L-24 4 Z', '#7a5a3e')
            + S('M-8 -16 Q4 -12 10 -4 Q-2 -2 -12 -8 Z', '#7a5a3e')
            + f'<circle cx="16" cy="-34" r="12" fill="#a87d57" stroke="{INK}" stroke-width="2"/>'
            + S('M27 -36 L36 -33 L27 -30 Z', '#f3b24a')
            + f'<path d="M15 -36 q3 3 6 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
            + '<circle cx="12" cy="-30" r="2.6" fill="#f7a8a0" opacity=".8"/>'
            + f'<path d="M-6 4 v6 M4 4 v6" stroke="{INK}" stroke-width="2"/></g>')
    figs = [rock, splash, bird]
    deco = (bird_fly(262, 52) + bird_fly(292, 68, .8) + T(372, 34, '浪再大，小鸟也不怕', 13, outline='#fff')
            + heart(424, 112 - UP, .9))
    return bg, figs, deco


def s3():
    bg = lake(horizon=116, shore=176)
    figs = [boat(330, 160, .55, sail=True),
            person(160, 254, 1.05, 'jesus', 'open', 'smile', ('down', 'point'), flip=False),
            person(62, 252, .8, 'discA', 'open', 'smile', ('down', 'down')),
            person(420, 252, .82, 'discB', 'open', 'smile', ('down', 'down'), flip=True)]
    deco = bubble(176, 30, 180, 34, '我们渡到那边去吧！', 186, 92, 15) + bird_fly(390, 60) + bird_fly(420, 72, .8)
    return bg, figs, deco


def s4():
    bg = lake(horizon=96, shore=196)
    crew = boat_crew(250, 172, .95, [(-50, 'discA', 'happy', 'smile', ('down', 'up'), False, None),
                                     (-24, 'c1', 'open', 'smile', ('down', 'down'), False, None),
                                     (38, 'discB', 'happy', 'smile', ('down', 'up'), True, None),
                                     (60, 'c4', 'open', 'smile', ('down', 'down'), True, None)],
                     jesus_at=8, jesus_kw=dict(arms=('down', 'up')), mast=None)
    figs = [crew,
            person(60, 268, .78, 'c2', 'happy', 'open', ('down', 'up')),
            person(130, 272, .7, 'boy', 'happy', 'open', ('up', 'down')),
            person(360, 270, .74, 'c5', 'happy', 'smile', ('down', 'up'), flip=True),
            person(430, 268, .8, 'c3', 'happy', 'open', ('up', 'down'), flip=True)]
    deco = bubble(30, 36, 120, 32, '再见！Bye-Bye!', 74, 132, 13) + bird_fly(360, 40) + bird_fly(390, 56, .8)
    return bg, figs, deco


def s5():
    bg = (f'<rect width="{W}" height="{H}" fill="#f6c35c"/>'
          + S('M246 -10 Q240 10 250 22 Q244 30 238 40 Q200 44 176 80 Q160 110 190 132 Q228 150 234 186 '
              'Q240 226 266 244 Q276 258 272 280 L286 280 Q290 252 304 236 Q330 200 320 160 Q318 120 330 90 '
              'Q332 52 296 40 Q268 36 258 28 Q264 14 258 -10 Z', '#8fd0ee'))
    for x, y in ((220, 90), (270, 120), (250, 180), (290, 210)):
        bg += f'<path d="M{x} {y} q8 -4 16 0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
    figs = [boat(262, 140, .22, sail=True)]
    deco = ('<path d="M214 56 Q238 100 286 166" fill="none" stroke="#c2453a" stroke-width="4" stroke-dasharray="8 6" stroke-linecap="round"/>'
            '<path d="M276 160 L290 172 L292 154 Z" fill="#c2453a"/>'
            '<circle cx="212" cy="52" r="7" fill="#e85a4a" stroke="#fff" stroke-width="2"/>'
            '<circle cx="300" cy="196" r="7" fill="#e85a4a" stroke="#fff" stroke-width="2"/>'
            + T(146, 48, '迦百农', 20, NAVY, outline='#fff') + T(206, 122, '加利利湖', 16, '#2f4f9c', outline='#fff')
            + T(390, 214, '格拉森地区', 20, NAVY, outline='#fff'))
    return bg, figs, deco


def s6():
    bg = sea_calm(150) + waves(206, 5, 70, '#7cc7e6')
    crew = boat_crew(240, 206, 1.6, [(-58, 'discA', 'open', 'smile', ('down', 'down'), False, None),
                                     (-34, 'c1', 'happy', 'smile', ('down', 'down'), False, None),
                                     (-10, 'c4', 'open', 'smile', ('down', 'down'), False, None),
                                     (40, 'discB', 'open', 'smile', ('down', 'down'), True, None),
                                     (62, 'c3', 'happy', 'smile', ('down', 'down'), True, None)],
                     jesus_at=14, jesus_kw=dict(arms=('down', 'down')), mast=240 + 26 * 1.6)
    figs = [crew]
    deco = bird_fly(330, 60) + bird_fly(356, 74, .8) + bird_fly(60, 100) + T(90, 48, '小船开到湖中间', 14, outline='#fff')
    return bg, figs, deco


def s7():
    bg = storm_sky() + waves(150, 16, 90, '#6cbccd') + waves(200, 22, 110, '#58adc2', phase=-40)
    crew = boat_crew(250, 214, 1.6, [(-58, 'discA', 'wide', 'o', ('up', 'down'), False, 'worried'),
                                     (-34, 'c1', 'wide', 'o', ('down', 'down'), False, 'worried'),
                                     (-10, 'c4', 'wide', 'o', ('up', 'up'), False, 'worried'),
                                     (54, 'discB', 'wide', 'o', ('down', 'up'), True, 'worried')],
                     mast=250 + 22 * 1.6, sail=False)
    figs = [tilt(crew, -9, 250, 214), waves(238, 14, 80, '#58adc2', phase=-20)]
    deco = wind(40, 100) + wind(390, 120, .9) + T(240, 30, '忽然起了大风暴', 16, NAVY, outline='#fff')
    return bg, figs, deco


def s8():
    bg = storm_sky() + waves(160, 18, 100, '#6cbccd')
    crew = boat_crew(240, 226, 2.0, [(-62, 'discA', 'wide', 'o', ('down', 'up'), False, 'worried'),
                                     (-26, 'c1', 'wide', 'o', ('gesture', 'gesture'), False, 'worried'),
                                     (40, 'discB', 'wide', 'o', ('up', 'gesture'), True, 'worried')],
                     mast=None)
    splash = (S('M300 184 Q330 120 380 132 Q360 150 352 170 Q382 148 410 160 Q376 176 356 194 Z', '#bfe7f3')
              + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
                        for x, y, r in ((372, 118, 6), (396, 140, 5), (344, 120, 4), (414, 156, 4))))
    figs = [crew, splash, waves(246, 12, 80, '#58adc2', phase=-30)]
    deco = (bubble(20, 30, 150, 34, '水灌进船里了！', 92, 112, 15) + wind(400, 60, .8)
)
    return bg, figs, deco


def s9():
    bg = storm_sky() + waves(170, 14, 100, '#6cbccd')
    # 船尾：耶稣靠着枕头睡觉
    pillow = '<ellipse cx="372" cy="150" rx="24" ry="18" fill="#f3d566" stroke="#5a3d2b" stroke-width="2"/>'
    hull = S('M-10 214 H490 Q470 262 420 272 H60 Q0 266 -10 214 Z', '#b07a4a') + \
        f'<path d="M0 230 H480" stroke="{INK}" stroke-width="1.4" opacity=".6"/>'
    figs = [pillow,
            person(330, 230, .92, 'jesus', 'closed', 'smile', ('rest', 'rest'), pose='sit', flip=True),
            person(150, 236, .9, 'discA', 'wide', 'o', ('gesture', 'reach'), brows='worried', reach=(118, -96)),
            person(60, 236, .82, 'c4', 'wide', 'o', ('up', 'down'), brows='worried'),
            hull]
    deco = zzz(370, 92) + bubble(20, 22, 220, 34, '夫子！我们丧命，你不顾吗？', 140, 98, 14) + wind(410, 40, .7)
    return bg, figs, deco


def s10():
    bg = storm_sky('#b4c2d2') + waves(168, 14, 100, '#6cbccd')
    crew = boat_crew(240, 236, 2.1, [(-70, 'discA', 'wide', 'o', ('down', 'down'), False, None),
                                     (-46, 'c1', 'wide', 'o', ('down', 'down'), False, None),
                                     (52, 'discB', 'wide', 'o', ('down', 'down'), True, None),
                                     (74, 'c4', 'wide', 'o', ('down', 'down'), True, None)],
                     jesus_at=0, jesus_kw=dict(arms=('up', 'up'), mouth='open', scale=1.15), mast=None)
    figs = [crew, waves(252, 10, 80, '#58adc2')]
    deco = (rays(240, 92, 9, 44, 120, 200, 340, '#fff3c4')
            + bubble(300, 22, 160, 36, '住了吧！静了吧！', 286, 74, 17) + wind(30, 120, .8))
    return bg, figs, deco


def s11():
    bg = sea_calm(140, '#d7ecf7', (60, 46)) + waves(220, 3, 80, '#7cc7e6', foam=False)
    crew = boat_crew(240, 240, 2.1, [(-60, 'discA', 'open', 'flat', ('down', 'down'), False, 'worried'),
                                     (-38, 'c1', 'open', 'hmm', ('down', 'down'), False, None),
                                     (42, 'discB', 'open', 'flat', ('down', 'down'), True, 'worried'),
                                     (60, 'c4', 'open', 'hmm', ('down', 'chin'), True, None)],
                     jesus_at=0, jesus_kw=dict(arms=('gesture', 'gesture'), scale=1.15), mast=None)
    figs = [crew]
    deco = (bubble(110, 18, 260, 34, '为什么胆怯？你们还没有信心吗？', 236, 70, 14)
            + sparkle(60, 100, 8) + sparkle(420, 110, 8) + bird_fly(430, 60) + bird_fly(400, 72, .8))
    return bg, figs, deco


def s12():
    bg = sea_calm(150, '#d7ecf7', (440, 46))
    hull = S('M-10 214 H490 Q470 262 420 272 H60 Q0 266 -10 214 Z', '#b07a4a')
    figs = [person(400, 220, .8, 'jesus', 'happy', 'smile', ('down', 'down'), flip=True),
            person(80, 236, .95, 'discA', 'wide', 'o', ('down', 'chin'), brows='worried'),
            person(180, 238, 1.0, 'c4', 'wide', 'o', ('down', 'down')),
            person(280, 236, .95, 'discB', 'wide', 'o', ('gesture', 'down'), flip=True),
            hull]
    deco = ('<circle cx="196" cy="84" r="5" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
            '<circle cx="206" cy="70" r="8" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
            '<ellipse cx="190" cy="36" rx="134" ry="28" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
            + T(190, 32, '这到底是谁？', 14) + T(190, 50, '连风和海也听从他了！', 14)
            + qmark(120, 116, 28) + qmark(236, 110, 28) + sparkle(400, 80, 9) + sparkle(440, 104, 7))
    return bg, figs, deco


SCENES = [(1, '标题', s1), (2, '引言：浪里的小鸟', s2), (3, '我们渡到那边去吧', s3), (4, '离开众人', s4),
          (5, '地图', s5), (6, '开船', s6), (7, '起了大风暴', s7), (8, '水灌进船里', s8),
          (9, '叫醒耶稣', s9), (10, '住了吧静了吧', s10), (11, '为什么胆怯', s11), (12, '这到底是谁', s12)]

if __name__ == '__main__':
    write_pages(SCENES, sys.argv[1])
