#!/usr/bin/env python3
"""用本机 Chrome / Edge（无界面模式）把 HTML 渲染成 PNG 或 PDF。Mac / Windows / Linux 通用。

用法：
  python3 render.py png  <in.html> <out.png> [--size 1920x1080] [--transparent]
  python3 render.py pngs <html目录> <png目录> [--size 1920x1080]      # 目录里所有 .html
  python3 render.py pdf  <in.html> <out.pdf>                          # 打印尺寸由 HTML 的 @page 决定
  python3 render.py sheet <out.jpg> <a.png> <b.png> ... [--cols 3]     # 拼总览图，方便一次检查
  python3 render.py which                                              # 显示找到的浏览器
找不到浏览器时，设置环境变量 CHROME_PATH 指向 chrome.exe / msedge.exe / Google Chrome 可执行文件。
"""
import glob
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
for _s in (sys.stdout, sys.stderr):  # Windows 中文控制台默认 GBK，统一成 UTF-8 防止打印报错
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass


def find_chrome():
    env = os.environ.get('CHROME_PATH')
    if env and os.path.exists(env):
        return env
    cands = []
    if sys.platform == 'darwin':
        cands += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                  os.path.expanduser('~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'),
                  '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
                  '/Applications/Chromium.app/Contents/MacOS/Chromium']
    elif sys.platform.startswith('win'):
        for base in (os.environ.get('PROGRAMFILES', r'C:\Program Files'),
                     os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)'),
                     os.environ.get('LOCALAPPDATA', '')):
            if base:
                cands += [os.path.join(base, 'Google', 'Chrome', 'Application', 'chrome.exe'),
                          os.path.join(base, 'Microsoft', 'Edge', 'Application', 'msedge.exe')]
    for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge'):
        p = shutil.which(name)
        if p:
            cands.append(p)
    # 云端 Linux（claude.ai）常见：Playwright 自带的 Chromium
    if sys.platform.startswith('linux'):
        for root in (os.environ.get('PLAYWRIGHT_BROWSERS_PATH'), os.path.expanduser('~/.cache/ms-playwright'),
                     '/opt/pw-browsers', '/ms-playwright', '/root/.cache/ms-playwright'):
            if root:
                for pat in ('chromium-*/chrome-linux*/chrome', 'chromium_headless_shell-*/*/*headless*shell'):
                    cands += sorted(glob.glob(os.path.join(root, pat)), reverse=True)
    for c in cands:
        if c and os.path.exists(c):
            return c
    sys.exit('找不到 Chrome 或 Edge。请安装 Google Chrome，或设置环境变量 CHROME_PATH。')


def _run(args):
    with tempfile.TemporaryDirectory() as prof:
        cmd = [find_chrome(), '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
               '--no-default-browser-check', f'--user-data-dir={prof}']
        if sys.platform.startswith('linux'):  # 容器里没有沙箱权限，/dev/shm 也很小
            cmd += ['--no-sandbox', '--disable-dev-shm-usage']
        cmd += args
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)


def _uri(path):
    return pathlib.Path(path).resolve().as_uri()


def png(html, out, size='1920x1080', transparent=False):
    w, h = size.lower().split('x')
    out = str(pathlib.Path(out).resolve())
    os.makedirs(os.path.dirname(out), exist_ok=True)
    args = [f'--window-size={w},{h}', f'--screenshot={out}']
    if transparent:
        args.append('--default-background-color=00000000')
    for _ in range(3):  # Chrome 偶尔会失败一次，重试
        if os.path.exists(out):
            os.remove(out)
        _run(args + [_uri(html)])
        if os.path.exists(out) and os.path.getsize(out) > 0:
            break
    else:
        sys.exit(f'渲染失败：{html}')
    return out


def pdf(html, out):
    out = str(pathlib.Path(out).resolve())
    os.makedirs(os.path.dirname(out), exist_ok=True)
    for _ in range(3):
        if os.path.exists(out):
            os.remove(out)
        _run([f'--print-to-pdf={out}', '--no-pdf-header-footer', _uri(html)])
        if os.path.exists(out) and os.path.getsize(out) > 0:
            break
    else:
        sys.exit(f'PDF 生成失败：{html}')
    return out


def sheet(out, pngs, cols=3, cell=(640, 360)):
    from PIL import Image, ImageDraw
    rows = (len(pngs) + cols - 1) // cols
    im = Image.new('RGB', (cols * cell[0], rows * (cell[1] + 22)), 'white')
    d = ImageDraw.Draw(im)
    for i, p in enumerate(pngs):
        x, y = (i % cols) * cell[0], (i // cols) * (cell[1] + 22)
        im.paste(Image.open(p).convert('RGB').resize(cell), (x, y + 22))
        d.text((x + 6, y + 4), f'{i+1}. {os.path.basename(p)}', fill='black')
    im.save(out, quality=85)
    return out


def _opt(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        v = argv[i + 1]
        del argv[i:i + 2]
        return v
    return default


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cmd, argv = argv[0], argv[1:]
    size = _opt(argv, '--size', '1920x1080')
    cols = int(_opt(argv, '--cols', '3'))
    transparent = '--transparent' in argv
    argv = [a for a in argv if a != '--transparent']
    if cmd == 'which':
        print(find_chrome())
    elif cmd == 'png':
        print(png(argv[0], argv[1], size, transparent))
    elif cmd == 'pngs':
        src, dst = argv
        for f in sorted(glob.glob(os.path.join(src, '*.html'))):
            print(png(f, os.path.join(dst, pathlib.Path(f).stem + '.png'), size, transparent))
    elif cmd == 'pdf':
        print(pdf(argv[0], argv[1]))
    elif cmd == 'sheet':
        print(sheet(argv[0], argv[1:], cols))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
