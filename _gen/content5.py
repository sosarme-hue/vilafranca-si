# Barrios de Calafell: índice con mapa y una página por zona
import re, math
from kit import *  # noqa
from sights import L
from fichas import F, listing

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

BARRIS = [
 dict(key='poble', c=(41.2003, 1.5690), slug=L('calafell-poble', 'calafell-poble', 'calafell-poble'),
  name=L('Calafell Poble', 'Calafell Poble', 'Calafell Poble'),
  where=L('El pueblo antiguo, a 2 km del mar', 'El poble antic, a 2 km del mar', 'The old village, 2 km inland'),
  photos=['carrermajor', 'castell', 'santacreu', 'ajuntament', 'rellotge'], sights=['castell', 'poble'],
  lead=L('El núcleo histórico al pie del castillo: Ayuntamiento, parroquia de la Santa Creu, calles medievales y vida de pueblo todo el año.', 'El nucli històric al peu del castell: Ajuntament, parròquia de la Santa Creu, carrers medievals i vida de poble tot l\'any.', 'The historic core below the castle: town hall, Santa Creu parish church, medieval lanes and village life all year round.'),
  body=[L('Calafell Poble es el origen del municipio y su capital administrativa: aquí están el Ayuntamiento, en la plaça de Catalunya, la parroquia, el castillo y buena parte de los servicios municipales. Sus calles empinadas, con casas de piedra y relojes de sol, tienen un ritmo tranquilo y muy diferente del de la playa.',
          'Calafell Poble és l\'origen del municipi i la seva capital administrativa: aquí hi ha l\'Ajuntament, a la plaça de Catalunya, la parròquia, el castell i bona part dels serveis municipals. Els seus carrers costeruts, amb cases de pedra i rellotges de sol, tenen un ritme tranquil i molt diferent del de la platja.',
          'Calafell Poble is where the town began and remains its administrative centre: the town hall on Plaça de Catalunya, the parish church, the castle and many council services are here. Its steep lanes of stone houses and sundials keep a calm pace, very different from the beach.'),
        L('Alrededor del casco antiguo han crecido barrios de casas y pisos. Es un buen lugar para vivir si buscas ambiente de pueblo, con la playa a cinco minutos en coche o en autobús urbano.',
          'Al voltant del nucli antic hi han crescut barris de cases i pisos. És un bon lloc per viure si busques ambient de poble, amb la platja a cinc minuts en cotxe o en autobús urbà.',
          'Neighbourhoods of houses and flats have grown up around the old core. It is a good place to live if you want a village feel, with the beach five minutes away by car or town bus.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), 'Plaça de Catalunya, Carrer Major, Carrer de les Penyes'), (L('Fiestas', 'Festes', 'Festivals'), L('Candelera, Santa Creu, Mercado Medieval', 'Candelera, Santa Creu, Mercat Medieval', 'Candelera, Santa Creu, Medieval Market'))]),
 dict(key='vilarenc', c=(41.1925, 1.5720), slug=L('el-vilarenc-y-la-estacion', 'el-vilarenc-i-l-estacio', 'el-vilarenc-and-the-station'),
  name=L('El Vilarenc y la estación', 'El Vilarenc i l\'estació', 'El Vilarenc and the station'),
  where=L('Entre el pueblo y la playa', 'Entre el poble i la platja', 'Between the village and the beach'),
  photos=['estacio', 'masvilarenc', 'vilarenc'], sights=['vilarenc'],
  lead=L('La franja que une los dos Calafells, alrededor de la estación de tren, el Mas Vilarenc y los equipamientos deportivos.', 'La franja que uneix els dos Calafells, al voltant de l\'estació de tren, el Mas Vilarenc i els equipaments esportius.', 'The strip that joins the two Calafells, around the railway station, Mas Vilarenc and the sports facilities.'),
  body=[L('Entre la vía del tren y la carretera hacia el pueblo, el Vilarenc reúne la estación de Rodalies, escuelas, instalaciones deportivas, supermercados y bloques de pisos donde vive mucha gente todo el año. El passeig de la Unió, con la Cooperativa Agrícola y el Mas Vilarenc, es el eje que sube al pueblo.',
          'Entre la via del tren i la carretera cap al poble, el Vilarenc reuneix l\'estació de Rodalies, escoles, instal·lacions esportives, supermercats i blocs de pisos on viu molta gent tot l\'any. El passeig de la Unió, amb la Cooperativa Agrícola i el Mas Vilarenc, és l\'eix que puja al poble.',
          'Between the railway and the road up to the village, El Vilarenc has the Rodalies station, schools, sports facilities, supermarkets and blocks of flats where many people live all year. Passeig de la Unió, with the Agricultural Cooperative and Mas Vilarenc, is the avenue that climbs to the village.'),
        L('Es la zona más práctica para quien va a trabajar a Barcelona o Tarragona en tren.', 'És la zona més pràctica per a qui va a treballar a Barcelona o Tarragona en tren.', 'It is the most practical area for commuting to Barcelona or Tarragona by train.')],
  facts=[(L('Transporte', 'Transport', 'Transport'), L('Estación de Calafell (R2 Sud)', 'Estació de Calafell (R2 Sud)', 'Calafell station (R2 Sud)')), (L('Ambiente', 'Ambient', 'Feel'), L('Residencial, práctico', 'Residencial, pràctic', 'Residential, practical'))]),
 dict(key='platja', c=(41.1875, 1.5690), slug=L('calafell-platja', 'calafell-platja', 'calafell-platja'),
  name=L('Calafell Platja', 'Calafell Platja', 'Calafell Platja'),
  where=L('El antiguo barrio de pescadores, frente al mar', 'L\'antic barri de pescadors, davant del mar', 'The old fishing quarter on the seafront'),
  photos=['hero', 'botigues', 'barral', 'confraria', 'santpere'], sights=['platja', 'barral'],
  lead=L('El centro comercial y turístico de Calafell: el paseo marítimo, la illa de vianants, el mercado, Sant Pere Pescador y la Casa Barral.', 'El centre comercial i turístic de Calafell: el passeig marítim, l\'illa de vianants, el mercat, Sant Pere Pescador i la Casa Barral.', 'Calafell\'s shopping and holiday hub: the promenade, the pedestrian zone, the market, Sant Pere Pescador church and Casa Barral.'),
  body=[L('Calafell Platja nació como barrio de pescadores a finales del siglo XVIII y hoy es la zona con más vida del municipio. El Passeig Marítim de Sant Joan de Déu concentra restaurantes y terrazas; detrás, la illa de vianants y las calles de alrededor tienen la mayoría de las tiendas, y el Mercado Municipal está en la carretera del Sanatori.',
          'Calafell Platja va néixer com a barri de pescadors a finals del segle XVIII i avui és la zona amb més vida del municipi. El Passeig Marítim de Sant Joan de Déu concentra restaurants i terrasses; al darrere, l\'illa de vianants i els carrers del voltant tenen la majoria de les botigues, i el Mercat Municipal és a la carretera del Sanatori.',
          'Calafell Platja began as a fishing quarter in the late 18th century and is now the liveliest part of town. Passeig Marítim de Sant Joan de Déu is lined with restaurants and terraces; behind it, the pedestrian zone and surrounding streets hold most of the shops, and the Municipal Market is on Carretera del Sanatori.'),
        L('Se llena en verano, pero mantiene vida todo el año gracias a los vecinos que viven en sus pisos. Aquí se celebran Sant Pere, las havaneres y el Carnaval.', 'S\'omple a l\'estiu, però manté vida tot l\'any gràcies als veïns que viuen als seus pisos. Aquí se celebren Sant Pere, les havaneres i el Carnaval.', 'It fills up in summer but stays lively all year thanks to the many residents in its flats. Sant Pere, the havaneres and Carnival are celebrated here.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), 'Passeig Marítim de Sant Joan de Déu, Carrer de Sant Pere, Av. de Sant Joan de Déu'), (L('Playa', 'Platja', 'Beach'), L('Playa de Calafell', 'Platja de Calafell', 'Calafell beach'))]),
 dict(key='costa', c=(41.1890, 1.5810), slug=L('platja-este-y-la-ciutadella', 'platja-est-i-la-ciutadella', 'east-beach-and-the-citadel'),
  name=L('Platja este y la Ciutadella', 'Platja est i la Ciutadella', 'East beach and the Citadel'),
  where=L('Al este de Calafell Platja', 'A l\'est de Calafell Platja', 'East of Calafell Platja'),
  photos=['ciutadella', 'platja2'], sights=['ciutadella'],
  lead=L('Apartamentos frente al mar, el tramo más tranquilo de la playa de Calafell y la Ciudadela Ibérica de les Toixoneres.', 'Apartaments davant del mar, el tram més tranquil de la platja de Calafell i la Ciutadella Ibèrica de les Toixoneres.', 'Seafront apartments, the quietest stretch of Calafell beach and the Iberian Citadel of Les Toixoneres.'),
  body=[L('Siguiendo el paseo hacia el este, los edificios de apartamentos se vuelven más bajos y espaciados. Junto a la carretera C-31 está la Ciudadela Ibérica, y la playa se vuelve más ancha y tranquila.',
          'Seguint el passeig cap a l\'est, els edificis d\'apartaments es tornen més baixos i espaiats. Al costat de la carretera C-31 hi ha la Ciutadella Ibèrica, i la platja es torna més ampla i tranquil·la.',
          'Following the promenade east, the apartment blocks become lower and more spread out. The Iberian Citadel stands beside the C-31 road, and the beach becomes wider and quieter.'),
        L('Es una zona sobre todo de segunda residencia, muy tranquila fuera del verano.', 'És una zona sobretot de segona residència, molt tranquil·la fora de l\'estiu.', 'It is mostly holiday homes and very quiet outside summer.')],
  facts=[(L('Qué hay', 'Què hi ha', 'Highlights'), L('Ciudadela Ibérica, playa ancha', 'Ciutadella Ibèrica, platja ampla', 'Iberian Citadel, wide beach'))]),
 dict(key='masmel', c=(41.1920, 1.5890), slug=L('mas-mel', 'mas-mel', 'mas-mel'),
  name=L('Mas Mel', 'Mas Mel', 'Mas Mel'),
  where=L('Entre Calafell y Segur', 'Entre Calafell i Segur', 'Between Calafell and Segur'),
  photos=['estany'], sights=['estany'],
  lead=L('El barrio entre Calafell Platja y Segur: casas, la zona comercial de la C-31, la laguna del Estany Llarg y la playa de Mas Mel.', 'El barri entre Calafell Platja i Segur: cases, la zona comercial de la C-31, la llacuna de l\'Estany Llarg i la platja de Mas Mel.', 'The district between Calafell Platja and Segur: houses, the C-31 shopping area, the Estany Llarg lagoon and Mas Mel beach.'),
  body=[L('Mas Mel, con unos 2.300 vecinos, es un barrio sobre todo de casas que va del mar a la carretera C-31. Junto a la carretera está la principal zona comercial del municipio, con supermercados, tiendas de electrónica y cines. Junto al mar está el Estany Llarg, el último resto de las antiguas lagunas litorales, y la playa de l\'Estany-Mas Mel.',
          'Mas Mel, amb uns 2.300 veïns, és un barri sobretot de cases que va del mar a la carretera C-31. Al costat de la carretera hi ha la principal zona comercial del municipi, amb supermercats, botigues d\'electrònica i cinemes. Arran de mar hi ha l\'Estany Llarg, l\'última resta de les antigues llacunes litorals, i la platja de l\'Estany-Mas Mel.',
          'Mas Mel, home to about 2,300 people, is a mostly residential district running from the sea up to the C-31 road. Along the road is the town\'s main shopping area, with supermarkets, electronics stores and a cinema. By the sea lies the Estany Llarg, the last remnant of the old coastal lagoons, and l\'Estany-Mas Mel beach.'),
        L('Fuera de la zona comercial es un barrio residencial y tranquilo.', 'Fora de la zona comercial és un barri residencial i tranquil.', 'Away from the shopping area it is a quiet residential district.')],
  facts=[(L('Ambiente', 'Ambient', 'Feel'), L('Residencial y comercial', 'Residencial i comercial', 'Residential and shopping')), (L('Población', 'Població', 'Population'), '2.295 (2025)')]),
 dict(key='segur', c=(41.1940, 1.6100), slug=L('segur-de-calafell', 'segur-de-calafell', 'segur-de-calafell'),
  name=L('Segur de Calafell', 'Segur de Calafell', 'Segur de Calafell'),
  where=L('El este del municipio, hasta Cubelles', 'L\'est del municipi, fins a Cubelles', 'The east of the town, up to Cubelles'),
  photos=['segurplatja', 'port', 'santmiquel'], sights=['santmiquel', 'portsegur', 'segurplatja'],
  lead=L('La gran ciudad jardín de 1947, donde vive casi la mitad de los calafellenses. Tiene su propia sección en esta guía.', 'La gran ciutat jardí del 1947, on viu gairebé la meitat dels calafellencs. Té la seva pròpia secció en aquesta guia.', 'The great 1947 garden city, home to almost half of Calafell\'s residents. It has its own section in this guide.'),
  body=[L('Segur de Calafell tiene estación de tren propia, CAP, biblioteca, puerto deportivo, paseo marítimo de 3 km y una red enorme de calles con casas y jardines. Lo contamos todo en la sección Segur de Calafell.',
          'Segur de Calafell té estació de tren pròpia, CAP, biblioteca, port esportiu, passeig marítim de 3 km i una xarxa enorme de carrers amb cases i jardins. Ho expliquem tot a la secció Segur de Calafell.',
          'Segur de Calafell has its own railway station, health centre, library, marina, a 3 km promenade and a huge grid of streets with houses and gardens. We cover it all in the Segur de Calafell section.')],
  facts=[(L('Sección propia', 'Secció pròpia', 'Own section'), L('Ver Segur de Calafell en el menú', 'Vegeu Segur de Calafell al menú', 'See Segur de Calafell in the menu'))]),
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
    c = next((b['c'] for b in BARRIS if b['key'] == cur), (41.1930, 1.5850))
    return f'<div class="vf-bmap{" vf-bmap--sm" if sm else ""}" data-c="{c[0]},{c[1]}" data-z="{z}" data-pts=\'{E(_j.dumps(P, ensure_ascii=False))}\' role="img" aria-label="Mapa"></div>'

SERV = ['farm', 'publ', 'clinic', 'mercat', 'cult', 'edu', 'dent']

def barri_page(b, lang):
    from content4 import SIGHTS, sight_url
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    n = L3(b['name'], lang)
    ph = first_photo(b)
    head = pagehead(lang, [(T_('Vivir', 'Viure', 'Living'), U('vivir', lang)), (T_('Barrios', 'Barris', 'Neighbourhoods'), U('barrios', lang)), (n, None)],
                    L3(b['where'], lang), n + ' · Calafell', E(L3(b['lead'], lang)), ph, n)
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
               more_link(T_('Volver a Barrios de Calafell', 'Torna a Barris de Calafell', 'Back to Neighbourhoods of Calafell'), U('barrios', lang)), soft=True)
    title = n + ' · ' + T_('Barrios de Calafell', 'Barris de Calafell', 'Neighbourhoods of Calafell') + ' | Calafell Sí'
    return title, L3(b['lead'], lang)[:155], head + art + mp + gal + bz + rel, 'vivir'

def barrios_index_body(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = ('<div class="vf-prose"><p>' + T_(
        'Calafell tiene tres núcleos y muchas urbanizaciones. Arriba, a 2 km del mar, está Calafell Poble, al pie del castillo; entre el pueblo y la costa, el Vilarenc y la estación; junto al mar, Calafell Platja, el antiguo barrio de pescadores, y hacia el este la Ciutadella, Mas Mel y, finalmente, Segur de Calafell, que tiene su propia sección.',
        'Calafell té tres nuclis i moltes urbanitzacions. A dalt, a 2 km del mar, hi ha Calafell Poble, al peu del castell; entre el poble i la costa, el Vilarenc i l\'estació; arran de mar, Calafell Platja, l\'antic barri de pescadors, i cap a l\'est la Ciutadella, Mas Mel i, finalment, Segur de Calafell, que té la seva pròpia secció.',
        'Calafell has three main districts and many housing estates. Up top, 2 km from the sea, is Calafell Poble, below the castle; between the village and the coast, El Vilarenc and the station; on the seafront, Calafell Platja, the old fishing quarter, and to the east the Citadel, Mas Mel and finally Segur de Calafell, which has its own section.') +
        f' <a href="{U("vilaseca", lang)}">' + T_('Ir a Segur de Calafell →', 'Anar a Segur de Calafell →', 'Go to Segur de Calafell →') + '</a></p></div>')
    mapa = band(h2(T_('Mapa de Calafell por zonas', 'Mapa de Calafell per zones', 'Map of Calafell by area')) + bmap(lang, None, None, z=14) +
                f'<p class="vf-src">{T_("Pulsa una zona para ver su página. Situación aproximada.", "Prem una zona per veure la seva pàgina. Situació aproximada.", "Tap an area to open its page. Approximate locations.")}</p>')
    return band(intro) + mapa + band(barri_cards(lang)) + band(f'<p class="vf-src">{T_("En el directorio puedes filtrar los negocios por estas mismas zonas.", "Al directori pots filtrar els negocis per aquestes mateixes zones.", "In the directory you can filter businesses by these same areas.")} <a href="{U("directorio", lang)}">{ui("dir", lang)} →</a></p>', soft=True)
