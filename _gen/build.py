# Genera el sitio estático completo en la raíz del repositorio (carpeta padre de _gen)
import os, sys, re, json, shutil
_G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _G); os.chdir(_G)
from content3 import *  # noqa
from content4 import *  # noqa
import blog as BLOG
_hist0, _dep0, _tra0, _apa0 = historia, deporte, transporte, aparcar
def historia(lang):
    t, d, m, a = _hist0(lang); return t, d, inject(m, historia_chapters(lang)), a
def deporte(lang):
    t, d, m, a = _dep0(lang); return t, d, inject(m, deporte_extra(lang)), a
def transporte(lang):
    t, d, m, a = _tra0(lang); return t, d, inject(m, transporte_extra(lang)), a
def aparcar(lang):
    t, d, m, a = _apa0(lang); return t, d, inject(m, aparcar_extra(lang)), a
OUT = ROOT

import perf
def write(path, html_):
    p = OUT + path
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(perf.optimize(html_))

# ---------------- portada ----------------
HOME_ES = open(GEN + '/home_main_es.html', encoding='utf-8').read()
HOME_ES = HOME_ES[HOME_ES.find('>') + 1:]  # quita <main ...>
HOME_TR = [  # (es, ca, en)
 ('Vilafranca del Penedès, capital del vino y de los castells.', 'Vilafranca del Penedès, capital del vi i dels castells.', 'Vilafranca del Penedès, capital of wine and human towers.'),
 ('Bodegas y cava, mercado, restaurantes, salud, castellers y agenda de la capital del Alt Penedès, en una sola guía hecha con vecinos y negocios. Lo oficial, siempre enlazado a su fuente.',
  'Cellers i cava, mercat, restaurants, salut, castellers i agenda de la capital de l\'Alt Penedès, en una sola guia feta amb veïns i negocis. Allò oficial, sempre enllaçat a la seva font.',
  'Wineries and cava, the market, restaurants, health, castellers and events in the capital of the Alt Penedès, in one guide made with residents and businesses. Official information always links to its source.'),
 ('Buscar en la guía', 'Cerca a la guia', 'Search the guide'), ('Hoteles, restaurantes, farmacias…', 'Hotels, restaurants, farmàcies…', 'Hotels, restaurants, pharmacies…'),
 ('>Categoría<', '>Categoria<', '>Category<'), ('>Toda la guía<', '>Tota la guia<', '>Whole guide<'), ('>Dormir<', '>Dormir<', '>Stay<'), ('>Comer y beber<', '>Menjar i beure<', '>Eat & drink<'),
 ('>Comprar<', '>Comprar<', '>Shopping<'), ('>Salud<', '>Salut<', '>Health<'), ('>Agenda<', '>Agenda<', '>What\'s on<'), ('>Buscar<', '>Cerca<', '>Search<'),
 ('Lo más consultado', 'El més consultat', 'Most viewed'), ('Farmacia de guardia', 'Farmàcia de guàrdia', 'Duty pharmacy'), ('Hoy en Vilafranca', 'Avui a Vilafranca', 'Today in Vilafranca'),
 ('Mercado del sábado', 'Mercat del dissabte', 'Saturday market'), ('>Bodegas<', '>Cellers<', '>Wineries<'), ('>Aparcar<', '>Aparcar<', '>Parking<'), ('Tren y bus', 'Tren i bus', 'Train & bus'),
 ('>Vivienda<', '>Habitatge<', '>Housing<'), ('>Trabajo<', '>Treball<', '>Work<'), ('>Mapa<', '>Mapa<', '>Map<'),
 ('Explora Vilafranca del Penedès', 'Explora Vilafranca del Penedès', 'Explore Vilafranca del Penedès'), ('Nueve puertas de entrada, para visitantes y para vecinos.', 'Nou portes d\'entrada, per a visitants i per a veïns.', 'Nine ways in, for visitors and residents alike.'),
 ('>Visitar<', '>Visitar<', '>Visit<'),
 ('Basílica de Santa Maria, Vinseum, el Palau Baltà, la Rambla y el centro modernista.', 'Basílica de Santa Maria, Vinseum, el Palau Baltà, la Rambla i el centre modernista.', 'The basilica of Santa Maria, the Vinseum, Palau Baltà, the Rambla and the Modernista centre.'),
 ('Hoteles en el centro y masías entre viñas, con licencia y filtros útiles.', 'Hotels al centre i masies entre vinyes, amb llicència i filtres útils.', 'Central hotels and farmhouses among the vines, licensed and easy to filter.'),
 ('Cocina del Penedès, gall del Penedès, xató, vermut y restaurantes de temporada.', 'Cuina del Penedès, gall del Penedès, xató, vermut i restaurants de temporada.', 'Penedès cooking, Penedès rooster, xató, vermouth and seasonal restaurants.'),
 ('>Vino y cava<', '>Vi i cava<', '>Wine & cava<'),
 ('Bodegas y caves, enoturismo, DO Penedès y Cava, catas y rutas entre viñedos.', 'Cellers i caves, enoturisme, DO Penedès i Cava, tastos i rutes entre vinyes.', 'Wineries and cava houses, wine tourism, the Penedès and Cava appellations, tastings and vineyard routes.'),
 ('>Comprar y servicios<', '>Comprar i serveis<', '>Shopping & services<'),
 ('El gran mercado de los sábados, comercio del centro y servicios del día a día.', 'El gran mercat dels dissabtes, comerç del centre i serveis del dia a dia.', 'The big Saturday market, town-centre shops and everyday services.'),
 ('Hospital Comarcal, CAP, farmacias, dentistas, fisioterapia y veterinarios.', 'Hospital Comarcal, CAP, farmàcies, dentistes, fisioteràpia i veterinaris.', 'District hospital, health centres, pharmacies, dentists, physio and vets.'),
 ('>Vivir en Vilafranca del Penedès<', '>Viure a Vilafranca del Penedès<', '>Living in Vilafranca del Penedès<'),
 ('Vivienda, trabajo, tren R4 a Barcelona, educación, deporte y trámites.', 'Habitatge, treball, tren R4 a Barcelona, educació, esport i tràmits.', 'Housing, work, the R4 train to Barcelona, education, sport and paperwork.'),
 ('Festa Major de Sant Fèlix, castells, Fira del Gall, Vijazz y vida asociativa.', 'Festa Major de Sant Fèlix, castells, Fira del Gall, Vijazz i vida associativa.', 'Festa Major of Sant Fèlix, castells, the Rooster Fair, Vijazz and community life.'),
 ('>Directorio<', '>Directori<', '>Directory<'),
 ('Todos los negocios y servicios de Vilafranca, con buscador, filtros por barrio y mapa.', 'Tots els negocis i serveis de Vilafranca, amb cercador, filtres per zona i mapa.', 'Every business and service in Vilafranca, with search, area filters and a map.'),
 ('Fotos de Wikimedia Commons:', 'Fotos de Wikimedia Commons:', 'Photos from Wikimedia Commons:'),
 ('El tiempo en Vilafranca del Penedès', 'El temps a Vilafranca del Penedès', 'Weather in Vilafranca del Penedès'),
 ('"today":"Hoy","rain":"lluvia","wind":"viento","sea":"Agua del mar","src":"Datos: ","off":"Previsión oficial (Meteocat)"', '"today":"Avui","rain":"pluja","wind":"vent","sea":"Aigua del mar","src":"Dades: ","off":"Previsió oficial (Meteocat)"', '"today":"Today","rain":"rain","wind":"wind","sea":"Sea","src":"Data: ","off":"Official forecast (Meteocat)"'),
 ('"L":"es"', '"L":"ca"', '"L":"en"'), ('ssiwx-es', 'ssiwx-ca', 'ssiwx-en'),
 ('Datos:', 'Dades:', 'Data:'), ('Previsión oficial (Meteocat)', 'Previsió oficial (Meteocat)', 'Official forecast (Meteocat)'),
 ('Grandes citas del año en Vilafranca del Penedès', 'Grans cites de l\'any a Vilafranca del Penedès', 'Big dates in the Vilafranca del Penedès year'), ('Próximamente en Vilafranca del Penedès', 'Properament a Vilafranca del Penedès', 'Coming up in Vilafranca del Penedès'), ('Ver toda la agenda →', 'Veure tota l\'agenda →', 'See all events →'),
 ('Tu opinión', 'La teva opinió', 'Your voice'), ('Esta guía la hacemos entre todos.', 'Aquesta guia la fem entre tots.', 'We make this guide together.'),
 ('Opina, corrige y propone. Cada aportación se revisa antes de publicarse para que la guía sea fiable.', 'Opina, corregeix i proposa. Cada aportació es revisa abans de publicar-se perquè la guia sigui fiable.', 'Comment, correct and suggest. Every contribution is reviewed before it goes live so the guide stays reliable.'),
 ('Opina sobre un sitio', 'Opina sobre un lloc', 'Review a place'), ('Reseñas de usuarios verificados.', 'Ressenyes d\'usuaris verificats.', 'Reviews from verified users.'),
 ('Corrige una ficha', 'Corregeix una fitxa', 'Correct a listing'), ('¿Ha cambiado un horario? Avísanos.', 'Ha canviat un horari? Avisa\'ns.', 'Have opening hours changed? Let us know.'),
 ('Colabora con el proyecto', 'Col·labora amb el projecte', 'Collaborate with the project'), ('Buscamos socios y colaboradores para hacer crecer la red de guías.', 'Busquem socis i col·laboradors per fer créixer la xarxa de guies.', 'We are looking for partners and contributors to grow the network of guides.'),
 ('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), ('Web propia, ficha destacada y promoción local.', 'Web pròpia, fitxa destacada i promoció local.', 'Your own website, a featured listing and local promotion.'),
 ('Lo oficial, a un clic', 'Allò oficial, a un clic', 'Official sources, one click away'),
 ('No duplicamos trámites ni información institucional: te llevamos directamente a la fuente.', 'No dupliquem tràmits ni informació institucional: et portem directament a la font.', 'We don\'t duplicate official procedures or information: we take you straight to the source.'),
 ('Turismo de Vilafranca ↗', 'Turisme de Vilafranca ↗', 'Vilafranca Tourism ↗'), ('Emergencias · 112', 'Emergències · 112', 'Emergencies · 112'),
 ('Castellers de Vilafranca levantando un castillo en la plaça de la Vila, delante del Ajuntament', 'Castellers de Vilafranca aixecant un castell a la plaça de la Vila, davant de l\'Ajuntament', 'Castellers de Vilafranca building a human tower in Plaça de la Vila, in front of the town hall'),
 ('Castells en la plaça de la Vila', 'Castells a la plaça de la Vila', 'Human towers in Plaça de la Vila'),
]
HOME_LINKS = {'/farmacia-de-guardia-en-vilafranca/': 'farmacia', '/vivir-en-vilafranca/salud/': 'salud', '/agenda/': 'agenda', '/mercado-de-vilafranca/': 'mercado', '/vino-y-cava/': 'vino',
              '/donde-aparcar-en-vilafranca/': 'aparcar', '/vivir-en-vilafranca/transporte/': 'transporte', '/vivir-en-vilafranca/vivienda/': 'vivienda', '/vivir-en-vilafranca/trabajo/': 'trabajo',
              '/mapa/': 'mapa', '/visitar/': 'visitar', '/dormir/': 'dormir', '/comer-y-beber/': 'comer', '/comprar-y-servicios/': 'comprar', '/vivir-en-vilafranca/': 'vivir', '/directorio/': 'directorio',
              '/anade-tu-negocio/': 'anade', '/colabora/': 'colabora', '/servicios-digitales-para-empresas/': 'servicios'}

def home(lang):
    m = HOME_ES
    # agenda de la portada
    import agenda_live as AL
    _f, live = AL.load()
    ev = [EVENTS[i] for i in (8, 0, 2, 4, 5, 7)]
    mon = {'es': ['Dic', 'Ene', 'May', 'Jul', 'Ago', 'Nov'], 'ca': ['Des', 'Gen', 'Maig', 'Jul', 'Ag', 'Nov'], 'en': ['Dec', 'Jan', 'May', 'Jul', 'Aug', 'Nov']}[lang]
    day = ['·', '5', '·', '·', '30', '1']
    kick = {'es': ['Ferias', 'Familia', 'Ferias', 'Música', 'Fiesta', 'Castells'], 'ca': ['Fires', 'Família', 'Fires', 'Música', 'Festa', 'Castells'], 'en': ['Fairs', 'Family', 'Fairs', 'Music', 'Festival', 'Castells']}[lang]
    badge = ['ink', 'sea', 'sun']
    evh = ''.join(f'<article class="ssi-event"><span class="ssi-badge ssi-badge--{badge[i % 3]}" aria-hidden="true"><span>{mon[i]}</span><b>{day[i]}</b></span><div><p class="ssi-kicker">{kick[i]}</p><h3><a href="{U("agenda", lang)}">{tr(e[2], lang)}</a></h3><p class="ssi-meta">{tr(e[1], lang)}</p></div></article>' for i, e in enumerate(ev))
    if live:
        seen = set(); L6 = []
        for e in live:
            k = e['title_ca'].split('.')[0][:18]
            if k in seen: continue
            seen.add(k); L6.append(e)
            if len(L6) == 6: break
        evh = ''.join(f'<article class="ssi-event"><span class="ssi-badge ssi-badge--{badge[i % 3]}" aria-hidden="true"><span>{AL.MON[lang][int(e["start"][5:7])-1]}</span><b>{int(e["start"][8:10])}</b></span><div><p class="ssi-kicker">{E(e["place"][:40])}</p><h3><a href="{AL.ev_url(e, lang)}">{E(AL.title(e, lang))}</a></h3><p class="ssi-meta">{AL.when(e, lang)}</p></div></article>' for i, e in enumerate(L6))
        m = m.replace('Grandes citas del año en Vilafranca', 'Próximamente en Vilafranca del Penedès')
    m = re.sub(r'<p class="ssi-lead-mute wp-block-paragraph">[^<]*</p><section class="ssi-finde"><div class="ssi-events">.*?</div></section>',
               lambda _: f'<section class="ssi-finde"><div class="ssi-events">{evh}</div></section>', m, count=1, flags=re.S)
    # directorio: fichas destacadas (más valoradas con muchas opiniones, de secciones distintas)
    pick = []
    for sub in ('cat', 'bodega', 'tapas', 'hotel', 'fornpa', 'cult'):
        if sub == 'bodega':  # para el visitante: el centro de visitas, no la sede
            c = [x for x in F if x['slug'] == 'familia-torres-centre-de-visites-mas-la-plana']
            if c: pick.append(c[0]); continue
        c = sorted((x for x in F if x['sub'] == sub and x['votes'] >= 80 and x['town'].startswith('Vilafranca')), key=lambda x: (-(x['rating'] or 0), -x['votes']))
        if c: pick.append(c[0])
    fr = ''.join(f'<article class="ssi-fresh__item ssi-fresh__item--noimg"><p class="ssi-kicker">{E(sublab(x["sub"], lang))}</p><h3><a href="{UF(x["slug"], lang)}">{E(x["name"])}</a></h3><p class="ssi-meta">{E(x["street"])}</p></article>' for x in pick[:4])
    m = re.sub(r'<div class="ssi-fresh">.*?</div>\n</div></div>', lambda _: f'<div class="ssi-fresh">{fr}</div>\n</div></div>', m, count=1, flags=re.S)
    m = m.replace('El directorio de Vilafranca', {'es': 'Del directorio de Vilafranca del Penedès', 'ca': 'Del directori de Vilafranca del Penedès', 'en': 'From the Vilafranca del Penedès directory'}[lang]) if lang != 'es' else m.replace('El directorio de Vilafranca', 'Del directorio de Vilafranca del Penedès')
    m = m.replace('Ver directorio →', {'es': 'Ver directorio →', 'ca': 'Veure el directori →', 'en': 'See the directory →'}[lang])
    # búsqueda: al directorio
    m = re.sub(r'<form class="ssi-search"[^>]*action="[^"]*"', f'<form class="ssi-search" role="search" method="get" action="{U("directorio", lang)}"', m)
    m = m.replace('name="s"', 'name="q"')
    m = re.sub(r'<label class="screen-reader-text" for="ssi-cat">.*?</select>', '', m, flags=re.S)
    m = m.replace('<input id="ssi-q" type="search"', '<input id="ssi-q" type="search" enterkeyhint="search" spellcheck="false"')
    # imágenes
    m = m.replace('src="img/', 'src="/img/').replace('url(img/', 'url(/img/')
    m = m.replace('href="https://vilafranca.si/', 'href="/')
    if lang != 'es':
        for es, ca, en in HOME_TR:
            m = m.replace(es, ca if lang == 'ca' else en)
        m = m.replace('/la-teva-veu/#ficha', U('voz', lang, '#ficha'))
    # enlaces internos
    def rl(mm):
        u = mm.group(1)
        return f'href="{U(HOME_LINKS[u], lang)}"' if u in HOME_LINKS else mm.group(0)
    m = re.sub(r'href="(/[^"]*)"', rl, m)
    title = {'es': 'Vilafranca Sí · La guía ciudadana de Vilafranca del Penedès', 'ca': 'Vilafranca Sí · La guia ciutadana de Vilafranca del Penedès', 'en': 'Vilafranca Sí · The citizens\' guide to Vilafranca del Penedès'}[lang]
    desc = {'es': 'Guía ciudadana de Vilafranca del Penedès: qué ver, dónde comer y dormir, bodegas y cava, mercado, salud, farmacia de guardia, agenda y directorio de negocios.',
            'ca': 'Guia ciutadana de Vilafranca del Penedès: què veure, on menjar i dormir, cellers i cava, mercat, salut, farmàcia de guàrdia, agenda i directori de negocis.',
            'en': 'Citizens\' guide to Vilafranca del Penedès: what to see, where to eat and stay, wineries and cava, the market, health, duty pharmacy, events and business directory.'}[lang]
    m += BLOG.home_block(lang)
    return title, desc, m, None

PAGES = {'home': home, 'visitar': visitar, 'dormir': dormir, 'comer': comer, 'vino': vino, 'comprar': comprar, 'vivir': vivir, 'salud': salud,
         'vivienda': vivienda, 'barrios': barrios, 'trabajo': trabajo, 'transporte': transporte, 'ninos': ninos, 'deporte': deporte,
         'farmacia': farmacia, 'mercado': mercado, 'aparcar': aparcar, 'mapa': mapa, 'agenda': agenda, 'directorio': directorio,
         'historia': historia, 'personajes': personajes, 'acerca': acerca, 'anade': anade, 'voz': voz, 'colabora': colabora, 'normas': normas, 'legal': legal,
         'privacidad': privacidad, 'cookies': cookies, 'servicios': servicios, 'creditos': creditos}
import guides as GD
for _hk in GD.HUBS:
    PAGES[_hk] = (lambda hk: (lambda lang: GD.hub_page(hk, lang)))(_hk)

def build_search():
    import unicodedata
    def nk(*xs):
        t = ' '.join(str(x) for x in xs if x)
        w = re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()).split()
        return ' ' + ' '.join(dict.fromkeys(w)) + ' '  # sin palabras repetidas: índice más ligero
    CNT = {}
    for x in F: CNT[x['sub']] = CNT.get(x['sub'], 0) + 1
    NS = {'es': 'sitios', 'ca': 'llocs', 'en': 'places'}
    for lang in LANGS:
        out = []
        for sub, n in sorted(CNT.items(), key=lambda kv: -kv[1]):
            lab = sublab(sub, lang)
            out.append([lab, U('directorio', lang) + '?tipo=' + sub, 'cat', f'{n} {NS[lang]}', nk(lab, sublab(sub, 'es'), sublab(sub, 'ca'), sublab(sub, 'en'), ' '.join(SUB[sub][0:1]) if isinstance(SUB[sub][0], str) else ''), 6])
        for sg in SIGHTS:
            n = L3(sg['name'], lang)
            out.append([n, sight_url(sg, lang), 'place', L3(sg['kind'], lang), nk(n, L3(sg['kind'], lang), L3(sg['addr'], lang)), 5])
        for key, fn in PAGES.items():
            if key in ('home', 'legal', 'privacidad', 'cookies', 'normas'): continue
            t, d = fn(lang)[:2]
            out.append([t.split(' · ')[0].split(' | ')[0], U(key, lang), 'page', '', nk(t, d), 4])
        for pid, (hk, gp) in GD.PAGES.items():
            t = GD.T3(gp['t'], lang)
            out.append([t, GD.gurl(pid, lang), 'page', GD.T3(GD.HUBS[hk]['eyebrow'], lang), nk(t, GD.plain(gp['lead'], lang)), 4])
        from content5 import BARRIS, barri_url
        for b in BARRIS:
            n = L3(b['name'], lang)
            out.append([n, barri_url(b, lang), 'place', L3(b['where'], lang), nk(n, 'barrio barri neighbourhood', L3(b['where'], lang)), 5])
        for k, n, yrs, role, bio, born in P:
            out.append([n, U('personajes', lang) + '#' + k, 'person', f'{yrs} · {L3(role, lang)}', nk(n, L3(role, lang)), 3])
        for x in F:
            sl = sublab(x['sub'], lang)
            meta = sl + ' · ' + x['street'] + (f" · {str(x['rating']).replace('.', ',') if lang != 'en' else x['rating']} ★" if x.get('rating') else '')
            out.append([x['name'], UF(x['slug'], lang), 'biz', meta, nk(x['name'], sl, sublab(x['sub'], 'es'), sublab(x['sub'], 'ca'), sublab(x['sub'], 'en'), x['street'], ' '.join(x['cats'])), 2 + min(x.get('votes') or 0, 2000) / 2000])
        open(f'{OUT}/assets/search-{lang}.json', 'w').write(json.dumps(out, ensure_ascii=False, separators=(',', ':')))

def main(only=None, fichas_too=True):
    urls = []
    for key, fn in PAGES.items():
        if only and key not in only: continue
        alts = {l: U(key, l) for l in LANGS}
        for lang in LANGS:
            title, desc, m, active = fn(lang)
            cls = 'home ssi-front ssi-is-home' if key == 'home' else ''
            write(U(key, lang), page(lang, alts, title, desc, m, active=active, body_cls=cls))
            urls.append(U(key, lang))
    if not only or 'visitar' in only:
        for sg in SIGHTS:
            salts = {l: sight_url(sg, l) for l in LANGS}
            for lang in LANGS:
                title, desc, m, active = sight_page(sg, lang)
                write(salts[lang], page(lang, salts, title, desc, m, active=active))
                urls.append(salts[lang])
    for pid in GD.PAGES:
        if only and GD.PAGES[pid][0] not in only: continue
        galts = {l: GD.gurl(pid, l) for l in LANGS}
        for lang in LANGS:
            title, desc, m, active = GD.guide_page(pid, lang)
            write(galts[lang], page(lang, galts, title, desc, m, active=active))
            urls.append(galts[lang])
    if not only or 'barrios' in only:
        from content5 import BARRIS, barri_page, barri_url
        for b in BARRIS:
            balts = {l: barri_url(b, l) for l in LANGS}
            for lang in LANGS:
                title, desc, m, active = barri_page(b, lang)
                write(balts[lang], page(lang, balts, title, desc, m, active=active))
                urls.append(balts[lang])
    if not only or 'agenda' in only:
        import agenda_live as AL
        _f, live = AL.load()
        for ev in live:
            ealts = {l: AL.ev_url(ev, l) for l in LANGS}
            for lang in LANGS:
                title, desc, m, active = AL.event_page(ev, lang, live)
                write(ealts[lang], page(lang, ealts, title, desc, m, active=active))
                urls.append(ealts[lang])
    if fichas_too:
        for x in F:
            for lang in LANGS:
                write(UF(x['slug'], lang), ficha(x, lang)); urls.append(UF(x['slug'], lang))
    if not only or 'blog' in only:
        urls += BLOG.build(write)
    return urls

if __name__ == '__main__':
    only = sys.argv[1:] or None
    dump_css(OUT + '/assets/base-inline.css')
    urls = main(only, fichas_too=not only)
    if not only:
        sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{DOMAIN}{u}</loc><lastmod>{__import__('datetime').date.today().isoformat()}</lastmod></url>\n' for u in urls) + '</urlset>\n'
        open(OUT + '/sitemap.xml', 'w').write(sm)
        m404 = '<div class="site-container" style="padding:80px 20px;text-align:center"><h1>Página no encontrada · Pàgina no trobada · Page not found</h1><p><a href="/">Inicio</a> · <a href="/ca/">Inici</a> · <a href="/en/">Home</a> · <a href="/directorio/">Directorio</a></p></div>'
        open(OUT + '/404.html', 'w').write(page('es', {'es': '/', 'ca': '/ca/', 'en': '/en/'}, 'Página no encontrada', 'vilafranca.si', m404))
        open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
        build_search()
    print('páginas', len(urls))

if __name__ == '__main__':
    # Bloque de enlaces a prevenir.si (seguros y prevención) en las páginas que encajan
    import sys as _s_pv; _s_pv.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import red_prevenir; red_prevenir.apply('vilafranca.si', ROOT)
