#!/usr/bin/env python3
"""Static site generator for Flexible LLC (Tbilisi).

Data:  _build/catalog.json  (categories + products, texts in ka / ru / en)
Texts: _build/ui.py         (interface strings and page copy)
Run from the repository root:  python3 _build/build.py
Output: / (English) and /ka/ (Georgian) trees with index.html files, sitemap.xml, robots.txt, 404.html.
"""
import html, json, os, re, shutil, sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from ui import UI, CONFIG  # noqa: E402
from privacy import PRIVACY, BANNER, UPDATED  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['en', 'ka']
PREFIX = {'en': '/', 'ka': '/ka/'}
LOCALE = {'ka': 'ka_GE', 'ru': 'ru_RU', 'en': 'en_US'}
BASE = CONFIG['base'].rstrip('/')
SITE = CONFIG['site'].rstrip('/')
import hashlib  # noqa: E402
# cache-busting version: changes whenever CSS, JS or fonts change, so phones never mix new HTML with old CSS
VER = hashlib.sha1(b''.join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', f), 'rb').read()
                            for f in ('site.css', 'site.js', 'fonts/fonts.css'))).hexdigest()[:10]

D = json.load(open(os.path.join(ROOT, '_build', 'catalog.json'), encoding='utf-8'))
CATS = D['cats']
PRODS = D['products']
BYCAT = {c['id']: [p for p in PRODS if p['cat'] == c['id']] for c in CATS}
CATS = [c for c in CATS if BYCAT[c['id']]]
CATORDER = [c['id'] for c in CATS]

e = lambda s: html.escape(str(s), quote=True)


def tx(obj, lang):
    """Localised block of a product or category, falling back to English."""
    return obj.get(lang) or obj['en']


def url(lang, path=''):
    return BASE + PREFIX[lang] + path


def asset(path):
    return BASE + path


# ------------------------------------------------------------------ pieces
LOGO = '''<svg class="mark" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="24" fill="#060c2e"/><circle cx="22" cy="17" r="5.60" fill="#fff" style="--i:0"/><circle cx="33" cy="17" r="5.05" fill="#fff" style="--i:1"/><circle cx="22" cy="28" r="5.16" fill="#fff" style="--i:1"/><circle cx="33" cy="28" r="4.90" fill="#fff" style="--i:2"/><circle cx="22" cy="39" r="4.72" fill="#fff" style="--i:2"/><circle cx="33" cy="39" r="4.56" fill="#fff" style="--i:3"/><circle cx="22" cy="50" r="4.28" fill="#fff" style="--i:3"/><circle cx="33" cy="50" r="4.17" fill="#fff" style="--i:4"/><circle cx="22" cy="61" r="3.84" fill="#fff" style="--i:4"/><circle cx="33" cy="61" r="3.76" fill="#fff" style="--i:5"/><circle cx="22" cy="72" r="3.40" fill="#fff" style="--i:5"/><circle cx="33" cy="72" r="3.33" fill="#fff" style="--i:6"/><circle cx="22" cy="83" r="2.96" fill="#fff" style="--i:6"/><circle cx="33" cy="83" r="2.90" fill="#fff" style="--i:7"/><circle cx="44" cy="17" r="4.50" fill="#fff" style="--i:2"/><circle cx="55" cy="17" r="3.95" fill="#fff" style="--i:3"/><circle cx="66" cy="17" r="3.40" fill="#fff" style="--i:4"/><circle cx="77" cy="17" r="5.40" fill="#ff5a1f" style="--i:5"/><circle cx="44" cy="50" r="3.88" fill="#fff" style="--i:5"/><circle cx="55" cy="50" r="3.49" fill="#fff" style="--i:6"/><circle cx="66" cy="50" r="5.40" fill="#ff5a1f" style="--i:7"/></svg><svg class="word" viewBox="0 -84 442.1 86" aria-hidden="true"><path d="M46.2 -63.400000000000006Q39.5 -63.400000000000006 36.85 -61.050000000000004Q34.2 -58.7 34.2 -53.5V0.0H13.8V-52.5Q13.8 -60.800000000000004 17.200000000000003 -66.65Q20.6 -72.5 27.25 -75.55000000000001Q33.9 -78.60000000000001 43.7 -78.60000000000001Q48.1 -78.60000000000001 51.55 -78.0Q55.0 -77.4 58.900000000000006 -76.3V-61.300000000000004Q55.900000000000006 -62.400000000000006 52.75 -62.900000000000006Q49.6 -63.400000000000006 46.2 -63.400000000000006Z M2.2 -37.300000000000004V-52.400000000000006H57.5V-37.300000000000004Z M62.50000000000001 -77.0H83.0V0.0H62.50000000000001Z M125.70000000000002 1.6Q115.30000000000001 1.6 107.15 -2.2Q99.00000000000001 -6.0 94.30000000000001 -12.850000000000001Q89.60000000000001 -19.700000000000003 89.60000000000001 -28.8Q89.60000000000001 -37.7 94.10000000000001 -44.45Q98.60000000000001 -51.2 106.45000000000002 -55.0Q114.30000000000001 -58.800000000000004 124.20000000000002 -58.800000000000004Q134.5 -58.800000000000004 141.75 -54.35000000000001Q149.0 -49.900000000000006 152.95 -41.800000000000004Q156.9 -33.7 156.9 -22.700000000000003H106.10000000000001V-35.0H145.4L138.70000000000002 -30.700000000000003Q138.3 -35.1 136.5 -38.150000000000006Q134.70000000000002 -41.2 131.75 -42.800000000000004Q128.8 -44.400000000000006 124.70000000000002 -44.400000000000006Q120.20000000000002 -44.400000000000006 117.00000000000001 -42.60000000000001Q113.80000000000001 -40.800000000000004 112.00000000000001 -37.650000000000006Q110.20000000000002 -34.5 110.20000000000002 -30.3Q110.20000000000002 -24.900000000000002 112.65 -21.150000000000002Q115.10000000000001 -17.400000000000002 119.85000000000001 -15.400000000000002Q124.60000000000001 -13.4 131.5 -13.4Q137.8 -13.4 144.05 -15.05Q150.3 -16.7 155.4 -19.700000000000003V-6.7Q149.5 -2.7 141.95 -0.55Q134.4 1.6 125.70000000000002 1.6Z M156.8 0.0 183.3 -32.0 183.2 -26.0 158.3 -57.1H181.0L197.1 -37.4H191.1L207.2 -57.1H229.60000000000002L203.8 -25.8L202.8 -33.9L231.2 0.0H208.0L190.5 -21.1H196.9L179.6 0.0Z M233.5 -58.0 243.8 -56.0 254.0 -58.0V0.0H233.5Z M263.20000000000005 -77.0H283.70000000000005V-40.5L281.0 -35.300000000000004V-20.900000000000002L283.70000000000005 -15.9V0.0H263.20000000000005Z M277.1 -28.5Q278.5 -37.800000000000004 282.6 -44.550000000000004Q286.70000000000005 -51.300000000000004 293.15000000000003 -55.050000000000004Q299.6 -58.800000000000004 307.6 -58.800000000000004Q316.0 -58.800000000000004 322.35 -55.0Q328.70000000000005 -51.2 332.25 -44.400000000000006Q335.8 -37.6 335.8 -28.5Q335.8 -19.6 332.25 -12.75Q328.70000000000005 -5.9 322.35 -2.1500000000000004Q316.0 1.6 307.6 1.6Q299.5 1.6 293.1 -2.1500000000000004Q286.70000000000005 -5.9 282.6 -12.7Q278.5 -19.5 277.1 -28.5Z M315.20000000000005 -28.5Q315.20000000000005 -32.800000000000004 313.45000000000005 -36.10000000000001Q311.70000000000005 -39.400000000000006 308.6 -41.300000000000004Q305.5 -43.2 301.40000000000003 -43.2Q297.3 -43.2 293.6 -41.300000000000004Q289.90000000000003 -39.400000000000006 287.1 -36.10000000000001Q284.3 -32.800000000000004 282.8 -28.5Q284.3 -24.3 287.1 -21.0Q289.90000000000003 -17.7 293.6 -15.85Q297.3 -14.0 301.40000000000003 -14.0Q305.5 -14.0 308.6 -15.85Q311.70000000000005 -17.7 313.45000000000005 -21.0Q315.20000000000005 -24.3 315.20000000000005 -28.5Z M342.6 -77.0H363.1V0.0H342.6Z M405.8 1.6Q395.4 1.6 387.25 -2.2Q379.09999999999997 -6.0 374.4 -12.850000000000001Q369.7 -19.700000000000003 369.7 -28.8Q369.7 -37.7 374.2 -44.45Q378.7 -51.2 386.54999999999995 -55.0Q394.4 -58.800000000000004 404.3 -58.800000000000004Q414.6 -58.800000000000004 421.85 -54.35000000000001Q429.1 -49.900000000000006 433.05 -41.800000000000004Q437.0 -33.7 437.0 -22.700000000000003H386.2V-35.0H425.5L418.8 -30.700000000000003Q418.4 -35.1 416.6 -38.150000000000006Q414.8 -41.2 411.85 -42.800000000000004Q408.9 -44.400000000000006 404.8 -44.400000000000006Q400.3 -44.400000000000006 397.1 -42.60000000000001Q393.9 -40.800000000000004 392.1 -37.650000000000006Q390.3 -34.5 390.3 -30.3Q390.3 -24.900000000000002 392.75 -21.150000000000002Q395.2 -17.400000000000002 399.95 -15.400000000000002Q404.7 -13.4 411.6 -13.4Q417.9 -13.4 424.15 -15.05Q430.4 -16.7 435.5 -19.700000000000003V-6.7Q429.6 -2.7 422.05 -0.55Q414.5 1.6 405.8 1.6Z" fill="currentColor"/><circle cx="243.75" cy="-72.6" r="11.95" fill="#ff5a1f"/></svg>'''

# logo mark used on product placeholders (no entrance animation)
PH_MARK = re.sub(r' style="--i:\d+"', '', LOGO[:LOGO.index('</svg>') + 6]).replace('class="mark"', 'class="phi"')

CAT_ICON = {
    'plates': '<rect x="10" y="18" width="44" height="30" fill="var(--c)"/><path d="M10 18 L20 10 H62 L54 18 Z" fill="var(--c2)"/><path d="M54 18 L62 10 V40 L54 48Z" fill="var(--c3)"/><g fill="#fff"><circle cx="20" cy="28" r="2.4"/><circle cx="28" cy="28" r="2.4"/><circle cx="36" cy="28" r="2.4"/><circle cx="20" cy="37" r="2.4"/><circle cx="28" cy="37" r="2.4"/></g>',
    'chem': '<path d="M24 8 h16 v6 h-2 v10 l12 24 a4 4 0 0 1 -4 6 H18 a4 4 0 0 1 -4 -6 l12 -24 V14 h-2z" fill="var(--c2)"/><path d="M19 40 h26 l4 8 a3 3 0 0 1 -3 4 H18 a3 3 0 0 1 -3 -4z" fill="var(--c)"/>',
    'clean': '<circle cx="32" cy="32" r="20" fill="none" stroke="var(--c)" stroke-width="6"/><path d="M32 12 l8 -6 v12z" fill="var(--a)"/><path d="M32 52 l-8 6 v-12z" fill="var(--a)"/>',
    'tooling': '<ellipse cx="14" cy="32" rx="6" ry="16" fill="var(--c3)"/><rect x="14" y="16" width="38" height="32" fill="var(--c)"/><ellipse cx="52" cy="32" rx="6" ry="16" fill="var(--c2)"/><path d="M20 16 V48 M26 16 V48 M32 16 V48 M38 16 V48 M44 16 V48" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>',
    'laser': '<rect x="8" y="10" width="48" height="16" fill="var(--c)"/><path d="M30 26 L34 26 L40 48 H24 Z" fill="var(--a)" opacity=".85"/><rect x="8" y="48" width="48" height="6" fill="var(--c3)"/>',
    'corr': '<path d="M6 40 Q12 28 18 40 T30 40 T42 40 T54 40 T60 40" fill="none" stroke="var(--c)" stroke-width="4"/><rect x="6" y="22" width="54" height="5" fill="var(--c2)"/><rect x="6" y="46" width="54" height="5" fill="var(--c2)"/>',
    'mount': '<ellipse cx="32" cy="16" rx="22" ry="6" fill="var(--c2)"/><rect x="10" y="16" width="44" height="32" fill="var(--c)"/><ellipse cx="32" cy="48" rx="22" ry="6" fill="var(--c)"/><rect x="18" y="24" width="20" height="16" fill="var(--a)"/>',
    'equip': '<rect x="6" y="20" width="52" height="30" fill="var(--c)"/><rect x="6" y="14" width="52" height="8" fill="var(--c2)"/><rect x="12" y="28" width="26" height="14" fill="#fff" opacity=".9"/><circle cx="48" cy="34" r="4" fill="var(--a)"/><rect x="10" y="50" width="6" height="6" fill="var(--c3)"/><rect x="48" y="50" width="6" height="6" fill="var(--c3)"/>',
    'color': '<rect x="10" y="8" width="26" height="48" rx="6" fill="var(--c)"/><circle cx="23" cy="44" r="6" fill="#fff" opacity=".9"/><rect x="40" y="12" width="14" height="10" fill="#00a6e0"/><rect x="40" y="24" width="14" height="10" fill="#e4007c"/><rect x="40" y="36" width="14" height="10" fill="#ffd400"/><rect x="40" y="48" width="14" height="8" fill="#111"/>',
    'soft': '<rect x="6" y="10" width="52" height="36" fill="var(--c)"/><rect x="11" y="15" width="42" height="26" fill="#fff" opacity=".92"/><path d="M16 34 L26 24 L33 30 L40 21 L48 34Z" fill="var(--c2)"/><rect x="24" y="48" width="16" height="6" fill="var(--c3)"/>',
}


def icon(cat, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true">{CAT_ICON.get(cat, CAT_ICON["equip"])}</svg>'


def pimg(p, lang, cls='pi'):
    name = e(tx(p, lang)['name'])
    if p.get('image'):
        return f'<img class="{cls}" src="{asset(p["image"])}" alt="{name}" loading="lazy" decoding="async">'
    return f'<div class="{cls} ph" role="img" aria-label="{name}">{PH_MARK}<span>{e(p["sku"])}</span></div>'


def head(lang, title, desc, path, extra=''):
    u = UI[lang]
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PREFIX[l]}{path}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/{path}">'
    full = f'{title} — Flexible' if title != 'Flexible' else u['site_title']
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="claude:search" content="Website of Flexible LLC, a Tbilisi supplier of flexographic prepress equipment and materials: printing plates, chemistry, press tooling, mounting, platemaking machines and colour control. Visitors browse a catalog of product cards, read about the company and send a quote request. Deep navy and cobalt look with an animated flexo print unit, a process line from file to print, a photo mosaic of catalog sections and a brand ticker, in English and Georgian.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{PREFIX[lang]}{path}">
{alts}
<meta property="og:type" content="website"><meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:locale" content="{LOCALE[lang]}"><meta property="og:url" content="{SITE}{PREFIX[lang]}{path}">
<link rel="icon" href="{asset('/assets/favicon.svg')}" type="image/svg+xml"><link rel="apple-touch-icon" href="{asset('/assets/apple-touch-icon.png')}"><meta name="theme-color" content="#060c2e">
<link rel="stylesheet" href="{asset('/assets/fonts/fonts.css')}?v={VER}">
<link rel="stylesheet" href="{asset('/assets/site.css')}?v={VER}">
{extra if 'og:image' in extra else extra + chr(10) + '<meta property="og:image" content="' + SITE + '/assets/og-image.png"><meta name="twitter:card" content="summary_large_image">'}
</head>'''


ARROW = '<svg class="ma" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
BACK = '<svg class="ma" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def menu_img(key):
    """Picture shown next to the menu item."""
    pick = {'': 1, 'about/': 16, 'contacts/': 19, 'sitemap/': 9}
    if key.startswith('cat:'):
        p = next((x for x in PRODS if x['cat'] == key[4:] and x.get('image')), None)
    else:
        p = next((x for x in PRODS if x['id'] == pick.get(key) and x.get('image')), None)
    p = p or next(x for x in PRODS if x.get('image'))
    return asset(p['image'])


def header(lang, path, active):
    u = UI[lang]
    nav = [('', u['nav_home'], 'home'), ('catalog/', u['nav_catalog'], 'catalog'),
           ('about/', u['nav_about'], 'about'), ('contacts/', u['nav_contacts'], 'contacts'), ('sitemap/', u['sm_h'], 'sitemap')]
    items = ''
    for i, (pth, t, k) in enumerate(nav):
        cur = ' aria-current="page"' if k == active else ''
        if k == 'catalog':
            items += f'<li style="--n:{i}"><button class="mi" type="button" data-sub aria-expanded="false" aria-controls="msub" data-img="{menu_img("cat:" + CATS[0]["id"])}" data-cap="{e(t)}"><span>{e(t)}</span>{ARROW}</button></li>'
        else:
            items += f'<li style="--n:{i}"><a class="mi" href="{url(lang, pth)}"{cur} data-img="{menu_img(pth)}" data-cap="{e(t)}"><span>{e(t)}</span>{ARROW}</a></li>'
    cats = ''
    for i, c in enumerate(CATS):
        n = sum(1 for p in PRODS if p['cat'] == c['id'])
        lab = tx(c, lang)['label']
        cats += f'<li style="--n:{i}"><a class="mc" href="{url(lang, "catalog/" + c["id"] + "/")}" data-img="{menu_img("cat:" + c["id"])}" data-cap="{e(lab)}"><span>{e(lab)}</span><em>{n}</em></a></li>'
    langs = ''.join(f'<a href="{url(l, path)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""} data-lang="{l}">{UI[l]["lang_short"]}</a>' for l in LANGS)
    first = menu_img('')
    return f'''<body>
<a class="skip" href="#main">{e(u["skip"])}</a>
<header class="top">
  <div class="bar">
    <button class="mbtn" id="mbtn" type="button" aria-controls="menu" aria-expanded="false"><span class="mic" aria-hidden="true"><i></i><i></i></span><span class="mlbl">{e(u["menu"])}</span></button>
    <a class="logo" href="{url(lang)}">{LOGO}<span class="vh">Flexible</span><small class="tick" aria-label="{e(u["tagline"])}"><span aria-hidden="true">{(e(u["tagline"]) + " <i>•</i> ") * 3}</span><span aria-hidden="true">{(e(u["tagline"]) + " <i>•</i> ") * 3}</span></small></a>
    <div class="hright"><div class="lang" aria-label="Language">{langs}</div><a class="btn sm hq" href="{url(lang, 'contacts/')}#quote">{e(u["cta_quote"])}</a></div>
  </div>
</header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="{e(u["menu"])}" hidden inert>
  <div class="mshade" data-close></div>
  <div class="mmedia" aria-hidden="true"><img id="mimg" src="{first}" alt=""><div class="mcap"><span>Flexible</span><b id="mcap">{e(u["nav_home"])}</b></div></div>
  <div class="mpanel">
    <div class="mhead"><button class="mclose" type="button" data-close><span class="mic x" aria-hidden="true"><i></i><i></i></span><span>{e(u["m_close"])}</span></button></div>
    <nav aria-label="{e(u["menu"])}"><ul class="mlist">{items}</ul></nav>
    <div class="mfoot">
      <a class="mphone" href="tel:{CONFIG["phone_tel"]}">{e(CONFIG["phone"])}</a>
      <a href="mailto:{CONFIG["email"]}">{e(CONFIG["email"])}</a>
      <div class="mrow"><div class="lang" aria-label="Language">{langs}</div><a class="btn sm" href="{url(lang, 'contacts/')}#quote">{e(u["cta_quote"])}</a></div>
    </div>
  </div>
  <div class="msub" id="msub">
    <button class="mback" type="button" data-back>{BACK}<span>{e(u["m_back"])}</span></button>
    <p class="mkick">{e(u["nav_catalog"])}</p>
    <a class="mall" href="{url(lang, 'catalog/')}"><span>{e(u["m_all"])}</span><em>{len(PRODS)}</em></a>
    <ul class="mcats">{cats}</ul>
  </div>
</div>
<main id="main">'''


def footer(lang):
    u = UI[lang]
    cats = ''.join(f'<li><a href="{url(lang, "catalog/" + c["id"] + "/")}">{e(tx(c, lang)["label"])}</a></li>' for c in CATS)
    return f'''</main>
<footer class="foot band">
  <div class="wrap fgrid">
    <div>
      <a class="logo" href="{url(lang)}">{LOGO}<span class="vh">Flexible</span><small>{e(u["tagline"])}</small></a>
      <p class="muted">{e(u["foot_about"])}</p>
    </div>
    <div><h4>{e(u["nav_catalog"])}</h4><ul>{cats}</ul></div>
    <div><h4>{e(u["nav_contacts"])}</h4>
      <p><a href="tel:{CONFIG["phone_tel"]}">{e(CONFIG["phone"])}</a><br><a href="mailto:{CONFIG["email"]}">{e(CONFIG["email"])}</a></p>
      <p class="muted">{e(u["address"])}</p>
      <p class="muted">{e(u["company_legal"])} · {e(u["id_label"])} {CONFIG["company_id"]}</p>
    </div>
  </div>
  <div class="wrap fbot"><span>© {date.today().year} {e(u["company_legal"])} · <a href="{url(lang, 'sitemap/')}">{e(u["sm_h"])}</a> · <a href="{url(lang, 'privacy/')}">{e(PRIVACY[lang]["title"])}</a> · <button class="linkbtn ckopen" type="button">{e(BANNER[lang]["ck_link"])}</button></span><span>{e(u["foot_note"])}</span></div>
</footer>
{cookie_banner(lang)}
<div class="scr" id="scr"><button class="scrb" type="button" data-scr="up" aria-label="{e(u["to_top"])}" title="{e(u["to_top"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button><span class="scrbar" aria-hidden="true"><i></i></span><button class="scrb" type="button" data-scr="down" aria-label="{e(u["to_next"])}" title="{e(u["to_next"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></button></div>
<script>window.FX={{lang:"{lang}",base:"{BASE}",lead:"{CONFIG["lead_url"]}",w3:"{CONFIG.get("web3forms_key", "")}",email:"{CONFIG["email"]}",ga:"{CONFIG.get("ga_id", "")}",t:{json.dumps({k: u[k] for k in ("form_ok", "form_err", "form_wait", "form_mail", "nothing")}, ensure_ascii=False)}}};</script>
<script src="{asset('/assets/site.js')}?v={VER}" defer></script>
</body>
</html>'''


def crumbs(lang, items):
    u = UI[lang]
    parts = [f'<a href="{url(lang)}">{e(u["nav_home"])}</a>']
    for href, label in items:
        parts.append(f'<a href="{href}">{e(label)}</a>' if href else f'<span aria-current="page">{e(label)}</span>')
    return '<nav class="crumbs" aria-label="breadcrumbs">' + '<i>/</i>'.join(parts) + '</nav>'


def card(p, lang):
    t = tx(p, lang)
    cat = next(c for c in CATS if c['id'] == p['cat'])
    q = ' '.join([t['name'], p['sku'], tx(cat, lang)['label']]).lower()
    return f'''<a class="card" href="{url(lang, "products/" + p["slug"] + "/")}" data-q="{e(q)}" data-cat="{p["cat"]}">
  <div class="cimg">{pimg(p, lang)}</div>
  <div class="cbody"><span class="sku">{e(p["sku"])}</span><h3>{e(t["name"])}</h3><p>{e(t["summary"])}</p></div>
</a>'''


def form(lang, product=None):
    u = UI[lang]
    opts = ''.join(f'<option value="{e(tx(c, lang)["label"])}">{e(tx(c, lang)["label"])}</option>' for c in CATS)
    prod = f'<input type="hidden" name="product" value="{e(product)}">' if product else ''
    topic = '' if product else f'<label>{e(u["f_topic"])}<select id="f-topic" name="topic"><option value="">{e(u["f_topic_any"])}</option>{opts}</select></label>'
    return f'''<form class="qform" id="lead" novalidate>
  {prod}<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <label>{e(u["f_name"])}<input id="f-name" name="name" autocomplete="name" required></label>
  <label>{e(u["f_company"])}<input id="f-company" name="company" autocomplete="organization"></label>
  <label>{e(u["f_phone"])}<input id="f-phone" name="phone" type="tel" autocomplete="tel" required></label>
  <label>{e(u["f_email"])}<input id="f-email" name="email" type="email" autocomplete="email"></label>
  {topic}
  <label class="full">{e(u["f_msg"])}<textarea id="f-msg" name="message" rows="4" placeholder="{e(u["f_msg_ph"])}"></textarea></label>
  <div class="full frow"><button class="btn" type="submit">{e(u["f_send"])}</button><p class="muted small">{e(BANNER[lang]["f_consent"]).replace("{link}", f'<a href="{url(lang, "privacy/")}">{e(BANNER[lang]["f_link"])}</a>')}</p></div>
  <p class="full fstatus" id="f-status" role="status" aria-live="polite"></p>
</form>'''


HERO_SVG = '''<svg class="hero-art" viewBox="0 0 640 560" role="img" aria-labelledby="ha-t">
<title id="ha-t">{title}</title>
<defs>
 <linearGradient id="g-steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f6ff"/><stop offset=".55" stop-color="#b9c6f3"/><stop offset="1" stop-color="#6d82d8"/></linearGradient>
 <linearGradient id="g-plate" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff8a55"/><stop offset="1" stop-color="#d93b0b"/></linearGradient>
 <linearGradient id="g-imp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a3fa8"/><stop offset="1" stop-color="#0a1450"/></linearGradient>
 <linearGradient id="g-cham" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#26357f"/><stop offset="1" stop-color="#0b1340"/></linearGradient>
 <pattern id="p-anilox" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(60)"><rect width="8" height="8" fill="#dfe6ff"/><circle cx="4" cy="4" r="2.5" fill="#7d91dc"/></pattern>
 <pattern id="p-relief" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" fill="#ffffff" fill-opacity=".35"/></pattern>
 <radialGradient id="g-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#3f6bff" stop-opacity=".55"/><stop offset="1" stop-color="#3f6bff" stop-opacity="0"/></radialGradient>
</defs>
<circle cx="330" cy="300" r="270" fill="url(#g-glow)"/>
<!-- floor shadows -->
<ellipse cx="330" cy="410" rx="120" ry="14" fill="#000" opacity=".25"/>
<!-- ink chamber -->
<g><path d="M62 112 L150 82 L180 146 L92 176 Z" fill="url(#g-cham)"/><path d="M62 112 L150 82 L154 90 L66 120Z" fill="#4a5fc4"/><path d="M92 176 L180 146 L174 158 L98 184 Z" fill="#ff5a1f"/></g>
<!-- anilox, turns -->
<g class="spin r"><circle cx="200" cy="200" r="64" fill="url(#p-anilox)"/><path d="M146 172 A64 64 0 0 1 240 152" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="6" stroke-linecap="round"/></g>
<circle cx="200" cy="200" r="64" fill="none" stroke="#fff" stroke-width="3"/>
<circle cx="200" cy="200" r="12" fill="#0b1340"/><circle cx="200" cy="200" r="4" fill="#9fb3ff"/>
<!-- plate cylinder, turns -->
<g class="spin">
 <circle cx="328" cy="300" r="100" fill="url(#g-steel)"/>
 <path d="M240 252 A100 100 0 0 1 416 252 L404 259 A88 88 0 0 0 252 259 Z" fill="url(#g-plate)"/>
 <path d="M416 348 A100 100 0 0 1 240 348 L252 341 A88 88 0 0 0 404 341 Z" fill="url(#g-plate)"/>
 <path d="M240 252 A100 100 0 0 1 416 252 L404 259 A88 88 0 0 0 252 259 Z" fill="url(#p-relief)"/>
 <path d="M416 348 A100 100 0 0 1 240 348 L252 341 A88 88 0 0 0 404 341 Z" fill="url(#p-relief)"/>
</g>
<path d="M248 236 A100 100 0 0 1 382 214" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="7" stroke-linecap="round"/>
<circle cx="328" cy="300" r="26" fill="#0b1340"/><circle cx="328" cy="300" r="9" fill="#9fb3ff"/>
<!-- impression cylinder -->
<g class="spin r slow"><circle cx="480" cy="430" r="86" fill="url(#g-imp)"/><path d="M420 380 A86 86 0 0 1 534 368" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="8" stroke-linecap="round"/></g>
<circle cx="480" cy="430" r="86" fill="none" stroke="#7d91dc" stroke-opacity=".6" stroke-width="2"/>
<circle cx="480" cy="430" r="18" fill="#1240e0"/>
<!-- web of film with moving print -->
<path d="M640 344 L462 344 Q414 346 398 376 L300 560" fill="none" stroke="#ffffff" stroke-width="12"/>
<path class="flow" d="M640 344 L462 344 Q414 346 398 376 L300 560" fill="none" stroke="#ff5a1f" stroke-width="8" stroke-dasharray="26 18 10 30"/>
<path class="flow" d="M640 344 L462 344 Q414 346 398 376 L300 560" fill="none" stroke="#1240e0" stroke-width="8" stroke-dasharray="0 44 14 26" opacity=".9"/>
<!-- labels -->
<g font-family="'Albert Sans','Noto Sans Georgian',sans-serif" font-size="14" font-weight="600" fill="#ffffff">
 <g><path d="M120 96 L96 50 H30" stroke="#9fb3ff" fill="none"/><circle cx="120" cy="96" r="4" fill="#ff5a1f"/><text x="30" y="40">{l_ink}</text></g>
 <g><path d="M250 162 L300 104 H430" stroke="#9fb3ff" fill="none"/><circle cx="250" cy="162" r="4" fill="#ff5a1f"/><text x="306" y="94">{l_anilox}</text></g>
 <g><path d="M412 258 L446 206 H610" stroke="#9fb3ff" fill="none"/><circle cx="412" cy="258" r="4" fill="#ff5a1f"/><text x="450" y="196">{l_plate}</text></g>
 <g><path d="M420 488 L340 520 H190" stroke="#9fb3ff" fill="none"/><circle cx="420" cy="488" r="4" fill="#ff5a1f"/><text x="110" y="514">{l_imp}</text></g>
 <text x="560" y="330" font-size="12" fill="#c6d0f7">{l_web}</text>
</g>
</svg>'''


def chip(p, lang, note):
    t = tx(p, lang)
    return f'''<a class="chip" href="{url(lang, "products/" + p["slug"] + "/")}"><span class="chimg">{pimg(p, lang)}</span><span><b>{e(p["sku"])}</b><small>{e(note)}</small></span></a>'''


def bento(lang):
    u = UI[lang]
    order = sorted(CATS, key=lambda c: -len(BYCAT[c['id']]))
    size = {}
    for i, c in enumerate(order):
        size[c['id']] = 'big' if i < 2 else 'mid' if i < 5 else 'sm'
    tiles = []
    for c in order:
        s = size[c['id']]
        t = tx(c, lang)
        imgs = [p for p in BYCAT[c['id']] if p.get('image')][:3 if s == 'big' else 2 if s == 'mid' else 0]
        pics = ''.join(f'<span class="bimg">{pimg(p, lang)}</span>' for p in imgs)
        art = f'<div class="bpics n{len(imgs)}">{pics}</div>' if imgs else icon(c['id'], 'ic bic')
        tiles.append(f'''<a class="tile {s}" href="{url(lang, "catalog/" + c["id"] + "/")}">
  {art}
  <div class="tcap"><span class="tn">{len(BYCAT[c["id"]])} {e(u["items"])}</span><h3>{e(t["label"])}</h3><p>{e(t["desc"])}</p></div>
  <span class="tarrow" aria-hidden="true">→</span>
</a>''')
    tiles.append(f'''<a class="tile sm ask" href="{url(lang, 'contacts/')}#quote"><div class="tcap"><h3>{e(u["need_help_h"])}</h3><p>{e(u["need_help_short"])}</p></div><span class="tarrow" aria-hidden="true">→</span></a>''')
    return '<div class="bento">' + ''.join(tiles) + '</div>'


def flow(lang):
    u = UI[lang]
    out = []
    for i, (h, t, cats) in enumerate(u['flow']):
        links = ''.join(f'<a href="{url(lang, "catalog/" + c + "/")}">{e(tx(next(x for x in CATS if x["id"] == c), lang)["label"])}</a>' for c in cats if c in BYCAT and BYCAT[c])
        out.append(f'<li><span class="fnum">{i + 1:02d}</span>{icon(cats[0], "ic fic")}<h3>{e(h)}</h3><p>{e(t)}</p><div class="flinks">{links}</div></li>')
    return '<ol class="flow">' + ''.join(out) + '</ol>'


def page_home(lang):
    u = UI[lang]
    byid = {p['id']: p for p in PRODS}
    feat = ''.join(card(byid[i], lang) for i in CONFIG['featured'] if i in byid)
    steps = ''.join(f'<li><b>{i + 1}</b><h3>{e(h)}</h3><p>{e(t)}</p></li>' for i, (h, t) in enumerate(u['steps']))
    brands = ''.join(f'<li>{e(b)}</li>' for b in CONFIG['brands'])
    art = HERO_SVG.format(title=e(u['hero_art']), l_ink=e(u['l_ink']), l_anilox=e(u['l_anilox']), l_plate=e(u['l_plate']), l_imp=e(u['l_imp']), l_web=e(u['l_web']))
    figs = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in [(str(len(PRODS)), u['fig_products']), (str(len(CATS)), u['fig_cats']), (str(len(CONFIG['brands'])), u['fig_brands'])])
    chips = chip(byid[11], lang, u['chip1']) + chip(byid[2], lang, u['chip2'])
    body = f'''
<section class="hero">
  <div class="hero-in wrap">
    <div class="htext">
      <p class="kicker"><i></i>{e(u["hero_kicker"])}</p>
      <h1>{e(u["hero_h1"])}</h1>
      <p class="hlead">{e(u["hero_lead"])}</p>
      <div class="btns"><a class="btn hot" href="{url(lang, 'catalog/')}">{e(u["cta_catalog"])} <span aria-hidden="true">→</span></a><a class="btn ghost" href="{url(lang, 'contacts/')}#quote">{e(u["cta_quote"])}</a></div>
      <div class="figs">{figs}</div>
    </div>
    <div class="hart">{art}<div class="chips">{chips}</div></div>
  </div>
  <div class="marquee" aria-label="{e(u["brands_h"])}"><ul>{brands}</ul><ul aria-hidden="true">{brands}</ul></div>
</section>
<section class="band">
  <div class="wrap">
    <div class="shead"><div><p class="eyebrow">{e(u["flow_kicker"])}</p><h2>{e(u["flow_h"])}</h2></div><p class="sside">{e(u["flow_p"])}</p></div>
    {flow(lang)}
  </div>
</section>
<section class="band pale">
  <div class="wrap">
    <div class="shead"><div><p class="eyebrow">{e(u["nav_catalog"])}</p><h2>{e(u["home_cats_h"])}</h2></div><a class="more" href="{url(lang, 'catalog/')}">{e(u["all_products"])} →</a></div>
    {bento(lang)}
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="shead"><div><p class="eyebrow">{e(u["feat_kicker"])}</p><h2>{e(u["feat_h"])}</h2></div><a class="more" href="{url(lang, 'catalog/')}">{e(u["all_products"])} →</a></div>
    <div class="cards">{feat}</div>
  </div>
</section>
<section class="band calm">
  <div class="wrap">
    <div class="shead"><div><p class="eyebrow">{e(u["steps_kicker"])}</p><h2>{e(u["steps_h"])}</h2></div><p class="sside">{e(u["brands_p"])}</p></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>
<section class="band blue qband" id="quote">
  <div class="wrap qgrid"><div><p class="eyebrow">{e(u["quote_kicker"])}</p><h2>{e(u["quote_h"])}</h2><p>{e(u["quote_p"])}</p><a class="qphone" href="tel:{CONFIG["phone_tel"]}">{e(CONFIG["phone"])}</a></div>{form(lang)}</div>
</section>'''
    return head(lang, 'Flexible', u['meta_home'], '') + header(lang, '', 'home') + body + footer(lang)


def page_catalog(lang, cat=None):
    u = UI[lang]
    path = 'catalog/' + (cat['id'] + '/' if cat else '')
    items = BYCAT[cat['id']] if cat else sorted(PRODS, key=lambda p: (CATORDER.index(p['cat']), p['id']))
    side = f'<a href="{url(lang, "catalog/")}"{" aria-current=page" if not cat else ""}>{e(u["all_products"])}<span>{len(PRODS)}</span></a>'
    side += ''.join(f'<a href="{url(lang, "catalog/" + c["id"] + "/")}"{" aria-current=page" if cat and c["id"] == cat["id"] else ""}>{e(tx(c, lang)["label"])}<span>{len(BYCAT[c["id"]])}</span></a>' for c in CATS)
    title = tx(cat, lang)['label'] if cat else u['nav_catalog']
    lead = tx(cat, lang)['desc'] if cat else u['catalog_lead']
    cr = [(url(lang, 'catalog/'), u['nav_catalog']), (None, title)] if cat else [(None, u['nav_catalog'])]
    cards = ''.join(card(p, lang) for p in items)
    body = f'''
<section class="band phead">
  <div class="wrap">{crumbs(lang, cr)}<h1>{e(title)}</h1><p class="lead">{e(lead)}</p></div>
</section>
<section class="band cat-wrap">
  <div class="wrap cgrid">
    <aside class="side" aria-label="{e(u["sections"])}">{side}</aside>
    <div>
      <div class="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15 15 L21 21" stroke="currentColor" stroke-width="2"/></svg><input id="q" type="search" placeholder="{e(u["search_ph"])}" aria-label="{e(u["search_ph"])}" autocomplete="off"><span id="qn" class="muted small">{len(items)}</span></div>
      <div class="cards" id="cards">{cards}</div>
      <p class="empty muted" id="empty" hidden>{e(u["nothing"])}</p>
    </div>
  </div>
</section>
<section class="band blue">
  <div class="wrap cta"><div><h2>{e(u["need_help_h"])}</h2><p>{e(u["need_help_p"])}</p></div><a class="btn inv" href="{url(lang, 'contacts/')}#quote">{e(u["cta_quote"])}</a></div>
</section>'''
    desc = f'{title}: {lead}'
    return head(lang, title, desc, path) + header(lang, path, 'catalog') + body + footer(lang)


def page_product(lang, p):
    u = UI[lang]
    t = tx(p, lang)
    cat = next(c for c in CATS if c['id'] == p['cat'])
    path = f'products/{p["slug"]}/'
    desc = ''.join(f'<p>{e(x)}</p>' for x in t['desc'])
    pros = ''.join(f'<li>{e(x)}</li>' for x in t['pros'])
    specs = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in t['specs'])
    rel = [x for x in BYCAT[p['cat']] if x['id'] != p['id']][:4]
    related = f'<section class="band pale"><div class="wrap"><div class="shead"><h2>{e(u["related_h"])}</h2><a class="more" href="{url(lang, "catalog/" + cat["id"] + "/")}">{e(tx(cat, lang)["label"])} →</a></div><div class="cards">{"".join(card(x, lang) for x in rel)}</div></div></section>' if rel else ''
    ld = {"@context": "https://schema.org", "@type": "Product", "name": t['name'], "sku": p['sku'], "description": t['summary'],
          "category": tx(cat, lang)['label'], "url": f'{SITE}{PREFIX[lang]}{path}',
          "brand": {"@type": "Organization", "name": next((b for a, b in p['en']['specs'] if a.lower().startswith('manufact')), 'Flexible').split(',')[0]}}
    if p.get('image'):
        ld['image'] = SITE + p['image']
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    if p.get('image'):
        extra += f'<meta property="og:image" content="{SITE}{p["image"]}">'
    body = f'''
<section class="band phead slim">
  <div class="wrap">{crumbs(lang, [(url(lang, 'catalog/'), u['nav_catalog']), (url(lang, 'catalog/' + cat['id'] + '/'), tx(cat, lang)['label']), (None, p['sku'])])}</div>
</section>
<section class="band prod">
  <div class="wrap pgrid">
    <div class="pmedia">{pimg(p, lang, 'pbig')}</div>
    <div class="pinfo">
      <p class="sku">{e(tx(cat, lang)["label"])} · {e(p["sku"])}</p>
      <h1>{e(t["name"])}</h1>
      <p class="lead">{e(t["summary"])}</p>
      <div class="btns"><a class="btn" href="#quote">{e(u["cta_price"])}</a><a class="btn line" href="{CONFIG["whatsapp"]}" rel="noopener" target="_blank">{e(u["cta_whatsapp"])}</a></div>
      {f'<h2 class="h3">{e(u["specs_h"])}</h2><div class="scroll"><table class="specs">{specs}</table></div>' if specs else ''}
    </div>
  </div>
  <div class="wrap pdesc">
    <div><h2 class="h3">{e(u["desc_h"])}</h2>{desc}</div>
    {f'<div><h2 class="h3">{e(u["pros_h"])}</h2><ul class="pros">{pros}</ul></div>' if pros else ''}
  </div>
</section>
{related}
<section class="band blue" id="quote">
  <div class="wrap qgrid"><div><h2>{e(u["price_h"])}</h2><p>{e(u["price_p"])}</p><p class="qprod">{e(t["name"])}</p></div>{form(lang, t["name"] + " (" + p["sku"] + ")")}</div>
</section>'''
    return head(lang, t['name'], t['summary'], path, extra) + header(lang, path, 'catalog') + body + footer(lang)


def page_about(lang):
    u = UI[lang]
    vals = ''.join(f'<li><h3>{e(h)}</h3><p>{e(t)}</p></li>' for h, t in u['about_vals'])
    paras = ''.join(f'<p>{e(x)}</p>' for x in u['about_text'])
    cats = ''.join(f'<li><a href="{url(lang, "catalog/" + c["id"] + "/")}">{icon(c["id"], "ic sm")}{e(tx(c, lang)["label"])}</a></li>' for c in CATS)
    body = f'''
<section class="band phead">
  <div class="wrap">{crumbs(lang, [(None, u["nav_about"])])}<h1>{e(u["about_h1"])}</h1><p class="lead">{e(u["about_lead"])}</p></div>
</section>
<section class="band">
  <div class="wrap agrid"><div class="prose">{paras}</div><div><h2 class="h3">{e(u["about_range"])}</h2><ul class="alist">{cats}</ul></div></div>
</section>
<section class="band pale">
  <div class="wrap"><div class="shead"><h2>{e(u["about_vals_h"])}</h2></div><ul class="vals">{vals}</ul></div>
</section>
<section class="band">
  <div class="wrap"><div class="shead"><h2>{e(u["details_h"])}</h2></div>{details(lang)}</div>
</section>
<section class="band blue">
  <div class="wrap cta"><div><h2>{e(u["need_help_h"])}</h2><p>{e(u["need_help_p"])}</p></div><a class="btn inv" href="{url(lang, 'contacts/')}#quote">{e(u["cta_quote"])}</a></div>
</section>'''
    return head(lang, u['nav_about'], u['about_lead'], 'about/') + header(lang, 'about/', 'about') + body + footer(lang)


def details(lang):
    u = UI[lang]
    rows = [(u['d_name'], u['company_legal']), (u['id_label'], CONFIG['company_id']), (u['d_form'], u['d_form_v']),
            (u['d_reg'], CONFIG['reg_date']), (u['d_addr'], u['legal_address']), (u['d_dir'], u['director'])]
    return '<div class="scroll"><table class="specs det">' + ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in rows) + '</table></div>'


def page_contacts(lang):
    u = UI[lang]
    maps = 'https://www.google.com/maps/search/?api=1&query=' + CONFIG['maps_query']
    body = f'''
<section class="band phead">
  <div class="wrap">{crumbs(lang, [(None, u["nav_contacts"])])}<h1>{e(u["nav_contacts"])}</h1><p class="lead">{e(u["contacts_lead"])}</p></div>
</section>
<section class="band">
  <div class="wrap kgrid">
    <div class="kcard"><h2 class="h3">{e(u["k_phone"])}</h2><a class="big" href="tel:{CONFIG["phone_tel"]}">{e(CONFIG["phone"])}</a><a class="link" href="{CONFIG["whatsapp"]}" rel="noopener" target="_blank">WhatsApp →</a></div>
    <div class="kcard"><h2 class="h3">Email</h2><a class="big" href="mailto:{CONFIG["email"]}">{e(CONFIG["email"])}</a><span class="muted small">{e(u["k_reply"])}</span></div>
    <div class="kcard"><h2 class="h3">{e(u["k_addr"])}</h2><p class="big sm">{e(u["address"])}</p><a class="link" href="{maps}" rel="noopener" target="_blank">{e(u["k_map"])} →</a></div>
    <div class="kcard"><h2 class="h3">{e(u["k_hours"])}</h2><p class="big sm">{e(u["hours"])}</p></div>
  </div>
</section>
<section class="band blue" id="quote">
  <div class="wrap qgrid"><div><h2>{e(u["quote_h"])}</h2><p>{e(u["quote_p"])}</p></div>{form(lang)}</div>
</section>
<section class="band">
  <div class="wrap"><div class="shead"><h2>{e(u["details_h"])}</h2></div>{details(lang)}</div>
</section>'''
    return head(lang, u['nav_contacts'], u['contacts_lead'], 'contacts/') + header(lang, 'contacts/', 'contacts') + body + footer(lang)


def page_sitemap(lang):
    u = UI[lang]
    li = lambda href, text: f'<li><a href="{href}">{e(text)}</a></li>'
    main = ''.join([li(url(lang), u['nav_home']), li(url(lang, 'catalog/'), u['nav_catalog']), li(url(lang, 'about/'), u['nav_about']), li(url(lang, 'contacts/'), u['nav_contacts'])])
    other = PREFIX['ka' if lang == 'en' else 'en']
    groups = ''
    for c in CATS:
        items = ''.join(li(url(lang, 'products/' + p['slug'] + '/'), tx(p, lang)['name']) for p in PRODS if p['cat'] == c['id'])
        groups += f'<div class="smcat"><h2 class="h3"><a href="{url(lang, "catalog/" + c["id"] + "/")}">{icon(c["id"], "ic sm")}{e(tx(c, lang)["label"])}</a></h2><ul>{items}</ul></div>'
    body = f'''
<section class="band phead">
  <div class="wrap">{crumbs(lang, [(None, u["sm_h"])])}<h1>{e(u["sm_h"])}</h1><p class="lead">{e(u["sm_lead"])}</p></div>
</section>
<section class="band">
  <div class="wrap">
    <div class="smtop"><div><h2 class="h3">{e(u["sm_main"])}</h2><ul class="smmain">{main}</ul></div>
    <div><h2 class="h3">{e(u["sm_other"])}</h2><ul class="smmain"><li><a href="{BASE}{other}sitemap/">{e(UI['ka' if lang == 'en' else 'en']["sm_h"])}</a></li><li><a href="{BASE}/sitemap.xml">sitemap.xml</a></li></ul></div></div>
    <div class="smgrid">{groups}</div>
  </div>
</section>'''
    return head(lang, u['sm_h'], u['sm_lead'], 'sitemap/') + header(lang, 'sitemap/', '') + body + footer(lang)


def page_privacy(lang):
    u, P = UI[lang], PRIVACY[lang]
    email = f'<a href="mailto:{CONFIG["email"]}">{e(CONFIG["email"])}</a>'
    phone = f'<a href="tel:{CONFIG["phone_tel"]}">{e(CONFIG["phone"])}</a>'
    fill = lambda t: e(t.format(company=u['company_legal'], id=CONFIG['company_id'], address=u['legal_address'], site=SITE.split('//')[1],
                                email='\x00E', phone='\x00P', updated=UPDATED)).replace('\x00E', email).replace('\x00P', phone)
    head_row = ''.join(f'<th scope="col">{e(h)}</th>' for h in P['cookie_head'])
    rows = ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in P['cookies'])
    table = f'<div class="scroll"><table class="specs ctab"><thead><tr>{head_row}</tr></thead><tbody>{rows}</tbody></table></div>'
    out = ''
    for h, blocks in P['sections']:
        body = ''
        for b in blocks:
            if b == 'COOKIE_TABLE':
                body += table
            elif isinstance(b, list):
                body += '<ul>' + ''.join(f'<li>{fill(x)}</li>' for x in b) + '</ul>'
            else:
                body += f'<p>{fill(b)}</p>'
        out += f'<section><h2 class="h3">{e(h)}</h2>{body}</section>'
    body = f'''
<section class="band phead">
  <div class="wrap">{crumbs(lang, [(None, P["title"])])}<h1>{e(P["title"])}</h1><p class="lead">{fill(P["lead"])}</p></div>
</section>
<section class="band">
  <div class="wrap legal"><p class="upd">{e(P["updated"])}: <time datetime="{UPDATED}">{UPDATED}</time></p>{out}
  <p><button class="btn line ckopen" type="button">{e(BANNER[lang]["ck_link"])}</button></p></div>
</section>'''
    return head(lang, P['title'], fill(P['lead']), 'privacy/') + header(lang, 'privacy/', '') + body + footer(lang)


def cookie_banner(lang):
    b = BANNER[lang]
    cats = ''
    for k, t, d in b['ck_cats']:
        fixed = k == 'necessary'
        cats += (f'<label class="ckcat"><span><b>{e(t)}</b><small>{e(d)}</small></span>'
                 f'<input type="checkbox" name="{k}"{" checked disabled" if fixed else ""}><i class="sw" aria-hidden="true"></i></label>')
    return f'''<div class="ck" id="ck" role="dialog" aria-labelledby="ck-h" aria-live="polite" hidden>
  <div class="ckin">
    <h2 id="ck-h">{e(b["ck_h"])}</h2>
    <p>{e(b["ck_p"])} <a href="{url(lang, 'privacy/')}">{e(b["ck_more"])}</a></p>
    <form class="ckset" id="ckset" hidden>{cats}</form>
    <div class="ckbtns">
      <button class="btn sm" type="button" data-ck="all">{e(b["ck_all"])}</button>
      <button class="btn sm line" type="button" data-ck="nec">{e(b["ck_nec"])}</button>
      <button class="btn sm line" type="button" data-ck="set" aria-controls="ckset" aria-expanded="false">{e(b["ck_set"])}</button>
      <button class="btn sm" type="button" data-ck="save" hidden>{e(b["ck_save"])}</button>
    </div>
  </div>
</div>'''


def page_404():
    lang = 'en'
    blocks = ''.join(f'<div><h1>{e(UI[l]["nf_h"])}</h1><p class="lead">{e(UI[l]["nf_p"])}</p><a class="btn inv" href="{url(l, "catalog/")}">{e(UI[l]["cta_catalog"])}</a></div>' for l in LANGS)
    return head(lang, '404', UI[lang]['nf_p'], '404.html', '<meta name="robots" content="noindex">') + header(lang, '', '') + f'<section class="band blue nf"><div class="wrap nfgrid">{blocks}</div></section>' + footer(lang)


# ------------------------------------------------------------------ write
def write(path, text):
    full = os.path.join(ROOT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    for l in ['ru', 'en', 'ka']:
        shutil.rmtree(os.path.join(ROOT, l), ignore_errors=True)
    for d in ['catalog', 'products', 'about', 'contacts', 'sitemap', 'privacy']:
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    urls = []
    for lang in LANGS:
        pre = PREFIX[lang]
        pages = {'': page_home(lang), 'catalog/': page_catalog(lang), 'about/': page_about(lang), 'contacts/': page_contacts(lang), 'sitemap/': page_sitemap(lang), 'privacy/': page_privacy(lang)}
        for c in CATS:
            pages[f'catalog/{c["id"]}/'] = page_catalog(lang, c)
        for p in PRODS:
            pages[f'products/{p["slug"]}/'] = page_product(lang, p)
        for path, text in pages.items():
            write(pre + path + 'index.html', text)
            urls.append((path, lang))
    write('/404.html', page_404())
    seen = sorted({p for p, _ in urls})
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in seen:
        for l in LANGS:
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{SITE}{PREFIX[a]}{p}"/>' for a in LANGS)
            sm.append(f'<url><loc>{SITE}{PREFIX[l]}{p}</loc><lastmod>{date.today()}</lastmod>{alts}</url>')
    sm.append('</urlset>')
    write('/sitemap.xml', '\n'.join(sm))
    write('/robots.txt', f'User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /404.html\n\nSitemap: {SITE}/sitemap.xml\n')
    missing = [(l, p['id']) for p in PRODS for l in LANGS if l not in p]
    print(f'{len(urls)} pages written; products without own translation (fall back to EN): {len(missing)}')


if __name__ == '__main__':
    main()
