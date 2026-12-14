# Listados y fichas del directorio (ES/CA/EN)
import json, math, os, urllib.parse
from kit import *  # noqa
from vtypes import T
import data as D
import guias_red as GR
SUB = D.SUB
F = json.load(open(GEN + '/fichas.json', encoding='utf-8'))
F.sort(key=lambda x: x['name'].lower())
BY = {x['slug']: x for x in F}
C0 = (41.3463, 1.6997)

def km(a, b, c, d):
    r = 6371; p = math.pi / 180
    x = (d - b) * p * math.cos((a + c) / 2 * p); y = (c - a) * p
    return r * math.hypot(x, y)

ZONES = {  # clave -> (es, ca, en)
 'centro': ('Centro histórico', 'Centre històric', 'Old town'),
 'norte': ('Norte', 'Nord', 'North'),
 'sur': ('Sur y estación', 'Sud i estació', 'South & station'),
 'este': ('Este', 'Est', 'East'),
 'oeste': ('Oeste', 'Oest', 'West'),
 'fuera': ('Alrededores', 'Voltants', 'Surroundings'),
}
def zone(x):
    if not x['town'].startswith('Vilafranca'): return 'fuera'
    d = km(C0[0], C0[1], x['lat'], x['lon'])
    if d > 4: return 'fuera'
    if d < 0.45: return 'centro'
    dy = x['lat'] - C0[0]; dx = (x['lon'] - C0[1]) * math.cos(C0[0] * math.pi / 180)
    if abs(dy) >= abs(dx): return 'norte' if dy > 0 else 'sur'
    return 'este' if dx > 0 else 'oeste'
for x in F:
    x['z'] = zone(x); x['d'] = km(C0[0], C0[1], x['lat'], x['lon'])

def sublab(sub, lang): return SUB[sub][1 + LI[lang]]
def zonelab(x, lang):
    if x['z'] == 'fuera': return x['town']
    return ZONES[x['z']][LI[lang]]

def addr(x): return f"{x['street']}, {x['cp']} {x['town']}"
def gmaps(x): return f"https://www.google.com/maps?cid={x['cid']}"

PIN = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>'
PHO = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>'
L = {
 'call': ('Llamar', 'Trucar', 'Call'), 'see': ('Ver ficha', 'Veure fitxa', 'View listing'), 'gm': ('Ver en Google Maps', 'Veure a Google Maps', 'View on Google Maps'),
 'all': ('Todo', 'Tot', 'All'), 'n': ('%n establecimientos', '%n establiments', '%n places'), 'word': ('Nombre o palabra…', 'Nom o paraula…', 'Name or keyword…'),
 'search': ('Buscar', 'Cerca', 'Search'), 'zone': ('Zona', 'Zona', 'Area'), 'allz': ('Todas las zonas', 'Totes les zones', 'All areas'),
 'list': ('Lista', 'Llista', 'List'), 'map': ('Mapa', 'Mapa', 'Map'), 'more': ('Ver más', 'Veure\'n més', 'Show more'),
 'rate': ('%r ★ en Google (%v opiniones)', '%r ★ a Google (%v opinions)', '%r ★ on Google (%v reviews)'),
 'cta_h': ('¿Tienes un negocio en Vilafranca?', 'Tens un negoci a Vilafranca?', 'Do you run a business in Vilafranca?'),
 'cta_p': ('Añade o verifica tu ficha gratis: fotos, horarios y enlace a tu web.', 'Afegeix o verifica la teva fitxa gratis: fotos, horaris i enllaç al teu web.', 'Add or verify your free listing: photos, opening hours and a link to your website.'),
}
def l(k, lang): return L[k][LI[lang]]

def card(x, lang):
    a = addr(x)
    # El buscador suma este texto al visible de la tarjeta (nombre y dirección ya están ahí)
    s = ' '.join(dict.fromkeys([sublab(x['sub'], 'es'), sublab(x['sub'], 'ca'), sublab(x['sub'], 'en')] + x['cats']))
    ph = ''
    if x['tel']:
        tl, pretty = tel(x['tel'])
        ph = f'<p class="vf-i vf-i--t">{pretty}</p>'
        btn = f'<a class="vf-call" href="tel:{x["tel"]}">{l("call", lang)}</a>'
    else:
        btn = f'<a class="vf-call" href="{gmaps(x)}" rel="noopener nofollow" target="_blank">{l("gm", lang)}</a>'
    rt = ''
    if x['rating'] and x['votes'] >= 5:
        rt = f'<p class="vf-rate">' + l('rate', lang).replace('%r', fmt_r(x['rating'], lang)).replace('%v', fmt_n(x['votes'], lang)) + '</p>'
    tg = ' '.join([x['sub']] + WTAGS.get(x['slug'], []))
    return (f'<article class="vf-card" data-t="{tg}" data-z="{x["z"]}" data-la="{x["lat"]:.5f}" data-lo="{x["lon"]:.5f}" data-k="{E(sublab(x["sub"], lang))}" data-s="{E(s)}">'
            f'<div class="vf-card__b"><h3><a href="{UF(x["slug"], lang)}">{E(x["name"])}</a></h3><p class="vf-i vf-i--p">{E(a)}</p>{ph}{rt}{btn}</div>'
            f'<div class="vf-card__f"><span>{E(sublab(x["sub"], lang))}</span><a href="{UF(x["slug"], lang)}">{l("see", lang)} →</a></div></article>')

def fmt_r(r, lang): return (f'{r:.1f}'.replace('.', ',') if lang != 'en' else f'{r:.1f}')
def fmt_n(n, lang):
    s = f'{n:,}'
    return s.replace(',', '.') if lang != 'en' else s

def listing(lang, items, subs=None, page=60, view='list', show_zone=True, cta=True, tags=None):
    """items: lista de fichas; subs: claves de subcategoría para los chips (en orden)"""
    chips = ''
    if subs:
        cnt = {s: sum(1 for x in items if x['sub'] == s) for s in subs}
        chips = f'<div class="vf-chips" role="group"><button type="button" data-t="" aria-pressed="true">{l("all", lang)}</button>' + ''.join(
            f'<button type="button" data-t="{s}" aria-pressed="false">{E(sublab(s, lang))}<small>{cnt[s]}</small></button>' for s in subs if cnt[s]) + '</div>'
    if tags:
        tc = {k: sum(1 for x in items if k in WTAGS.get(x['slug'], [])) for k, _ in tags}
        chips = f'<div class="vf-chips" role="group"><button type="button" data-t="" aria-pressed="true">{l("all", lang)}</button>' + ''.join(
            f'<button type="button" data-t="{k}" aria-pressed="false">{E(lab[LI[lang]])}<small>{tc[k]}</small></button>' for k, lab in tags if tc[k]) + '</div>'
    zs = sorted({x['z'] for x in items}, key=list(ZONES).index)
    zsel = ''
    if show_zone and len(zs) > 1:
        zsel = f'<label for="vfz-{id(items)}">{l("zone", lang)}</label><select class="vf-zone" id="vfz-{id(items)}"><option value="">{l("allz", lang)}</option>' + ''.join(f'<option value="{z}">{ZONES[z][LI[lang]]}</option>' for z in zs) + '</select>'
    n = l('n', lang)
    bar = (f'<form class="vf-list__bar" role="search"><p class="vf-list__count" data-l="{n}">{n.replace("%n", str(len(items)))}</p>'
           f'<input type="search" placeholder="{l("word", lang)}" aria-label="{l("search", lang)}">{zsel}'
           f'<div class="vf-toggle"><button type="button" data-v="list" aria-pressed="true">{l("list", lang)}</button><button type="button" data-v="map" aria-pressed="false">{l("map", lang)}</button></div></form>')
    cards = [card(x, lang) for x in items]
    if len(cards) > 6:
        cards.insert(6, GR.ad(lang))
    cards = ''.join(cards)
    c = ''
    if cta:
        c = f'<div class="vf-cta"><div><h2>{l("cta_h", lang)}</h2><p>{l("cta_p", lang)}</p></div><a class="ssi-btn ssi-btn--ink" href="{U("anade", lang)}">{ui("add", lang)}</a></div>'
    return (f'<div class="vf-list" data-page="{page}" data-view="{view}">{chips}{bar}<div class="vf-grid">{cards}</div><div class="vf-map vf-hide" aria-label="{l("map", lang)}"></div>'
            f'<p class="vf-more vf-hide"><button type="button">{l("more", lang)}</button></p></div>{c}')

def sec_items(sec): return [x for x in F if x['sec'] == sec]
def subs_of(sec):
    return [s for s, v in SUB.items() if v[0] == sec]

# ---------- ficha ----------
FL = {
 'upd': ('Actualizada: 13 de diciembre de 2026', 'Actualitzada: 13 de desembre de 2026', 'Updated: 13 December 2026'),
 'dir': ('Dirección', 'Adreça', 'Address'), 'tel': ('Teléfono', 'Telèfon', 'Phone'), 'web': ('Web', 'Web', 'Website'),
 'rat': ('Valoración en Google', 'Valoració a Google', 'Google rating'),
 'claim_h': ('¿Es tu negocio?', 'És el teu negoci?', 'Is this your business?'),
 'claim_p': ('Verifica la ficha gratis para añadir fotos, horarios y una descripción propia.', 'Verifica la fitxa gratis per afegir-hi fotos, horaris i una descripció pròpia.', 'Verify this listing for free to add photos, opening hours and your own description.'),
 'claim_b': ('Verificar la ficha', 'Verificar la fitxa', 'Verify listing'),
 'claim_m': ('Mejora tu presencia digital', 'Millora la teva presència digital', 'Improve your online presence'),
 'fix': ('¿Algún dato incorrecto? Propón una corrección', 'Alguna dada incorrecta? Proposa una correcció', 'Something wrong? Suggest a correction'),
 'baja': ('¿Es tu negocio y prefieres no aparecer? Solicita la baja', 'És el teu negoci i prefereixes no aparèixer-hi? Sol·licita la baixa', 'Your business and you would rather not be listed? Ask for removal'),
 'more': ('Más en %s', 'Més a %s', 'More in %s'),
 'mapt': ('Mapa de OpenStreetMap', 'Mapa d\'OpenStreetMap', 'OpenStreetMap map'),
}
def fl(k, lang): return FL[k][LI[lang]]

MONTH = ('diciembre de 2026', 'desembre de 2026', 'December 2026')
import desc2 as D2
from wtags import WTAGS
_EDIT = None
def editorial(x, lang):
    """Texto editorial propio (data/fichas_editorial.json), si existe para esta ficha."""
    global _EDIT
    if _EDIT is None:
        try: _EDIT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'fichas_editorial.json')))
        except FileNotFoundError: _EDIT = {}
    e = _EDIT.get(x['cid'])
    return e.get(lang, '') if e else ''

def _barri(x):
    import content5 as C5
    k = C5.barri_of(x)
    return next((b for b in C5.BARRIS if b['key'] == k), None), C5.barri_url

def desc(x, lang):
    """Texto base de la ficha (sin HTML de enlaces): presentación, otras actividades, valoración y contacto."""
    tp = T.get(x['type'], ('un negocio', 'un negoci', 'a business'))[LI[lang]]
    n = E(x['name']); st = E(x['street']); tw = E(x['town'])
    sl = sublab(x['sub'], lang)
    far = x['town'] and not x['town'].startswith('Vilafranca')
    d = round(x['d']) if x['d'] >= 1.5 else None
    if far:
        first = {'es': f'{n} es {tp} situad{"a" if D2.fem(tp, lang) else "o"} en {st}, en {tw}, a unos {d} km del centro de Vilafranca.',
                 'ca': f'{n} és {tp} situa{"da" if D2.fem(tp, lang) else "t"} a {st}, a {tw}, a uns {d} km del centre de Vilafranca.',
                 'en': f'{n} is {tp} at {st}, {tw}, about {d} km from the centre of Vilafranca.'}[lang]
    else:
        b, _ = _barri(x)
        first = D2.intro(x, lang, tp, n, st, E(b['name'][LI[lang]]) if b else '', b['key'] if b else '')
    r, nall = D2.rank_info(x, F)
    parts = [first, D2.extra_cats(x, lang, tp),
             D2.rating_txt(x, lang, r, nall, E(sl), fmt_r(x['rating'], lang) if x['rating'] else '', fmt_n(x['votes'], lang) if x['votes'] else '', MONTH[LI[lang]]),
             D2.contact_txt(x, lang, tel(x['tel'])[1] if x['tel'] else '')]
    return ' '.join(p for p in parts if p)

def context(x, lang):
    from sights import SIGHTS
    from content4 import sight_url
    b, bu = _barri(x)
    return D2.context_html(x, lang, F, sublab(x['sub'], lang), SIGHTS, sight_url, b, bu)

def sec_key(sec): return {'comer': 'comer', 'dormir': 'dormir', 'vino': 'vino', 'comprar': 'comprar', 'salud': 'salud', 'visitar': 'visitar'}[sec]

PUBLIC_NAMES = ('Alberg Municipal de Joventut', 'Pavelló Firal', 'Camp de futbol municipal', 'Pavelló Poliesportiu Nou', 'Centre de Normalització Lingüística',
    'VINSEUM', 'Fòrum Berger Balaguer', 'Oficina de Turisme', 'Consorci de Promoció Turística', 'Auditori Maria Rosa Juncosa', 'Teatre Municipal Cal Bolet',
    'Casa de la Festa Major', 'Parc del Tívoli', 'Pavelló Municipal', 'Muntanya de Sant Pau', 'Claustre de Sant Francesc', "Oficina d'expedició del DNI", 'Biblioteca Torras i Bages', "L'Escorxador", 'Parc de la Rambla')

def is_public(x):
    """Centros e instituciones públicas: sin «¿Es tu negocio?» ni baja."""
    return x['sub'] in ('publ', 'mercat') or any(x['name'].startswith(n) for n in PUBLIC_NAMES)

def wwp_line(x, lang):
    import wwp
    if x['slug'].startswith('familia-torres'):
        k, t = 'torres', {'es': 'Más sobre la bodega y sus vinos en', 'ca': 'Més sobre el celler i els seus vins a', 'en': 'More about the winery and its wines on'}[lang]
    elif x.get('sec') == 'vino':
        k, t = 'penedes', {'es': 'Más sobre los vinos de la DO Penedès en', 'ca': 'Més sobre els vins de la DO Penedès a', 'en': 'More about Penedès DO wines on'}[lang]
    else:
        return ''
    return f'<p>{t} <a href="{wwp.url(k, lang)}" rel="noopener" target="_blank">Worldwinepedia</a>.</p>'

def ficha(x, lang):
    sec = x['sec']; sk = sec_key(sec)
    alts = {l2: UF(x['slug'], l2) for l2 in LANGS}
    secname = {'comer': 'nav_comer', 'dormir': 'nav_dormir', 'vino': 'nav_vino', 'comprar': 'nav_comprar', 'salud': 'salud', 'visitar': 'nav_visitar'}[sec]
    sl = sublab(x['sub'], lang)
    caturl = U(sk, lang) + '?tipo=' + x['sub']
    cr = crumbs(lang, [(ui(secname, lang), U(sk, lang)), (sl, caturl), (x['name'], None)])
    a = addr(x)
    facts = f'<div><span class="ssi-kicker">{fl("dir", lang)}</span><p>{E(a)}</p></div>'
    if x['tel']:
        tl, pretty = tel(x['tel'])
        facts += f'<div><span class="ssi-kicker">{fl("tel", lang)}</span><p>{tl}</p></div>'
    if x['rating'] and x['votes'] >= 5:
        facts += f'<div><span class="ssi-kicker">{fl("rat", lang)}</span><p>{fmt_r(x["rating"], lang)} / 5 · {fmt_n(x["votes"], lang)}</p></div>'
    bb = 0.004
    osm = f'https://www.openstreetmap.org/export/embed.html?bbox={x["lon"]-bb:.6f}%2C{x["lat"]-bb*.75:.6f}%2C{x["lon"]+bb:.6f}%2C{x["lat"]+bb*.75:.6f}&amp;layer=mapnik&amp;marker={x["lat"]:.6f}%2C{x["lon"]:.6f}'
    web = f' <a class="ssi-btn ssi-btn--line" href="{E(x["web"])}" rel="noopener nofollow" target="_blank">{fl("web", lang)} ↗</a>' if x['web'] else ''
    q = urllib.parse.urlencode({'fix-business': x['name'], 'fix-link': DOMAIN + UF(x['slug'], 'es')})
    tags = ''.join(f'<li>{E(c)}</li>' for c in x['cats'][:6]) if lang == 'en' else ''
    near = sorted((y for y in F if y['sub'] == x['sub'] and y['slug'] != x['slug']), key=lambda y: km(x['lat'], x['lon'], y['lat'], y['lon']))[:4]
    if len(near) < 4:
        near += sorted((y for y in F if y['sec'] == sec and y['sub'] != x['sub'] and y['slug'] != x['slug']), key=lambda y: km(x['lat'], x['lon'], y['lat'], y['lon']))[:4 - len(near)]
    nt = ''.join(f'<div class="ssi-tile"><p class="ssi-kicker">{E(sublab(y["sub"], lang))}</p><h3><a href="{UF(y["slug"], lang)}">{E(y["name"])}</a></h3><p>{E(addr(y))}</p></div>' for y in near)
    pub = is_public(x)
    claim = f'''<div class="ssi-aside-box ssi-claim"><h2 class="ssi-aside-h">{fl("claim_h", lang)}</h2><p>{fl("claim_p", lang)}</p><a class="ssi-btn ssi-btn--ink" href="{U("voz", lang, "#ficha")}">{fl("claim_b", lang)}</a><p class="ssi-more ssi-claim__more"><a href="{U("servicios", lang)}">{fl("claim_m", lang)} →</a></p></div>'''
    baja = f'''<p class="ssi-more ssi-baja" style="margin-top:-.6rem"><a href="{U("voz", lang)}?baja=1&amp;{E(q)}#ficha" rel="nofollow" style="color:#5b6b75">{fl("baja", lang)} →</a></p>'''
    main = f'''<div class="ssi-listing">
<section class="ssi-band ssi-soft"><div class="ssi-in ssi-listing__head">{cr}</div></section>
<div class="ssi-band"><div class="ssi-in ssi-listing__body">
<article class="ssi-listing__main"><div class="ssi-listing__meta"><span>{fl("upd", lang)}</span></div>
<h1 class="ssi-h1 ssi-h1--page">{E(x["name"])}</h1>
<p class="ssi-listing__kind">{E(sl)} · {E(zonelab(x, lang))} · {E(a)}</p>
<div class="ssi-listing__desc">{"<p>" + editorial(x, lang) + "</p>" if editorial(x, lang) else ""}<p>{desc(x, lang)}</p>{"<p>" + context(x, lang) + "</p>" if context(x, lang) else ""}{wwp_line(x, lang)}</div>{"<ul class=\"vf-tags\">" + tags + "</ul>" if tags else ""}</article>
<aside class="ssi-aside ssi-listing__aside">{"" if pub else GR.box(lang, U("voz", lang, "#ficha"))}
<div class="ssi-aside-box ssi-facts">{facts}<div class="ssi-map"><iframe title="{fl("mapt", lang)}" loading="lazy" src="{osm}"></iframe></div>
<div class="ssi-actions"><a class="ssi-btn ssi-btn--line" href="{gmaps(x)}" target="_blank" rel="noopener nofollow">Google Maps ↗</a>{web}</div></div>
{"" if pub else claim}
<p class="ssi-more"><a href="{U("voz", lang, "#ficha")}">{fl("fix", lang)} →</a></p>{"" if pub else baja}
</aside></div></div>
<section class="ssi-band ssi-soft"><div class="ssi-in"><div class="ssi-row"><h2 class="ssi-h2 ssi-h2--sm">{fl("more", lang).replace("%s", E(sl))}</h2><p class="ssi-more"><a href="{caturl}">{E(sl)} →</a></p></div><div class="ssi-tiles">{nt}</div></div></section>
</div>'''
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": x['name'], "address": {"@type": "PostalAddress", "streetAddress": x['street'], "postalCode": x['cp'], "addressLocality": x['town'], "addressCountry": "ES"}, "geo": {"@type": "GeoCoordinates", "latitude": x['lat'], "longitude": x['lon']}}
    if x['tel']: ld['telephone'] = x['tel']
    if x['web']: ld['url'] = x['web']
    head = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    title = f"{x['name']} · {sl} en Vilafranca del Penedès" if lang == 'es' else (f"{x['name']} · {sl} a Vilafranca del Penedès" if lang == 'ca' else f"{x['name']} · {sl} in Vilafranca del Penedès")
    dsc = editorial(x, lang) or desc(x, lang)
    dsc = html.unescape(dsc)[:155]
    return page(lang, alts, title + ' | Vilafranca Sí', dsc, main, active=sk, extra_head=head, body_cls='single-at_biz_dir')
