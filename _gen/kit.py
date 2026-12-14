# Piezas reutilizables para las páginas
import json, os, html, math
from vsite import *  # noqa
E = html.escape
IMG = {}
for f, base in ((GEN + '/meta/img.json', '/img/'), (GEN + '/meta/img2.json', '/img/f/'), (GEN + '/meta/img3.json', '/img/p/')):
    if os.path.exists(f):
        for k, v in json.load(open(f)).items():
            kk = ('f-' + k) if base == '/img/f/' else k
            IMG[kk] = dict(v, src=base + k + '.jpg', key=kk)
UNS = {
 'u-cava': ('Maria Petersson', 'https://unsplash.com/photos/NvPDn6LmMUc'),
 'u-hotel': ('reisetopia', 'https://unsplash.com/photos/aI6Su7Mu9Ro'),
 'u-farmacia': ('Richard Bell', 'https://unsplash.com/photos/MR0LrKp5Myw'),
 'arros': ('Kaitlin Dowis', 'https://unsplash.com/photos/VjM2t7VH9Uo'),
}
for k, (a, u) in UNS.items():
    IMG[k] = dict(artist=a, page=u, lic='Unsplash', src=f'/img/{k}.jpg', key=k, title=k)
SITE = ROOT

def has(k):
    i = IMG.get(k)
    return bool(i) and os.path.exists(SITE + i['src'])

PH = {'es': 'Foto', 'ca': 'Foto', 'en': 'Photo'}
def credit(k, lang):
    i = IMG[k]
    return f'{PH[lang]}: <a href="{E(i["page"])}" rel="noopener">{E(i["artist"])}</a> ({E(i["lic"])})'

# Versión horizontal (foto entera con fondo difuminado) para tarjetas de fotos verticales
CARD_SRC = {'torreport': '/img/torreport-h.jpg'}

def img(k, alt, cls='', eager=False, card=False):
    i = IMG[k]
    src = CARD_SRC.get(k, i['src']) if card else i['src']
    return f'<img src="{src}" alt="{E(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"{" class=\"" + cls + "\"" if cls else ""}>'

def fig(k, alt, cap, lang):
    if not has(k): return ''
    return f'<figure>{img(k, alt)}<figcaption>{cap} · {credit(k, lang)}</figcaption></figure>'

def figs(lang, items, two=False):
    h = ''.join(fig(k, a, c, lang) for k, a, c in items if has(k))
    return f'<div class="vf-figs{" vf-figs--2" if two else ""}">{h}</div>' if h else ''

def band(inner, soft=False, cls=''):
    return f'<section class="wp-block-group alignfull ssi-band{" ssi-soft" if soft else ""} {cls}"><div class="wp-block-group ssi-in">{inner}</div></section>'

def crumbs(lang, items):
    h = f'<a href="{U("home", lang)}">{ui("home", lang)}</a>'
    for i, (t, u) in enumerate(items):
        h += ' <span aria-hidden="true">/</span> '
        h += f'<span aria-current="page">{E(t)}</span>' if u is None else f'<a href="{u}">{E(t)}</a>'
    return f'<nav class="ssi-crumbs" aria-label="Ruta">{h}</nav>'

def pagehead(lang, cr, eyebrow, h1, lead, photo=None, alt='', chips=None):
    ph = ''
    if photo and has(photo):
        ph = f'<figure class="ssi-pagephoto">{img(photo, alt, eager=True)}</figure><p class="vf-src" style="margin:-6px 0 10px">{credit(photo, lang)}</p>'
    ch = ''
    if chips:
        ch = '<div class="wp-block-buttons ssi-chips ssi-chips--row ssi-toc">' + ''.join(f'<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="{u}">{E(t)}</a></div>' for t, u in chips) + '</div>'
    return f'''<section class="wp-block-group alignfull ssi-band ssi-soft ssi-pagehead"><div class="wp-block-group ssi-in">{crumbs(lang, cr)}
<p class="ssi-eyebrow">{E(eyebrow)}</p><h1 class="wp-block-heading ssi-h1 ssi-h1--page">{E(h1)}</h1><p class="ssi-lead">{lead}</p>{ph}{ch}</div></section>'''

def tiles(items, four=False):
    h = ''
    for k, t, u, p in items:
        tt = f'<a href="{u}">{t}</a>' if u else t
        h += f'<div class="wp-block-group ssi-tile"><p class="ssi-kicker">{k}</p><h3 class="wp-block-heading">{tt}</h3><p>{p}</p></div>'
    return f'<div class="wp-block-group ssi-tiles{" ssi-tiles--4" if four else ""}">{h}</div>'

def h2(t, id=None, sm=True):
    return f'<h2{" id=\"" + id + "\"" if id else ""} class="wp-block-heading ssi-h2{" ssi-h2--sm" if sm else ""}">{t}</h2>'

def sights(lang, items):
    h = ''
    for k, t, meta, p, u in items:
        im = img(k, t, card=True) if has(k) else ''
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if has(k) else ''
        tt = f'<a href="{u}">{t}</a>' if u else t
        h += f'<article class="vf-sight">{im}<div class="vf-sight__b"><h3>{tt}</h3><p class="vf-meta">{meta}</p><p>{p}</p></div>{cr}</article>'
    return f'<div class="vf-sights">{h}</div>'

def info(items):
    return '<div class="vf-info">' + ''.join(f'<div><h3>{t}</h3>{"".join("<p>" + x + "</p>" for x in ps)}</div>' for t, *ps in items) + '</div>'

def tel(n):
    d = n.replace(' ', '')
    if d.startswith('+34'): d = d[3:]
    pretty = f'{d[0:2]} {d[2:5]} {d[5:7]} {d[7:9]}' if len(d) == 9 and d[0] in '89' else (f'{d[0:3]} {d[3:5]} {d[5:7]} {d[7:9]}' if len(d) == 9 else d)
    return f'<a href="tel:+34{d}">{pretty}</a>', pretty

def more_link(t, u):
    return f'<p class="ssi-more"><a href="{u}">{t} →</a></p>'
