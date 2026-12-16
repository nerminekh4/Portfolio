"""Generate project pages, the about page and redirect stubs for the portfolio.
python3 -I outils/generer_pages.py .
"""
import sys, os, html, json

ROOT = sys.argv[1]
V = '29'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BACK = '<svg viewBox="0 0 24 24" width="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>'


def head(title, desc, prefix, url):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)} — Nermine Khadhraoui</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="Nermine Khadhraoui">
<meta name="theme-color" content="#FFF7F0">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://nerminekhadhraoui.com/{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(title)} — Nermine Khadhraoui">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="https://nerminekhadhraoui.com/{url}">
<meta property="og:image" content="https://nerminekhadhraoui.com/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{prefix}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/css/site.css?v={V}">
<script>
  (function () {{
    try {{
      if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
        var d = document.documentElement;
        d.className += ' anim';
        setTimeout(function () {{ if (!window.__site) d.classList.remove('anim'); }}, 4000);
      }}
    }} catch (e) {{}}
  }})();
</script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
'''


def nav(prefix, current=None):
    cur = lambda k: ' aria-current="page"' if current == k else ''
    return f'''<header class="nav" id="nav">
  <a class="home" href="{prefix}index.html" aria-label="Nermine Khadhraoui, accueil">
    <img src="{prefix}assets/img/avatar-head.webp" alt="" width="38" height="38">
    <span>Nermine Khadhraoui</span>
  </a>
  <a class="lk" href="{prefix}index.html#projets"{cur('projets')}>Projets</a>
  <a class="lk opt" href="{prefix}index.html#aujourdhui">Aujourd'hui</a>
  <a class="lk" href="{prefix}a-propos.html"{cur('apropos')}>À propos</a>
  <a class="lk lang" href="{prefix}en/__SELF__" hreflang="en" lang="en" aria-label="English version">EN</a>
  <a class="cta" href="#contact">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <span class="t">M'écrire</span>
  </a>
</header>
'''


def foot(prefix):
    return f'''<footer class="foot" id="contact">
  <span class="sun" aria-hidden="true"></span>
  <div class="wrap">
   <div class="foot-grid">
   <div>
    <h2>Un projet, une idée, une question&nbsp;?</h2>
    <p class="lead">Écrivez-moi, je réponds vite : un projet, une question sur mon travail, une idée à creuser.</p>
    <div class="socials">
      <a class="ico main" href="mailto:nerminekhadhraoui4@gmail.com" data-label="nerminekhadhraoui4@gmail.com" aria-label="M'écrire : nerminekhadhraoui4@gmail.com">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>
      </a>
      <button class="ico" type="button" data-copy="nerminekhadhraoui4@gmail.com" data-label="Copier l'adresse" aria-label="Copier l'adresse e-mail">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2.5"/><path d="M5 15H4.5A1.5 1.5 0 0 1 3 13.5v-9A1.5 1.5 0 0 1 4.5 3h9A1.5 1.5 0 0 1 15 4.5V5"/></svg>
      </button>
      <a class="ico" href="https://www.linkedin.com/in/nermine-k-749138264/" data-label="LinkedIn" aria-label="LinkedIn">
        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45z"/></svg>
      </a>
      <a class="ico" href="https://github.com/nerminekh4" data-label="GitHub" aria-label="GitHub">
        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .3a12 12 0 0 0-3.8 23.38c.6.11.82-.26.82-.58v-2.04c-3.34.73-4.04-1.61-4.04-1.61-.55-1.39-1.33-1.76-1.33-1.76-1.09-.74.08-.73.08-.73 1.2.09 1.84 1.24 1.84 1.24 1.07 1.83 2.81 1.3 3.5 1 .1-.78.42-1.31.76-1.61-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.14-.3-.54-1.52.1-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6 0c2.28-1.55 3.29-1.23 3.29-1.23.64 1.66.24 2.88.12 3.18.77.84 1.23 1.91 1.23 3.22 0 4.61-2.8 5.62-5.48 5.92.43.37.82 1.1.82 2.22v3.29c0 .32.21.69.83.57A12 12 0 0 0 12 .3"/></svg>
      </a>
      <a class="ico" href="{prefix}assets/cv/CV_Nermine_Khadhraoui.pdf" data-cv="{prefix}assets/cv/cv-apercu.webp" data-label="Voir mon CV" aria-label="Voir mon CV">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M12 11v6M9.5 14.5 12 17l2.5-2.5"/></svg>
      </a>
      <span class="copied" role="status" aria-live="polite"></span>
    </div>
   </div>
   </div>
    <div class="base-line">
      <span>© <span data-year>2026</span> Nermine Khadhraoui. Conçu et développé par moi, à Paris.</span>
      <nav aria-label="Pied de page"><a href="{prefix}index.html#projets">Projets</a><a href="{prefix}index.html#aujourdhui">Aujourd'hui</a><a href="{prefix}a-propos.html">À propos</a></nav>
    </div>
  </div>
</footer>
<script src="{prefix}assets/js/site.js?v={V}"></script>
</body>
</html>
'''

# Icônes au trait (24x24, contour), pour remplacer les emojis
ICON_PATHS = {
 'file':'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>',
 'note':'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
 'folder':'<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'compass':'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
 'link':'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 'upload':'<path d="M12 16V4M7 9l5-5 5 5M5 20h14"/>',
 'bag':'<path d="M6 8h12l-1 12H7z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
 'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/>',
 'calc':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
 'cap':'<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'receipt':'<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
 'mic':'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 'coin':'<circle cx="12" cy="12" r="9"/><path d="M12 6.5v11M15 9.2c0-1-1.3-1.7-3-1.7s-3 .8-3 1.9 1.3 1.6 3 1.9 3 .9 3 2-1.3 1.9-3 1.9-3-.8-3-1.8"/>',
 'cloud':'<path d="M7 18a5 5 0 1 1 1.2-9.9A6 6 0 0 1 19 10a4 4 0 0 1-1 8z"/>',
 'filter':'<path d="M3 5h18l-7 8v6l-4 2v-8z"/>',
 'alert':'<path d="M12 3 21 19H3z"/><path d="M12 10v4M12 17h.01"/>',
 'chart':'<path d="M4 20V10M10 20V4M16 20v-7M3 20h18"/>',
 'blocks':'<path d="M3 4h8v7H3zM13 4h8v7h-8zM3 13h18v7H3z"/>',
 'db':'<path d="M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3z"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 'clock':'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
 'bot':'<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9 17h6"/>',
 'camera':'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 'eye':'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'pen':'<path d="m4 20 4-1L19 8l-3-3L5 16z"/><path d="m14 6 3 3"/>',
 'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'image':'<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
 'volume':'<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9a4 4 0 0 1 0 6M19.5 6.5a8 8 0 0 1 0 11"/>',
 'type':'<path d="M4 7V5h16v2M12 5v14M9 19h6"/>',
 'archive':'<path d="M3 4h18v5H3z"/><path d="M5 9v11h14V9M10 13h4"/>',
 'repeat':'<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14M7 22l-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
 'award':'<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
}
EMO = {'🗂️':'folder','🧭':'compass','🔗':'link','🚀':'upload','🥐':'bag','🔎':'search','📞':'phone','🌍':'globe',
 '👥':'users','🧮':'calc','✉️':'mail','🎓':'cap','🧾':'receipt','🎙️':'mic','💰':'coin','☁️':'cloud','📄':'file',
 '🧹':'filter','🚨':'alert','📊':'chart','🧱':'blocks','🗄️':'db','⏱️':'clock','🤖':'bot','📸':'camera','👁️':'eye',
 '✍️':'pen','🧒':'user','📝':'note','🎨':'image','🔊':'volume','🖼️':'image','🔤':'type','🗃️':'archive','🔁':'repeat'}
def svg(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON_PATHS[name]}</svg>'


P = '../'
IMG = P + 'assets/img/'

def phone(src, alt, w, h, scroll=True, safe=False):
    ds = ' data-scroll' if scroll else ''
    sc = 'screen safe' if safe else 'screen'
    return f'<div class="phone"><div class="{sc}"><img{ds} src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"></div></div>'

def browser(src, alt, w, h, url='', scroll=True):
    ds = ' data-scroll' if scroll else ''
    return (f'<div class="browser"><div class="bar" aria-hidden="true"><i></i><i></i><i></i>'
            f'<span>{html.escape(url)}</span></div><div class="view"><img{ds} src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"></div></div>')

BC_DEVICES = f'''<div class="devices show bc" data-scroll-screens style="display:block">
  <div class="glow" aria-hidden="true"></div>
  <div class="langs" aria-hidden="true"><span class="on">FR</span><span>PT</span><span>EN</span><span>ES</span><span>DE</span></div>
  <div class="laptop"><div class="lcd"><div class="screen" data-langs>
    <img class="lang on" src="{IMG}sites/bc-fr.webp" alt="L'accueil du site BestCall en français" width="1280" height="800">
    <img class="lang" src="{IMG}sites/bc-pt.webp" alt="" width="1280" height="800">
    <img class="lang" src="{IMG}sites/bc-en.webp" alt="" width="1280" height="800">
    <img class="lang" src="{IMG}sites/bc-es.webp" alt="" width="1280" height="800">
    <img class="lang" src="{IMG}sites/bc-de.webp" alt="" width="1280" height="800">
  </div></div><div class="deck"></div></div>
  {phone(IMG + 'sites/bc-mobile.webp', 'Le site BestCall sur téléphone, de haut en bas', 600, 8440)}
</div>
<p class="visual-cap">Le même code, cinq langues : la pastille en haut change toute seule. Le téléphone défile avec la page.</p>'''

OPD_DEVICES = f'''<div class="devices show opd" data-scroll-screens style="display:block">
  <div class="glow" aria-hidden="true"></div>
  <div class="laptop"><div class="lcd"><div class="screen">
    <img data-scroll src="{IMG}sites/opd-full.webp" alt="Le site Ô Pain Doré sur ordinateur, de haut en bas" width="1280" height="9000">
  </div></div><div class="deck"></div></div>
  {phone(IMG + 'sites/opd-mobile.webp', 'Le site Ô Pain Doré sur téléphone', 600, 12000)}
</div>
<p class="visual-cap">Faites défiler : les deux écrans parcourent le site, de l'accueil aux avis.</p>'''

DESK_ART = '''<div class="art proj-like" aria-hidden="true"><div class="art-desk">
  <div class="bar"><b>Plannings de la semaine</b><span class="on">Direction</span><span>Conseillère</span><span>Formation</span><span>Admin</span></div>
  <div class="grid">
    <em class="n"></em><em>L</em><em>M</em><em>M</em><em>J</em><em>V</em><em>S</em><em>D</em>
    <em class="n">Conseillère A</em><i></i><i></i><i class="m"></i><i></i><i></i><i class="x"></i><i class="x"></i>
    <em class="n">Conseillère B</em><i class="m"></i><i class="m"></i><i></i><i class="a"></i><i></i><i class="x"></i><i class="x"></i>
    <em class="n">Conseiller C</em><i></i><i></i><i></i><i></i><i class="m"></i><i class="m"></i><i class="x"></i>
    <em class="n">Conseillère D</em><i class="x"></i><i></i><i></i><i></i><i></i><i></i><i class="x"></i>
    <em class="n">Conseillère E</em><i></i><i class="a"></i><i></i><i class="m"></i><i class="m"></i><i class="x"></i><i class="x"></i>
    <em class="n">Conseiller F</em><i class="m"></i><i></i><i></i><i></i><i class="x"></i><i></i><i></i>
  </div>
</div></div>'''

ACAD_ART = f'''<div class="art-acad" aria-hidden="true">
  <div class="lvl"><span class="badge">{svg("award")}</span><div><b>Academia, niveau 3 sur 5</b><small>Conseillère A, 1 240 XP</small></div></div>
  <div class="xp"><i></i></div>
  <span class="streak">🔥 5 jours d'affilée</span>
  <div class="defi"><b>Défi du jour</b><span>5 cartes, +25 XP</span></div>
  <div class="mods"><span class="done">Accueil client ✓</span><span class="done">Objections ✓</span><span>Fidélisation</span><span>Qualité</span></div>
</div>'''

ID_ART = f'''<div class="art-stage"><div class="art" aria-hidden="true"><div class="art-id">
  <div class="card-id"><span class="ph">{svg("user")}</span><span class="ln"><i></i><i></i><i></i></span></div>
  <div class="verdict"><span><b>✓</b>Image redressée et nettoyée</span><span><b>✓</b>Type de document reconnu</span><span><b>✓</b>Champs extraits</span></div>
</div></div></div>'''

CITY_ART = '''<div class="art-stage"><div class="art" aria-hidden="true"><div class="art-city"><svg viewBox="0 0 400 190" fill="none">
  <g stroke="#2A1838" stroke-opacity=".12"><path d="M0 160H400M0 115H400M0 70H400M0 25H400"/></g>
  <path d="M0 140 C 40 130, 60 90, 100 96 S 160 150, 200 120 S 260 40, 300 60 S 360 110, 400 70" stroke="#2457D6" stroke-width="4" stroke-linecap="round"/>
  <path d="M0 150 C 50 150, 70 120, 110 125 S 170 160, 210 140 S 270 90, 310 100 S 370 130, 400 110" stroke="#E5407A" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>
  <circle cx="300" cy="60" r="7" fill="#2457D6"/>
  <g font-family="Bricolage, sans-serif" font-size="13" font-weight="600" fill="#2A1838"><text x="232" y="34">Vélib' occupés</text><text x="250" y="178" fill="#B8235A">pluie (mm)</text></g>
  <g stroke="#2457D6" stroke-width="3" stroke-linecap="round" opacity=".7"><path d="M40 20l-4 10M64 10l-4 10M88 24l-4 10M52 40l-4 10M76 44l-4 10"/></g>
  <g transform="translate(130 18)" stroke="#2A1838" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="22" r="8"/><circle cx="40" cy="22" r="8"/><path d="M8 22l10-14h14l8 14M18 8l-4-6h-4M28 8l4-8h6"/></g>
</svg></div></div></div>
<p class="visual-cap">Illustration : l'occupation des stations suit la météo. Le modèle apprend cette relation heure par heure.</p>'''

PROJECTS = [
 dict(slug='bestcall', title='BestCall', c='var(--sky)',
  desc="Le site de BestCall recodé sous Astro : 45 pages en cinq langues, générées depuis une seule route.",
  one="Le site d'un centre d'appels francophone, sorti de WordPress et recodé : cinq langues, un seul code.",
  meta=[('Pour', 'BestCall, pendant mon alternance'), ('Année', '2026'), ('Mon rôle', 'Logo, design, code')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/Bestcall', '')],
  visual=BC_DEVICES,
  brief=("Le site tournait sous WordPress, avec un constructeur de pages : lent, difficile à faire évoluer, et une image qui ne servait plus l'entreprise.",
         "J'ai redessiné le logo, puis recodé tout le site sous Astro. Les textes vivent dans un fichier par langue : il n'y a aucun texte dans le code.",
         '45 pages', "générées depuis une seule route, en français, portugais, anglais, espagnol et allemand."),
  flow=[('🗂️', 'Un fichier par langue', "Toutes les phrases sont dans fr.ts, pt.ts, en.ts, es.ts et de.ts. Changer une phrase, c'est changer une ligne."),
        ('🧭', 'Une seule route', "Une route Astro fabrique les 9 pages dans les 5 langues, avec la bonne adresse pour chacune."),
        ('🔗', 'Des liens qui se traduisent', "Dans les textes, {services} ou {quote} deviennent le lien vers la bonne page, dans la bonne langue."),
        ('🚀', 'En ligne tout seul', "Chaque modification se déploie automatiquement. Devis et candidatures passent par Netlify Forms, sans serveur.")],
  quote="Un bon site, c'est un site que l'équipe peut faire vivre sans moi.",
  learn=["Séparer le texte du code dès le premier jour : c'est ce qui rend cinq langues tenables.",
         "Réécrire les textes à partir des mots de la fondatrice plutôt qu'inventer un discours de marque.",
         "Un site statique se charge vite et n'a rien à maintenir côté serveur."],
  stack=['Astro 5', 'TypeScript', 'CSS écrit à la main', 'Netlify Forms', 'Netlify', 'Polices hébergées localement']),

 dict(slug='o-pain-dore', title='Ô Pain Doré', c='var(--peach)',
  desc="Le site d'une boulangerie-pâtisserie de Tunis : la carte filtrable, les gâteaux, l'espace et les avis. En ligne.",
  one="Le site d'une boulangerie-pâtisserie de Tunis, pensé pour le téléphone, conçu, codé et mis en ligne.",
  meta=[('Pour', 'Ô Pain Doré, Tunis'), ('Année', '2026'), ('Mon rôle', 'Conception, code, mise en ligne')],
  links=[('Visiter le site', 'https://www.opaindoretunisie.com', 'rose'), ('Le code', 'https://github.com/nerminekh4/o_pain_dore', '')],
  visual=OPD_DEVICES,
  brief=("Une boutique de quartier a besoin qu'on trouve sa carte, un prix et son adresse en quelques secondes, souvent depuis la rue, sur un téléphone.",
         "Une seule page qui se parcourt d'un trait : l'histoire de la maison, la carte, les gâteaux sur commande, l'espace, les avis et le contact.",
         'En ligne', "sur opaindoretunisie.com, avec la carte et les prix que la boutique met à jour elle-même."),
  flow=[('🥐', 'Les produits à part', "La carte, les gâteaux et les avis sont dans des fichiers simples : la boutique les modifie sans toucher à la page."),
        ('🔎', 'Une carte qui se filtre', "Viennoiseries, pâtisseries, pains, cakes, snacks, café : un geste pour trier, chaque produit porte son prix."),
        ('📞', 'Commander en un geste', "Les grands gâteaux ont leur prix par taille, et des boutons pour appeler ou écrire sur WhatsApp."),
        ('🌍', 'Trouvable', "Nom de domaine, plan du site, données structurées : la boutique ressort quand on la cherche.")],
  quote="Un site de commerce se juge en quelques secondes : si la carte et l'adresse ne se trouvent pas tout de suite, le reste ne sert à rien.",
  learn=["Travailler pour quelqu'un dont c'est le gagne-pain change la façon de décider : chaque choix se discute avec la personne qui tient la boutique.",
         "Mobile d'abord, parce que c'est là qu'arrivent les visites, parfois avec une connexion moyenne.",
         "Après le site, la boutique avait besoin d'un outil de gestion : je l'ai construit aussi."],
  stack=['HTML', 'CSS', 'JavaScript', 'Données en fichiers JS', 'SEO : sitemap, schema.org', 'Nom de domaine']),

 dict(slug='bestdesk', title='BestDesk', c='var(--lilac)',
  desc="BestDesk, l'outil interne de BestCall : plannings, paie, absences et formation, avec une vue par rôle.",
  one="L'outil interne que l'équipe de BestCall ouvre chaque jour : plannings, paie, absences et formation.",
  meta=[('Pour', "L'équipe de BestCall"), ('Depuis', '2025'), ('Mon rôle', 'Conception et développement')],
  links=[],
  visual=f'''<div class="duo">
  <div class="art-stage">{DESK_ART}</div>
  {ACAD_ART}
</div>
<p class="fict">illustrations avec des noms et des chiffres fictifs : les vraies données de l'équipe restent privées</p>''',
  brief=("Heures, primes, absences, factures, formation : sans outil commun, chaque information se ressaisissait d'un fichier à l'autre.",
         "Une application web où chacun voit ce qui le concerne. Les conseillères déclarent et consultent, la direction calcule et facture, la formation suit les progrès.",
         '4 rôles', "dans une seule application, en français et en portugais, utilisée chaque jour par l'équipe."),
  flow=[('👥', 'Chacun sa vue', "Admin, direction, conseillère, formation : quatre rôles, dix écrans, et chacun ne voit que ce qui le concerne."),
        ('🧮', 'Les heures deviennent la paie', "Le planning calcule la paie jour par jour, primes comprises. La facture du mois sort en Excel, en un clic."),
        ('✉️', 'Une absence prévient toute seule', "Une conseillère signale une absence, la responsable reçoit un e-mail automatiquement."),
        ('🎓', 'On se forme dans l\'outil', "20 modules en 5 étapes, 107 questions de quiz, et une académie avec niveaux, XP et défis du jour.")],
  quote="Un outil interne réussi, c'est celui qu'on oublie : il fait juste gagner du temps.",
  learn=["Penser les rôles avant le design : qui voit quoi, et qui a le droit de modifier quoi.",
         "Construire avec les personnes qui l'utilisent, écran par écran, en français et en portugais.",
         "La formation marche mieux quand elle ressemble à un jeu : niveaux, badges, défi du jour."],
  stack=['JavaScript natif', 'Firebase Auth', 'Firestore', 'EmailJS', 'Export Excel', 'FR / PT']),

 dict(slug='gestion-o-pain-dore', title='Espace gestion Ô Pain Doré', c='var(--peach)',
  desc="L'appli de gestion d'Ô Pain Doré : coût de revient, prix conseillé et un assistant à qui l'on parle.",
  one="Combien coûte un gâteau, et à quel prix le vendre : l'outil du patron, avec un assistant à qui l'on parle.",
  meta=[('Pour', 'Ô Pain Doré, Tunis'), ('Année', '2026'), ('Mon rôle', 'Conception et développement')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/gestion-o-pain-dore', '')],
  visual=f'''<div class="phones" style="--c:var(--peach)">
  <figure>{phone(IMG + 'projets/gopd-accueil.webp', "L'accueil : trois étapes, les charges, les ingrédients, les gâteaux", 600, 1298, scroll=False)}<figcaption>trois étapes, dans l'ordre</figcaption></figure>
  <figure>{phone(IMG + 'projets/gopd-assistant.webp', "L'assistant : on écrit ou on parle", 600, 1298, scroll=False)}<figcaption>on écrit, ou on parle</figcaption></figure>
  <figure>{phone(IMG + 'projets/gopd-demo-resultat.webp', "Le résultat : le prix conseillé par taille, avec le détail des coûts", 600, 1298, scroll=False)}<figcaption>le prix conseillé</figcaption></figure>
</div>
<p class="fict">captures en mode essai, avec des données fictives</p>''',
  brief=("Fixer un prix de vente au feeling, c'est risquer de vendre un gâteau sous son coût sans le savoir.",
         "Une application qu'on installe sur son téléphone. On entre ses charges et ses ingrédients, l'outil calcule le coût de revient et propose un prix.",
         '6 onglets', "accueil, assistant, produits et prix, ingrédients, charges, Drive. Utilisable même hors ligne."),
  flow=[('🧾', 'Les charges', "Une heure de travail, le four, le loyer, l'électricité : on les entre une fois, l'outil les répartit."),
        ('🎙️', 'On parle à l\'assistant', "« 25 kilos à 40 dinars » : l'assistant comprend et prépare un brouillon. Rien n'est enregistré sans confirmation."),
        ('💰', 'Le prix conseillé', "Coût de revient complet, marge réelle, et une alerte si un produit est vendu sous son coût."),
        ('☁️', 'Tout dans le Drive', "Les données se synchronisent avec un classeur Google, sauvegardé chaque jour, exportable en Excel.")],
  quote="L'IA ne décide rien : elle remplit un brouillon, et c'est le patron qui valide.",
  learn=["Une appli pour un commerçant doit se comprendre sans mode d'emploi : trois étapes numérotées, dans l'ordre.",
         "La voix change tout quand on a les mains dans la farine.",
         "Garder les données chez le client, dans son propre Drive, plutôt que dans une base à moi."],
  stack=['PWA (installable, hors ligne)', 'JavaScript', 'Gemini', 'Web Speech', 'Google Apps Script', 'Google Sheets']),

 dict(slug='anidata-lab', title='AniData Lab', c='var(--sky)',
  desc="Pipeline Airflow : 17 562 animes en trois formats deviennent un jeu de données fiable et un tableau de bord Grafana.",
  one="17 562 animes livrés en trois formats deviennent un jeu de données fiable et un tableau de bord, sans aucune intervention à la main.",
  meta=[('Cadre', 'Bachelor Data & IA, HETIC'), ('Année', '2026'), ('Mon rôle', 'Conception et développement')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/anime', '')],
  visual=f'''<div class="charts">
  <figure><a class="zoom" href="{IMG}projets/anidata-nan.webp" aria-label="Agrandir le graphique"><img src="{IMG}projets/anidata-nan.webp" alt="75 470 valeurs manquantes déguisées en texte, par colonne" width="1200" height="702" loading="lazy"></a><figcaption>L'audit : 75 470 trous déguisés en texte (« Unknown », « N/A », score à 0).</figcaption></figure>
  <figure><a class="zoom" href="{IMG}projets/anidata-scores.webp" aria-label="Agrandir le graphique"><img src="{IMG}projets/anidata-scores.webp" alt="Score moyen par décennie, sur le jeu nettoyé" width="1100" height="670" loading="lazy"></a><figcaption>Ce que le jeu nettoyé permet de lire.</figcaption></figure>
  <figure><a class="zoom" href="{IMG}projets/anidata-anomalies.webp" aria-label="Agrandir le graphique"><img src="{IMG}projets/anidata-anomalies.webp" alt="8 831 anomalies signalées automatiquement, par règle" width="1300" height="587" loading="lazy"></a><figcaption>8 831 anomalies signalées automatiquement, dont 8 717 « membres fantômes » : beaucoup d'inscrits, aucun spectateur actif.</figcaption></figure>
</div>''',
  brief=("Les données arrivent en CSV, en JSON ou en XML, avec des trous déguisés en texte. Il faut les rendre fiables, puis lisibles par quelqu'un qui n'ouvrira jamais un terminal.",
         "Trois DAG Airflow qui s'enchaînent : l'ingestion reconnaît le format, l'ETL nettoie et vérifie, la détection d'anomalies signale le reste. Grafana lit le résultat.",
         '18 / 18', "contrôles de validation passent. Si un seul échoue, la chaîne s'arrête au lieu de propager des chiffres faux."),
  flow=[('📄', 'Ingestion', "Le DAG détecte le format du fichier (CSV, JSON, XML) et l'envoie vers le bon convertisseur."),
        ('🧹', 'Nettoyage', "Audit, conversion des faux trous, types normalisés, colonnes découpées, variables dérivées : 35 colonnes deviennent 49."),
        ('🚨', 'Contrôles et anomalies', "18 contrôles bloquants, puis 4 familles de règles : scores aberrants, engagement incohérent, avis suspects."),
        ('📊', 'Tableau de bord', "Tout est indexé dans Elasticsearch, et Grafana affiche le tableau de bord, provisionné automatiquement.")],
  quote="Un contrôle qui arrête tout vaut mieux qu'un tableau de bord qui affiche sereinement des chiffres faux.",
  learn=["Chaque brique marche seule ; tout le travail est de les faire tourner ensemble. C'est ça, orchestrer.",
         "Les vrais trous ne sont presque jamais des NaN : ils se cachent dans du texte.",
         "Tout tourne sous Docker Compose : Airflow, Elasticsearch, Logstash, Grafana et PostgreSQL."],
  stack=['Apache Airflow', 'Python', 'pandas', 'Elasticsearch', 'Logstash', 'Grafana', 'PostgreSQL', 'Docker Compose']),

 dict(slug='climacity-paris', title='ClimaCity Paris', c='var(--lilac)',
  desc="Prévoir l'occupation des Vélib' selon la météo, avec toute la chaîne Spark : RDD, Delta Lake, streaming, MLlib et MLflow.",
  one="Prévoir où les Vélib' vont manquer selon la météo, avec toute la chaîne Spark, du flux en direct au modèle.",
  meta=[('Cadre', 'Bachelor Data & IA, en binôme avec Imen Khlifi'), ('Année', '2026'), ('Mon rôle', 'Développement en binôme')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/ClimaCity-Paris-', '')],
  visual=f'''<div class="charts">
  <figure><a class="zoom" href="{IMG}projets/clima-prevision-gbt.webp" aria-label="Agrandir le graphique"><img src="{IMG}projets/clima-prevision-gbt.webp" alt="Une semaine de novembre 2023 pour une station : l'occupation réelle et la prévision du modèle se superposent" width="1200" height="576" loading="lazy"></a><figcaption>Une semaine de novembre : la courbe prévue (en pointillés) suit la réalité de près.</figcaption></figure>
  <figure><a class="zoom" href="{IMG}projets/clima-profils-kmeans.webp" aria-label="Agrandir le graphique"><img src="{IMG}projets/clima-profils-kmeans.webp" alt="Trois familles de stations trouvées par K-Means : se remplit le matin, se remplit le soir, plutôt stable" width="1200" height="624" loading="lazy"></a><figcaption>K-Means retrouve trois familles de stations.</figcaption></figure>
  <figure><a class="zoom" href="{IMG}projets/clima-occupation-heure-pluie.webp" aria-label="Agrandir le graphique"><img src="{IMG}projets/clima-occupation-heure-pluie.webp" alt="Occupation heure par heure, par temps sec et sous la pluie" width="1200" height="624" loading="lazy"></a><figcaption>Sous la pluie, les vélos restent davantage à quai.</figcaption></figure>
</div>
<p class="fict">données de démonstration générées par le projet (un million de relevés horaires, au format Vélib' et Météo-France)</p>''',
  brief=("Un opérateur de vélos veut savoir où ses vélos vont manquer, et quand, selon la météo. Deux ans de relevés heure par heure, c'est trop pour travailler comme avec pandas.",
         "Avec Imen Khlifi, nous avons complété six carnets Spark, de l'API RDD jusqu'à MLlib. Les données fournies étant incomplètes, nous avons écrit un générateur : un million de relevés sur 60 stations.",
         'R² 0,85', "pour la prévision d'occupation sur la fin 2023, contre 0,73 pour une prévision naïve (la même heure la veille)."),
  flow=[('🧱', 'Nettoyer en distribué', "RDD puis DataFrame : nettoyage en sept étapes, jointure avec la météo, écriture en Parquet partitionné."),
        ('🗄️', 'Historiser', "Spark SQL et Delta Lake : moyennes mobiles, retour dans le temps sur les données, fusion des mises à jour."),
        ('⏱️', 'Suivre en direct', "Structured Streaming : fenêtres glissantes, données en retard gérées, alertes quand une station se vide."),
        ('🤖', 'Prévoir', "MLlib : variables d'heure et de météo, découpage dans le temps, modèle GBT, puis K-Means pour trouver des familles de stations.")],
  quote="Sur des séries temporelles, on entraîne sur le passé et on teste sur l'avenir. Sinon, le modèle triche.",
  learn=["Le temps réel oblige à décider quoi faire des données en retard : le watermark est cette décision.",
         "Penser en distribué, c'est accepter de ne plus tout charger en mémoire.",
         "Un projet en binôme se joue autant dans la relecture que dans le code."],
  stack=['PySpark', 'Spark SQL', 'Delta Lake', 'Structured Streaming', 'MLlib', 'MLflow', 'Folium']),

 dict(slug='agentic-expense-agent', title='Expense Agent', c='var(--peach)',
  desc="On photographie un ticket, un modèle de vision remplit la note de frais, et la ligne part dans le Google Sheet de la compta.",
  one="On photographie un ticket, l'IA remplit la note de frais, on vérifie, et la ligne part dans le tableau de la compta.",
  meta=[('Type', 'Agent IA, déployé'), ('Année', '2026'), ('Mon rôle', 'Conception et développement')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/agentic-expense-agent', '')],
  visual=f'''<div class="duo" data-scroll-screens>
  {browser(IMG + 'projets/expense-d.webp', "Le parcours complet sur ordinateur : importer, vérifier, envoyer", 1280, 1623, 'notes de frais')}
  {phone(IMG + 'projets/expense-m.webp', "Le parcours sur téléphone", 600, 2573, safe=True)}
</div>
<p class="fict">captures en mode démo : l'extraction affichée est un exemple fictif</p>''',
  brief=("Une note de frais, c'est trois minutes à recopier ce qui est déjà écrit sur le ticket : fournisseur, date, montant, TVA. Multiplié par chaque déplacement.",
         "Une appli web : on prend le ticket en photo, un modèle de vision lit les champs, on corrige si besoin, et la ligne est écrite dans le Google Sheet partagé.",
         '1 photo', "suffit : fournisseur, date, montant TTC, TVA, devise et type de dépense sont remplis, avec un niveau de confiance."),
  flow=[('📸', 'La photo', "Depuis le téléphone, on photographie le justificatif."),
        ('👁️', 'La lecture', "Llama 4 Scout, un modèle de vision, extrait les champs et dit à quel point il est sûr."),
        ('✍️', 'La vérification', "Les valeurs s'affichent dans un formulaire modifiable : l'IA propose, l'humain valide."),
        ('📊', 'La compta', "La ligne confirmée est écrite dans le Google Sheet de la comptable. Un mode démo marche sans aucune clé.")],
  quote="L'IA propose, l'humain dispose. Sans l'étape de correction, l'outil serait inutilisable en vrai.",
  learn=["Faire tenir ensemble un modèle qui se trompe parfois et une compta qui ne tolère pas l'erreur.",
         "Traiter une limite de plateforme proprement plutôt que la cacher : si l'archivage Drive échoue, la ligne part quand même.",
         "C'est la suite de mon premier projet de vision, une « Google Lens » faite à la main."],
  stack=['Python', 'FastAPI', 'HTMX', 'Llama 4 Scout (Groq)', 'Google Sheets API', 'Render']),

 dict(slug='storygrow', title='StoryGrow', c='var(--sky)',
  desc="Des histoires illustrées pour enfants, adaptées à leur âge, leur niveau et leur langue : texte, images, voix et PDF.",
  one="Et si c'était l'histoire qui s'adaptait à l'enfant, et pas l'inverse ?",
  meta=[('Type', 'Application IA'), ('Année', '2026'), ('Mon rôle', 'Conception et développement')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/story_generator', '')],
  visual=f'''<div class="charts">
  <figure>{browser(IMG + 'projets/story-histoire.webp', "Une scène d'histoire : le texte, l'illustration et la lecture audio", 1280, 800, 'storygrow', scroll=False)}<figcaption>Une scène : le texte, l'illustration générée et la lecture à voix haute.</figcaption></figure>
  <figure>{browser(IMG + 'projets/story-accueil.webp', "L'écran de départ : le profil de l'enfant", 1280, 800, 'storygrow', scroll=False)}<figcaption>On décrit d'abord l'enfant.</figcaption></figure>
  <figure>{browser(IMG + 'projets/story-parents.webp', "L'espace parents : mots appris, émotions, choix", 1280, 800, 'storygrow', scroll=False)}<figcaption>L'espace parents suit les progrès.</figcaption></figure>
</div>''',
  brief=("Un livre ne s'adapte pas à l'enfant qui le lit : celui qui lit déjà bien s'ennuie, celui qui déchiffre encore décroche.",
         "On décrit l'enfant (âge, niveau, goûts, difficultés), puis l'IA écrit une histoire sur mesure, l'illustre, la lit à voix haute et l'exporte en PDF.",
         '6 langues', "français, anglais, espagnol, italien, arabe et chinois, avec un espace parents pour suivre les mots appris."),
  flow=[('🧒', 'Le profil', "Âge, niveau de lecture, centres d'intérêt, objectif : ce profil guide toute l'histoire."),
        ('📝', 'L\'histoire', "Un modèle de langage rend un JSON strict : titre, scènes, mots à retenir, petites questions à choix."),
        ('🎨', 'Les images', "Chaque scène a son illustration, en style livre pour enfants, avec le même personnage d'une image à l'autre."),
        ('🔊', 'La voix et le PDF', "Le texte est lu à voix haute et l'histoire s'exporte en PDF, dans la langue choisie.")],
  quote="Un projet qui touche à des enfants impose de penser d'abord aux garde-fous.",
  learn=["Obtenir d'un modèle une structure fiable demande un vrai schéma : le format est décrit avec Pydantic.",
         "Les consignes vivent dans un fichier à part, jamais au milieu du code.",
         "Pas de texte dans les images, un vocabulaire contrôlé, et un parent qui garde la main."],
  stack=['Streamlit', 'Groq (LLM)', 'Hugging Face (images)', 'gTTS', 'ReportLab', 'Pydantic']),

 dict(slug='stage-kyc', title="Vérification d'identité", c='var(--lilac)',
  desc="Stage chez TALYS : automatiser la lecture des pièces d'identité avec OpenCV, EasyOCR et un flux n8n.",
  one="Mon stage chez TALYS : lire une pièce d'identité automatiquement, de la photo floue aux champs en base.",
  meta=[('Où', 'Stage chez TALYS'), ('Année', '2025'), ('Mon rôle', 'Développement du module')],
  links=[('Le code sur GitHub', 'https://github.com/nerminekh4/Stage-KYC-ReconnaissanceFaciale', '')],
  visual=ID_ART,
  brief=("À l'ouverture d'un compte, quelqu'un doit vérifier la pièce d'identité à la main : c'est long, inégal, et ça laisse passer des erreurs.",
         "Un module qui nettoie la photo, lit le document avec l'OCR, reconnaît son type, extrait les champs utiles, et vérifie le visage (reconnaissance faciale et contrôle de vivacité). Le dépôt public montre la partie OCR et le flux n8n.",
         '%%KYC_BIG%%', "%%KYC_RES%%"),
  flow=[('🖼️', 'Nettoyer l\'image', "Contraste local, débruitage, contrôle qualité : une photo de nuit au téléphone n'a rien d'une image de labo."),
        ('🔤', 'Lire', "EasyOCR lit le texte en français et en anglais, puis des motifs reconnaissent le type : carte d'identité française, passeport français ou tunisien, permis."),
        ('🗃️', 'Extraire', "Nom, prénom, date de naissance, numéro : l'API Flask renvoie les champs trouvés, avec un score de confiance."),
        ('🔁', 'Brancher', "Un flux n8n reçoit la demande, fait relire le document par un modèle de vision et renvoie « accepté » ou « refusé ».")],
  quote="Sur un projet de vision, la moitié du travail se joue avant le modèle : si l'image est mauvaise, rien ne la rattrape.",
  learn=["Un système qui décide à la place de quelqu'un doit savoir dire « je ne suis pas sûr ».",
         "Un dossier douteux part en revue humaine plutôt que d'être tranché à l'aveugle.",
         "Une API simple (Flask) suffit pour que d'autres équipes s'en servent."],
  stack=['Python', 'OpenCV (CLAHE, débruitage)', 'EasyOCR', 'Reconnaissance faciale', 'Flask', 'n8n', 'GPT-4 Vision', 'PostgreSQL']),
]

COLORS2 = ['var(--peach)', 'var(--lilac)', '#F6E7C8', 'var(--peach)', 'var(--sky)', 'var(--mint)', 'var(--butter)', 'var(--blush)', 'var(--sky)']


def project_page(p, nxt, extra):
    links = ''.join(f'<a class="btn {cls}" href="{u}">{html.escape(t)}</a>' for t, u, cls in p['links'])
    links_html = f'<div class="btns">{links}</div>' if links else ''
    meta = ''.join(f'<span>{html.escape(k)} : <b>{html.escape(v)}</b></span>' for k, v in p['meta'])
    prob, did, big, res = p['brief']
    big = extra.get('big', big); res = extra.get('res', res)
    visual = p['visual']
    if visual == '%%CLIMACITY_VISUAL%%': visual = extra.get('climacity', CITY_ART)
    flow = ''.join(f'<li><span class="ic" aria-hidden="true">{svg(EMO.get(ic, "file"))}</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></li>' for ic, t, d in p['flow'])
    learn = ''.join(f'<li>{html.escape(x)}</li>' for x in p['learn'])
    stack = ''.join(f'<li>{html.escape(x)}</li>' for x in p['stack'])
    return (head(p['title'], p['desc'], P, f"projets/{p['slug']}.html") + nav(P, 'projets') + f'''
<main id="contenu">
  <section class="case-hero" style="--c:{p['c']}">
    <div class="wrap">
      <a class="back" href="../index.html#projets">{BACK} Tous les projets</a>
      <h1>{html.escape(p['title'])}</h1>
      <p class="one">{html.escape(p['one'])}</p>
      <div class="meta">{meta}</div>
      {links_html}
    </div>
  </section>

  <div class="wrap" style="--c:{p['c']}">
    <section class="case-visual rv" aria-label="Aperçu">
      {visual}
    </section>

    <section class="brief" aria-label="En bref">
      <div class="rv"><h2>Le problème</h2><p>{html.escape(prob)}</p></div>
      <div class="rv d1"><h2>Ce que j'ai fait</h2><p>{html.escape(did)}</p></div>
      <div class="rv d2"><h2>Le résultat</h2><span class="big">{html.escape(big)}</span><p>{html.escape(res)}</p></div>
    </section>

    <section class="how">
      <h2 class="rv">Comment ça marche</h2>
      <ol class="flow rv" style="--n:{len(p['flow'])};padding:0;margin:0">{flow}</ol>
    </section>

    <section class="learn">
      <div class="rv"><h2>Ce que ça m'a appris</h2><blockquote>{html.escape(p['quote'])}</blockquote></div>
      <ul class="rv d1" style="padding-top:clamp(0px,6vw,96px)">{learn}</ul>
    </section>

    <section class="stack rv">
      <h2>Les outils</h2>
      <ul class="chips">{stack}</ul>
    </section>

    <nav class="next rv" aria-label="Projet suivant" style="--c2:{nxt['c']}">
      <a href="{nxt['slug']}.html"><span class="k">Projet suivant</span><span class="t">{html.escape(nxt['title'])} {ARROW}</span></a>
    </nav>
  </div>
</main>
''' + foot(P))


def about_page():
    pre = ''
    return (head('À propos', "Le parcours de Nermine Khadhraoui : de l'architecture à Tunis au Bachelor Data & IA à Paris, et l'alternance chez MyBestPro.", pre, 'a-propos.html')
            + nav(pre, 'apropos') + '''
<main id="contenu">
  <section class="page-head">
    <div class="wrap">
      <a class="back" href="index.html">''' + BACK + ''' Accueil</a>
      <div class="me-grid">
        <div>
          <h1>J'ai d'abord appris à dessiner des bâtiments.</h1>
          <p class="sub">Un an d'architecture à Tunis, puis Paris et la data. Je n'ai rien laissé derrière : le dessin, la structure, et l'habitude de penser un projet en entier, du premier croquis à la mise en ligne.</p>
          <div class="btns" style="margin-top:26px"><a class="btn small rose" href="assets/cv/CV_Nermine_Khadhraoui.pdf" data-cv="assets/cv/cv-apercu.webp">Voir mon CV</a></div>
        </div>
        <figure><img src="assets/img/avatar.png" alt="Mon avatar, une tablette à la main" width="720" height="926"></figure>
      </div>
    </div>
  </section>

  <section class="band" style="padding-top:clamp(20px,3vw,40px)">
    <div class="wrap">
      <div class="sec-head rv"><h2>Mon parcours</h2></div>
      <div class="timeline">
        <div class="step rv"><span class="dot"></span><div><span class="yr">2023</span><h3>Baccalauréat scientifique</h3><p>Diplôme canadien, à l'École Canadienne de Tunis. La rigueur vient de là.</p></div></div>
        <div class="step rv"><span class="dot"></span><div><span class="yr">2023 – 2024</span><h3>Architecture, à Tunis</h3><p>J'ai voulu être architecte, je suis allée voir. Ce n'était pas ça, mais j'en ai gardé l'œil, le dessin, et le réflexe de penser un projet en entier.</p></div></div>
        <div class="step rv"><span class="dot"></span><div><span class="yr">2024 – 2027</span><h3>Bachelor Data &amp; IA, HETIC</h3><p>J'ai déménagé à Paris pour reprendre dans la data. Les deux moitiés s'y sont rejointes. Je suis aussi membre des Women Techmakers de Google.</p></div></div>
        <div class="step rv"><span class="dot"></span><div><span class="yr">Été 2025</span><h3>Stage chez TALYS</h3><p>Un module qui lit les pièces d'identité automatiquement : vision, OCR, et un flux n8n. <a href="projets/stage-kyc.html">Voir le projet</a></p></div></div>
        <div class="step now rv"><span class="dot"></span><div><span class="yr">Depuis décembre 2025</span><h3>Data analyst en alternance chez MyBestPro</h3><p>En mission pour BestCall. J'ai commencé par l'analyse ; aujourd'hui, je couvre aussi le produit, le design et le code des outils de l'équipe. <a href="index.html#aujourdhui">Ce que je fais</a></p></div></div>
      </div>
    </div>
  </section>

  <section class="band" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head rv"><h2>Ce que je sais faire</h2><p>Trois familles d'outils, qui se rejoignent dans presque tous mes projets.</p></div>
      <div class="skills">
        <div class="skill rv"><h3>Les données</h3><p>Les rendre fiables, puis lisibles.</p><ul class="chips"><li>Python</li><li>pandas</li><li>SQL</li><li>Spark</li><li>Airflow</li><li>Elasticsearch</li><li>Grafana</li><li>Dataviz</li></ul></div>
        <div class="skill rv d1"><h3>L'IA</h3><p>La brancher là où elle fait gagner du temps, avec un humain qui garde la main.</p><ul class="chips"><li>LLM et agents</li><li>Vision</li><li>OCR</li><li>MLlib</li><li>MLflow</li><li>n8n</li></ul></div>
        <div class="skill rv d2"><h3>Le produit et le design</h3><p>Des outils et des sites que les gens ont envie d'ouvrir.</p><ul class="chips"><li>JavaScript</li><li>Astro</li><li>FastAPI</li><li>Firebase</li><li>Logo et identité</li><li>Mobile d'abord</li></ul></div>
      </div>
      <div class="btns rv" style="margin-top:40px"><a class="btn rose" href="index.html#projets">Voir mes projets</a><a class="btn ghost" href="#contact">M'écrire</a></div>
    </div>
  </section>
</main>
''' + foot(pre))


def redirect(target, title):
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{title}</title>
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}"></head>
<body><p>Cette page a déménagé : <a href="{target}">continuer</a>.</p></body></html>
'''


extra_path = os.path.join(os.path.dirname(__file__), 'extra.json')
extra = json.load(open(extra_path)) if os.path.exists(extra_path) else {}

for i, p in enumerate(PROJECTS):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    ex = {}
    if p['slug'] == 'stage-kyc':
        ex = {'big': extra.get('kyc_big', '−70 %'), 'res': extra.get('kyc_res', "de temps de traitement par dossier, mesuré pendant le stage. Un document est lu en moins de trente secondes.")}
    if p['slug'] == 'climacity-paris' and 'climacity_visual' in extra:
        ex = {'climacity': extra['climacity_visual']}
    open(os.path.join(ROOT, 'projets', p['slug'] + '.html'), 'w').write(project_page(p, nxt, ex).replace('__SELF__', 'projets/' + p['slug'] + '.html'))

open(os.path.join(ROOT, 'a-propos.html'), 'w').write(about_page().replace('__SELF__', 'a-propos.html'))
open(os.path.join(ROOT, 'projets', 'handcrafted-google-lens.html'), 'w').write(redirect('agentic-expense-agent.html', 'Expense Agent'))
open(os.path.join(ROOT, 'projets', 'knn-from-scratch.html'), 'w').write(redirect('../index.html#data', 'Projets'))
open(os.path.join(ROOT, 'projets', 'forge-optipick.html'), 'w').write(redirect('../index.html#data', 'Projets'))
print('built', len(PROJECTS), 'projects')
