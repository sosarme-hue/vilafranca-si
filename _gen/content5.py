# Barrios de Cambrils: índice con mapa y una página por zona
import re, math
from kit import *  # noqa
from sights import L
from fichas import F, listing

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

BARRIS = [
 dict(key='vila', c=(41.0744, 1.0528), slug=L('la-vila', 'la-vila', 'la-vila-old-town'),
  name=L('La Vila', 'La Vila', 'La Vila (old town)'),
  where=L('El casco antiguo, a 1 km del mar', 'El nucli antic, a 1 km del mar', 'The old town, 1 km inland'),
  photos=['vila', 'portal', 'santamaria', 'ermita'], sights=['barriantic', 'ermita', 'moli', 'agricola'],
  lead=L('El Cambrils de siempre: la plaça de la Vila, el Ayuntamiento, la iglesia de Santa Maria, los museos y el mercadillo de los miércoles.', 'El Cambrils de sempre: la plaça de la Vila, l\'Ajuntament, l\'església de Santa Maria, els museus i el mercadet dels dimecres.', 'Cambrils as it has always been: Plaça de la Vila, the town hall, Santa Maria church, the museums and the Wednesday market.'),
  body=[L('La Vila es el núcleo medieval y el centro administrativo: aquí están el Ayuntamiento, la Oficina de Atención Ciudadana, la parroquia de Santa Maria, el Molí de les Tres Eres y el Museu Agrícola. Sus calles estrechas, con el portal de la muralla y la Torre de la Presó, se animan cada miércoles con el mercadillo.',
          'La Vila és el nucli medieval i el centre administratiu: aquí hi ha l\'Ajuntament, l\'Oficina d\'Atenció Ciutadana, la parròquia de Santa Maria, el Molí de les Tres Eres i el Museu Agrícola. Els seus carrers estrets, amb el portal de la muralla i la Torre de la Presó, s\'animen cada dimecres amb el mercadet.',
          'La Vila is the medieval core and administrative centre: the town hall, the citizen service office, Santa Maria parish church, the Tres Eres Mill and the Agricultural Museum are all here. Its narrow streets, with the old town gate and the Torre de la Presó, come alive every Wednesday with the market.'),
        L('Alrededor ha crecido la ciudad residencial, con escuelas, el Ateneu Juvenil y la estación de tren al norte. Es la zona con más vida de pueblo todo el año, y el Port queda a 15 minutos a pie por la rambla de Jaume I.',
          'Al voltant hi ha crescut la ciutat residencial, amb escoles, l\'Ateneu Juvenil i l\'estació de tren al nord. És la zona amb més vida de poble tot l\'any, i el Port queda a 15 minuts a peu per la rambla de Jaume I.',
          'The residential town has grown around it, with schools, the youth centre and the railway station to the north. It is the area with the most year-round local life, and the harbour is 15 minutes\' walk down Rambla de Jaume I.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), 'Plaça de la Vila, Carrer de Sant Pere, Passeig d\'Albert'), (L('Fiesta', 'Festa', 'Festival'), L('Mare de Déu del Camí, 8 de septiembre', 'Mare de Déu del Camí, 8 de setembre', 'Mare de Déu del Camí, 8 September'))]),
 dict(key='eixample', c=(41.0698, 1.0575), slug=L('eixample-y-rambla', 'eixample-i-rambla', 'eixample-and-rambla'),
  name=L('Eixample y rambla de Jaume I', 'Eixample i rambla de Jaume I', 'Eixample and Rambla de Jaume I'),
  where=L('Entre la Vila y el Port', 'Entre la Vila i el Port', 'Between the old town and the harbour'),
  photos=['rambla', 'botigues'], sights=[],
  lead=L('La franja que unió los dos pueblos: la rambla de Jaume I, tiendas, pisos, servicios y el Parc del Pescador al final.', 'La franja que va unir els dos pobles: la rambla de Jaume I, botigues, pisos, serveis i el Parc del Pescador al final.', 'The strip that joined the two villages: Rambla de Jaume I, shops, flats, services and Parc del Pescador at the end.'),
  body=[L('Durante siglos, entre la Vila y la Marina solo había huertos. El crecimiento del siglo XX los llenó de calles alrededor de la rambla de Jaume I y la avenida de la Diputació, y hoy es la zona más comercial y céntrica para el día a día: supermercados, bancos, consultas, academias y bares de barrio.',
          'Durant segles, entre la Vila i la Marina només hi havia horts. El creixement del segle XX els va omplir de carrers al voltant de la rambla de Jaume I i l\'avinguda de la Diputació, i avui és la zona més comercial i cèntrica per al dia a dia: supermercats, bancs, consultes, acadèmies i bars de barri.',
          'For centuries there were only orchards between the farming town and the fishing quarter. 20th-century growth filled them with streets around Rambla de Jaume I and Avinguda de la Diputació, and today it is the most central area for everyday shopping: supermarkets, banks, clinics, schools and neighbourhood bars.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), 'Rambla de Jaume I, Av. de la Diputació'), (L('Para', 'Per a', 'Good for'), L('Vivir sin coche', 'Viure sense cotxe', 'Car-free living'))]),
 dict(key='port', c=(41.0655, 1.0595), slug=L('el-port', 'el-port', 'the-harbour'),
  name=L('El Port', 'El Port', 'The Harbour'),
  where=L('El antiguo barrio marinero', 'L\'antic barri mariner', 'The old fishing quarter'),
  photos=['port', 'torreport', 'barques'], sights=['torreport', 'port', 'llotja'],
  lead=L('El corazón turístico y gastronómico: la Torre del Port, la lonja, el club náutico y el paseo de restaurantes. Tiene su propia sección.', 'El cor turístic i gastronòmic: la Torre del Port, la llotja, el club nàutic i el passeig de restaurants. Té la seva pròpia secció.', 'The tourist and food heart of town: the harbour tower, the fish market, the yacht club and the restaurant promenade. It has its own section.'),
  body=[L('El Port concentra la mayor parte de restaurantes, hoteles y apartamentos turísticos de Cambrils, junto a las playas del Regueral y la Llosa. Lo contamos todo en la sección El Port.',
          'El Port concentra la major part de restaurants, hotels i apartaments turístics de Cambrils, al costat de les platges del Regueral i la Llosa. Ho expliquem tot a la secció El Port.',
          'The harbour area has most of Cambrils\'s restaurants, hotels and holiday flats, next to the Regueral and La Llosa beaches. We cover it all in the Harbour section.')],
  facts=[(L('Sección propia', 'Secció pròpia', 'Own section'), L('Ver El Port en el menú', 'Vegeu El Port al menú', 'See The Harbour in the menu'))]),
 dict(key='regueral', c=(41.0692, 1.0735), slug=L('regueral-y-cavet', 'regueral-i-cavet', 'regueral-and-cavet'),
  name=L('Regueral y Cavet', 'Regueral i Cavet', 'Regueral and Cavet'),
  where=L('Primera línea al este del Port', 'Primera línia a l\'est del Port', 'Seafront east of the harbour'),
  photos=['platja', 'passeig'], sights=['platja'],
  lead=L('La playa grande de Cambrils, con el paseo marítimo, hoteles, apartamentos, el Club Natació y urbanizaciones hasta l\'Esquirol.', 'La platja gran de Cambrils, amb el passeig marítim, hotels, apartaments, el Club Natació i urbanitzacions fins a l\'Esquirol.', 'Cambrils\'s big beach, with the promenade, hotels, apartments, the swimming club and estates as far as l\'Esquirol.'),
  body=[L('Del Port hacia el este se extiende la playa del Prat d\'en Forès o Regueral, la más amplia y concurrida, seguida por las del Cavet y l\'Esquirol. Es zona de hoteles y segundas residencias, muy animada en verano y tranquila en invierno, con supermercados y restaurantes a pie de paseo.',
          'Del Port cap a l\'est s\'estén la platja del Prat d\'en Forès o Regueral, la més àmplia i concorreguda, seguida per les del Cavet i l\'Esquirol. És zona d\'hotels i segones residències, molt animada a l\'estiu i tranquil·la a l\'hivern, amb supermercats i restaurants a peu de passeig.',
          'East of the harbour stretches Prat d\'en Forès or Regueral beach, the widest and busiest, followed by Cavet and l\'Esquirol. It is an area of hotels and second homes, lively in summer and quiet in winter, with supermarkets and restaurants along the promenade.')],
  facts=[(L('Playas', 'Platges', 'Beaches'), 'Regueral, Cavet, l\'Esquirol'), (L('Para', 'Per a', 'Good for'), L('Playa y paseo', 'Platja i passeig', 'Beach and promenade'))]),
 dict(key='vilafortuny', c=(41.0705, 1.0930), slug=L('vilafortuny', 'vilafortuny', 'vilafortuny'),
  name=L('Vilafortuny', 'Vilafortuny', 'Vilafortuny'),
  where=L('Entre pinos, junto a Salou', 'Entre pins, tocant a Salou', 'Among pines, next to Salou'),
  photos=['vilafortuny', 'vilafortuny2'], sights=['vilafortuny'],
  lead=L('Antiguo señorío medieval, hoy barrio de casas con jardín, pinares, el castillo de 1152 y las playas de Vilafortuny y el Cap de Sant Pere.', 'Antiga senyoria medieval, avui barri de cases amb jardí, pinedes, el castell del 1152 i les platges de Vilafortuny i el Cap de Sant Pere.', 'A former medieval lordship, now a neighbourhood of houses with gardens, pine woods, the 1152 castle and the Vilafortuny and Cap de Sant Pere beaches.'),
  body=[L('Vilafortuny fue un señorío propio hasta la Edad Moderna y hoy es el barrio más verde de Cambrils: casas unifamiliares, pinares, campings y playas más recogidas. Linda con Salou y PortAventura, y tiene parada de autobús hacia el centro y hacia Salou.',
          'Vilafortuny va ser una senyoria pròpia fins a l\'edat moderna i avui és el barri més verd de Cambrils: cases unifamiliars, pinedes, càmpings i platges més recollides. Limita amb Salou i PortAventura, i té parada d\'autobús cap al centre i cap a Salou.',
          'Vilafortuny was a lordship in its own right until early modern times and is now Cambrils\'s greenest neighbourhood: detached houses, pine woods, campsites and more sheltered beaches. It borders Salou and PortAventura, with buses to the centre and to Salou.')],
  facts=[(L('Playas', 'Platges', 'Beaches'), 'Vilafortuny, Cap de Sant Pere'), (L('Para', 'Per a', 'Good for'), L('Familias y casas con jardín', 'Famílies i cases amb jardí', 'Families and houses with gardens'))]),
 dict(key='ponent', c=(41.0630, 1.0420), slug=L('la-llosa-y-poniente', 'la-llosa-i-ponent', 'la-llosa-and-the-west'),
  name=L('La Llosa y poniente', 'La Llosa i ponent', 'La Llosa and the west'),
  where=L('Al oeste del Port, hacia Mont-roig', 'A l\'oest del Port, cap a Mont-roig', 'West of the harbour, towards Mont-roig'),
  photos=['llosa', 'platja2'], sights=['llosa'],
  lead=L('Barrio de la Llosa, la villa romana, campings y urbanizaciones como Horta de Santa Maria, el Dorado y la Dorada, con playas tranquilas hasta l\'Ardiaca.', 'Barri de la Llosa, la vil·la romana, càmpings i urbanitzacions com Horta de Santa Maria, el Dorado i la Dorada, amb platges tranquil·les fins a l\'Ardiaca.', 'La Llosa neighbourhood, the Roman villa, campsites and estates such as Horta de Santa Maria, El Dorado and La Dorada, with quiet beaches as far as l\'Ardiaca.'),
  body=[L('Al oeste del Port, la Llosa es un barrio con vida propia, parroquia y servicios, rodeado de urbanizaciones de casas y apartamentos. Las playas de la Llosa, Horta de Santa Maria y l\'Ardiaca son las más tranquilas del municipio, con el Parc Ardiaca y el paseo marítimo que sigue hacia Miami Platja.',
          'A l\'oest del Port, la Llosa és un barri amb vida pròpia, parròquia i serveis, envoltat d\'urbanitzacions de cases i apartaments. Les platges de la Llosa, Horta de Santa Maria i l\'Ardiaca són les més tranquil·les del municipi, amb el Parc Ardiaca i el passeig marítim que continua cap a Miami Platja.',
          'West of the harbour, La Llosa is a neighbourhood with its own life, church and services, surrounded by estates of houses and apartments. The beaches of La Llosa, Horta de Santa Maria and l\'Ardiaca are the quietest in town, with Parc Ardiaca and the promenade continuing towards Miami Platja.')],
  facts=[(L('Playas', 'Platges', 'Beaches'), 'La Llosa, Horta de Santa Maria, l\'Ardiaca'), (L('Para', 'Per a', 'Good for'), L('Tranquilidad y camping', 'Tranquil·litat i càmping', 'Peace and quiet, camping'))]),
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
        im = f'<a href="{u}" tabindex="-1" aria-hidden="true">{img(k, n, card=True)}</a>' if k else ''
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
    c = next((b['c'] for b in BARRIS if b['key'] == cur), (41.0690, 1.0650))
    return f'<div class="vf-bmap{" vf-bmap--sm" if sm else ""}" data-c="{c[0]},{c[1]}" data-z="{z}" data-pts=\'{E(_j.dumps(P, ensure_ascii=False))}\' role="img" aria-label="Mapa"></div>'

SERV = ['farm', 'publ', 'clinic', 'mercat', 'cult', 'edu', 'dent']

def barri_page(b, lang):
    from content4 import SIGHTS, sight_url
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    n = L3(b['name'], lang)
    ph = first_photo(b)
    head = pagehead(lang, [(T_('Vivir', 'Viure', 'Living'), U('vivir', lang)), (T_('Barrios', 'Barris', 'Neighbourhoods'), U('barrios', lang)), (n, None)],
                    L3(b['where'], lang), n + ' · Cambrils', E(L3(b['lead'], lang)), ph, n)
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
               more_link(T_('Volver a Barrios de Cambrils', 'Torna a Barris de Cambrils', 'Back to Neighbourhoods of Cambrils'), U('barrios', lang)), soft=True)
    title = n + ' · ' + T_('Barrios de Cambrils', 'Barris de Cambrils', 'Neighbourhoods of Cambrils') + ' | Cambrils Sí'
    return title, L3(b['lead'], lang)[:155], head + art + mp + gal + bz + rel, 'vivir'

def barrios_index_body(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = ('<div class="vf-prose"><p>' + T_(
        'Cambrils se reparte a lo largo de 9 km de costa. Tierra adentro está la Vila, el casco antiguo; entre la Vila y el mar, el Eixample alrededor de la rambla de Jaume I; junto al mar, el Port, el antiguo barrio marinero, que tiene su propia sección. Hacia el este siguen el Regueral, el Cavet y Vilafortuny, hasta Salou, y hacia el oeste la Llosa y las urbanizaciones de poniente.',
        'Cambrils es reparteix al llarg de 9 km de costa. Terra endins hi ha la Vila, el nucli antic; entre la Vila i el mar, l\'Eixample al voltant de la rambla de Jaume I; arran de mar, el Port, l\'antic barri mariner, que té la seva pròpia secció. Cap a l\'est segueixen el Regueral, el Cavet i Vilafortuny, fins a Salou, i cap a l\'oest la Llosa i les urbanitzacions de ponent.',
        'Cambrils stretches along 9 km of coast. Inland is La Vila, the old town; between it and the sea, the Eixample around Rambla de Jaume I; on the seafront, the Harbour, the old fishing quarter, which has its own section. To the east lie Regueral, Cavet and Vilafortuny, up to Salou, and to the west La Llosa and the western estates.') +
        f' <a href="{U("vilaseca", lang)}">' + T_('Ir a El Port →', 'Anar a El Port →', 'Go to The Harbour →') + '</a></p></div>')
    mapa = band(h2(T_('Mapa de Cambrils por zonas', 'Mapa de Cambrils per zones', 'Map of Cambrils by area')) + bmap(lang, None, None, z=13) +
                f'<p class="vf-src">{T_("Pulsa una zona para ver su página. Situación aproximada.", "Prem una zona per veure la seva pàgina. Situació aproximada.", "Tap an area to open its page. Approximate locations.")}</p>')
    return band(intro) + mapa + band(barri_cards(lang)) + band(f'<p class="vf-src">{T_("En el directorio puedes filtrar los negocios por estas mismas zonas.", "Al directori pots filtrar els negocis per aquestes mateixes zones.", "In the directory you can filter businesses by these same areas.")} <a href="{U("directorio", lang)}">{ui("dir", lang)} →</a></p>', soft=True)
