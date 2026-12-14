# Secciones «PortAventura» y «Planifica tu viaje»: páginas guía generadas a partir de datos (pa_data.py, plan_data.py)
import math
from kit import *  # noqa
from fichas import F, listing, subs_of
from vsite import R, LI

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

HUBS = {
    'pa': {'slug': ('portaventura', 'portaventura', 'portaventura'),
           'name': ('PortAventura', 'PortAventura', 'PortAventura')},
    'plan': {'slug': ('planifica-tu-viaje', 'planifica-el-teu-viatge', 'plan-your-trip'),
             'name': ('Planifica tu viaje', 'Planifica el teu viatge', 'Plan your trip')},
}
for k, h in HUBS.items():
    R[k] = h['slug']

def GU(g, lang):
    return U(g['hub'], lang) + g['slug'][LI[lang]] + '/'

import re as _re
def _txt(x, lang):
    t = L3(x, lang)
    def rep(m):
        kind, key = m.group(1), m.group(2)
        if kind == 'U': return U(key, lang)
        if kind == 'S':
            from content4 import sight_url
            from sights import SIGHTS
            return sight_url(next(s for s in SIGHTS if s['key'] == key), lang)
        if kind == 'G': return GU(next(g for g in GUIDES if g['key'] == key), lang)
        if kind == 'B':
            from content5 import BARRIS, barri_url
            return barri_url(next(b for b in BARRIS if b.get('key') == key), lang)
        return m.group(0)
    return _re.sub(r'\{([USGB]):(\w+)\}', rep, t)

def block(b, lang):
    """b: (es,ca,en) párrafo · ('ul', [..]) lista · ('ol', [..]) pasos · ('tip', (es,ca,en)) aviso"""
    if isinstance(b, tuple) and len(b) == 2 and b[0] in ('ul', 'ol'):
        tag = b[0]
        return f'<{tag}>' + ''.join(f'<li>{_txt(i, lang)}</li>' for i in b[1]) + f'</{tag}>'
    if isinstance(b, tuple) and len(b) == 2 and b[0] == 'tip':
        return f'<p class="vf-tip" style="background:#FFF6E5;border-left:4px solid #F2A541;padding:12px 16px;border-radius:8px">{_txt(b[1], lang)}</p>'
    return f'<p>{_txt(b, lang)}</p>'

OFFICIAL_NOTE = ('Horarios, precios, restricciones de altura y disponibilidad cambian cada temporada: confírmalos siempre en la fuente oficial antes de viajar.',
                 'Horaris, preus, restriccions d\'alçada i disponibilitat canvien cada temporada: confirma-ho sempre a la font oficial abans de viatjar.',
                 'Opening times, prices, height restrictions and availability change every season: always check the official source before you travel.')

def _dist(x, ll):
    return math.hypot((x['lat'] - ll[0]) * 111, (x['lon'] - ll[1]) * 84)

PA_LL = (41.0879, 1.1574)
def extra(name, lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    if name == 'pa_hotels':
        xs = [x for x in F if x['sub'] == 'hotel' and 'portaventura' in x['name'].lower()]
        return h2(T_('Hoteles del resort en el directorio', 'Hotels del resort al directori', 'Resort hotels in the directory')) + listing(lang, xs, None, cta=False, show_zone=False)
    if name == 'pa_near':
        xs = sorted([x for x in F if x['sub'] in ('hotel', 'hostal') and 'portaventura' not in x['name'].lower() and _dist(x, PA_LL) < 2.5], key=lambda x: _dist(x, PA_LL))[:30]
        return h2(T_('Hoteles a menos de 2,5 km del resort', 'Hotels a menys de 2,5 km del resort', 'Hotels within 2.5 km of the resort')) + listing(lang, xs, None, cta=False)
    if name == 'pa_rest':
        xs = sorted([x for x in F if x['sec'] == 'comer' and _dist(x, PA_LL) < 1.6], key=lambda x: -(x.get('votes') or 0))[:30]
        return h2(T_('Restaurantes cerca de PortAventura', 'Restaurants a prop de PortAventura', 'Restaurants near PortAventura')) + listing(lang, xs, subs_of('comer'), cta=False)
    if name == 'sea_rest':
        keys = ('jaume i', 'miramar', 'pau casals', 'passeig de la mar', 'platja', 'cala ', 'llevant', 'ponent', 'passeig marítim', 'passeig maritim', 'carles buïgas', 'carles buigas')
        xs = [x for x in F if x['sec'] == 'comer' and x['sub'] not in ('fast', 'cafe', 'fornpa') and any(k in x['street'].lower() for k in keys)]
        xs.sort(key=lambda x: -(x.get('votes') or 0))
        return h2(T_('Restaurantes en primera línea y paseos marítimos', 'Restaurants a primera línia i passejos marítims', 'Restaurants on the seafront promenades')) + listing(lang, xs, subs_of('comer'), cta=False)
    if name == 'vets':
        xs = [x for x in F if x['sub'] == 'vet']
        return h2(T_('Veterinarios', 'Veterinaris', 'Vets')) + listing(lang, xs, None, cta=False)
    if name == 'kids_oci':
        xs = sorted([x for x in F if x['sub'] == 'oci'], key=lambda x: -(x.get('votes') or 0))[:24]
        return h2(T_('Ocio y actividades en el directorio', 'Lleure i activitats al directori', 'Leisure and activities in the directory')) + listing(lang, xs, None, cta=False)
    if name == 'hotels_all':
        xs = sorted([x for x in F if x['sub'] in ('hotel', 'hostal')], key=lambda x: -(x.get('votes') or 0))
        return h2(T_('Todos los hoteles, por zona', 'Tots els hotels, per zona', 'All hotels, by area')) + listing(lang, xs, None, cta=False)
    return ''

def guide_page(g, lang, siblings):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    H = HUBS[g['hub']]
    hubn = L3(H['name'], lang)
    head = pagehead(lang, [(hubn, U(g['hub'], lang)), (L3(g['nav'], lang), None)], hubn, L3(g['h1'], lang), _txt(g['lead'], lang),
                    g.get('photo'), L3(g.get('alt', g['h1']), lang),
                    chips=[(L3(s[0], lang), '#s' + str(i)) for i, s in enumerate(g['secs'])] if len(g['secs']) > 2 else None)
    body = ''
    for i, (t, blocks) in enumerate(g['secs']):
        body += h2(L3(t, lang), 's' + str(i)) + ''.join(block(b, lang) for b in blocks)
    m = head + band('<div class="vf-prose">' + body + '</div>')
    if g.get('extra'):
        m += band(extra(g['extra'], lang), soft=True)
    if g.get('links'):
        lk = '<ul class="vf-links">' + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{E(L3(t, lang))} ↗</a></li>' for t, u in g['links']) + '</ul>'
        m += band('<div class="vf-prose">' + h2(T_('Fuentes oficiales', 'Fonts oficials', 'Official sources')) + lk + block(('tip', OFFICIAL_NOTE), lang) + '</div>')
    rel = [s for s in siblings if s is not g]
    see = ''.join(f'<li><a href="{u}">{E(t)}</a></li>' for t, u in [(L3(H['name'], lang), U(g['hub'], lang))] + [(L3(s['nav'], lang), GU(s, lang)) for s in rel])
    m += band('<div class="vf-prose">' + h2(T_('Más en esta sección', 'Més en aquesta secció', 'More in this section')) + f'<ul class="vf-links" style="columns:2;column-gap:28px">{see}</ul></div>', soft=True)
    return (L3(g['title'], lang) + ' | Salou Sí', L3(g['desc'], lang), m, g['hub'])

def hub_page(hub, items, lang, intro):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    H = HUBS[hub]
    n = L3(H['name'], lang)
    head = pagehead(lang, [(n, None)], n, L3(intro['h1'], lang), _txt(intro['lead'], lang), intro.get('photo'), L3(intro.get('alt', intro['h1']), lang))
    groups = intro['groups']
    m = head
    for gi, (gt, keys) in enumerate(groups):
        ts = [(L3(g['kick'], lang), E(L3(g['nav'], lang)), GU(g, lang), _txt(g['desc'], lang)) for k in keys for g in items if g['key'] == k]
        m += band(h2(L3(gt, lang)) + tiles(ts), soft=gi % 2 == 1)
    if intro.get('secs'):
        body = ''.join(h2(L3(t, lang)) + ''.join(block(b, lang) for b in bl) for t, bl in intro['secs'])
        m += band('<div class="vf-prose">' + body + '</div>')
    if intro.get('links'):
        lk = '<ul class="vf-links">' + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{E(L3(t, lang))} ↗</a></li>' for t, u in intro['links']) + '</ul>'
        m += band('<div class="vf-prose">' + h2(T_('Fuentes oficiales', 'Fonts oficials', 'Official sources')) + lk + block(('tip', OFFICIAL_NOTE), lang) + '</div>', soft=True)
    return (L3(intro['title'], lang) + ' | Salou Sí', L3(intro['desc'], lang), m, hub)

from pa_data import PA, PA_HUB
from plan_data import PLAN, PLAN_HUB
for g in PA: g['hub'] = 'pa'
for g in PLAN: g['hub'] = 'plan'
GUIDES = PA + PLAN

def pa_hub(lang): return hub_page('pa', PA, lang, PA_HUB)
def plan_hub(lang): return hub_page('plan', PLAN, lang, PLAN_HUB)
def guide(g, lang): return guide_page(g, lang, PA if g['hub'] == 'pa' else PLAN)


def home_bands(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    pick = lambda items, keys: [(L3(g['kick'], lang), E(L3(g['nav'], lang)), GU(g, lang), _txt(g['desc'], lang)) for k in keys for g in items if g['key'] == k]
    pa = band(h2(T_('PortAventura, a un paso de Salou', 'PortAventura, a tocar de Salou', 'PortAventura, right next to Salou'), 'portaventura', sm=False)
              + f'<p class="ssi-lead">{T_("Tres parques, seis hoteles temáticos, Halloween y Navidad: todo lo práctico para organizar la visita.", "Tres parcs, sis hotels temàtics, Halloween i Nadal: tot el que és pràctic per organitzar la visita.", "Three parks, six themed hotels, Halloween and Christmas: everything practical for planning your visit.")}</p>'
              + tiles(pick(PA, ['park', 'ferrari', 'caribe', 'hotels', 'train', 'kids', 'calendar', 'faq']), four=True)
              + more_link(T_('Toda la sección PortAventura', 'Tota la secció PortAventura', 'The full PortAventura section'), U('pa', lang)))
    pl = band(h2(T_('Planifica tu viaje a Salou', 'Planifica el teu viatge a Salou', 'Plan your trip to Salou'), 'planifica', sm=False)
              + tiles(pick(PLAN, ['day', 'three', 'pkids', 'rain', 'beaches', 'stay', 'bcn', 'reus']), four=True)
              + more_link(T_('Las 20 guías prácticas', 'Les 20 guies pràctiques', 'All 20 practical guides'), U('plan', lang)), soft=True)
    return pa + pl
