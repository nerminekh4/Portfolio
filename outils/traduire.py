"""Version anglaise du site.

    python3 -I outils/traduire.py extraire   -> outils/i18n/textes.json (tous les textes FR à traduire)
    python3 -I outils/traduire.py construire -> en/ (pages anglaises, à partir des pages FR et de outils/i18n/en.json)

À lancer après outils/generer_pages.py. Les pages FR restent la source :
on modifie le français, puis on ajoute dans en.json la traduction des textes nouveaux.
"""
import sys, os, re, json, glob, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
I18N = os.path.join(ROOT, 'outils', 'i18n')
SITE = 'https://nerminekhadhraoui.com/'
ATTRS = ('alt', 'aria-label', 'data-label', 'title', 'content', 'placeholder')
BLOCK = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>)', re.S | re.I)
TEXT = re.compile(r'>([^<>]+)<')
ATTR = re.compile(r'\b(' + '|'.join(ATTRS) + r')="([^"]*)"')
SKIP_META = re.compile(r'<meta (?:name="(?:viewport|theme-color|author|twitter:card)"|property="og:(?:type|url|image)")[^>]*>')


def pages():
    out = ['index.html', 'a-propos.html']
    for p in sorted(glob.glob(os.path.join(ROOT, 'projets', '*.html'))):
        if 'http-equiv="refresh"' not in open(p).read():
            out.append(os.path.relpath(p, ROOT))
    return out


def wanted(s):
    s = s.strip()
    return bool(s) and re.search(r'[A-Za-zÀ-ÿ]', s) is not None


def outside_scripts(src):
    """Découpe le HTML en morceaux (texte_normal, est_script)."""
    parts, last = [], 0
    for m in BLOCK.finditer(src):
        parts.append((src[last:m.start()], False))
        parts.append((m.group(0), True))
        last = m.end()
    parts.append((src[last:], False))
    return parts


def extract():
    seen = {}
    for rel in pages():
        src = open(os.path.join(ROOT, rel)).read()
        for chunk, is_script in outside_scripts(src):
            if is_script:
                continue
            chunk = SKIP_META.sub('', chunk)
            for m in TEXT.finditer(chunk):
                s = m.group(1).strip()
                if wanted(s):
                    seen.setdefault(s, rel)
            for m in ATTR.finditer(chunk):
                s = m.group(2).strip()
                if wanted(s) and not s.startswith(('http', '#', 'width=')):
                    seen.setdefault(s, rel)
    os.makedirs(I18N, exist_ok=True)
    json.dump([{'fr': k, 'page': v} for k, v in seen.items()], open(os.path.join(I18N, 'textes.json'), 'w'),
              ensure_ascii=False, indent=1)
    print(len(seen), 'textes')


def build():
    table = json.load(open(os.path.join(I18N, 'en.json')))
    missing = set()

    def tr(s):
        core = s.strip()
        if not wanted(core):
            return s
        if core not in table:
            missing.add(core)
            return s
        lead = s[:len(s) - len(s.lstrip())]
        trail = s[len(s.rstrip()):]
        return lead + table[core] + trail

    for rel in pages():
        src = open(os.path.join(ROOT, rel)).read()
        depth = rel.count('/')            # 0 pour index / a-propos, 1 pour projets/
        out = []
        for chunk, is_script in outside_scripts(src):
            if is_script:
                if 'application/ld+json' in chunk:
                    chunk = chunk.replace('"jobTitle":"Data analyst en alternance"', '"jobTitle":"Apprentice data analyst"')
                out.append(chunk)
                continue
            keep = {}
            def hide(m):
                keep[str(len(keep))] = m.group(0)
                return f'\x00{len(keep) - 1}\x00'
            chunk = SKIP_META.sub(hide, chunk)
            chunk = TEXT.sub(lambda m: '>' + tr(m.group(1)) + '<', chunk)
            chunk = ATTR.sub(lambda m: f'{m.group(1)}="{tr(m.group(2))}"', chunk)
            chunk = re.sub('\x00(\\d+)\x00', lambda m: keep[m.group(1)], chunk)
            out.append(chunk)
        page = ''.join(out)

        # titre de l'accueil : mot par mot, traité à part
        if rel == 'index.html':
            words = 'I turn data into tools that people actually use.'.split()
            spans = ' '.join(f'<span class="w" style="--i:{i}">{w}</span>' for i, w in enumerate(words))
            page = re.sub(r'(<section class="hero" id="top">.*?<h1>).*?(</h1>)', lambda m: m.group(1) + '\n        ' + spans + '\n      ' + m.group(2), page, count=1, flags=re.S)
        # langue, adresses, liens
        page = page.replace('<html lang="fr">', '<html lang="en">', 1)
        url = '' if rel == 'index.html' else rel
        page = page.replace(f'<link rel="canonical" href="{SITE}{url}">',
                            f'<link rel="canonical" href="{SITE}en/{url}">', 1)
        page = page.replace(f'<meta property="og:url" content="{SITE}{url}">',
                            f'<meta property="og:url" content="{SITE}en/{url}">', 1)
        page = re.sub(r'<meta property="og:url" content="https://nerminekhadhraoui\.com/(?!en/)([^"]*)">',
                      lambda m: f'<meta property="og:url" content="{SITE}en/{m.group(1)}">', page, count=1)
        # chemins vers les ressources : un niveau de plus
        up = '../' * (depth + 1)
        page = re.sub(r'(href|src)="(?:\.\./)*(assets/[^"]*)"', lambda m: f'{m.group(1)}="{up}{m.group(2)}"', page)
        page = re.sub(r'data-cv="(?:\.\./)*(assets/[^"]*)"', lambda m: f'data-cv="{up}{m.group(1)}"', page)
        # bouton de langue : retour vers le français
        fr_href = ('../' * (depth + 1)) + url
        page = re.sub(r'<a class="lk lang" href="[^"]*" hreflang="en" lang="en" aria-label="English version">EN</a>',
                      f'<a class="lk lang" href="{fr_href or "../"}" hreflang="fr" lang="fr" aria-label="Version française">FR</a>', page)
        # alternates
        alt = (f'<link rel="alternate" hreflang="fr" href="{SITE}{url}">\n'
               f'<link rel="alternate" hreflang="en" href="{SITE}en/{url}">\n')
        page = page.replace('<link rel="preload"', alt + '<link rel="preload"', 1)
        dest = os.path.join(ROOT, 'en', rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w').write(page)

        # pages FR : mêmes liens alternates (ajoutés une seule fois)
        fr = open(os.path.join(ROOT, rel)).read()
        if 'hreflang="en" href=' not in fr:
            fr = fr.replace('<link rel="preload"', alt + '<link rel="preload"', 1)
            open(os.path.join(ROOT, rel), 'w').write(fr)

    # sitemap bilingue
    urls = []
    for rel in pages():
        u = '' if rel == 'index.html' else rel
        urls += [SITE + u, SITE + 'en/' + u]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    if missing:
        print('NON TRADUITS :', len(missing))
        for m in sorted(missing):
            print(' -', m[:90])
    print('en/ construit')


if __name__ == '__main__':
    {'extraire': extract, 'construire': build}[sys.argv[1]]()
