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

import agenda_live as AL
AL.BASE = {l: U('agenda', l) for l in LANGS}

CATS = {'Exposicions': ('Exposiciones', 'Exhibitions'), 'Festes': ('Fiestas', 'Festivals'), 'Cinema i teatre': ('Cine y teatro', 'Film & theatre'),
        'Concerts, dansa i espectacles': ('Conciertos, danza y espectáculos', 'Concerts, dance & shows'), 'Rutes i visites guiades': ('Rutas y visitas guiadas', 'Routes & guided tours'),
        'Esports': ('Deportes', 'Sport'), 'Fires i mercats': ('Ferias y mercados', 'Fairs & markets'), 'Xerrades i conferències': ('Charlas y conferencias', 'Talks'), 'Tallers': ('Talleres', 'Workshops'), 'Infantil': ('Infantil', 'Children')}
def catl(c, lang):
    if not c or lang == 'ca': return c
    return CATS.get(c, (c, c))[0 if lang == 'es' else 1]

def event_page(e, lang):
    T_ = lambda es, ca, en: {'es': es, 'ca': ca, 'en': en}[lang]
    A = ui('nav_agenda', lang); t = AL.title(e, lang); a = AL.abstract(e, lang)
    head = pagehead(lang, [(A, U('agenda', lang)), (t, None)], catl(e.get('cat'), lang) or A, t, AL.when(e, lang))
    im = f'<figure class="ssi-pagephoto"><img src="{E(e["img"])}" alt="{E(t)}" loading="eager" referrerpolicy="no-referrer"></figure>' if e.get('img') else ''
    rows = [(T_('Cuándo', 'Quan', 'When'), AL.when(e, lang))]
    if e.get('place'): rows.append((T_('Dónde', 'On', 'Where'), E(e['place']) + ', Calafell'))
    if e.get('cat'): rows.append((T_('Tipo', 'Tipus', 'Type'), E(catl(e['cat'], lang))))
    dl = ''.join(f'<p><b>{k}:</b> {v}</p>' for k, v in rows)
    body = band('<div class="vf-prose">' + im + (f'<p class="ssi-lead">{E(a)}</p>' if a else '') + dl +
        f'<p><a class="wp-block-button__link wp-element-button" href="{E(e["url"])}" rel="noopener">' + AL.SRC[lang] + ' ↗</a></p>' +
        '<p class="vf-src">' + T_('Información del Ayuntamiento de Calafell, traducida por Calafell Sí. Confirma horarios y entradas en la fuente oficial.', 'Informació de l\'Ajuntament de Calafell. Confirma horaris i entrades a la font oficial.', 'Information from Calafell Town Council, translated by Calafell Sí. Check times and tickets at the official source.') + '</p>' +
        f'<p><a href="{U("agenda", lang)}">← ' + T_('Toda la agenda', 'Tota l\'agenda', 'All events') + '</a></p></div>')
    return t + ' · ' + A + ' | Calafell Sí', (a or t)[:155], head + body, 'agenda'

def write(path, html_):
    p = OUT + path
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html_)

# ---------------- portada ----------------
HOME_ES = open(GEN + '/home_main_es.html', encoding='utf-8').read()
HOME_ES = HOME_ES[HOME_ES.find('>') + 1:]  # quita <main ...>
HOME_TR = [  # (es, ca, en)
 ('Los próximos actos de la agenda oficial, actualizados cada lunes.', 'Els propers actes de l\'agenda oficial, actualitzats cada dilluns.', 'Upcoming events from the official listings, updated every Monday.'), ('Sede electrónica ↗', 'Seu electrònica ↗', 'Online services ↗'),
 ('El directorio de Calafell', 'El directori de Calafell', 'The Calafell directory'),
 ('Ajuntament de Calafell ↗', 'Ajuntament de Calafell ↗', 'Calafell Town Council ↗'),
 ('Segur de Calafell', 'Segur de Calafell', 'Segur de Calafell'),
 ('>Playa, puerto y dunas</a>', '>Platja, port i dunes</a>', '>Beach, marina & dunes</a>'),
 ('>Historia y ciudad jardín</a>', '>Història i ciutat jardí</a>', '>History & garden city</a>'),
 ('Calafell y Segur: castillo, playa y mucho más.', 'Calafell i Segur: castell, platja i molt més.', 'Calafell and Segur: castle, beach and much more.'),
 ('Cinco kilómetros de playa, el castillo de la Santa Creu, la Ciudadela Ibérica, restaurantes, hoteles, salud, farmacias de guardia y agenda, en una sola guía hecha con vecinos y negocios. Lo oficial, siempre enlazado a su fuente.', 'Cinc quilòmetres de platja, el castell de la Santa Creu, la Ciutadella Ibèrica, restaurants, hotels, salut, farmàcies de guàrdia i agenda, en una sola guia feta amb veïns i negocis. Allò oficial, sempre enllaçat a la seva font.', 'Five kilometres of beach, Santa Creu castle, the Iberian Citadel, restaurants, hotels, health, duty pharmacies and events, in one guide made with residents and businesses. Official information always linked to its source.'),
 ('Buscar en la guía', 'Cerca a la guia', 'Search the guide'), ('Hoteles, restaurantes, farmacias…', 'Hotels, restaurants, farmàcies…', 'Hotels, restaurants, pharmacies…'),
 ('>Buscar<', '>Cerca<', '>Search<'),
 ('Lo más consultado', 'El més consultat', 'Most viewed'), ('Farmacia de guardia', 'Farmàcia de guàrdia', 'Duty pharmacy'), ('>Fiestas<', '>Festes<', '>Festivals<'),
 ('>Segur de Calafell<', '>Segur de Calafell<', '>Segur de Calafell<'), ('>Playas<', '>Platges<', '>Beaches<'), ('>Aparcar<', '>Aparcar<', '>Parking<'), ('Tren y bus', 'Tren i bus', 'Train & bus'),
 ('>Vivienda<', '>Habitatge<', '>Housing<'), ('>Trabajo<', '>Treball<', '>Work<'), ('>Mapa<', '>Mapa<', '>Map<'), ('>Salud<', '>Salut<', '>Health<'),
 ('Explora Calafell', 'Explora Calafell', 'Explore Calafell'), ('Nueve puertas de entrada, para visitantes y para vecinos.', 'Nou portes d\'entrada, per a visitants i per a veïns.', 'Nine ways in, for visitors and residents alike.'),
 ('>Visitar<', '>Visitar<', '>Visit<'), ('>Dormir<', '>Dormir<', '>Stay<'), ('>Comer y beber<', '>Menjar i beure<', '>Eat & drink<'), ('>Agenda<', '>Agenda<', '>What\'s on<'),
 ('Castillo de la Santa Creu, Ciudadela Ibérica, Casa Barral, el paseo marítimo y las dunas.', 'Castell de la Santa Creu, Ciutadella Ibèrica, Casa Barral, el passeig marítim i les dunes.', 'Santa Creu castle, the Iberian Citadel, Casa Barral, the seafront and the dunes.'),
 ('Hoteles frente al mar, apartamentos, campings y casas en Segur.', 'Hotels davant del mar, apartaments, càmpings i cases a Segur.', 'Seafront hotels, apartments, campsites and houses in Segur.'),
 ('Arrossejat, xató, pescado de la Confraria, tapas, cafés y copas.', 'Arrossejat, xató, peix de la Confraria, tapes, cafès i copes.', 'Arrossejat, xató, fish from the Confraria, tapas, cafés and drinks.'),
 ('>Playas y ocio<', '>Platges i lleure<', '>Beaches & fun<'),
 ('La playa del biberón, Port Segur, vela, pádel surf y el Estany Llarg.', 'La platja del biberó, Port Segur, vela, pàdel surf i l\'Estany Llarg.', 'The "baby-bottle" beach, Port Segur, sailing, paddle-boarding and the Estany Llarg lagoon.'),
 ('>Tiendas y negocios<', '>Botigues i negocis<', '>Shops & businesses<'),
 ('Mercados, supermercados, comercio y servicios del día a día.', 'Mercats, supermercats, comerç i serveis del dia a dia.', 'Markets, supermarkets, shops and everyday services.'),
 ('CAP 24 horas, hospital del Vendrell, farmacias, dentistas y veterinarios.', 'CAP 24 hores, hospital del Vendrell, farmàcies, dentistes i veterinaris.', '24-hour health centre, El Vendrell hospital, pharmacies, dentists and vets.'),
 ('>Vivir en Calafell<', '>Viure a Calafell<', '>Living in Calafell<'),
 ('Vivienda, trabajo, tren y bus, educación, deporte y trámites.', 'Habitatge, treball, tren i bus, educació, esport i tràmits.', 'Housing, work, trains and buses, education, sport and paperwork.'),
 ('Candelera, Sant Pere, Mercat Medieval, havaneres, Sant Miquel de Segur y más.', 'Candelera, Sant Pere, Mercat Medieval, havaneres, Sant Miquel de Segur i més.', 'Candelera, Sant Pere, the Medieval Market, havaneres, Sant Miquel de Segur and more.'),
 ('>Directorio<', '>Directori<', '>Directory<'),
 ('Todos los negocios de Calafell y Segur de Calafell, con buscador, zonas y mapa.', 'Tots els negocis de Calafell i Segur de Calafell, amb cercador, zones i mapa.', 'Every business in Calafell and Segur de Calafell, with search, areas and a map.'),
 ('Segur de Calafell, un mundo aparte', 'Segur de Calafell, un món a part', 'Segur de Calafell, a world of its own'),
 ('Una ciudad jardín de 1947 con su propia playa, puerto deportivo, estación de tren, iglesia románica y fiesta mayor. Pertenece a Calafell, pero tiene vida propia.', 'Una ciutat jardí del 1947 amb platja pròpia, port esportiu, estació de tren, església romànica i festa major. Pertany a Calafell, però té vida pròpia.', 'A 1947 garden city with its own beach, marina, railway station, Romanesque church and festival. It belongs to Calafell but has a life of its own.'),
 ('Sant Miquel de Segur (1238), el plan de Baldrich, el apeadero del tren y la Festa Major de Sant Miquel.', 'Sant Miquel de Segur (1238), el pla de Baldrich, el baixador del tren i la Festa Major de Sant Miquel.', 'Sant Miquel de Segur (1238), the Baldrich plan, the railway halt and the Sant Miquel festival.'),
 ('Tres kilómetros de arena, Port Segur-Calafell, dunas protegidas y el paseo hacia Cunit.', 'Tres quilòmetres de sorra, Port Segur-Calafell, dunes protegides i el passeig cap a Cunit.', 'Three kilometres of sand, Port Segur-Calafell, protected dunes and the promenade towards Cunit.'),
 ('Dormir, comer y directorio', 'Dormir, menjar i directori', 'Stay, eat & directory'),
 ('Restaurantes, comercios, salud y todos los negocios de Segur de Calafell.', 'Restaurants, comerços, salut i tots els negocis de Segur de Calafell.', 'Restaurants, shops, health and every business in Segur de Calafell.'),
 ('Todo el capítulo Segur de Calafell', 'Tot el capítol Segur de Calafell', 'The full Segur de Calafell chapter'),
 ('Fotos de Wikimedia Commons:', 'Fotos de Wikimedia Commons:', 'Photos from Wikimedia Commons:'),
 ('El tiempo en Calafell', 'El temps a Calafell', 'Weather in Calafell'),
 ('"today":"Hoy","rain":"lluvia","wind":"viento","sea":"Agua del mar","src":"Datos: ","off":"Previsión oficial (Meteocat)"', '"today":"Avui","rain":"pluja","wind":"vent","sea":"Aigua del mar","src":"Dades: ","off":"Previsió oficial (Meteocat)"', '"today":"Today","rain":"rain","wind":"wind","sea":"Sea","src":"Data: ","off":"Official forecast (Meteocat)"'),
 ('"L":"es"', '"L":"ca"', '"L":"en"'), ('ssiwx-es', 'ssiwx-ca', 'ssiwx-en'),
 ('Datos:', 'Dades:', 'Data:'), ('Previsión oficial (Meteocat)', 'Previsió oficial (Meteocat)', 'Official forecast (Meteocat)'),
 ('Próximos actos en Calafell', 'Propers actes a Calafell', 'Coming up in Calafell'), ('Ver toda la agenda →', 'Veure tota l\'agenda →', 'See all events →'),
 ('Tu opinión', 'La teva opinió', 'Your voice'), ('Esta guía la hacemos entre todos.', 'Aquesta guia la fem entre tots.', 'We make this guide together.'),
 ('Opina, corrige y propone. Cada aportación se revisa antes de publicarse para que la guía sea fiable.', 'Opina, corregeix i proposa. Cada aportació es revisa abans de publicar-se perquè la guia sigui fiable.', 'Comment, correct and suggest. Every contribution is reviewed before it goes live so the guide stays reliable.'),
 ('Opina sobre un sitio', 'Opina sobre un lloc', 'Review a place'), ('Reseñas de usuarios verificados.', 'Ressenyes d\'usuaris verificats.', 'Reviews from verified users.'),
 ('Corrige una ficha', 'Corregeix una fitxa', 'Correct a listing'), ('¿Ha cambiado un horario? Avísanos.', 'Ha canviat un horari? Avisa\'ns.', 'Have opening hours changed? Let us know.'),
 ('Colabora con el proyecto', 'Col·labora amb el projecte', 'Collaborate with the project'), ('Buscamos socios y colaboradores para hacer crecer la red de guías.', 'Busquem socis i col·laboradors per fer créixer la xarxa de guies.', 'We are looking for partners and contributors to grow the network of guides.'),
 ('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), ('Web propia, ficha destacada y promoción local.', 'Web pròpia, fitxa destacada i promoció local.', 'Your own website, a featured listing and local promotion.'),
 ('Lo oficial, a un clic', 'Allò oficial, a un clic', 'Official sources, one click away'),
 ('No duplicamos trámites ni información institucional: te llevamos directamente a la fuente.', 'No dupliquem tràmits ni informació institucional: et portem directament a la font.', 'We don\'t duplicate official procedures or information: we take you straight to the source.'),
 ('Visita Calafell ↗', 'Visita Calafell ↗', 'Visit Calafell ↗'), ('Emergencias · 112', 'Emergències · 112', 'Emergencies · 112'),
 ('La playa de Calafell con el paseo marítimo', 'La platja de Calafell amb el passeig marítim', 'Calafell beach and seafront'),
 ('Playa de Calafell', 'Platja de Calafell', 'Calafell beach'),
]
HOME_LINKS = {'/farmacia-de-guardia-en-calafell/': 'farmacia', '/vivir-en-calafell/salud/': 'salud', '/agenda/': 'agenda', '/mercados-de-calafell/': 'mercado', '/playas-y-ocio/': 'vino',
              '/donde-aparcar-en-calafell/': 'aparcar', '/vivir-en-calafell/transporte/': 'transporte', '/vivir-en-calafell/vivienda/': 'vivienda', '/vivir-en-calafell/trabajo/': 'trabajo',
              '/mapa/': 'mapa', '/visitar/': 'visitar', '/dormir/': 'dormir', '/comer-y-beber/': 'comer', '/tiendas-y-negocios/': 'comprar', '/vivir-en-calafell/': 'vivir', '/directorio/': 'directorio',
              '/anade-tu-negocio/': 'anade', '/colabora/': 'colabora', '/servicios-digitales-para-empresas/': 'servicios',
              '/segur-de-calafell/': 'vilaseca', '/segur-de-calafell/historia-y-ciudad-jardin/': 'vs_poble', '/segur-de-calafell/playa-puerto-y-dunas/': 'vs_pineda'}

def home(lang):
    m = HOME_ES
    # agenda de la portada
    import agenda_live as AL
    _f, live = AL.load()
    ev = [EVENTS[i] for i in (0, 2, 6, 8, 10, 12)]
    mon = {'es': ['Ene', 'Feb', 'Jun', 'Ago', 'Sep', 'Sep'], 'ca': ['Gen', 'Febr', 'Juny', 'Ag', 'Set', 'Set'], 'en': ['Jan', 'Feb', 'Jun', 'Aug', 'Sep', 'Sep']}[lang]
    day = ['5', '·', '29', '·', '·', '·']
    kick = {l: ['Calafell', 'Calafell Poble', 'Calafell Platja', 'Calafell Platja', 'Calafell Poble', 'Segur de Calafell'] for l in LANGS}[lang]
    badge = ['ink', 'sea', 'sun']
    evh = ''.join(f'<article class="ssi-event"><span class="ssi-badge ssi-badge--{badge[i % 3]}" aria-hidden="true"><span>{mon[i]}</span><b>{day[i]}</b></span><div><p class="ssi-kicker">{kick[i]}</p><h3><a href="{U("agenda", lang)}">{tr(e[2], lang)}</a></h3><p class="ssi-meta">{tr(e[1], lang)}</p></div></article>' for i, e in enumerate(ev))
    if live:
        seen = set(); L6 = []
        for e in live:
            k = e['title_ca'].split('.')[0][:18]
            if k in seen: continue
            seen.add(k); L6.append(e)
            if len(L6) == 6: break
        evh = ''.join(f'<article class="ssi-event"><span class="ssi-badge ssi-badge--{badge[i % 3]}" aria-hidden="true"><span>{AL.MON[lang][int(e["start"][5:7])-1]}</span><b>{int(e["start"][8:10])}</b></span><div><p class="ssi-kicker">{E(e["place"][:40])}</p><h3><a href="{E(AL.link(e, lang))}">{E(AL.title(e, lang))}</a></h3><p class="ssi-meta">{AL.when(e, lang)}</p></div></article>' for i, e in enumerate(L6))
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
    m = m.replace('El directorio de Calafell', {'es': 'Del directorio de Calafell', 'ca': 'Del directori de Calafell', 'en': 'From the Calafell directory'}[lang])
    cr = [k for k in ('hero', 'castell-b', 'platja2', 'arrossejat', 'segurplatja2', 'vilamar', 'ajuntament', 'estacio', 'havaneres', 'botigues', 'santmiquel', 'segurplatja', 'port') if has(k)]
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
    m = m.replace('href="https://calafell.si/', 'href="/')
    if lang != 'es':
        for es, ca, en in HOME_TR:
            m = m.replace(es, ca if lang == 'ca' else en)
        m = m.replace('/la-teva-veu/#ficha', U('voz', lang, '#ficha'))
    # enlaces internos
    def rl(mm):
        u = mm.group(1)
        return f'href="{U(HOME_LINKS[u], lang)}"' if u in HOME_LINKS else mm.group(0)
    m = re.sub(r'href="(/[^"]*)"', rl, m)
    title = {'es': 'Calafell Sí · La guía ciudadana de Calafell y Segur de Calafell', 'ca': 'Calafell Sí · La guia ciutadana de Calafell i Segur de Calafell', 'en': 'Calafell Sí · The citizens\' guide to Calafell and Segur de Calafell'}[lang]
    desc = {'es': 'Guía ciudadana de Calafell y Segur de Calafell: playas, castillo y Ciudadela Ibérica, qué ver, dónde comer y dormir, salud, farmacias de guardia, agenda y directorio de negocios.',
            'ca': 'Guia ciutadana de Calafell i Segur de Calafell: platges, castell i Ciutadella Ibèrica, què veure, on menjar i dormir, salut, farmàcies de guàrdia, agenda i directori de negocis.',
            'en': 'Citizens\' guide to Calafell and Segur de Calafell: beaches, the castle and Iberian Citadel, sights, where to eat and stay, health, duty pharmacies, events and business directory.'}[lang]
    m += BLOG.home_block(lang)
    return title, desc, m, None

PAGES = {'home': home, 'vilaseca': vilaseca, 'vs_poble': vs_poble, 'vs_pineda': vs_pineda, 'visitar': visitar, 'dormir': dormir, 'comer': comer, 'vino': vino, 'comprar': comprar, 'vivir': vivir, 'salud': salud,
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
    if not only or 'barrios' in only:
        from content5 import BARRIS, barri_page, barri_url
        for b in BARRIS:
            balts = {l: barri_url(b, l) for l in LANGS}
            for lang in LANGS:
                title, desc, m, active = barri_page(b, lang)
                write(balts[lang], page(lang, balts, title, desc, m, active=active))
                urls.append(balts[lang])
    if not only or 'agenda' in only:
        _f, live = AL.load()
        for e in live:
            ealts = {l: AL.link(e, l) for l in LANGS}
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
        open(OUT + '/404.html', 'w').write(page('es', {'es': '/', 'ca': '/ca/', 'en': '/en/'}, 'Página no encontrada', 'calafell.si', m404))
        open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
        build_search()
    print('páginas', len(urls))
