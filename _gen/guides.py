# Guías temáticas: Enoturismo, Planifica tu visita, Castells y tradiciones.
# Cada guía tiene una portada (hub) y páginas propias en ES/CA/EN.
# Texto con enlaces: [[r:clave|texto]] ruta, [[f:slug|texto]] ficha, [[s:clave|texto]] monumento,
# [[g:id|texto]] otra página de guía, [[x:https://...|texto]] enlace externo.
import re
from kit import *  # noqa
from fichas import F, listing
from content4 import SIGHTS, sight_url

def T3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

HUBS = {}   # clave -> dict(hub)
PAGES = {}  # id -> (hubkey, page)
FBY = {x['slug']: x for x in F}

def register(hubkey, hub, pages):
    hub['pages'] = pages
    HUBS[hubkey] = hub
    for pg in pages: PAGES[pg['id']] = (hubkey, pg)

def gurl(pid, lang):
    hk, pg = PAGES[pid]
    return U(hk, lang) + T3(pg['slug'], lang) + '/'

def _link(m, lang):
    k, key, txt = m.group(1), m.group(2), m.group(3)
    if k == 'r': u = U(key, lang)
    elif k == 'f':
        if key not in FBY: return txt
        u = UF(key, lang)
    elif k == 's':
        sg = next((s for s in SIGHTS if s['key'] == key), None)
        if not sg: return txt
        u = sight_url(sg, lang)
    elif k == 'g':
        if key not in PAGES: return txt
        u = gurl(key, lang)
    else:
        return f'<a href="{key}" rel="noopener" target="_blank">{txt}</a>'
    return f'<a href="{u}">{txt}</a>'

LK = re.compile(r'\[\[([rfsgx]):([^|\]]+)\|([^\]]+)\]\]')
def rich(t, lang):
    return LK.sub(lambda m: _link(m, lang), E(T3(t, lang)).replace('&#x27;', "'"))

def plain(t, lang):
    return LK.sub(lambda m: m.group(3), T3(t, lang))

L_ = {
 'esencial': ('Lo esencial', "L'essencial", 'At a glance'),
 'tips': ('Consejos prácticos', 'Consells pràctics', 'Practical tips'),
 'biz': ('Fichas relacionadas', 'Fitxes relacionades', 'Related listings'),
 'sights': ('Para ver cerca', 'Per veure a prop', 'Nearby sights'),
 'more': ('Más en esta guía', 'Més en aquesta guia', 'More in this guide'),
 'src': ('Fuentes', 'Fonts', 'Sources'),
 'check': ('Horarios, precios e idiomas cambian a menudo: confírmalos siempre en la web oficial antes de ir.',
           'Horaris, preus i idiomes canvien sovint: confirma-ho sempre al web oficial abans d\'anar-hi.',
           'Opening times, prices and languages change often: always check the official website before you go.'),
 'read': ('Leer', 'Llegir', 'Read'),
}

def _facts(pg, lang):
    if not pg.get('facts'): return ''
    dl = ''.join(f'<div><dt>{E(T3(a, lang))}</dt><dd>{rich(b, lang)}</dd></div>' for a, b in pg['facts'])
    return f'<aside class="vf-facts"><h2 class="ssi-h2 ssi-h2--sm">{T3(L_["esencial"], lang)}</h2><dl>{dl}</dl></aside>'

def _secs(pg, lang):
    h = ''
    for sec in pg.get('secs', []):
        hd, ps = sec[0], sec[1]
        if hd: h += h2(E(T3(hd, lang)))
        for p in ps:
            if isinstance(p, list):  # lista
                h += '<ul>' + ''.join(f'<li>{rich(i, lang)}</li>' for i in p) + '</ul>'
            else:
                h += f'<p>{rich(p, lang)}</p>'
    return h

def _tips(pg, lang):
    if not pg.get('tips'): return ''
    return (f'<div class="vf-tipbox"><h2 class="ssi-h2 ssi-h2--sm">{T3(L_["tips"], lang)}</h2><ul>' +
            ''.join(f'<li>{rich(t, lang)}</li>' for t in pg['tips']) + '</ul></div>')

def _cards(items, lang):
    return tiles([(E(T3(pg.get('kicker', hub_label), lang)), E(T3(pg['t'], lang)), gurl(pg['id'], lang), E(plain(pg['lead'], lang))) for pg, hub_label in items])

def guide_page(pid, lang):
    hk, pg = PAGES[pid]
    hub = HUBS[hk]
    hn = T3(hub['eyebrow'], lang)
    cr = ([(T3(hub['parent'][1], lang), U(hub['parent'][0], lang))] if hub.get('parent') else []) + [(hn, U(hk, lang)), (T3(pg['t'], lang), None)]
    head = pagehead(lang, cr, hn, T3(pg['h1'] if pg.get('h1') else pg['t'], lang), rich(pg['lead'], lang), pg.get('ph'), T3(pg['t'], lang))
    body = _secs(pg, lang) + _tips(pg, lang)
    if pg.get('check', hub.get('check')):
        body += f'<p class="vf-src">{T3(L_["check"], lang)}</p>'
    art = band(f'<div class="vf-sightpage">{_facts(pg, lang)}<div class="vf-sightpage__txt vf-prose">{body}</div></div>' if pg.get('facts') else f'<div class="vf-prose">{body}</div>')
    gal = ''
    if pg.get('photos'):
        gal = band(figs(lang, [(k, T3(c, lang), E(T3(c, lang))) for k, c in pg['photos'] if has(k)]), soft=True)
    bz = ''
    items = [FBY[s] for s in pg.get('biz', []) if s in FBY]
    if items:
        bz = band(h2(T3(pg.get('biz_h', L_['biz']), lang)) + listing(lang, items, None, page=24, show_zone=False, cta=False))
    sg = ''
    sl = [s for k in pg.get('sights', []) for s in SIGHTS if s['key'] == k]
    if sl:
        sg = band(h2(T3(L_['sights'], lang)) + tiles([(E(T3(s['kind'], lang)), E(T3(s['name'], lang)), sight_url(s, lang), E(T3(s['lead'], lang))[:180] + '…') for s in sl]), soft=True)
    src = ''
    if pg.get('src'):
        src = '<p class="vf-src">' + T3(L_['src'], lang) + ': ' + ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{E(n)}</a>' for n, u in pg['src']) + '</p>'
    sib = [p for p in hub['pages'] if p['id'] != pid]
    more = band(h2(T3(L_['more'], lang)) + _cards([(p, hub['eyebrow']) for p in sib[:6]], lang) +
                f'<p style="margin-top:14px"><a class="ssi-btn ssi-btn--ink" href="{U(hk, lang)}">{E(T3(hub["h1"], lang))} →</a></p>' + src)
    title = T3(pg.get('title', pg['t']), lang) + ' | Vilafranca Sí'
    ww = __import__('wwp').box(lang) if hk == 'enoturismo' else ''
    return title, plain(pg['lead'], lang)[:300], head + art + gal + bz + sg + ww + more, hub.get('active')

def hub_page(hk, lang):
    hub = HUBS[hk]
    cr = ([(T3(hub['parent'][1], lang), U(hub['parent'][0], lang))] if hub.get('parent') else []) + [(T3(hub['eyebrow'], lang), None)]
    head = pagehead(lang, cr, T3(hub['eyebrow'], lang), T3(hub['h1'], lang), rich(hub['lead'], lang), hub.get('ph'), T3(hub['h1'], lang))
    intro = band('<div class="vf-prose">' + ''.join(f'<p>{rich(p, lang)}</p>' for p in hub.get('intro', [])) + '</div>') if hub.get('intro') else ''
    groups = ''
    for g in hub.get('groups', [(None, [p['id'] for p in hub['pages']])]):
        gh, ids = g
        groups += (h2(E(T3(gh, lang))) if gh else '') + _cards([(PAGES[i][1], hub['eyebrow']) for i in ids], lang)
    body = band(groups, soft=True)
    extra = (hub['extra'](lang) if hub.get('extra') else '') + (__import__('wwp').box(lang) if hk == 'enoturismo' else '')
    return T3(hub['title'], lang) + ' | Vilafranca Sí', plain(hub['lead'], lang)[:300], head + intro + body + extra, hub.get('active')

def all_pages():
    for pid in PAGES: yield pid

import guides_eno  # noqa: E402,F401
import guides_castells  # noqa: E402,F401
import guides_plan  # noqa: E402,F401
