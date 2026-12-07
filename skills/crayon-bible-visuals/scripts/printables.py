#!/usr/bin/env python3
"""A4 打印素材：一张纸一个物品（饼、鱼、羊、灯……），蜡笔风，合成一个 PDF。

用法：
  python3 printables.py <items.py> <out.pdf> [--portrait] [--no-label] [--width 270]
  items.py 里定义：
      import crayon as C          # 本脚本会把 scripts 目录加入 sys.path
      VIEW = (400, 280)           # 画布大小（可省略，默认 400x280）
      def bread1(): return [svg片段, ...]
      ITEMS = [('饼 1', bread1), ...]
  会同时生成同名 .html（可在浏览器里预览）和 .pdf。
  默认 A4 横向、图宽 270mm、右下角小字标签（裁剪后不影响使用）。
  示例：examples/five_loaves_items.py
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import crayon as C  # noqa: E402
import render  # noqa: E402
for _s in (sys.stdout, sys.stderr):  # Windows 中文控制台默认 GBK，统一成 UTF-8 防止打印报错
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass


def build(items_path, out_pdf, portrait=False, label=True, width_mm=None):
    sp = importlib.util.spec_from_file_location('items', items_path)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, os.path.dirname(os.path.abspath(items_path)))
    sp.loader.exec_module(m)
    vw, vh = getattr(m, 'VIEW', (400, 280))
    pw, ph = (210, 297) if portrait else (297, 210)
    width_mm = width_mm or (190 if portrait else 270)
    pages = []
    for i, (name, fn) in enumerate(m.ITEMS):
        p = f'it{i}'
        svg = (f'<svg viewBox="0 0 {vw} {vh}" xmlns="http://www.w3.org/2000/svg"><defs>{C.defs(p, vw, vh)}</defs>'
               f'<g filter="url(#{p}c)">{"".join(fn())}</g></svg>')
        lb = f'<div class="lb">{name}</div>' if label else ''
        pages.append(f'<section class="pg"><div class="art">{svg}</div>{lb}</section>')
    title = os.path.splitext(os.path.basename(out_pdf))[0]
    html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>{title}</title><style>
@page{{size:A4 {"portrait" if portrait else "landscape"};margin:0}}
*{{box-sizing:border-box}}body{{margin:0;background:#fff;font-family:{C.FONT}}}
.pg{{width:{pw}mm;height:{ph}mm;position:relative;page-break-after:always;break-after:page;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.pg:last-child{{page-break-after:auto;break-after:auto}}
.art{{width:{width_mm}mm}}.art svg{{display:block;width:100%;height:auto}}
.lb{{position:absolute;right:10mm;bottom:7mm;font-size:11pt;color:#b9a58f}}
@media screen{{body{{background:#ddd}}.pg{{background:#fff;margin:10px auto;box-shadow:0 2px 8px rgba(0,0,0,.15)}}}}
</style></head><body>{"".join(pages)}</body></html>'''
    out_pdf = os.path.abspath(out_pdf)
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    out_html = os.path.splitext(out_pdf)[0] + '.html'
    with open(out_html, 'w', encoding='utf-8') as f:
        f.write(html)
    render.pdf(out_html, out_pdf)
    print(out_html)
    print(out_pdf, f'（{len(m.ITEMS)} 页）')
    return out_pdf


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    w = None
    if '--width' in a:
        w = float(a[a.index('--width') + 1])
    build(a[0], a[1], '--portrait' in a, '--no-label' not in a, w)
