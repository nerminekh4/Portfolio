"""Full-page captures of the two client sites, with fonts served locally.

Usage: python3 -I outils/capturer_sites.py OUTDIR
Expects: Bestcall dist on :8820, o_pain_dore on :8821, fonts node_modules on :8830.
"""
import sys, os, re, glob, time
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FONTROOT = '/home/claude/fonts/node_modules'

FAMILIES = {
    'Playfair Display': '@fontsource/playfair-display',
    'Cormorant Garamond': '@fontsource/cormorant-garamond',
    'Montserrat': '@fontsource/montserrat',
    'Inter': '@fontsource/inter',
}

def font_css():
    parts = []
    for fam, pkg in FAMILIES.items():
        for css in sorted(glob.glob(f'{FONTROOT}/{pkg}/*.css')):
            name = os.path.basename(css)
            if not re.match(r'^\d{3}(-italic)?\.css$', name):
                continue
            txt = open(css).read()
            txt = txt.replace('url(./files/', f'url(http://localhost:8830/{pkg}/files/')
            parts.append(txt)
    return '\n'.join(parts)

FONT_CSS = font_css()

def handle(route):
    url = route.request.url
    if 'fonts.googleapis.com' in url:
        return route.fulfill(status=200, content_type='text/css', body=FONT_CSS)
    if url.startswith('http://localhost'):
        return route.continue_()
    return route.abort()

def settle(page):
    # walk down the page so scroll-triggered reveals fire, then back up
    h = page.evaluate('document.documentElement.scrollHeight')
    y = 0
    while y < h:
        page.evaluate(f'window.scrollTo(0,{y})')
        page.wait_for_timeout(120)
        y += 500
        h = page.evaluate('document.documentElement.scrollHeight')
    page.evaluate('window.scrollTo(0,0)')
    page.wait_for_timeout(700)
    # force any reveal classes on
    page.evaluate("""() => {
      document.querySelectorAll('[class*="reveal"],[class*="fade"],[data-reveal],.rv').forEach(e=>{
        e.classList.add('is-visible','visible','in','revealed','show');
        e.style.opacity='1'; e.style.transform='none';
      });
    }""")
    page.wait_for_timeout(500)

def shoot(browser, url, path, width, height, dpr, full, mobile=False):
    ctx = browser.new_context(viewport={'width': width, 'height': height}, device_scale_factor=dpr,
                              is_mobile=mobile, has_touch=mobile)
    page = ctx.new_page()
    page.route('**/*', handle)
    page.goto(url, wait_until='networkidle')
    page.wait_for_timeout(2500)  # opening animations
    settle(page)
    page.screenshot(path=path, full_page=full, type='png')
    ctx.close()
    print('ok', path)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    BC = 'http://localhost:8820'
    OPD = 'http://localhost:8821'
    # BestCall : accueil dans les 5 langues (ecran), + pleine page FR desktop et mobile
    for lang, path in [('fr', '/'), ('pt', '/pt/inicio/'), ('en', '/en/home/'), ('es', '/es/inicio-es/'), ('de', '/de/startseite/')]:
        shoot(b, BC + path, f'{OUT}/bc-{lang}.png', 1440, 900, 1, False)
    shoot(b, BC + '/', f'{OUT}/bc-full.png', 1440, 900, 1, True)
    shoot(b, BC + '/', f'{OUT}/bc-mobile-full.png', 390, 844, 2, True, mobile=True)
    # O Pain Dore
    shoot(b, OPD + '/', f'{OUT}/opd-full.png', 1440, 900, 1, True)
    shoot(b, OPD + '/', f'{OUT}/opd-mobile-full.png', 390, 844, 2, True, mobile=True)
    b.close()
