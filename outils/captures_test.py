"""Screens of the portfolio for review.
python3 -I shoot.py URL OUTPREFIX [w h] [--seq] [--steps N] [--reduced]
Takes viewport shots while scrolling down (each step = 0.85 viewport)."""
import sys
from playwright.sync_api import sync_playwright

url, out = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
w, h = 1440, 900
if len(args) >= 2 and args[0].isdigit():
    w, h = int(args[0]), int(args[1]); args = args[2:]
seq = '--seq' in args
reduced = '--reduced' in args
steps = 99
if '--steps' in args: steps = int(args[args.index('--steps') + 1])
mobile = w < 600

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1 if not mobile else 2,
                        is_mobile=mobile, has_touch=mobile, reduced_motion='reduce' if reduced else 'no-preference')
    page = ctx.new_page()
    errs = []
    page.on('console', lambda m: errs.append(m.text) if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.route('**/*', lambda r: r.continue_() if r.request.url.startswith('http://localhost') else r.abort())
    page.goto(url, wait_until='networkidle')
    if seq:
        for t in [600, 1700, 3200, 6200, 9500]:
            page.wait_for_timeout(t - (0 if t == 600 else 0))
            page.screenshot(path=f'{out}-t{t}.png')
    else:
        page.wait_for_timeout(9500)
    H = page.evaluate('document.documentElement.scrollHeight')
    y, i = 0, 0
    while y < H and i < steps:
        page.evaluate(f'window.scrollTo(0,{y})')
        page.wait_for_timeout(1300)
        page.screenshot(path=f'{out}-{i:02d}.png')
        i += 1
        y += int(h * 0.85)
    print('height', H, 'shots', i)
    print('errors', errs[:10])
    b.close()
