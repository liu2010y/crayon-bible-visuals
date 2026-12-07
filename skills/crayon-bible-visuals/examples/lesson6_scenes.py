# 示例：第六课《耶稣喂饱五千人》14 个故事场景（16:9）
# 运行：python3 lesson6_scenes.py <输出目录>   → 生成 s1.html…s14.html，再用 render.py pngs 出图
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from kit16 import *  # noqa: F401,F403


# ---------- 场景 ----------
def s1():
    figs = [crowd([(176, .42, 250, 480, 6), (214, .52, 230, 480, 4)], seed=3),
            person(140, 252, .95, 'discB', 'open', 'smile', ('down', 'gesture')),
            basket(193, 196, .9, 'bread'),
            crowd([(262, .7, 230, 470, 3)], seed=8, eyes=('happy',))]
    deco = ('<rect x="14" y="12" width="214" height="112" rx="14" fill="#fff" fill-opacity=".93" stroke="#5a3d2b" stroke-width="2"/>'
            + T(121, 44, '耶稣喂饱五千人', 22, '#c2453a', weight=800)
            + T(121, 66, '马太福音 14章13–22节', 11, weight=500) + T(121, 81, '马可福音 6章31–46节', 11, weight=500)
            + T(121, 96, '路加福音 9章10–17节', 11, weight=500) + T(121, 111, '约翰福音 6章1–13节', 11, weight=500))
    return lake(horizon=112, shore=140), figs, deco


def s2():
    figs = [person(200, 128, .42, 'discA', 'open', 'smile'), person(240, 126, .44, 'jesus', 'open', 'smile'),
            person(278, 128, .42, 'discB', 'open', 'smile'), boat(262, 140, 1, sail=True),
            person(70, 262, .9, 'c1', 'wide', 'o', ('down', 'point')),
            person(400, 262, .85, 'c5', 'open', 'open', ('down', 'point'), flip=True),
            person(330, 266, .62, 'c6', 'wide', 'smile', ('down', 'up'), flip=True)]
    return lake(horizon=100, shore=170), figs, bubble(96, 52, 104, 30, '是耶稣！', 92, 98, 14)


def s3():
    figs = [boat(110, 196, 1, sail=True),
            person(200, 252, .95, 'jesus', 'open', 'smile', ('down', 'gesture')),
            crowd([(184, .4, 270, 480, 6), (222, .5, 270, 480, 4)], seed=5),
            person(300, 262, .6, 'c3', 'happy', 'open', ('up', 'down')),
            person(452, 262, .62, 'c2', 'open', 'smile', ('down', 'up'), flip=True)]
    return lake(horizon=100, shore=150), figs, heart(200, 66, 1.6) + T(200, 42, '耶稣看见许多人，就怜悯他们', 13)


def s4():
    leg = (S('M292 222 L222 226 Q212 228 212 238 L292 240 Z', C.SKIN)
           + '<ellipse cx="210" cy="232" rx="8" ry="10" fill="%s" stroke="%s" stroke-width="2"/>' % (C.SKIN, INK)
           + S('M244 224 L274 223 L275 240 L244 239 Z', '#ffffff')
           + ''.join(f'<path d="M{x} 224 L{x+2} 240" stroke="#c9c9c9" stroke-width="1.5"/>' for x in (250, 257, 264, 271)))
    crutch = S('M332 258 L414 248', 'none', 'stroke-width="5" stroke="#9a6b3a"') + S('M410 239 L417 257', 'none', 'stroke-width="5" stroke="#9a6b3a"')
    plaster = ('<g transform="rotate(-35 337 176)"><rect x="331" y="173" width="13" height="6" rx="3" fill="#f6d7b0" stroke="%s" stroke-width="1.4"/>'
               '<rect x="335" y="174" width="5" height="4" fill="#fbe8cf"/></g>' % INK)
    figs = [person(440, 250, .78, 'c4', 'wide', 'o', ('down', 'gesture'), flip=True),
            person(60, 250, .78, 'c5', 'wide', 'o', ('pray', 'pray')),
            leg,
            person(318, 240, .85, 'sick', 'wide', 'open', ('gesture', 'rest'), pose='sit'),
            plaster, crutch,
            person(150, 250, .85, 'jesus', 'open', 'smile', ('down', 'reach'), pose='kneel', reach=(108, -24))]
    deco = (sparkle(250, 206, 10) + sparkle(284, 214, 7) + sparkle(228, 212, 6) + sparkle(262, 252, 7)
            + T(240, 34, '耶稣医治受伤的人', 16) + bubble(300, 62, 120, 32, '腿不痛了！', 322, 142, 14))
    return lake(horizon=96, shore=128), figs, deco


def s5():
    figs = [crowd([(170, .36, 330, 480, 6), (198, .42, 320, 480, 5)], seed=9),
            person(110, 256, 1, 'jesus', 'open', 'smile', ('down', 'down')),
            person(232, 256, .95, 'discA', 'open', 'hmm', ('down', 'point'), brows='worried')]
    deco = bubble(176, 28, 200, 32, '天晚了，叫大家去买吃的吧！', 232, 104, 13)
    return lake(horizon=104, shore=140, skycol='#f8dcb8', sun=(420, 92)), figs, deco


def s6():
    figs = [person(150, 258, 1.05, 'jesus', 'open', 'open', ('down', 'gesture')),
            person(290, 256, .92, 'discA', 'wide', 'o', ('down', 'down')),
            person(380, 256, .92, 'discB', 'wide', 'o', ('down', 'chin'), flip=True)]
    deco = bubble(40, 24, 170, 34, '你们给他们吃吧！', 140, 82, 15) + qmark(282, 96, 34) + qmark(372, 96, 34)
    return lake(horizon=104, shore=140, skycol='#f8dcb8', sun=(420, 92)), figs, deco


def s7():
    figs = [person(110, 254, .85, 'discB', 'open', 'hmm', ('down', 'chin')),
            person(240, 258, 1.05, 'discA', 'open', 'hmm', ('gesture', 'gesture'), brows='worried'),
            person(370, 254, .85, 'c4', 'open', 'flat', ('down', 'down'), brows='worried')]
    deco = ('<circle cx="300" cy="96" r="5" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
            '<circle cx="316" cy="80" r="8" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
            '<ellipse cx="386" cy="48" rx="84" ry="34" fill="#fff" stroke="#5a3d2b" stroke-width="2"/>'
            + T(386, 44, '这么多人，', 13) + T(386, 62, '买多少饼都不够啊！', 13))
    return lake(horizon=104, shore=140, skycol='#f8dcb8', sun=None), figs, deco


def s8():
    figs = [person(110, 256, 1, 'jesus', 'open', 'smile', ('down', 'gesture')),
            person(330, 256, .95, 'discB', 'open', 'smile', ('down', 'gesture'), flip=True),
            person(250, 258, .66, 'boy', 'happy', 'open', ('pray', 'pray')),
            basket(253, 212, .95, 'five')]
    deco = bubble(274, 24, 196, 34, '这孩子有五个饼、两条鱼', 334, 86, 13) + sparkle(222, 186, 7) + sparkle(286, 182, 7)
    return lake(horizon=104, shore=140), figs, deco


def s9():
    figs = [crowd([(160, .34, 0, 480, 14), (188, .4, 0, 480, 11), (222, .48, 0, 480, 9), (262, .58, 0, 480, 7)],
                  seed=11, skip=((345, 440),)),
            person(392, 250, .85, 'jesus', 'open', 'smile', ('down', 'gesture'), flip=True)]
    return lake(horizon=100, shore=130), figs, T(240, 32, '大家一排一排坐在青草地上', 15)


def s10():
    figs = [person(240, 262, 1.1, 'jesus', 'happy', 'smile', ('up', 'up')),
            basket(240, 92, 1, 'five')]
    deco = rays(240, 70, 9, 40, 150, 200, 340) + bubble(300, 160, 150, 32, '谢谢天父！', 290, 126, 15)
    return lake(horizon=150, shore=180, sun=None), figs, deco


def s11():
    figs = [crowd([(172, .4, 0, 480, 11), (206, .48, 0, 480, 8)], seed=13, eyes=('happy',), skip=((150, 230),)),
            person(180, 252, .95, 'discA', 'open', 'smile', ('down', 'gesture')),
            basket(232, 194, .9, 'bread'),
            crowd([(264, .66, 240, 480, 3)], seed=14, eyes=('happy',)),
            crowd([(264, .66, 0, 140, 2)], seed=15, eyes=('happy',))]
    deco = sparkle(110, 210, 7) + sparkle(380, 214, 7) + T(240, 32, '大家都吃饱了！', 16, '#c2453a', weight=800)
    return lake(horizon=104, shore=132), figs, deco


def s12():
    figs = [person(90, 250, .9, 'discA', 'happy', 'open', ('down', 'pray')), basket(94, 192, .8, 'bread'),
            person(390, 250, .9, 'discB', 'happy', 'open', ('pray', 'down')), basket(386, 192, .8, 'bread')]
    o = []
    n = 0
    for row, (y, xs) in enumerate(((178, range(160, 352, 32)), (222, range(160, 352, 32)))):
        for x in xs:
            n += 1
            o.append(basket(x, y, .62, 'bread'))
            o.append(f'<circle cx="{x}" cy="{y+22}" r="8" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' + T(x, y + 26, n, 10))
    deco = T(240, 36, '剩下的装满了十二个篮子！', 16, '#c2453a', weight=800) + ''.join(o[1::2])
    figs.append(''.join(o[0::2]))
    return lake(horizon=104, shore=132), figs, deco


def s13():
    figs = [boat(110, 170, .8, sail=True),
            person(220, 254, .82, 'discA', 'open', 'smile', ('walk', 'down'), flip=True),
            person(150, 250, .8, 'discB', 'open', 'smile', ('walk', 'down'), flip=True),
            person(320, 258, 1, 'jesus', 'open', 'smile', ('down', 'point'), flip=True),
            person(420, 252, .7, 'c2', 'happy', 'smile', ('down', 'up')),
            person(460, 248, .62, 'c3', 'happy', 'smile', ('up', 'down'))]
    deco = bubble(250, 24, 150, 32, '你们先上船吧！', 300, 84, 14)
    return lake(horizon=104, shore=150, skycol='#f8dcb8', sun=(440, 96)), figs, deco


def s14():
    bg = (f'<rect width="{W}" height="{H}" fill="#ffd9a6"/>'
          '<circle cx="380" cy="150" r="40" fill="#ffb25a" stroke="#e8893a" stroke-width="2"/>'
          + S('M0 150 H480 V176 H0 Z', '#8fbfd8')
          + S('M0 270 V190 Q110 120 240 150 Q330 172 480 200 V270 Z', '#a8cf86'))
    figs = [person(170, 214, .95, 'jesus', 'closed', 'smile', ('pray', 'pray'), pose='kneel')]
    deco = sparkle(120, 80, 6, '#fff3c4') + sparkle(240, 60, 7, '#fff3c4') + T(170, 254, '耶稣独自上山祷告', 15)
    return bg, figs, deco


SCENES = [(1, '标题页', s1), (2, '耶稣和门徒坐船，许多人在岸上跟着', s2), (3, '耶稣下船，看见许多人，就怜悯他们', s3),
          (4, '耶稣医治受伤的人', s4), (5, '门徒说：天晚了，叫大家去买吃的吧', s5), (6, '耶稣说：你们给他们吃吧！', s6),
          (7, '腓力想：买多少饼都不够', s7), (8, '安得烈带来一个有五饼二鱼的孩子', s8), (9, '大家一排一排坐在草地上', s9),
          (10, '耶稣拿着饼和鱼，向天祝谢', s10), (11, '门徒分给大家，大家都吃饱了', s11), (12, '剩下的装满十二个篮子', s12),
          (13, '耶稣叫门徒先上船', s13), (14, '耶稣独自上山祷告', s14)]

if __name__ == '__main__':
    for p in write_pages(SCENES, sys.argv[1] if len(sys.argv) > 1 else 'html'):
        print(p)
