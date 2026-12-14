# Páginas ampliadas: fichas de monumentos, historia, personajes y bloques extra
from kit import *  # noqa
from sights import SIGHTS, L

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

def sight_url(s, lang):
    return U(s.get('area', 'visitar'), lang) + s['slug'][LI[lang]] + '/'

def first_photo(s):
    return next((k for k in s['photos'] if has(k)), None)

def sight_cards(lang, exclude=None, area=None):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    h = ''
    for s in SIGHTS:
        if s['key'] == exclude or (area and s['area'] != area): continue
        k = first_photo(s); n = L3(s['name'], lang); u = sight_url(s, lang)
        im = f'<a href="{u}" tabindex="-1" aria-hidden="true">{img(k, n)}</a>' if k else ''
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if k else ''
        h += (f'<article class="vf-sight">{im}<div class="vf-sight__b"><h3><a href="{u}">{E(n)}</a></h3><p class="vf-meta">{E(L3(s["kind"], lang))} · {E(L3(s["addr"], lang))}</p>'
              f'<p>{E(L3(s["lead"], lang))}</p><p class="ssi-more"><a href="{u}">{T_("Leer la ficha completa", "Llegeix la fitxa completa", "Read the full guide")} →</a></p></div>{cr}</article>')
    return f'<div class="vf-sights">{h}</div>'

def sight_page(s, lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    n = L3(s['name'], lang)
    ph = first_photo(s)
    vs = s['area'] == 'vilaseca'
    parent = (T_('Vila-seca y La Pineda', 'Vila-seca i la Pineda', 'Vila-seca & La Pineda') if vs else T_('Visitar', 'Visitar', 'Visit'))
    head = pagehead(lang, [(parent, U(s['area'], lang)), (n, None)], L3(s['kind'], lang), n, E(L3(s['lead'], lang)), ph, n)
    facts = ''.join(f'<div><dt>{E(L3(a, lang))}</dt><dd>{E(L3(b, lang))}</dd></div>' for a, b in s['facts'])
    lat, lon = s['ll']
    osm = f'https://www.openstreetmap.org/?mlat={lat}&amp;mlon={lon}#map=17/{lat}/{lon}'
    gm = f'https://www.google.com/maps/search/?api=1&amp;query={lat},{lon}'
    side = (f'<aside class="vf-facts"><h2 class="ssi-h2 ssi-h2--sm">{T_("Datos prácticos", "Dades pràctiques", "Key facts")}</h2><dl>'
            f'<div><dt>{T_("Dirección", "Adreça", "Address")}</dt><dd>{E(L3(s["addr"], lang))}</dd></div>{facts}</dl>'
            f'<p class="vf-facts__links"><a href="{gm}" rel="noopener">Google Maps ↗</a> · <a href="{osm}" rel="noopener">OpenStreetMap ↗</a>'
            + (f' · <a href="{s["link"]}" rel="noopener">{T_("Web oficial", "Web oficial", "Official website")} ↗</a>' if s.get('link') else '')
            + (f'</p><p class="vf-facts__links"><a href="{UF(s["fic"], lang)}">{T_("Ficha con opiniones y mapa", "Fitxa amb opinions i mapa", "Listing with reviews and map")} →</a>' if s.get('fic') else '')
            + '</p></aside>')
    body = ''.join(f'<p>{E(L3(p, lang))}</p>' for p in s['body'])
    art = band(f'<div class="vf-sightpage">{side}<div class="vf-sightpage__txt">{body}</div></div>')
    more = [k for k in s['photos'] if has(k) and k != ph]
    gal = band(h2(T_('Fotos', 'Fotos', 'Photos')) + figs(lang, [(k, n, E(IMG[k].get('title', n).replace('File:', '').rsplit('.', 1)[0])) for k in more]), soft=True) if more else ''
    back = (T_('Volver a Vila-seca y La Pineda', 'Torna a Vila-seca i la Pineda', 'Back to Vila-seca & La Pineda') if vs else T_('Volver a Qué ver en Salou', 'Torna a Què veure a Salou', 'Back to What to see in Salou'))
    rel = band(h2(T_('Más lugares para visitar', 'Més llocs per visitar', 'More places to visit')) + sight_cards(lang, exclude=s['key'], area=s['area']) + more_link(back, U(s['area'], lang)))
    src = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia, Enciclopèdia Catalana, Ajuntament de Salou y Ajuntament de Vila-seca.", "Fonts: Viquipèdia, Enciclopèdia Catalana, Ajuntament de Salou i Ajuntament de Vila-seca.", "Sources: Catalan Wikipedia, Enciclopèdia Catalana, Salou and Vila-seca town councils.")} <a href="{U("voz", lang)}">{T_("¿Ves un error? Avísanos", "Hi veus un error? Avisa\'ns", "Spotted a mistake? Tell us")}</a>.</p>')
    town = 'Vila-seca' if vs else 'Salou'
    title = f'{n} · ' + T_(f'Qué ver en {town}', f'Què veure a {town}', f'What to see in {town}') + ' | Salou Sí'
    return title, L3(s['lead'], lang)[:155], head + art + gal + rel + src, s['area']

# ---------------- HISTORIA (capítulos) ----------------
HIST = [
 ('orig', L('Salauris y el puerto romano', 'Salauris i el port romà', 'Salauris and the Roman harbour'), 'ponent', [
  L('Algunos historiadores identifican Salou con «Salauris», un lugar citado en un texto de finales del siglo IV, aunque ningún hallazgo arqueológico lo ha confirmado. Lo que sí está documentado es la villa romana de Barenys, cerca de la platja de Ponent, ocupada desde finales del siglo I a. C. hasta el siglo II d. C., y otras villas en el término de Vila-seca, de donde procede el Mosaico de los Peces.',
    'Alguns historiadors identifiquen Salou amb «Salauris», un lloc citat en un text de finals del segle IV, tot i que cap troballa arqueològica no ho ha confirmat. El que sí que està documentat és la vil·la romana de Barenys, a prop de la platja de Ponent, ocupada des de finals del segle I aC fins al segle II dC, i altres vil·les al terme de Vila-seca, d\'on prové el Mosaic dels Peixos.',
    'Some historians identify Salou with "Salauris", a place mentioned in a late 4th-century text, although no archaeological find has confirmed it. What is documented is the Roman villa of Barenys near Ponent beach, occupied from the late 1st century BC to the 2nd century AD, and other villas around Vila-seca, where the Fish Mosaic was found.')]),
 ('jaume', L('1229: la flota de Jaume I', '1229: la flota de Jaume I', '1229: Jaume I\'s fleet'), 'jaume', [
  L('En 1114 Salou ya había sido punto de partida de la cruzada pisano-catalana contra la taifa de Mallorca. En 1194 Alfons I otorgó carta de población y, desde 1211, la jurisdicción pasó al arzobispo de Tarragona.',
    'El 1114 Salou ja havia estat punt de partida de la croada pisanocatalana contra la taifa de Mallorca. El 1194 Alfons I va atorgar carta de població i, des del 1211, la jurisdicció va passar a l\'arquebisbe de Tarragona.',
    'In 1114 Salou had already been the starting point of the Pisan-Catalan crusade against the Taifa of Majorca. In 1194 Alfons I granted a settlement charter and from 1211 jurisdiction passed to the Archbishop of Tarragona.'),
  L('En septiembre de 1229 el rey Jaume I reunió aquí, junto con Cambrils y Tarragona, la gran flota que conquistó Mallorca. Es el episodio que da nombre al paseo marítimo y que recuerda el monumento de 1965.',
    'El setembre del 1229 el rei Jaume I va reunir aquí, juntament amb Cambrils i Tarragona, la gran flota que va conquerir Mallorca. És l\'episodi que dona nom al passeig marítim i que recorda el monument del 1965.',
    'In September 1229 King Jaume I gathered here, together with Cambrils and Tarragona, the great fleet that conquered Majorca. The episode gives the promenade its name and is recalled by the 1965 monument.')]),
 ('pirates', L('Piratas, torres y comercio', 'Pirates, torres i comerç', 'Pirates, towers and trade'), 'torre', [
  L('Durante siglos la costa fue peligrosa: en 1530 el arzobispo Pere de Cardona hizo construir la Torre Vella contra los corsarios. En 1641, durante la guerra dels Segadors, Salou fue escenario de combates en el asedio de Tarragona.',
    'Durant segles la costa va ser perillosa: el 1530 l\'arquebisbe Pere de Cardona va fer construir la Torre Vella contra els corsaris. El 1641, durant la guerra dels Segadors, Salou va ser escenari de combats en el setge de Tarragona.',
    'For centuries the coast was dangerous: in 1530 Archbishop Pere de Cardona had the Torre Vella built against corsairs. In 1641, during the Reapers\' War, Salou saw fighting in the siege of Tarragona.'),
  L('En el siglo XVIII el puerto vivió su época dorada como salida al mar de Reus: vino, aguardiente y frutos secos partían hacia Europa y América. De esa época es la iglesia de Santa Maria del Mar (1766). En el siglo XIX el puerto de Tarragona le tomó el relevo y la actividad decayó.',
    'Al segle XVIII el port va viure la seva època daurada com a sortida al mar de Reus: vi, aiguardent i fruits secs sortien cap a Europa i Amèrica. D\'aquesta època és l\'església de Santa Maria del Mar (1766). Al segle XIX el port de Tarragona va prendre el relleu i l\'activitat va decaure.',
    'In the 18th century the harbour enjoyed its golden age as Reus\'s outlet to the sea: wine, brandy and nuts were shipped to Europe and the Americas. The church of Santa Maria del Mar (1766) dates from this period. In the 19th century the port of Tarragona took over and trade declined.')]),
 ('tur', L('De los baños de mar al turismo de masas', 'Dels banys de mar al turisme de masses', 'From sea bathing to mass tourism'), 'xalet', [
  L('En 1858 se encendió el faro; en 1865 llegó el tren y en 1887 el «Carrilet» de Reus a Salou, que traía a las primeras familias de veraneantes. Desde los años veinte se construyeron los chalets del Passeig Jaume I, muchos de Domènec Sugrañes, y en 1929 el Hotel La Terrassa, derribado en 1979.',
    'El 1858 es va encendre el far; el 1865 va arribar el tren i el 1887 el «Carrilet» de Reus a Salou, que portava les primeres famílies d\'estiuejants. Des dels anys vint es van construir els xalets del Passeig Jaume I, molts de Domènec Sugrañes, i el 1929 l\'Hotel La Terrassa, enderrocat el 1979.',
    'The lighthouse was lit in 1858; the railway arrived in 1865 and in 1887 the "Carrilet" tramway from Reus, bringing the first summer families. From the 1920s the villas of Passeig Jaume I went up, many by Domènec Sugrañes, followed in 1929 by the Hotel La Terrassa, demolished in 1979.'),
  L('A partir de los años sesenta llegó el turismo internacional: hoteles, apartamentos y campings transformaron la costa. En 1973 se inauguró la Font Lluminosa de Carles Buïgas.',
    'A partir dels anys seixanta va arribar el turisme internacional: hotels, apartaments i càmpings van transformar la costa. El 1973 es va inaugurar la Font Lluminosa de Carles Buïgas.',
    'From the 1960s international tourism arrived: hotels, apartments and campsites transformed the coast. In 1973 Carles Buïgas\'s Font Lluminosa was inaugurated.')]),
 ('seg', L('1989: Salou, municipio', '1989: Salou, municipi', '1989: Salou becomes a municipality'), 'passeig', [
  L('Salou perteneció a Vila-seca durante siglos. Hubo intentos de separación durante el siglo XX (en 1936 un comité declaró la independencia, revocada en 1937) y un largo proceso entre 1981 y 1989. El 30 de octubre de 1989 el Tribunal Supremo reconoció la segregación. Desde entonces el 30 de octubre es fiesta local.',
    'Salou va pertànyer a Vila-seca durant segles. Hi va haver intents de separació durant el segle XX (el 1936 un comitè va declarar la independència, revocada el 1937) i un llarg procés entre el 1981 i el 1989. El 30 d\'octubre de 1989 el Tribunal Suprem va reconèixer la segregació. Des d\'aleshores el 30 d\'octubre és festa local.',
    'Salou belonged to Vila-seca for centuries. There were attempts to break away in the 20th century (in 1936 a committee declared independence, revoked in 1937) and a long process from 1981 to 1989. On 30 October 1989 Spain\'s Supreme Court recognised the separation, and 30 October has been a local holiday ever since.'),
  L('En 1995 abrió PortAventura, entre Salou y Vila-seca, y la zona se convirtió en uno de los grandes destinos de ocio de Europa. Hoy Salou tiene unos 31.500 habitantes empadronados.',
    'El 1995 va obrir PortAventura, entre Salou i Vila-seca, i la zona es va convertir en una de les grans destinacions d\'oci d\'Europa. Avui Salou té uns 31.500 habitants empadronats.',
    'In 1995 PortAventura opened between Salou and Vila-seca, and the area became one of Europe\'s major leisure destinations. Today Salou has about 31,500 registered residents.')]),
]

def historia_chapters(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    toc = '<ol class="vf-toc">' + ''.join(f'<li><a href="#{k}">{E(L3(t, lang))}</a></li>' for k, t, _, _ in HIST) + \
          f'<li><a href="{U("personajes", lang)}">{T_("Personajes", "Personatges", "Notable people")} →</a></li></ol>'
    h = band(h2(T_('La historia, capítulo a capítulo', 'La història, capítol a capítol', 'The story, chapter by chapter')) + toc, soft=True)
    for i, (k, t, ph, ps) in enumerate(HIST):
        f = fig(ph, L3(t, lang), E(L3(t, lang)), lang) if has(ph) else ''
        h += band(h2(E(L3(t, lang)), k) + f'<div class="vf-chapter">{f}' + ''.join(f'<p>{E(L3(p, lang))}</p>' for p in ps) + '</div>', soft=bool(i % 2))
    return h

# ---------------- PERSONAJES ----------------
P = [
 ('p-jaume', 'Jaume I el Conqueridor', '1208–1276', L('Rey de la Corona de Aragón', 'Rei de la Corona d\'Aragó', 'King of the Crown of Aragon'),
  L('En 1229 reunió en Salou, Cambrils y Tarragona la flota con la que conquistó Mallorca. Salou le dedica su paseo marítimo, un monumento y una fiesta en septiembre.', 'El 1229 va reunir a Salou, Cambrils i Tarragona la flota amb què va conquerir Mallorca. Salou li dedica el passeig marítim, un monument i una festa al setembre.', 'In 1229 he gathered at Salou, Cambrils and Tarragona the fleet with which he conquered Majorca. Salou has named its promenade after him, with a monument and a festival in September.'), False),
 ('p-bonanat', 'Bonanat de Vila-seca', '1253–1308', L('Abad de Santes Creus', 'Abat de Santes Creus', 'Abbot of Santes Creus'),
  L('Nacido en Vila-seca, fue abad del monasterio cisterciense de Santes Creus, uno de los grandes monasterios de la Corona.', 'Nascut a Vila-seca, va ser abat del monestir cistercenc de Santes Creus, un dels grans monestirs de la Corona.', 'Born in Vila-seca, he was abbot of the Cistercian monastery of Santes Creus, one of the Crown\'s great monasteries.'), True),
 ('p-cardona', 'Pere de Cardona', '†1530', L('Arzobispo de Tarragona', 'Arquebisbe de Tarragona', 'Archbishop of Tarragona'),
  L('Señor del territorio, compró el señorío de Vila-seca y unió las dos Vila-secas en 1525. En 1530 mandó construir la Torre Vella de Salou contra los piratas.', 'Senyor del territori, va comprar la senyoria de Vila-seca i va unir les dues Vila-seques el 1525. El 1530 va manar construir la Torre Vella de Salou contra els pirates.', 'Lord of the area, he bought the lordship of Vila-seca and united the two Vila-secas in 1525. In 1530 he ordered the Torre Vella of Salou built against pirates.'), False),
 ('p-dolsa', 'Lluís Dolsa i Ramon', '1850–1909', L('Psiquiatra', 'Psiquiatre', 'Psychiatrist'),
  L('Nacido en Vila-seca, fue un psiquiatra destacado y concejal del Ayuntamiento de Barcelona.', 'Nascut a Vila-seca, va ser un psiquiatre destacat i regidor de l\'Ajuntament de Barcelona.', 'Born in Vila-seca, he was a leading psychiatrist and a Barcelona city councillor.'), True),
 ('p-maseras', 'Maria Elena Maseras i Ribera', '1853–1905', L('Médica y pedagoga', 'Metgessa i pedagoga', 'Physician and educator'),
  L('Nacida en Vila-seca, fue la primera mujer que se matriculó en una universidad española, en la Facultad de Medicina de Barcelona en 1872. Después se dedicó a la enseñanza.', 'Nascuda a Vila-seca, va ser la primera dona que es va matricular en una universitat espanyola, a la Facultat de Medicina de Barcelona el 1872. Després es va dedicar a l\'ensenyament.', 'Born in Vila-seca, she was the first woman to enrol at a Spanish university, in Barcelona\'s Faculty of Medicine in 1872. She later devoted herself to teaching.'), True),
 ('p-morell', 'Esteve Morell Scott', '1870–1941', L('Alcalde de Melbourne', 'Alcalde de Melbourne', 'Lord Mayor of Melbourne'),
  L('Nacido en Vila-seca, emigró a Australia y llegó a ser alcalde de Melbourne.', 'Nascut a Vila-seca, va emigrar a Austràlia i va arribar a ser alcalde de Melbourne.', 'Born in Vila-seca, he emigrated to Australia and became Lord Mayor of Melbourne.'), True),
 ('p-sugranyes', 'Domènec Sugrañes i Gras', '1878–1938', L('Arquitecto', 'Arquitecte', 'Architect'),
  L('Colaborador de Gaudí en la Sagrada Família, diseñó muchos de los chalets del Passeig Jaume I de Salou, como la Casa Bonet.', 'Col·laborador de Gaudí a la Sagrada Família, va dissenyar molts dels xalets del Passeig Jaume I de Salou, com la Casa Bonet.', 'One of Gaudí\'s collaborators on the Sagrada Família, he designed many of the villas on Salou\'s Passeig Jaume I, such as Casa Bonet.'), False),
 ('p-salvado', 'Joan Salvadó i Voltas', '1890–1976', L('Escultor', 'Escultor', 'Sculptor'),
  L('Escultor nacido en Vila-seca.', 'Escultor nascut a Vila-seca.', 'Sculptor born in Vila-seca.'), True),
 ('p-buigas', 'Carles Buïgas', '1898–1979', L('Ingeniero de fuentes luminosas', 'Enginyer de fonts lluminoses', 'Fountain designer'),
  L('Creador de la Font Màgica de Montjuïc (1929), diseñó también la Font Lluminosa de Salou, inaugurada en 1973.', 'Creador de la Font Màgica de Montjuïc (1929), va dissenyar també la Font Lluminosa de Salou, inaugurada el 1973.', 'Creator of Barcelona\'s Magic Fountain of Montjuïc (1929), he also designed Salou\'s Font Lluminosa, inaugurated in 1973.'), False),
 ('p-casas', 'Helena Casas Roigé', '1988', L('Ciclista de pista', 'Ciclista de pista', 'Track cyclist'),
  L('Ciclista de Vila-seca, internacional en velocidad de pista.', 'Ciclista de Vila-seca, internacional en velocitat de pista.', 'A Vila-seca cyclist who has competed internationally in track sprint events.'), True),
]

def personajes(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    head = pagehead(lang, [(T_('Historia y curiosidades', 'Història i curiositats', 'History and curiosities'), U('historia', lang)), (T_('Personajes', 'Personatges', 'Notable people'), None)],
        T_('Historia', 'Història', 'History'), T_('Personajes de Salou y Vila-seca', 'Personatges de Salou i Vila-seca', 'Notable people of Salou and Vila-seca'),
        T_('Reyes, arzobispos, arquitectos, médicos y deportistas que nacieron aquí o dejaron su huella, por orden cronológico.', 'Reis, arquebisbes, arquitectes, metges i esportistes que van néixer aquí o hi van deixar petjada, per ordre cronològic.', 'Kings, archbishops, architects, doctors and athletes who were born here or left their mark, in chronological order.'),
        'jaume', T_('Monumento a Jaume I', 'Monument a Jaume I', 'Jaume I monument'))
    cards = ''
    for k, n, yrs, role, bio, born in P:
        im = (f'<figure class="vf-person__ph">{img(k, n)}</figure>') if has(k) else f'<div class="vf-person__ph vf-person__ph--none" aria-hidden="true">{E("".join(w[0] for w in n.split()[:2] if w[0].isupper()))}</div>'
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if has(k) else ''
        tag = T_('Nacido/a aquí', 'Nascut/da aquí', 'Born here') if born else T_('Vinculado/a', 'Vinculat/da', 'Linked to the area')
        cards += f'<article class="vf-person" id="{k}">{im}<div><h3>{E(n)}</h3><p class="vf-meta">{yrs} · {E(L3(role, lang))} · <span class="vf-tag">{tag}</span></p><p>{E(L3(bio, lang))}</p>{cr}</div></article>'
    main = band(f'<div class="vf-people">{cards}</div>')
    note = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia y Enciclopèdia Catalana. Esta lista crece: si echas en falta a alguien, ", "Fonts: Viquipèdia i Enciclopèdia Catalana. Aquesta llista creix: si hi trobes a faltar algú, ", "Sources: Catalan Wikipedia and Enciclopèdia Catalana. This list keeps growing: if someone is missing, ")}<a href="{U("voz", lang, "#idea")}">{T_("propónlo", "proposa-ho", "suggest them")}</a>.</p>' +
                more_link(T_('Historia de Salou', 'Història de Salou', 'History of Salou'), U('historia', lang)), soft=True)
    return (T_('Personajes de Salou y Vila-seca', 'Personatges de Salou i Vila-seca', 'Notable people of Salou and Vila-seca') + ' | Salou Sí',
            T_('Jaume I, Pere de Cardona, Maria Elena Maseras, Domènec Sugrañes, Carles Buïgas y otros personajes ligados a Salou y Vila-seca.', 'Jaume I, Pere de Cardona, Maria Elena Maseras, Domènec Sugrañes, Carles Buïgas i altres personatges lligats a Salou i Vila-seca.', 'Jaume I, Pere de Cardona, Maria Elena Maseras, Domènec Sugrañes, Carles Buïgas and others linked to Salou and Vila-seca.'),
            head + main + note, 'historia')

def deporte_extra(lang): return ''
def transporte_extra(lang): return ''
def aparcar_extra(lang): return ''

def inject(m, extra):
    if not extra: return m
    i = m.find('</section>')
    return m if i < 0 else m[:i + 10] + extra + m[i + 10:]
