# Listados y fichas del directorio (ES/CA/EN)
import json, math, urllib.parse
from kit import *  # noqa
from vtypes import T
import data as D
import guias_red as GR
SUB = D.SUB
F = json.load(open(GEN + '/fichas.json', encoding='utf-8'))
F.sort(key=lambda x: x['name'].lower())
BY = {x['slug']: x for x in F}
C0 = (41.0765, 1.1390)
PA = (41.0872, 1.1572)

def km(a, b, c, d):
    r = 6371; p = math.pi / 180
    x = (d - b) * p * math.cos((a + c) / 2 * p); y = (c - a) * p
    return r * math.hypot(x, y)

ZONES = {  # clave -> (es, ca, en)
 'centro': ('Salou centro y Passeig Jaume I', 'Salou centre i Passeig Jaume I', 'Salou centre & Passeig Jaume I'),
 'norte': ('Salou norte y estación', 'Salou nord i estació', 'Salou north & station'),
 'ponent': ('Ponent y Barenys', 'Ponent i Barenys', 'Ponent & Barenys'),
 'llevant': ('Capellans y Llenguadets', 'Capellans i Llenguadets', 'Capellans & Llenguadets'),
 'cap': ('Cap Salou y Platja Llarga', 'Cap Salou i Platja Llarga', 'Cap Salou & Platja Llarga'),
 'pa': ('PortAventura', 'PortAventura', 'PortAventura'),
 'vilaseca': ('Vila-seca', 'Vila-seca', 'Vila-seca'),
 'pineda': ('La Pineda', 'La Pineda', 'La Pineda'),
 'fuera': ('Alrededores', 'Voltants', 'Surroundings'),
}
LOCAL = ('Salou', 'Vila-seca', 'La Pineda')
def zone(x):
    t = x['town']
    if km(PA[0], PA[1], x['lat'], x['lon']) < 1.0: return 'pa'
    if t.startswith('La Pineda') or x['cp'] == '43481': return 'pineda'
    if t.startswith('Vila-seca'): return 'vilaseca'
    if not t.startswith('Salou'): return 'fuera'
    la, lo = x['lat'], x['lon']
    if lo < 1.1285: return 'ponent'
    if lo > 1.152 or (la < 41.068 and lo > 1.143): return 'cap'
    if lo > 1.1435: return 'llevant'
    if la > 41.0815: return 'norte'
    return 'centro'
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
 'cta_h': ('¿Tienes un negocio en Salou, Vila-seca o La Pineda?', 'Tens un negoci a Salou, Vila-seca o la Pineda?', 'Do you run a business in Salou, Vila-seca or La Pineda?'),
 'cta_p': ('Añade o verifica tu ficha gratis: fotos, horarios y enlace a tu web.', 'Afegeix o verifica la teva fitxa gratis: fotos, horaris i enllaç al teu web.', 'Add or verify your free listing: photos, opening hours and a link to your website.'),
}
def l(k, lang): return L[k][LI[lang]]

def card(x, lang):
    a = addr(x)
    s = ' '.join([x['name'], a, sublab(x['sub'], 'es'), sublab(x['sub'], 'ca'), sublab(x['sub'], 'en')] + x['cats'])
    ph = ''
    if x['tel']:
        tl, pretty = tel(x['tel'])
        ph = f'<p>{PHO}<span>{pretty}</span></p>'
        btn = f'<a class="vf-call" href="tel:{x["tel"]}">{l("call", lang)}</a>'
    else:
        btn = f'<a class="vf-call" href="{gmaps(x)}" rel="noopener nofollow" target="_blank">{l("gm", lang)}</a>'
    rt = ''
    if x['rating'] and x['votes'] >= 5:
        rt = f'<p class="vf-rate">' + l('rate', lang).replace('%r', fmt_r(x['rating'], lang)).replace('%v', fmt_n(x['votes'], lang)) + '</p>'
    return (f'<article class="vf-card" data-t="{x["sub"]}" data-z="{x["z"]}" data-la="{x["lat"]:.6f}" data-lo="{x["lon"]:.6f}" data-k="{E(sublab(x["sub"], lang))}" data-s="{E(s)}">'
            f'<div class="vf-card__b"><h3><a href="{UF(x["slug"], lang)}">{E(x["name"])}</a></h3><p>{PIN}<span>{E(a)}</span></p>{ph}{rt}{btn}</div>'
            f'<div class="vf-card__f"><span>{E(sublab(x["sub"], lang))}</span><a href="{UF(x["slug"], lang)}">{l("see", lang)} →</a></div></article>')

def fmt_r(r, lang): return (f'{r:.1f}'.replace('.', ',') if lang != 'en' else f'{r:.1f}')
def fmt_n(n, lang):
    s = f'{n:,}'
    return s.replace(',', '.') if lang != 'en' else s

def listing(lang, items, subs=None, page=60, view='list', show_zone=True, cta=True):
    """items: lista de fichas; subs: claves de subcategoría para los chips (en orden)"""
    chips = ''
    if subs:
        cnt = {s: sum(1 for x in items if x['sub'] == s) for s in subs}
        chips = f'<div class="vf-chips" role="group"><button type="button" data-t="" aria-pressed="true">{l("all", lang)}</button>' + ''.join(
            f'<button type="button" data-t="{s}" aria-pressed="false">{E(sublab(s, lang))}<small>{cnt[s]}</small></button>' for s in subs if cnt[s]) + '</div>'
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
def desc(x, lang):
    tp = T.get(x['type'], ('un negocio', 'un negoci', 'a business'))[LI[lang]]
    n = E(x['name']); st = E(x['street']); tw = E(x['town'])
    sl = E(sublab(x['sub'], lang))
    far = x['town'] and not x['town'].startswith(LOCAL)
    d = round(x['d']) if x['d'] >= 1.5 else None
    p = []
    if lang == 'es':
        p.append(f'{n} es {tp} situado en {st}, {tw}.' if not far else f'{n} es {tp} situado en {st}, en {tw}, a unos {d} km del centro de Salou.')
        p.append(f'En esta guía aparece en la categoría «{sl}».')
        if x['rating'] and x['votes'] >= 5:
            p.append(f'En Google Maps tiene una valoración media de {fmt_r(x["rating"], lang)} sobre 5 con {fmt_n(x["votes"], lang)} opiniones (datos de {MONTH[0]}).')
        if x['tel']: p.append(f'Puedes contactar por teléfono en el {tel(x["tel"])[1]}' + (' o a través de su web.' if x['web'] else '.'))
        p.append('Los horarios pueden cambiar en festivos y en verano: confírmalos antes de ir.')
    elif lang == 'ca':
        p.append(f'{n} és {tp} situat a {st}, {tw}.' if not far else f'{n} és {tp} situat a {st}, a {tw}, a uns {d} km del centre de Salou.')
        p.append(f'En aquesta guia apareix a la categoria «{sl}».')
        if x['rating'] and x['votes'] >= 5:
            p.append(f'A Google Maps té una valoració mitjana de {fmt_r(x["rating"], lang)} sobre 5 amb {fmt_n(x["votes"], lang)} opinions (dades de {MONTH[1]}).')
        if x['tel']: p.append(f'Hi pots contactar per telèfon al {tel(x["tel"])[1]}' + (' o a través del seu web.' if x['web'] else '.'))
        p.append('Els horaris poden canviar els festius i a l\'estiu: confirma\'ls abans d\'anar-hi.')
    else:
        p.append(f'{n} is {tp} at {st}, {tw}.' if not far else f'{n} is {tp} at {st}, {tw}, about {d} km from the centre of Salou.')
        p.append(f'In this guide it is listed under “{sl}”.')
        if x['rating'] and x['votes'] >= 5:
            p.append(f'On Google Maps it has an average rating of {fmt_r(x["rating"], lang)} out of 5 from {fmt_n(x["votes"], lang)} reviews (data from {MONTH[2]}).')
        if x['tel']: p.append(f'You can call them on +34 {tel(x["tel"])[1]}' + (' or visit their website.' if x['web'] else '.'))
        p.append('Opening hours may change on public holidays and in summer, so check before you go.')
    return ' '.join(p)

def sec_key(sec): return {'comer': 'comer', 'dormir': 'dormir', 'vino': 'vino', 'comprar': 'comprar', 'salud': 'salud', 'visitar': 'visitar'}[sec]

PUBLIC_NAMES = ('Ajuntament de', 'Mercat Municipal', 'Piscines Vila-seca', 'Torre Vella', 'Castell del Comte', 'Celler de Vila-seca', 'Parròquia')

def is_public(x):
    """Centros e instituciones públicas: sin «¿Es tu negocio?» ni baja."""
    return x['sub'] in ('publ', 'mercat', 'cult') or any(x['name'].startswith(n) for n in PUBLIC_NAMES)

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
<div class="ssi-listing__desc"><p>{desc(x, lang)}</p></div>{"<ul class=\"vf-tags\">" + tags + "</ul>" if tags else ""}</article>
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
    tw = x['town'] if x['town'] in LOCAL else 'Salou'
    title = f"{x['name']} · {sl} en {tw}" if lang == 'es' else (f"{x['name']} · {sl} a {tw}" if lang == 'ca' else f"{x['name']} · {sl} in {tw}")
    dsc = desc(x, lang)
    dsc = html.unescape(dsc)[:155]
    return page(lang, alts, title + ' | Salou Sí', dsc, main, active=sk, extra_head=head, body_cls='single-at_biz_dir')
