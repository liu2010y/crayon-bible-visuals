#!/usr/bin/env python3
"""PPT 工具：查看内容、导出原图、按计划换图/插页/重排，生成新的 pptx。

用法：
  python3 pptx_tools.py info  <deck.pptx> [--extract <目录>]
      列出每页的形状、文字、图片（含 md5，用来判断两份 PPT 是否是同一套图）；
      --extract 时把每页最大的那张图存成 slide01.jpg ...，方便逐张看原图。
  python3 pptx_tools.py build <plan.json>
      按计划生成新 PPT。plan.json 示例：
      {
        "source": "原.pptx",
        "output": "原_蜡笔风.pptx",
        "slides": [
          {"keep": 1, "image": "png/s1.png"},   保留原第1页，把页面上最大的图换成新图
          {"keep": 2},                           原样保留原第2页
          {"new": "png/verse.png"},              新插入一页（整页图片）
          {"keep": 3, "image": "png/s3.png"}
        ]
      }
      没写进 slides 的原页会被删掉；顺序就是 slides 的顺序。
      output 已存在时不会覆盖，会自动加 _2、_3……（加 "overwrite": true 才覆盖）。
  python3 pptx_tools.py export <deck.pptx> <页码> <out.png>
      把某一页最大的图片原样导出。
"""
import hashlib
import io
import json
import os
import sys

from pptx import Presentation
from pptx.util import Emu
for _s in (sys.stdout, sys.stderr):  # Windows 中文控制台默认 GBK，统一成 UTF-8 防止打印报错
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

PIC = 13


def _pics(slide):
    return [sh for sh in slide.shapes if sh.shape_type == PIC]


def _main_pic(slide):
    ps = _pics(slide)
    return max(ps, key=lambda s: (s.width or 0) * (s.height or 0)) if ps else None


def info(path, extract=None):
    p = Presentation(path)
    print(f'{path}\n尺寸 {Emu(p.slide_width).inches:.2f}x{Emu(p.slide_height).inches:.2f} 英寸，共 {len(p.slides)} 页')
    if extract:
        os.makedirs(extract, exist_ok=True)
    for i, s in enumerate(p.slides, 1):
        print(f'--- 第 {i} 页  版式: {s.slide_layout.name}')
        for sh in s.shapes:
            line = f'  [{sh.shape_type}] {sh.name}  pos=({sh.left},{sh.top}) size=({sh.width},{sh.height})'
            if sh.shape_type == PIC:
                blob = sh.image.blob
                line += f'  图片 {sh.image.ext} {len(blob)//1024}KB md5={hashlib.md5(blob).hexdigest()[:10]}'
            if sh.has_text_frame and sh.text_frame.text.strip():
                line += '  文字: ' + sh.text_frame.text.replace('\n', ' / ')[:80]
            print(line)
        if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip():
            print('  备注:', s.notes_slide.notes_text_frame.text.strip()[:120].replace('\n', ' / '))
        mp = _main_pic(s)
        if extract and mp is not None:
            out = os.path.join(extract, f'slide{i:02d}.{mp.image.ext}')
            with open(out, 'wb') as f:
                f.write(mp.image.blob)


def _img_bytes(path, keep_png=False):
    from PIL import Image
    im = Image.open(path)
    b = io.BytesIO()
    if keep_png or (im.mode in ('RGBA', 'LA') and im.getextrema()[-1][0] < 255):
        im.save(b, 'PNG')
    else:
        im.convert('RGB').save(b, 'JPEG', quality=92)
    b.seek(0)
    return b


def _free_name(path):
    if not os.path.exists(path):
        return path
    root, ext = os.path.splitext(path)
    k = 2
    while os.path.exists(f'{root}_{k}{ext}'):
        k += 1
    return f'{root}_{k}{ext}'


def build(plan_path):
    base = os.path.dirname(os.path.abspath(plan_path))
    plan = json.load(open(plan_path, encoding='utf-8'))
    rel = lambda x: x if os.path.isabs(x) else os.path.join(base, x)  # noqa: E731
    p = Presentation(rel(plan['source']))
    orig = list(p.slides._sldIdLst)
    orig_slides = list(p.slides)
    blank = min(p.slide_layouts, key=lambda l: len(l.placeholders))
    order = []
    for k, item in enumerate(plan['slides'], 1):
        if 'keep' in item:
            n = item['keep']
            if not 1 <= n <= len(orig):
                sys.exit(f'第 {k} 项: keep={n} 超出原 PPT 页数 {len(orig)}')
            sid, slide = orig[n - 1], orig_slides[n - 1]
            if item.get('image'):
                pic = _main_pic(slide)
                data = _img_bytes(rel(item['image']))
                if pic is None:
                    pic = slide.shapes.add_picture(data, 0, 0, p.slide_width, p.slide_height)
                    tree = slide.shapes._spTree
                    tree.remove(pic._element)
                    tree.insert(2, pic._element)
                else:
                    blip = pic._element.blipFill.blip
                    old = blip.rEmbed
                    _, rid = slide.part.get_or_add_image_part(data)
                    blip.rEmbed = rid
                    if old != rid and not any(pp._element.blipFill.blip.rEmbed == old for pp in _pics(slide)):
                        slide.part.drop_rel(old)
            if sid in order:
                sys.exit(f'第 {k} 项: 原第 {n} 页被用了两次（python-pptx 不支持复制页面）')
            order.append(sid)
        elif 'new' in item:
            s = p.slides.add_slide(blank)
            for ph in list(s.placeholders):
                ph._element.getparent().remove(ph._element)
            s.shapes.add_picture(_img_bytes(rel(item['new'])), 0, 0, p.slide_width, p.slide_height)
            if item.get('notes'):
                s.notes_slide.notes_text_frame.text = item['notes']
            order.append(p.slides._sldIdLst[-1])
        else:
            sys.exit(f'第 {k} 项缺少 keep 或 new')
    lst = p.slides._sldIdLst
    for e in list(lst):
        lst.remove(e)
        if e not in order:
            p.part.drop_rel(e.rId)
    for e in order:
        lst.append(e)
    out = rel(plan['output'])
    if not plan.get('overwrite'):
        out = _free_name(out)
    p.save(out)
    q = Presentation(out)
    print(f'已生成：{out}\n共 {len(q.slides)} 页')
    return out


def export(path, n, out):
    p = Presentation(path)
    pic = _main_pic(p.slides[int(n) - 1])
    if pic is None:
        sys.exit('这一页没有图片')
    from PIL import Image
    Image.open(io.BytesIO(pic.image.blob)).save(out)
    print(out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == 'info':
        ex = a[a.index('--extract') + 1] if '--extract' in a else None
        info(a[1], ex)
    elif a[0] == 'build':
        build(a[1])
    elif a[0] == 'export':
        export(a[1], a[2], a[3])
    else:
        sys.exit(__doc__)
