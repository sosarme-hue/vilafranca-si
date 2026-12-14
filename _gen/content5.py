# Barrios de Salou: índice con mapa y una página por zona
import re, math
from kit import *  # noqa
from sights import L
from fichas import F, listing

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

BARRIS = [
 dict(key='centro', c=(41.0770, 1.1360), slug=L('centro-y-passeig-jaume-i', 'centre-i-passeig-jaume-i', 'centre-and-passeig-jaume-i'),
  name=L('Centro y Passeig Jaume I', 'Centre i Passeig Jaume I', 'Centre & Passeig Jaume I'),
  where=L('Entre el puerto y la platja de Llevant', 'Entre el port i la platja de Llevant', 'Between the harbour and Llevant beach'),
  photos=['passeig', 'torre', 'smm', 'port'], sights=['passeig', 'torre', 'smm'],
  lead=L('El Salou de siempre: el núcleo antiguo de la Torre Vella, el puerto deportivo, el Passeig Jaume I y las calles comerciales.', 'El Salou de sempre: el nucli antic de la Torre Vella, el port esportiu, el Passeig Jaume I i els carrers comercials.', 'Old Salou: the Torre Vella quarter, the marina, Passeig Jaume I and the shopping streets.'),
  body=[L('Aquí nació Salou, alrededor del puerto y de la Torre Vella. Las calles cercanas a la iglesia de Santa Maria del Mar conservan algo del antiguo barrio de pescadores y comerciantes, y el puerto deportivo, con el Club Nàutic, es el punto de salida de las excursiones en barco.',
          'Aquí va néixer Salou, al voltant del port i de la Torre Vella. Els carrers propers a l\'església de Santa Maria del Mar conserven alguna cosa de l\'antic barri de pescadors i comerciants, i el port esportiu, amb el Club Nàutic, és el punt de sortida de les excursions en vaixell.',
          'Salou was born here, around the harbour and the Torre Vella. The streets near the church of Santa Maria del Mar keep something of the old quarter of fishermen and merchants, and the marina, home to the Club Nàutic, is where boat trips depart.'),
        L('El Passeig Jaume I y las calles de detrás (carrer de Barcelona, carrer Major, Via Roma con el mercado municipal) concentran comercios, restaurantes y la vida durante todo el año. Es la zona más cómoda para vivir sin coche, aunque en verano es la más concurrida.',
          'El Passeig Jaume I i els carrers del darrere (carrer de Barcelona, carrer Major, Via Roma amb el mercat municipal) concentren comerços, restaurants i la vida durant tot l\'any. És la zona més còmoda per viure sense cotxe, tot i que a l\'estiu és la més concorreguda.',
          'Passeig Jaume I and the streets behind it (Carrer de Barcelona, Carrer Major, Via Roma with the covered market) hold the shops, restaurants and year-round life. It is the easiest area to live without a car, though the busiest in summer.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), 'Passeig Jaume I, Carrer de Barcelona, Carrer Major, Via Roma'), (L('Playa', 'Platja', 'Beach'), 'Llevant')]),
 dict(key='ponent', c=(41.0760, 1.1220), slug=L('ponent-y-barenys', 'ponent-i-barenys', 'ponent-and-barenys'),
  name=L('Ponent y Barenys', 'Ponent i Barenys', 'Ponent & Barenys'),
  where=L('Al oeste del puerto, hasta Cambrils', 'A l\'oest del port, fins a Cambrils', 'West of the harbour, up to Cambrils'),
  photos=['ponent'], sights=['playas'],
  lead=L('La zona tranquila del oeste: la platja de Ponent, el paseo de Miramar y los restos de la villa romana de Barenys.', 'La zona tranquil·la de l\'oest: la platja de Ponent, el passeig de Miramar i les restes de la vil·la romana de Barenys.', 'The quiet west side: Ponent beach, the Miramar promenade and the remains of the Roman villa of Barenys.'),
  body=[L('Ponent se extiende desde el puerto hasta el límite con Cambrils, con la playa del mismo nombre, el paseo de Miramar y urbanizaciones de apartamentos y casas. Cerca de la playa se excavó la villa romana de Barenys, ocupada entre el siglo I a. C. y el II d. C.',
          'Ponent s\'estén des del port fins al límit amb Cambrils, amb la platja del mateix nom, el passeig de Miramar i urbanitzacions d\'apartaments i cases. A prop de la platja es va excavar la vil·la romana de Barenys, ocupada entre el segle I aC i el II dC.',
          'Ponent stretches from the harbour to the Cambrils boundary, with the beach of the same name, the Miramar promenade and estates of apartments and houses. The Roman villa of Barenys, occupied from the 1st century BC to the 2nd century AD, was excavated near the beach.'),
        L('Es más residencial y familiar que el centro, con mucha vida en verano y calma el resto del año. El carril bici junto al mar lleva a Cambrils en unos veinte minutos.',
          'És més residencial i familiar que el centre, amb molta vida a l\'estiu i calma la resta de l\'any. El carril bici arran de mar porta a Cambrils en uns vint minuts.',
          'It is more residential and family-oriented than the centre, lively in summer and calm the rest of the year. The seaside cycle lane reaches Cambrils in about twenty minutes.')],
  facts=[(L('Playa', 'Platja', 'Beach'), 'Ponent'), (L('Ambiente', 'Ambient', 'Feel'), L('Residencial y familiar', 'Residencial i familiar', 'Residential, family-friendly'))]),
 dict(key='norte', c=(41.0840, 1.1370), slug=L('salou-norte', 'salou-nord', 'salou-north'),
  name=L('Salou norte', 'Salou nord', 'Salou north'),
  where=L('Por encima de la antigua vía del tren', 'Per sobre de l\'antiga via del tren', 'Above the old railway line'),
  photos=['estacio'], sights=[],
  lead=L('La zona donde vive buena parte de los vecinos todo el año: Ajuntament, escuelas, instalaciones deportivas y comercio de barrio.', 'La zona on viu bona part dels veïns tot l\'any: Ajuntament, escoles, instal·lacions esportives i comerç de barri.', 'Where many year-round residents live: the town hall, schools, sports facilities and local shops.'),
  body=[L('Al norte de la antigua vía del tren, que hasta 2020 cruzaba el centro, se extienden barrios de pisos y casas con menos turismo: aquí están el Ajuntament (Passeig del 30 d\'Octubre), escuelas e institutos y equipamientos municipales. La liberación del trazado ferroviario abre la puerta a un nuevo gran paseo y al futuro tranvía.',
          'Al nord de l\'antiga via del tren, que fins al 2020 travessava el centre, s\'estenen barris de pisos i cases amb menys turisme: aquí hi ha l\'Ajuntament (Passeig del 30 d\'Octubre), escoles i instituts i equipaments municipals. L\'alliberament del traçat ferroviari obre la porta a un nou gran passeig i al futur tramvia.',
          'North of the old railway, which crossed the centre until 2020, lie neighbourhoods of flats and houses with less tourism: the town hall (Passeig del 30 d\'Octubre), schools and municipal facilities are here. Freeing the old rail corridor opens the way for a new boulevard and the future tram.')],
  facts=[(L('Servicios', 'Serveis', 'Services'), L('Ajuntament, escuelas, deporte', 'Ajuntament, escoles, esport', 'Town hall, schools, sport'))]),
 dict(key='llevant', c=(41.0715, 1.1480), slug=L('capellans-y-llenguadets', 'capellans-i-llenguadets', 'capellans-and-llenguadets'),
  name=L('Capellans y Llenguadets', 'Capellans i Llenguadets', 'Capellans & Llenguadets'),
  where=L('Al final del paseo, camino del cabo', 'Al final del passeig, camí del cap', 'At the end of the promenade, towards the cape'),
  photos=['capellans', 'ronda'], sights=['ronda'],
  lead=L('La zona de grandes hoteles al final del Passeig Jaume I, con la platja dels Capellans, la cala dels Llenguadets y la animación nocturna.', 'La zona de grans hotels al final del Passeig Jaume I, amb la platja dels Capellans, la cala dels Llenguadets i l\'animació nocturna.', 'The big-hotel area at the end of Passeig Jaume I, with Capellans beach, Llenguadets cove and the nightlife.'),
  body=[L('Entre la Font Lluminosa y el inicio del Cap de Salou se concentran hoteles, apartamentos, bares y locales nocturnos. La pequeña platja dels Capellans y la cala dels Llenguadets están a pie de calle, y aquí empieza el Camí de Ronda.',
          'Entre la Font Lluminosa i l\'inici del Cap de Salou es concentren hotels, apartaments, bars i locals nocturns. La petita platja dels Capellans i la cala dels Llenguadets són a peu de carrer, i aquí comença el Camí de Ronda.',
          'Between the Font Lluminosa and the start of Cap de Salou you will find hotels, apartments, bars and nightclubs. Little Capellans beach and Llenguadets cove are right there, and the Camí de Ronda starts here.'),
        L('Es la zona más turística: muy animada de abril a octubre y muy tranquila en invierno, cuando muchos hoteles cierran.', 'És la zona més turística: molt animada d\'abril a octubre i molt tranquil·la a l\'hivern, quan molts hotels tanquen.', 'It is the most touristy area: very lively from April to October and very quiet in winter, when many hotels close.')],
  facts=[(L('Playas', 'Platges', 'Beaches'), 'Capellans, Llenguadets'), (L('Ambiente', 'Ambient', 'Feel'), L('Turístico y nocturno en temporada', 'Turístic i nocturn en temporada', 'Touristy, nightlife in season'))]),
 dict(key='cap', c=(41.0620, 1.1630), slug=L('cap-salou', 'cap-salou', 'cap-salou'),
  name=L('Cap Salou y Platja Llarga', 'Cap Salou i Platja Llarga', 'Cap Salou & Platja Llarga'),
  where=L('El cabo entre Salou y La Pineda', 'El cap entre Salou i la Pineda', 'The cape between Salou and La Pineda'),
  photos=['llarga', 'far', 'crancs', 'aerial'], sights=['ronda', 'far'],
  lead=L('Urbanizaciones entre pinos, calas de agua transparente, el faro y la Platja Llarga: la cara más natural de Salou.', 'Urbanitzacions entre pins, cales d\'aigua transparent, el far i la Platja Llarga: la cara més natural de Salou.', 'Residential estates among the pines, clear-water coves, the lighthouse and Platja Llarga: Salou\'s most natural side.'),
  body=[L('El Cap de Salou es una península cubierta de pinos con casas, villas y algunos hoteles. Su litoral rocoso esconde las mejores calas: Crancs, Font, Penya Tallada, Vinya y Morisca, unidas por el Camí de Ronda. En la punta está el faro de 1858.',
          'El Cap de Salou és una península coberta de pins amb cases, viles i alguns hotels. El litoral rocós amaga les millors cales: Crancs, Font, Penya Tallada, Vinya i Morisca, unides pel Camí de Ronda. A la punta hi ha el far del 1858.',
          'Cap de Salou is a pine-covered peninsula with houses, villas and a few hotels. Its rocky shore hides the best coves, Crancs, Font, Penya Tallada, Vinya and Morisca, linked by the Camí de Ronda. The 1858 lighthouse stands at the tip.'),
        L('Es una zona tranquila y con cuestas, mejor con coche o bici. Desde aquí La Pineda y PortAventura quedan a pocos minutos.', 'És una zona tranquil·la i amb pujades, millor amb cotxe o bici. Des d\'aquí la Pineda i PortAventura queden a pocs minuts.', 'It is quiet and hilly, best with a car or bike. La Pineda and PortAventura are a few minutes away.')],
  facts=[(L('Playas y calas', 'Platges i cales', 'Beaches & coves'), 'Platja Llarga, Crancs, Font, Penya Tallada, Vinya'), (L('Ambiente', 'Ambient', 'Feel'), L('Residencial, naturaleza', 'Residencial, natura', 'Residential, nature'))]),
]

def barri_url(b, lang):
    return U('barrios', lang) + b['slug'][LI[lang]] + '/'

def first_photo(b):
    return next((k for k in b['photos'] if has(k)), None)

def barri_cards(lang, exclude=None):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    h = ''
    for b in BARRIS:
        if b['key'] == exclude: continue
        k = first_photo(b); n = L3(b['name'], lang); u = barri_url(b, lang)
        im = f'<a href="{u}" tabindex="-1" aria-hidden="true">{img(k, n)}</a>' if k else ''
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if k else ''
        h += (f'<article class="vf-sight">{im}<div class="vf-sight__b"><h3><a href="{u}">{E(n)}</a></h3><p class="vf-meta">{E(L3(b["where"], lang))}</p>'
              f'<p>{E(L3(b["lead"], lang))}</p><p class="ssi-more"><a href="{u}">{T_("Conocer la zona", "Coneix la zona", "Explore the area")} →</a></p></div>{cr}</article>')
    return f'<div class="vf-sights">{h}</div>'

def barri_biz(b):
    out = [x for x in F if x['z'] == b['key']]
    out.sort(key=lambda x: -(x.get('votes') or 0))
    return out

def bmap(lang, cur=None, pts=None, z=14, sm=False):
    import json as _j
    P = [[b['c'][0], b['c'][1], L3(b['name'], lang), barri_url(b, lang), 1 if b['key'] == cur else 0] for b in BARRIS]
    P += pts or []
    c = next((b['c'] for b in BARRIS if b['key'] == cur), (41.0745, 1.1420))
    return f'<div class="vf-bmap{" vf-bmap--sm" if sm else ""}" data-c="{c[0]},{c[1]}" data-z="{z}" data-pts=\'{E(_j.dumps(P, ensure_ascii=False))}\' role="img" aria-label="Mapa"></div>'

SERV = ['farm', 'publ', 'clinic', 'mercat', 'cult', 'edu', 'dent']

def barri_page(b, lang):
    from content4 import SIGHTS, sight_url
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    n = L3(b['name'], lang)
    ph = first_photo(b)
    head = pagehead(lang, [(T_('Vivir', 'Viure', 'Living'), U('vivir', lang)), (T_('Barrios', 'Barris', 'Neighbourhoods'), U('barrios', lang)), (n, None)],
                    L3(b['where'], lang), n + ' · Salou', E(L3(b['lead'], lang)), ph, n)
    facts = ''.join(f'<div><dt>{E(L3(a, lang))}</dt><dd>{E(L3(c, lang))}</dd></div>' for a, c in b['facts'])
    sl = [s for s in SIGHTS if s['key'] in b['sights']]
    if sl:
        facts += f'<div><dt>{T_("Qué ver", "Què veure", "What to see")}</dt><dd>' + ', '.join(f'<a href="{sight_url(s, lang)}">{E(L3(s["name"], lang))}</a>' for s in sl) + '</dd></div>'
    side = f'<aside class="vf-facts"><h2 class="ssi-h2 ssi-h2--sm">{T_("Lo esencial", "L\'essencial", "At a glance")}</h2><dl>{facts}</dl></aside>'
    body = ''.join(f'<p>{E(L3(p, lang))}</p>' for p in b['body'])
    art = band(f'<div class="vf-sightpage">{side}<div class="vf-sightpage__txt">{body}</div></div>')
    biz = barri_biz(b)
    serv = [x for x in biz if x['sub'] in SERV]
    pts = [[float(x['lat']), float(x['lon']), E(x['name']), UF(x['slug'], lang), 2] for x in serv]
    mp = band(h2(T_(f'Mapa de {n}', f'Mapa de {n}', f'Map of {n}')) + bmap(lang, b['key'], pts, z=15) +
              f'<p class="vf-src">{T_("Situación aproximada. Los puntos verdes son farmacias, servicios y equipamientos.", "Situació aproximada. Els punts verds són farmàcies, serveis i equipaments.", "Approximate location. Green dots are pharmacies, services and facilities.")}</p>')
    more = [k for k in b['photos'] if has(k) and k != ph]
    gal = band(h2(T_('Fotos', 'Fotos', 'Photos')) + figs(lang, [(k, n, E(IMG[k].get('title', n).replace('File:', '').rsplit('.', 1)[0])) for k in more]), soft=True) if more else ''
    bz = band(h2(T_(f'Negocios y servicios en {n}', f'Negocis i serveis a {n}', f'Businesses and services in {n}')) + listing(lang, biz, None, page=24, show_zone=False, cta=False)) if biz else ''
    rel = band(h2(T_('Otras zonas', 'Altres zones', 'Other areas')) + barri_cards(lang, exclude=b['key']) +
               more_link(T_('Volver a Barrios de Salou', 'Torna a Barris de Salou', 'Back to Neighbourhoods of Salou'), U('barrios', lang)), soft=True)
    title = n + ' · ' + T_('Barrios de Salou', 'Barris de Salou', 'Neighbourhoods of Salou') + ' | Salou Sí'
    return title, L3(b['lead'], lang)[:155], head + art + mp + gal + bz + rel, 'vivir'

def barrios_index_body(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = ('<div class="vf-prose"><p>' + T_(
        'Salou se recorre de oeste a este siguiendo la costa: Ponent y Barenys, el centro con el puerto y el Passeig Jaume I, Capellans y Llenguadets y, al final, el Cap de Salou y la Platja Llarga. Por encima de la antigua vía del tren está Salou norte, donde vive buena parte de los vecinos todo el año. Vila-seca y La Pineda tienen su propia sección.',
        'Salou es recorre d\'oest a est seguint la costa: Ponent i Barenys, el centre amb el port i el Passeig Jaume I, Capellans i Llenguadets i, al final, el Cap de Salou i la Platja Llarga. Per sobre de l\'antiga via del tren hi ha Salou nord, on viu bona part dels veïns tot l\'any. Vila-seca i la Pineda tenen la seva pròpia secció.',
        'Salou runs west to east along the coast: Ponent and Barenys, the centre with the harbour and Passeig Jaume I, Capellans and Llenguadets and, at the end, Cap de Salou and Platja Llarga. Above the old railway line is Salou north, where many year-round residents live. Vila-seca and La Pineda have their own section.') +
        f' <a href="{U("vilaseca", lang)}">' + T_('Ir a Vila-seca y La Pineda →', 'Anar a Vila-seca i la Pineda →', 'Go to Vila-seca & La Pineda →') + '</a></p></div>')
    mapa = band(h2(T_('Mapa de Salou por zonas', 'Mapa de Salou per zones', 'Map of Salou by area')) + bmap(lang, None, None, z=14) +
                f'<p class="vf-src">{T_("Pulsa una zona para ver su página. Situación aproximada.", "Prem una zona per veure la seva pàgina. Situació aproximada.", "Tap an area to open its page. Approximate locations.")}</p>')
    return band(intro) + mapa + band(barri_cards(lang)) + band(f'<p class="vf-src">{T_("En el directorio puedes filtrar los negocios por estas mismas zonas.", "Al directori pots filtrar els negocis per aquestes mateixes zones.", "In the directory you can filter businesses by these same areas.")} <a href="{U("directorio", lang)}">{ui("dir", lang)} →</a></p>', soft=True)
