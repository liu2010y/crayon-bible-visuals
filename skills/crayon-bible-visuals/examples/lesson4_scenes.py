# 示例：第四课《感谢耶稣的救赎》十个病人 7 页（人多的场景、背影、两行对话框）
# 运行：python3 lesson4_scenes.py <输出目录>
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from kit16 import *  # noqa: F401,F403

# 回来感谢的那个人 + 另外九个人（每页固定同一套颜色）
CHAR['thx'] = dict(robe='#b5524a', hair='short', hc='#4a3020', beard='#4a3020', belt='#f1e4c2')
NINE = ['n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7', 'n8', 'n9']
for k, (r, h, hc, b) in zip(NINE, [
        ('#e0b55e', 'scarf', '#f1e4c2', '#5b3a22'), ('#9ccf9a', 'short', '#5b3a22', None),
        ('#8fa6cf', 'scarf', '#f3d566', '#3b2a1e'), ('#c7a0d8', 'scarf', '#e9edf2', '#c4c4c4'),
        ('#e98f6b', 'short', '#3b2a1e', '#3b2a1e'), ('#a8b98a', 'scarf', '#e2a15c', '#6b4a2e'),
        ('#f3d566', 'scarf', '#8fb3e0', '#5b3a22'), ('#8cc7c0', 'short', '#8a5a32', None),
        ('#d9b48a', 'scarf', '#b9d8a8', '#8a7a6a')]):
    CHAR[k] = dict(robe=r, hair=h, hc=hc, beard=b)


def nine_far():
    """九个人往村子走远：3 排 × 3。"""
    o = ''
    for r, (y, s) in enumerate(((144, .17), (160, .2), (178, .23))):
        for k in range(3):
            o += back(384 + k * (17 + 2 * r) + r * 1, y, s, NINE[r * 3 + k])
    return o


def s1():
    figs = [nine_far(), person(56, 256, .76, 'discA', 'happy', 'smile', ('down', 'down')),
            person(228, 256, .95, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(62, -58)),
            person(318, 260, .92, 'thx', 'happy', 'open', ('pray', 'pray'), pose='kneel', flip=True)]
    deco = ('<rect x="14" y="14" width="200" height="82" rx="14" fill="#fff" fill-opacity=".93" stroke="#5a3d2b" stroke-width="2"/>'
            + T(114, 52, '感谢耶稣的救赎', 24, '#2f6fb0', weight=800) + T(114, 78, '路加福音 17章11–18节', 12.5, weight=600)
            + heart(284, 124, 1.4) + heart(288, 92, .8) + sparkle(150, 136, 7) + sparkle(420, 212, 7))
    return road(), figs, deco


def s2():
    figs = [person(80, 246, .8, 'discA', 'open', 'smile', ('walk', 'walk')),
            person(160, 238, .78, 'discB', 'happy', 'smile', ('walk', 'walk')),
            person(232, 252, .8, 'c4', 'open', 'smile', ('walk', 'walk')),
            person(330, 256, 1.0, 'jesus', 'open', 'smile', ('walk', 'gesture'))]
    deco = T(170, 34, '耶稣往耶路撒冷去', 17, NAVY, outline='#fff') + sparkle(400, 160, 7) + sparkle(36, 150, 6)
    return road(), figs, deco


def s3():
    ten = [(262, 190, NINE[0], 'up'), (308, 184, NINE[1], 'down'), (354, 188, NINE[2], 'up'), (400, 184, NINE[3], 'down'), (446, 190, NINE[4], 'up'),
           (252, 254, 'thx', 'up'), (302, 258, NINE[5], 'gesture'), (352, 254, NINE[6], 'up'), (402, 258, NINE[7], 'gesture'), (450, 254, NINE[8], 'up')]
    figs = [ill(x, y, .54 if y < 200 else .6, w, ('down', a), flip=True, cheek=1 if i % 2 else -1) for i, (x, y, w, a) in enumerate(ten)]
    figs += [person(36, 238, .7, 'discA', 'open', 'smile', ('down', 'down')),
             person(150, 236, .68, 'discB', 'open', 'smile', ('down', 'down')),
             person(94, 258, .95, 'jesus', 'open', 'smile', ('down', 'gesture'))]
    return road(houses=False, sun=(40, 40)), figs, bubble(228, 20, 226, 36, '耶稣，夫子，可怜我们吧！', 354, 92, 16)


def s4():
    figs = []
    for i, w in enumerate(NINE[:5]):
        figs.append(person(56 + i * 92, 174, .6, w, 'happy', 'open', ('up', 'up') if i % 2 else ('down', 'up')))
    for i, w in enumerate([NINE[5], NINE[6], 'thx', NINE[7], NINE[8]]):
        a = [('gesture', 'gesture'), ('up', 'down'), ('up', 'up'), ('down', 'up'), ('gesture', 'gesture')][i]
        figs.append(person(56 + i * 92, 264, .8, w, 'happy', 'open', a))
    deco = (T(130, 34, '他们去的时候就洁净了', 16, NAVY, outline='#fff') + bubble(256, 10, 130, 32, '我们好了！', 330, 66, 17)
            + ''.join(sparkle(x, y, r) for x, y, r in ((20, 120, 7), (102, 176, 7), (194, 80, 6), (378, 176, 7), (462, 120, 7))))
    return road(houses=False), figs, deco


def s5():
    figs = [nine_far(), person(58, 250, .8, 'discA', 'happy', 'smile', ('down', 'down')),
            person(176, 254, 1.0, 'jesus', 'open', 'smile', ('down', 'reach'), reach=(66, -58)),
            person(276, 260, 1.0, 'thx', 'happy', 'open', ('pray', 'pray'), pose='kneel', flip=True)]
    return road(), figs, bubble(232, 40, 116, 36, '谢谢耶稣！', 280, 122, 17) + heart(226, 130, 1.5) + sparkle(122, 100, 7) + sparkle(330, 226, 7)


def s6():
    figs = [nine_far(), person(120, 260, .95, 'thx', 'open', 'smile', ('pray', 'pray'), pose='kneel'),
            person(228, 256, 1.05, 'jesus', 'open', 'smile', ('down', 'point'))]
    deco = bubble2(24, 14, 212, 58, '洁净了的不是十个人吗？', '那九个在哪里呢？', 206, 92, 16) + qmark(364, 92, 30) + qmark(448, 90, 24)
    return road(), figs, deco


def s7():
    figs = [person(64, 240, .76, 'discA', 'happy', 'smile', ('down', 'down')),
            person(170, 252, 1.0, 'jesus', 'happy', 'smile', ('down', 'gesture')),
            person(320, 260, 1.08, 'thx', 'happy', 'open', ('up', 'gesture'))]
    deco = (bubble(356, 48, 116, 36, '感谢耶稣！', 364, 116, 17) + heart(244, 118, 2) + heart(216, 92, 1) + heart(440, 200, 1.2)
            + sparkle(256, 74, 8) + sparkle(410, 226, 8) + sparkle(116, 90, 7))
    return road(sun=(180, 44)), figs, deco


SCENES = [(1, '标题', s1), (2, '往耶路撒冷去', s2), (3, '十个病人呼求', s3), (4, '洁净了', s4),
          (5, '一个人回来感谢', s5), (6, '那九个在哪里', s6), (7, '感谢耶稣', s7)]
if __name__ == '__main__':
    write_pages(SCENES, sys.argv[1])
