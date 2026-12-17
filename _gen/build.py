# Genera el sitio estático completo en la raíz del repositorio (carpeta padre de _gen)
import os, sys, re, json, shutil
_G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _G); os.chdir(_G)
from content3 import *  # noqa
from content4 import *  # noqa
import blog as BLOG
import guides as GD
import transp as TP
_hist0, _dep0, _tra0, _apa0 = historia, deporte, transporte, aparcar
def historia(lang):
    t, d, m, a = _hist0(lang); return t, d, inject(m, historia_chapters(lang)), a
def deporte(lang):
    t, d, m, a = _dep0(lang); return t, d, inject(m, deporte_extra(lang)), a
def transporte(lang):
    t, d, m, a = _tra0(lang); return t, d, m + TP.transporte_extra(lang), a
def aparcar(lang):
    t, d, m, a = _apa0(lang); return t, d, m + TP.aparcar_extra(lang), a
OUT = ROOT

def write(path, html_):
    p = OUT + path
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html_)

# ---------------- portada ----------------
HOME_ES = open(GEN + '/home_main_es.html', encoding='utf-8').read()
HOME_ES = HOME_ES[HOME_ES.find('>') + 1:]  # quita <main ...>
HOME_TR = [  # (es, ca, en)
 ('Salou, Vila-seca y La Pineda: mar, calas y mucho más.', 'Salou, Vila-seca i la Pineda: mar, cales i molt més.', 'Salou, Vila-seca and La Pineda: sea, coves and much more.'),
 ('Playas y calas, PortAventura, restaurantes, hoteles, salud, farmacias y agenda de la Costa Daurada, en una sola guía hecha con vecinos y negocios. Lo oficial, siempre enlazado a su fuente.',
  'Platges i cales, PortAventura, restaurants, hotels, salut, farmàcies i agenda de la Costa Daurada, en una sola guia feta amb veïns i negocis. Allò oficial, sempre enllaçat a la seva font.',
  'Beaches and coves, PortAventura, restaurants, hotels, health, pharmacies and events on the Costa Daurada, in one guide made with residents and businesses. Official information always links to its source.'),
 ('Buscar en la guía', 'Cerca a la guia', 'Search the guide'), ('Hoteles, restaurantes, farmacias…', 'Hotels, restaurants, farmàcies…', 'Hotels, restaurants, pharmacies…'),
 ('>Buscar<', '>Cerca<', '>Search<'),
 ('Lo más consultado', 'El més consultat', 'Most viewed'), ('Farmacia de guardia', 'Farmàcia de guàrdia', 'Duty pharmacy'), ('>Fiestas<', '>Festes<', '>Festivals<'),
 ('>Vila-seca y La Pineda<', '>Vila-seca i la Pineda<', '>Vila-seca & La Pineda<'), ('>Playas<', '>Platges<', '>Beaches<'), ('>Aparcar<', '>Aparcar<', '>Parking<'), ('Tren y bus', 'Tren i bus', 'Train & bus'),
 ('>Vivienda<', '>Habitatge<', '>Housing<'), ('>Trabajo<', '>Treball<', '>Work<'), ('>Mapa<', '>Mapa<', '>Map<'), ('>Salud<', '>Salut<', '>Health<'),
 ('Explora Salou', 'Explora Salou', 'Explore Salou'), ('Nueve puertas de entrada, para visitantes y para vecinos.', 'Nou portes d\'entrada, per a visitants i per a veïns.', 'Nine ways in, for visitors and residents alike.'),
 ('>Visitar<', '>Visitar<', '>Visit<'), ('>Dormir<', '>Dormir<', '>Stay<'), ('>Comer y beber<', '>Menjar i beure<', '>Eat & drink<'), ('>Agenda<', '>Agenda<', '>What\'s on<'),
 ('Passeig Jaume I, Font Lluminosa, Torre Vella, Camí de Ronda, calas y el faro.', 'Passeig Jaume I, Font Lluminosa, Torre Vella, Camí de Ronda, cales i el far.', 'Passeig Jaume I, the Font Lluminosa, Torre Vella, the Camí de Ronda, coves and the lighthouse.'),
 ('Hoteles de playa, apartamentos, campings y hoteles de PortAventura.', 'Hotels de platja, apartaments, càmpings i hotels de PortAventura.', 'Beach hotels, apartments, campsites and PortAventura hotels.'),
 ('Arroces frente al mar, cocina mediterránea, tapas, cafés y copas.', 'Arrossos davant del mar, cuina mediterrània, tapes, cafès i copes.', 'Seaside rice dishes, Mediterranean cooking, tapas, cafés and drinks.'),
 ('>Playas y ocio<', '>Platges i lleure<', '>Beaches & fun<'),
 ('Playas y calas, barcos, deportes náuticos, PortAventura y Aquopolis.', 'Platges i cales, vaixells, esports nàutics, PortAventura i Aquopolis.', 'Beaches and coves, boats, water sports, PortAventura and Aquopolis.'),
 ('>Tiendas y negocios<', '>Botigues i negocis<', '>Shops & businesses<'),
 ('Mercados, supermercados, comercio y servicios del día a día.', 'Mercats, supermercats, comerç i serveis del dia a dia.', 'Markets, supermarkets, shops and everyday services.'),
 ('CAP 24 horas, hospitales, farmacias, dentistas y veterinarios.', 'CAP 24 hores, hospitals, farmàcies, dentistes i veterinaris.', '24-hour health centre, hospitals, pharmacies, dentists and vets.'),
 ('>Vivir en Salou<', '>Viure a Salou<', '>Living in Salou<'),
 ('Vivienda, trabajo, tren y bus, educación, deporte y trámites.', 'Habitatge, treball, tren i bus, educació, esport i tràmits.', 'Housing, work, trains and buses, education, sport and paperwork.'),
 ('Cós Blanc, Nits Daurades, Sant Antoni, Festa Major de Vila-seca y más.', 'Cós Blanc, Nits Daurades, Sant Antoni, Festa Major de Vila-seca i més.', 'Cós Blanc, Nits Daurades, Sant Antoni, Vila-seca\'s Festa Major and more.'),
 ('>Directorio<', '>Directori<', '>Directory<'),
 ('Todos los negocios de Salou, Vila-seca y La Pineda, con buscador, zonas y mapa.', 'Tots els negocis de Salou, Vila-seca i la Pineda, amb cercador, zones i mapa.', 'Every business in Salou, Vila-seca and La Pineda, with search, areas and a map.'),
 ('Vila-seca y La Pineda, la otra mitad', 'Vila-seca i la Pineda, l\'altra meitat', 'Vila-seca and La Pineda, the other half'),
 ('Salou fue parte de Vila-seca hasta 1989. Hoy son dos municipios que se viven como uno: un pueblo con castillo, una playa de más de tres kilómetros y PortAventura justo en medio.',
  'Salou va ser part de Vila-seca fins al 1989. Avui són dos municipis que es viuen com un de sol: un poble amb castell, una platja de més de tres quilòmetres i PortAventura just al mig.',
  'Salou was part of Vila-seca until 1989. Today they are two municipalities that feel like one: a village with a castle, a beach more than three kilometres long and PortAventura right in between.'),
 ('Castillo de los Sicart, iglesia de Sant Esteve, Celler de 1917, Torre d\'en Dolça y fiestas como Sant Antoni.', 'Castell dels Sicart, església de Sant Esteve, Celler del 1917, Torre d\'en Dolça i festes com Sant Antoni.', 'The Sicart castle, the church of Sant Esteve, the 1917 winery, Torre d\'en Dolça and festivals like Sant Antoni.'),
 ('Playas anchas y tranquilas, Passeig de Pau Casals, Aquopolis, Aquum Spa y hoteles frente al mar.', 'Platges amples i tranquil·les, Passeig de Pau Casals, Aquopolis, Aquum Spa i hotels davant del mar.', 'Wide, quiet beaches, Passeig de Pau Casals, Aquopolis, Aquum Spa and seafront hotels.'),
 ('Dormir, comer y directorio', 'Dormir, menjar i directori', 'Stay, eat & directory'),
 ('Hoteles, restaurantes y todos los negocios de Vila-seca, La Pineda y PortAventura.', 'Hotels, restaurants i tots els negocis de Vila-seca, la Pineda i PortAventura.', 'Hotels, restaurants and every business in Vila-seca, La Pineda and PortAventura.'),
 ('Toda la sección Vila-seca y La Pineda', 'Tota la secció Vila-seca i la Pineda', 'The full Vila-seca & La Pineda section'),
 ('Fotos de Wikimedia Commons:', 'Fotos de Wikimedia Commons:', 'Photos from Wikimedia Commons:'),
 ('El tiempo en Salou', 'El temps a Salou', 'Weather in Salou'),
 ('"today":"Hoy","rain":"lluvia","wind":"viento","sea":"Agua del mar","src":"Datos: ","off":"Previsión oficial (Meteocat)"', '"today":"Avui","rain":"pluja","wind":"vent","sea":"Aigua del mar","src":"Dades: ","off":"Previsió oficial (Meteocat)"', '"today":"Today","rain":"rain","wind":"wind","sea":"Sea","src":"Data: ","off":"Official forecast (Meteocat)"'),
 ('"L":"es"', '"L":"ca"', '"L":"en"'), ('ssiwx-es', 'ssiwx-ca', 'ssiwx-en'),
 ('Datos:', 'Dades:', 'Data:'), ('Previsión oficial (Meteocat)', 'Previsió oficial (Meteocat)', 'Official forecast (Meteocat)'),
 ('Grandes citas del año en Salou y Vila-seca', 'Grans cites de l\'any a Salou i Vila-seca', 'Big dates of the year in Salou and Vila-seca'), ('Ver toda la agenda →', 'Veure tota l\'agenda →', 'See all events →'),
 ('Tu opinión', 'La teva opinió', 'Your voice'), ('Esta guía la hacemos entre todos.', 'Aquesta guia la fem entre tots.', 'We make this guide together.'),
 ('Opina, corrige y propone. Cada aportación se revisa antes de publicarse para que la guía sea fiable.', 'Opina, corregeix i proposa. Cada aportació es revisa abans de publicar-se perquè la guia sigui fiable.', 'Comment, correct and suggest. Every contribution is reviewed before it goes live so the guide stays reliable.'),
 ('Opina sobre un sitio', 'Opina sobre un lloc', 'Review a place'), ('Reseñas de usuarios verificados.', 'Ressenyes d\'usuaris verificats.', 'Reviews from verified users.'),
 ('Corrige una ficha', 'Corregeix una fitxa', 'Correct a listing'), ('¿Ha cambiado un horario? Avísanos.', 'Ha canviat un horari? Avisa\'ns.', 'Have opening hours changed? Let us know.'),
 ('Colabora con el proyecto', 'Col·labora amb el projecte', 'Collaborate with the project'), ('Buscamos socios y colaboradores para hacer crecer la red de guías.', 'Busquem socis i col·laboradors per fer créixer la xarxa de guies.', 'We are looking for partners and contributors to grow the network of guides.'),
 ('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), ('Web propia, ficha destacada y promoción local.', 'Web pròpia, fitxa destacada i promoció local.', 'Your own website, a featured listing and local promotion.'),
 ('Lo oficial, a un clic', 'Allò oficial, a un clic', 'Official sources, one click away'),
 ('No duplicamos trámites ni información institucional: te llevamos directamente a la fuente.', 'No dupliquem tràmits ni informació institucional: et portem directament a la font.', 'We don\'t duplicate official procedures or information: we take you straight to the source.'),
 ('Turismo de Salou ↗', 'Turisme de Salou ↗', 'Salou Tourism ↗'), ('Emergencias · 112', 'Emergències · 112', 'Emergencies · 112'),
 ('La Platja Llarga, entre pinos, en el Cap de Salou', 'La Platja Llarga, entre pins, al Cap de Salou', 'Platja Llarga among the pines on Cap de Salou'),
 ('Platja Llarga y Cap de Salou', 'Platja Llarga i Cap de Salou', 'Platja Llarga and Cap de Salou'),
]
HOME_LINKS = {'/farmacia-de-guardia-en-salou/': 'farmacia', '/vivir-en-salou/salud/': 'salud', '/agenda/': 'agenda', '/mercados-de-salou/': 'mercado', '/playas-y-ocio/': 'vino',
              '/donde-aparcar-en-salou/': 'aparcar', '/vivir-en-salou/transporte/': 'transporte', '/vivir-en-salou/vivienda/': 'vivienda', '/vivir-en-salou/trabajo/': 'trabajo',
              '/mapa/': 'mapa', '/visitar/': 'visitar', '/dormir/': 'dormir', '/comer-y-beber/': 'comer', '/tiendas-y-negocios/': 'comprar', '/vivir-en-salou/': 'vivir', '/directorio/': 'directorio',
              '/anade-tu-negocio/': 'anade', '/colabora/': 'colabora', '/servicios-digitales-para-empresas/': 'servicios',
              '/vila-seca-y-la-pineda/': 'vilaseca', '/vila-seca-y-la-pineda/vila-seca/': 'vs_poble', '/vila-seca-y-la-pineda/la-pineda/': 'vs_pineda'}

def home(lang):
    m = HOME_ES
    # agenda de la portada
    import agenda_live as AL
    _f, live = AL.load()
    ev = [EVENTS[i] for i in (11, 0, 1, 6, 7, 9)]
    mon = {'es': ['Dic', 'Ene', 'Feb', 'Ago', 'Ago', 'Oct'], 'ca': ['Des', 'Gen', 'Febr', 'Ag', 'Ag', 'Oct'], 'en': ['Dec', 'Jan', 'Feb', 'Aug', 'Aug', 'Oct']}[lang]
    day = ['·', '17', '·', '3', '15', '30']
    kick = {'es': ['La Pineda', 'Vila-seca', 'Salou', 'Vila-seca', 'Salou', 'Salou'], 'ca': ['La Pineda', 'Vila-seca', 'Salou', 'Vila-seca', 'Salou', 'Salou'], 'en': ['La Pineda', 'Vila-seca', 'Salou', 'Vila-seca', 'Salou', 'Salou']}[lang]
    badge = ['ink', 'sea', 'sun']
    evh = ''.join(f'<article class="ssi-event"><span class="ssi-badge ssi-badge--{badge[i % 3]}" aria-hidden="true"><span>{mon[i]}</span><b>{day[i]}</b></span><div><p class="ssi-kicker">{kick[i]}</p><h3><a href="{U("agenda", lang)}">{tr(e[2], lang)}</a></h3><p class="ssi-meta">{tr(e[1], lang)}</p></div></article>' for i, e in enumerate(ev))
    if live:
        seen = set(); L6 = []
        for e in live:
            k = e['title_ca'].split('.')[0][:18]
            if k in seen: continue
            seen.add(k); L6.append(e)
            if len(L6) == 6: break
        evh = ''.join(f'<article class="ssi-event"><span class="ssi-badge ssi-badge--{badge[i % 3]}" aria-hidden="true"><span>{AL.MON[lang][int(e["start"][5:7])-1]}</span><b>{int(e["start"][8:10])}</b></span><div><p class="ssi-kicker">{E(e["place"][:40])}</p><h3><a href="{E(e["url"])}" rel="noopener">{E(e["title_ca"])}</a></h3><p class="ssi-meta">{AL.when(e, lang)}</p></div></article>' for i, e in enumerate(L6))
        pass
    m = re.sub(r'<p class="ssi-lead-mute wp-block-paragraph">[^<]*</p><section class="ssi-finde"><div class="ssi-events">.*?</div></section>',
               lambda _: f'<section class="ssi-finde"><div class="ssi-events">{evh}</div></section>', m, count=1, flags=re.S)
    # directorio: fichas destacadas (más valoradas con muchas opiniones, de secciones distintas)
    pick = []
    for sub in ('cat', 'tapas', 'hotel', 'cafe', 'nautic', 'fornpa'):
        c = sorted((x for x in F if x['sub'] == sub and x['votes'] >= 200), key=lambda x: (-(x['rating'] or 0), -x['votes']))
        if c: pick.append(c[0])
    fr = ''.join(f'<article class="ssi-fresh__item ssi-fresh__item--noimg"><p class="ssi-kicker">{E(sublab(x["sub"], lang))}</p><h3><a href="{UF(x["slug"], lang)}">{E(x["name"])}</a></h3><p class="ssi-meta">{E(x["street"])}</p></article>' for x in pick[:4])
    m = re.sub(r'<div class="ssi-fresh">.*?</div>\n</div></div>', lambda _: f'<div class="ssi-fresh">{fr}</div>\n</div></div>', m, count=1, flags=re.S)
    m = m.replace('El directorio de Salou', {'es': 'Del directorio de Salou', 'ca': 'Del directori de Salou', 'en': 'From the Salou directory'}[lang])
    cr = [k for k in ('hero', 'passeig', 'llevant', 'capellans', 'crancs', 'xalet', 'smm', 'estacio', 'portaventura', 'ronda', 'castell', 'pinedabeach') if has(k)]
    seen = set(); cl = []
    for k in cr:
        i = IMG[k]
        if i['page'] in seen: continue
        seen.add(i['page']); cl.append(f'<a href="{E(i["page"])}" rel="noopener">{E(i["artist"])}</a> ({E(i["lic"])})')
    m = m.replace('@@CREDITS@@', 'Fotos de Wikimedia Commons: ' + ' · '.join(cl))
    m = m.replace('Ver directorio →', {'es': 'Ver directorio →', 'ca': 'Veure el directori →', 'en': 'See the directory →'}[lang])
    # búsqueda: al directorio
    m = re.sub(r'<form class="ssi-search"[^>]*action="[^"]*"', f'<form class="ssi-search" role="search" method="get" action="{U("directorio", lang)}"', m)
    m = m.replace('name="s"', 'name="q"')
    m = re.sub(r'<label class="screen-reader-text" for="ssi-cat">.*?</select>', '', m, flags=re.S)
    m = m.replace('<input id="ssi-q" type="search"', '<input id="ssi-q" type="search" enterkeyhint="search" spellcheck="false"')
    # imágenes
    m = m.replace('src="img/', 'src="/img/').replace('url(img/', 'url(/img/')
    m = m.replace('href="https://salou.si/', 'href="/')
    if lang != 'es':
        for es, ca, en in HOME_TR:
            m = m.replace(es, ca if lang == 'ca' else en)
        m = m.replace('/la-teva-veu/#ficha', U('voz', lang, '#ficha'))
    # enlaces internos
    def rl(mm):
        u = mm.group(1)
        return f'href="{U(HOME_LINKS[u], lang)}"' if u in HOME_LINKS else mm.group(0)
    m = re.sub(r'href="(/[^"]*)"', rl, m)
    m = m.replace('<section class="wp-block-group alignfull ssi-band ssi-vsband"', GD.home_bands(lang) + '<section class="wp-block-group alignfull ssi-band ssi-vsband"', 1)
    title = {'es': 'Salou Sí · La guía ciudadana de Salou, Vila-seca y La Pineda', 'ca': 'Salou Sí · La guia ciutadana de Salou, Vila-seca i la Pineda', 'en': 'Salou Sí · The citizens\' guide to Salou, Vila-seca and La Pineda'}[lang]
    desc = {'es': 'Guía ciudadana de Salou, Vila-seca y La Pineda: playas y calas, qué ver, dónde comer y dormir, PortAventura, salud, farmacias, agenda y directorio de negocios.',
            'ca': 'Guia ciutadana de Salou, Vila-seca i la Pineda: platges i cales, què veure, on menjar i dormir, PortAventura, salut, farmàcies, agenda i directori de negocis.',
            'en': 'Citizens\' guide to Salou, Vila-seca and La Pineda: beaches and coves, sights, where to eat and stay, PortAventura, health, pharmacies, events and business directory.'}[lang]
    m += BLOG.home_block(lang)
    return title, desc, m, None

PAGES = {'home': home, 'pa': GD.pa_hub, 'plan': GD.plan_hub, 'vilaseca': vilaseca, 'vs_poble': vs_poble, 'vs_pineda': vs_pineda, 'visitar': visitar, 'dormir': dormir, 'comer': comer, 'vino': vino, 'comprar': comprar, 'vivir': vivir, 'salud': salud,
         'vivienda': vivienda, 'barrios': barrios, 'trabajo': trabajo, 'transporte': transporte, 'ninos': ninos, 'deporte': deporte,
         'farmacia': farmacia, 'mercado': mercado, 'aparcar': aparcar, 'mapa': mapa, 'agenda': agenda, 'directorio': directorio,
         'historia': historia, 'personajes': personajes, 'acerca': acerca, 'anade': anade, 'voz': voz, 'colabora': colabora, 'normas': normas, 'legal': legal,
         'privacidad': privacidad, 'cookies': cookies, 'servicios': servicios, 'creditos': creditos}

def build_search():
    import unicodedata
    def nk(*xs):
        t = ' '.join(str(x) for x in xs if x)
        return ' ' + re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()).strip() + ' '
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
        for g in GD.GUIDES:
            n = GD.L3(g['nav'], lang)
            out.append([n, GD.GU(g, lang), 'page', GD.L3(GD.HUBS[g['hub']]['name'], lang), nk(n, GD.L3(g['title'], lang), GD.L3(g['desc'], lang)), 4.5])
        from content5 import BARRIS, barri_url
        for b in BARRIS:
            n = L3(b['name'], lang)
            out.append([n, barri_url(b, lang), 'place', L3(b['where'], lang), nk(n, 'barrio barri neighbourhood', L3(b['where'], lang)), 5])
        for k, n, yrs, role, bio, born in P:  # noqa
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
    if not only or 'pa' in only or 'plan' in only:
        for g in GD.GUIDES:
            galts = {l: GD.GU(g, l) for l in LANGS}
            for lang in LANGS:
                title, desc, m, active = GD.guide(g, lang)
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
        _, live = AL.load()
        for lang in LANGS:  # borra fichas de eventos ya pasados
            base = OUT + U('agenda', lang)
            for dn in os.listdir(base) if os.path.isdir(base) else []:
                if os.path.isfile(os.path.join(base, dn, 'index.html')): shutil.rmtree(os.path.join(base, dn))
        for e in live:
            ealts = {l: AL.ev_url(e, l) for l in LANGS}
            for lang in LANGS:
                title, desc, m, active = event_page(e, lang)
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
        open(OUT + '/404.html', 'w').write(page('es', {'es': '/', 'ca': '/ca/', 'en': '/en/'}, 'Página no encontrada', 'salou.si', m404))
        open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
        build_search()
    print('páginas', len(urls))
