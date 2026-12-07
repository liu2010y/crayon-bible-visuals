#!/usr/bin/env python3
"""检查运行环境：Python 版本、需要的库、Chrome/Edge、中文字体。"""
import importlib
import sys
for _s in (sys.stdout, sys.stderr):  # Windows 中文控制台默认 GBK，统一成 UTF-8 防止打印报错
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

ok = True
print(f'Python {sys.version.split()[0]}', '✓' if sys.version_info >= (3, 8) else '✗ 需要 3.8 以上')
for mod, pip in (('pptx', 'python-pptx'), ('PIL', 'pillow')):
    try:
        importlib.import_module(mod)
        print(f'{pip} ✓')
    except ImportError:
        ok = False
        print(f'{pip} ✗  请运行：python -m pip install {pip}')
for mod, pip, why in (('fitz', 'pymupdf', '检查 PDF 页面（可选）'), ('pypinyin', 'pypinyin', '金句页自动拼音（可选）')):
    try:
        importlib.import_module(mod)
        print(f'{pip} ✓')
    except ImportError:
        print(f'{pip} -  未安装，{why}')
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import render
    print('浏览器 ✓', render.find_chrome())
except SystemExit as e:
    ok = False
    print('浏览器 ✗', e)
print('\n环境就绪' if ok else '\n请先按上面提示安装缺少的部分')
sys.exit(0 if ok else 1)
