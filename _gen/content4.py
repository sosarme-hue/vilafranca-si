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
    parent = (T_('Segur de Calafell', 'Segur de Calafell', 'Segur de Calafell') if vs else T_('Visitar', 'Visitar', 'Visit'))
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
    back = (T_('Volver a Segur de Calafell', 'Torna a Segur de Calafell', 'Back to Segur de Calafell') if vs else T_('Volver a Qué ver en Calafell', 'Torna a Què veure a Calafell', 'Back to What to see in Calafell'))
    rel = band(h2(T_('Más lugares para visitar', 'Més llocs per visitar', 'More places to visit')) + sight_cards(lang, exclude=s['key'], area=s['area']) + more_link(back, U(s['area'], lang)))
    src = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia, Enciclopèdia Catalana, Inventari del Patrimoni Arquitectònic de Catalunya, Ajuntament de Calafell y visit.calafell.cat.", "Fonts: Viquipèdia, Enciclopèdia Catalana, Inventari del Patrimoni Arquitectònic de Catalunya, Ajuntament de Calafell i visit.calafell.cat.", "Sources: Catalan Wikipedia, Enciclopèdia Catalana, Catalan Architectural Heritage Inventory, Calafell town council and visit.calafell.cat.")} <a href="{U("voz", lang)}">{T_("¿Ves un error? Avísanos", "Hi veus un error? Avisa\'ns", "Spotted a mistake? Tell us")}</a>.</p>')
    town = 'Segur de Calafell' if vs else 'Calafell'
    title = f'{n} · ' + T_(f'Qué ver en {town}', f'Què veure a {town}', f'What to see in {town}') + ' | Calafell Sí'
    return title, L3(s['lead'], lang)[:155], head + art + gal + rel + src, s['area']

# ---------------- HISTORIA (capítulos) ----------------
HIST = [
 ('prehist', L('Neandertales en las colinas', 'Neandertals als turons', 'Neanderthals in the hills'), 'graiera', [
  L('Las colinas del norte del término, entre pinos y viñas abandonadas, guardan las huellas humanas más antiguas de Calafell. En la Cova Foradada, en el turó de l\'Escarnosa, descubierta por unos excursionistas en 1997, apareció una falange de águila imperial con doce marcas de corte. En 2019 la revista Science Advances explicó que la habían trabajado neandertales hace unos 39.000 años, probablemente para llevar la garra como adorno: una prueba de que esta especie también tenía pensamiento simbólico.',
    'Els turons del nord del terme, entre pins i vinyes abandonades, guarden les petjades humanes més antigues de Calafell. A la Cova Foradada, al turó de l\'Escarnosa, descoberta per uns excursionistes el 1997, hi va aparèixer una falange d\'àliga imperial amb dotze marques de tall. El 2019 la revista Science Advances va explicar que l\'havien treballada neandertals fa uns 39.000 anys, probablement per portar l\'urpa com a ornament: una prova que aquesta espècie també tenia pensament simbòlic.',
    'The hills in the north of the municipality, among pines and abandoned vineyards, hold Calafell\'s oldest human traces. In Cova Foradada, on Turó de l\'Escarnosa, found by hikers in 1997, archaeologists recovered an imperial eagle toe bone with twelve cut marks. In 2019 the journal Science Advances explained that Neanderthals had worked it about 39,000 years ago, probably to wear the talon as an ornament: evidence that this species also had symbolic thought.'),
  L('Muy cerca, la Balma de la Graiera, un abrigo bajo la roca, fue ocupada hace unos 22.000 años por cazadores de nuestra especie. Más tarde, en el Neolítico y la Edad del Bronce, la misma cueva Foradada se usó como lugar de enterramiento.',
    'Molt a prop, la Balma de la Graiera, un abric sota la roca, va ser ocupada fa uns 22.000 anys per caçadors de la nostra espècie. Més tard, al neolític i l\'edat del bronze, la mateixa Cova Foradada es va fer servir com a lloc d\'enterrament.',
    'Close by, the Balma de la Graiera rock shelter was occupied about 22,000 years ago by hunters of our own species. Later, in the Neolithic and Bronze Age, Cova Foradada itself was used as a burial place.')]),
 ('ibers', L('Los iberos de les Toixoneres', 'Els ibers de les Toixoneres', 'The Iberians of Les Toixoneres'), 'ciutadella', [
  L('Hace 2.600 años la costa de Calafell era una sucesión de lagunas y marismas. Sobre un pequeño promontorio junto a una de ellas, les Toixoneres, los cosetanos, el pueblo ibérico que vivía entre el Penedès y el Camp de Tarragona, levantaron a principios del siglo VI a. C. un recinto amurallado. Era pequeño pero estaba bien defendido, y controlaba un fondeadero para el comercio con griegos y púnicos.',
    'Fa 2.600 anys la costa de Calafell era una successió de llacunes i maresmes. Sobre un petit promontori al costat d\'una d\'elles, les Toixoneres, els cossetans, el poble ibèric que vivia entre el Penedès i el Camp de Tarragona, van aixecar a principis del segle VI aC un recinte emmurallat. Era petit però ben defensat, i controlava un ancoratge per al comerç amb grecs i púnics.',
    '2,600 years ago Calafell\'s coast was a chain of lagoons and marshes. On a small headland beside one of them, Les Toixoneres, the Cossetani, the Iberian people living between the Penedès and the Camp de Tarragona, built a walled settlement in the early 6th century BC. It was small but well defended, and controlled an anchorage for trade with Greeks and Carthaginians.'),
  L('A finales del siglo IV a. C. el poblado se reformó a fondo, con nuevas murallas y torres. Se abandonó hacia la Segunda Guerra Púnica (218-201 a. C.), cuando Roma se instaló en Tarraco. Desde 1980 lo excava la Universitat de Barcelona, y entre 1992 y 1994 se reconstruyó a tamaño real: es la Ciutadella Ibèrica que hoy se visita.',
    'A finals del segle IV aC el poblat es va reformar a fons, amb noves muralles i torres. Es va abandonar cap a la Segona Guerra Púnica (218-201 aC), quan Roma es va instal·lar a Tàrraco. Des del 1980 l\'excava la Universitat de Barcelona, i entre el 1992 i el 1994 es va reconstruir a mida real: és la Ciutadella Ibèrica que avui es visita.',
    'In the late 4th century BC the settlement was thoroughly rebuilt with new walls and towers. It was abandoned around the Second Punic War (218-201 BC), when Rome settled at Tarraco. The University of Barcelona has excavated it since 1980, and between 1992 and 1994 it was rebuilt full-size: it is the Iberian Citadel visitors see today.')]),
 ('castell', L('Romanos, frontera y castillo', 'Romans, frontera i castell', 'Romans, frontier and castle'), 'castell', [
  L('Con Roma, la población bajó a la llanura y se repartió en villas agrícolas que producían vino para exportar, como la del Vilarenc. Tras la caída del Imperio y la conquista musulmana, el Penedès se convirtió en una tierra de frontera casi despoblada entre los condados catalanes y al-Andalus.',
    'Amb Roma, la població va baixar a la plana i es va repartir en vil·les agrícoles que produïen vi per exportar, com la del Vilarenc. Després de la caiguda de l\'Imperi i la conquesta musulmana, el Penedès es va convertir en una terra de frontera gairebé despoblada entre els comtats catalans i al-Andalus.',
    'Under Rome people moved down to the plain and spread out into farming villas producing wine for export, such as El Vilarenc. After the fall of the Empire and the Muslim conquest, the Penedès became a sparsely populated frontier between the Catalan counties and al-Andalus.'),
  L('Para repoblarla, en 1037 el conde de Barcelona concedió el castillo de Calafell al caballero Bernat Otger. Junto a la fortaleza se levantó la iglesia románica de la Santa Creu, citada en 1189, y a su alrededor creció el pueblo. Durante la Edad Media Calafell perteneció a varios linajes y al monasterio de Santes Creus, y vivió del cereal, la viña y el algarrobo.',
    'Per repoblar-la, el 1037 el comte de Barcelona va concedir el castell de Calafell al cavaller Bernat Otger. Al costat de la fortalesa es va aixecar l\'església romànica de la Santa Creu, citada el 1189, i al seu voltant va créixer el poble. Durant l\'edat mitjana Calafell va pertànyer a diversos llinatges i al monestir de Santes Creus, i va viure del cereal, la vinya i el garrofer.',
    'To resettle it, in 1037 the Count of Barcelona granted Calafell castle to the knight Bernat Otger. The Romanesque church of Santa Creu, recorded in 1189, was built beside the fortress, and the village grew around it. In the Middle Ages Calafell belonged to several noble families and to the monastery of Santes Creus, and lived from cereals, vines and carob trees.')]),
 ('guerres', L('Guerras, ruina y viñas', 'Guerres, ruïna i vinyes', 'Wars, ruin and vineyards'), 'castell3', [
  L('El castillo sufrió las guerras de la Edad Moderna: fue destruido hacia 1640, en la Guerra dels Segadors, y en 1671 ya estaba en ruinas. La costa vivía además con miedo a los piratas berberiscos, y por eso el pueblo se mantuvo en la colina, lejos del mar.',
    'El castell va patir les guerres de l\'edat moderna: va ser destruït cap al 1640, a la Guerra dels Segadors, i el 1671 ja era en ruïnes. La costa vivia, a més, amb por dels pirates barbarescos, i per això el poble es va mantenir al turó, lluny del mar.',
    'The castle suffered the wars of the early modern period: it was destroyed around 1640, during the Reapers\' War, and lay in ruins by 1671. The coast also lived in fear of Barbary pirates, which is why the village stayed on its hill, away from the sea.'),
  L('En el siglo XVIII llegó la recuperación: se rehízo la escalinata del castillo, el pueblo creció por el carrer Major y la viña se extendió por todo el término. Calafell fue, hasta mediados del siglo XX, un pueblo de payeses que vendía vino y aguardiente; la Cooperativa Agrícola es testimonio de esa época.',
    'Al segle XVIII va arribar la recuperació: es va refer l\'escalinata del castell, el poble va créixer pel carrer Major i la vinya es va estendre per tot el terme. Calafell va ser, fins a mitjan segle XX, un poble de pagesos que venia vi i aiguardent; la Cooperativa Agrícola és testimoni d\'aquella època.',
    'Recovery came in the 18th century: the castle stairway was rebuilt, the village spread along Carrer Major and vines covered the whole municipality. Until the mid-20th century Calafell was a farming village selling wine and brandy; the Agricultural Cooperative is a reminder of that time.')]),
 ('platja', L('Los pescadores bajan a la playa', 'Els pescadors baixen a la platja', 'Fishermen move down to the beach'), 'botigues', [
  L('A finales del siglo XVIII, con la costa ya segura, algunas familias del pueblo bajaron a la arena y construyeron las botigues, almacenes para las barcas y las redes que pronto se convirtieron en viviendas. Así nació Calafell Platja, un barrio de pescadores con su propia cofradía y su iglesia, Sant Pere Pescador.',
    'A finals del segle XVIII, amb la costa ja segura, algunes famílies del poble van baixar a la sorra i van construir les botigues, magatzems per a les barques i les xarxes que aviat es van convertir en habitatges. Així va néixer Calafell Platja, un barri de pescadors amb la seva pròpia confraria i la seva església, Sant Pere Pescador.',
    'In the late 18th century, with the coast now safe, some village families moved down to the sand and built "botigues", stores for boats and nets that soon became homes. So Calafell Platja was born, a fishing quarter with its own guild and its own church, Sant Pere Pescador.'),
  L('Desde entonces Calafell tiene dos identidades y dos apodos: los del pueblo son los «terrossos» y los de la playa, los «migos» o «popets». La llegada del tren de la costa a finales del siglo XIX acercó a los primeros veraneantes de Barcelona, que descubrieron la tranquilidad de la playa.',
    'Des d\'aleshores Calafell té dues identitats i dos malnoms: els del poble són els «terrossos» i els de la platja, els «migos» o «popets». L\'arribada del tren de la costa a finals del segle XIX va acostar els primers estiuejants de Barcelona, que van descobrir la tranquil·litat de la platja.',
    'Ever since, Calafell has had two identities and two nicknames: villagers are "terrossos" (clods of earth) and beach people "migos" or "popets" (little octopuses). The coastal railway, which arrived in the late 19th century, brought the first summer visitors from Barcelona, who discovered the quiet beach.')]),
 ('segur', L('Segur, la ciudad jardín', 'Segur, la ciutat jardí', 'Segur, the garden city'), 'segur', [
  L('Hasta los años cuarenta, Segur era una quadra de masías alrededor de la ermita románica de Sant Miquel. En 1946 José Orbaneja, con la sociedad Construccions i Urbanitzacions Segur SA, compró la finca de Sant Miquel y encargó al arquitecto Manuel Baldrich i Tibau un plan de ciudad jardín. El Ayuntamiento lo aprobó el 21 de diciembre de 1946, y el 1 de noviembre de 1947 se bendijeron los terrenos y se abrió el apeadero del tren.',
    'Fins als anys quaranta, Segur era una quadra de masies al voltant de l\'ermita romànica de Sant Miquel. El 1946 José Orbaneja, amb la societat Construccions i Urbanitzacions Segur SA, va comprar la finca de Sant Miquel i va encarregar a l\'arquitecte Manuel Baldrich i Tibau un pla de ciutat jardí. L\'Ajuntament el va aprovar el 21 de desembre de 1946, i l\'1 de novembre de 1947 es van beneir els terrenys i es va obrir el baixador del tren.',
    'Until the 1940s Segur was a cluster of farmhouses around the Romanesque chapel of Sant Miquel. In 1946 José Orbaneja, through the company Construccions i Urbanitzacions Segur SA, bought the Sant Miquel estate and commissioned the architect Manuel Baldrich i Tibau to draw up a garden-city plan. The town council approved it on 21 December 1946, and on 1 November 1947 the land was blessed and the railway halt opened.'),
  L('Segur creció durante décadas hasta llegar a presumir de ser la urbanización más grande de Europa, con unos 100 km de calles. Hoy vive allí cerca de la mitad de la población del municipio. Por eso esta guía le dedica una sección propia.',
    'Segur va créixer durant dècades fins a presumir de ser la urbanització més gran d\'Europa, amb uns 100 km de carrers. Avui hi viu prop de la meitat de la població del municipi. Per això aquesta guia li dedica una secció pròpia.',
    'Segur grew for decades until it could claim to be the largest residential development in Europe, with some 100 km of streets. Today nearly half the town\'s population lives there, which is why this guide gives it a section of its own.')]),
 ('boom', L('Turismo, Barral y el Calafell de hoy', 'Turisme, Barral i el Calafell d\'avui', 'Tourism, Barral and today\'s Calafell'), 'barral', [
  L('En los años cincuenta y sesenta Calafell Platja se llenó de veraneantes. El editor Carlos Barral, que pasaba aquí los veranos en la casa de pescadores de su familia, atrajo a escritores como Jaime Gil de Biedma y José Agustín Goytisolo, y a autores del boom latinoamericano. Sus memorias convirtieron Calafell en un lugar literario.',
    'Als anys cinquanta i seixanta Calafell Platja es va omplir d\'estiuejants. L\'editor Carlos Barral, que hi passava els estius a la casa de pescadors de la seva família, hi va atreure escriptors com Jaime Gil de Biedma i José Agustín Goytisolo, i autors del boom llatinoamericà. Les seves memòries van convertir Calafell en un lloc literari.',
    'In the 1950s and 60s Calafell Platja filled with summer visitors. The publisher Carlos Barral, who spent his summers in his family\'s fisherman\'s house, drew writers such as Jaime Gil de Biedma and José Agustín Goytisolo, as well as Latin American Boom authors. His memoirs turned Calafell into a literary landmark.'),
  L('Los apartamentos y las urbanizaciones transformaron la costa; en 1977 abrió Port Segur-Calafell. Desde 2006 Calafell tiene el sello de Destino de Turismo Familiar. El municipio, con unos 31.500 habitantes (2024), tres núcleos y 28 urbanizaciones, es hoy una ciudad viva todo el año, que celebra la Candelera, Sant Pere, la Santa Creu, Sant Miquel y su Mercado Medieval.',
    'Els apartaments i les urbanitzacions van transformar la costa; el 1977 va obrir Port Segur-Calafell. Des del 2006 Calafell té el segell de Destinació de Turisme Familiar. El municipi, amb uns 31.500 habitants (2024), tres nuclis i 28 urbanitzacions, és avui una ciutat viva tot l\'any, que celebra la Candelera, Sant Pere, la Santa Creu, Sant Miquel i el seu Mercat Medieval.',
    'Apartments and housing developments transformed the coast; Port Segur-Calafell opened in 1977. Since 2006 Calafell has held the Family Tourism Destination seal. With about 31,500 residents (2024), three main districts and 28 housing estates, it is now a year-round town that celebrates the Candelera, Sant Pere, Santa Creu, Sant Miquel and its Medieval Market.')]),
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
 ('p-otger', 'Bernat Otger', L('siglo XI', 'segle XI', '11th century'), L('Caballero repoblador', 'Cavaller repoblador', 'Knight and settler'),
  L('En 1037 recibió del conde de Barcelona el castillo de Calafell, con el encargo de repoblar y defender esta tierra de frontera. Es el primer señor conocido del lugar.', 'El 1037 va rebre del comte de Barcelona el castell de Calafell, amb l\'encàrrec de repoblar i defensar aquesta terra de frontera. És el primer senyor conegut del lloc.', 'In 1037 he received Calafell castle from the Count of Barcelona, tasked with resettling and defending this frontier land. He is the first known lord of the place.'), False),
 ('p-nin', 'Joan Nin i Romeu', '1922–1998', L('Poeta payés', 'Poeta pagès', 'Farmer poet'),
  L('Nacido en Calafell el 17 de junio de 1922, compaginó el campo con la poesía en catalán. Publicó «De tot» (1982), y «Fins aquí» salió póstumamente en 1999.', 'Nascut a Calafell el 17 de juny de 1922, va compaginar el camp amb la poesia en català. Va publicar «De tot» (1982), i «Fins aquí» va sortir pòstumament el 1999.', 'Born in Calafell on 17 June 1922, he combined farming with poetry in Catalan. He published "De tot" (1982); "Fins aquí" appeared posthumously in 1999.'), True),
 ('p-barral', 'Carlos Barral', '1928–1989', L('Editor, poeta y senador', 'Editor, poeta i senador', 'Publisher, poet and senator'),
  L('Al frente de Seix Barral, publicó a los grandes autores del boom latinoamericano. Veraneaba en la casa de pescadores de su familia, hoy Museo Casa Barral; se casó en Calafell en 1954 y fue senador por Tarragona (1982-1989). Escribió «Metropolitano» (1957) y unas memorias célebres, «Años de penitencia» (1975). Sus cenizas se esparcieron frente a Calafell.', 'Al capdavant de Seix Barral, va publicar els grans autors del boom llatinoamericà. Estiuejava a la casa de pescadors de la seva família, avui Museu Casa Barral; es va casar a Calafell el 1954 i va ser senador per Tarragona (1982-1989). Va escriure «Metropolitano» (1957) i unes memòries cèlebres, «Años de penitencia» (1975). Les seves cendres es van escampar davant de Calafell.', 'As head of Seix Barral he published the great Latin American Boom authors. He summered in his family\'s fisherman\'s house, now the Casa Barral Museum; he married in Calafell in 1954 and was senator for Tarragona (1982-1989). He wrote "Metropolitano" (1957) and celebrated memoirs, "Años de penitencia" (1975). His ashes were scattered off Calafell.'), False),
 ('p-baldrich', 'Manuel Baldrich i Tibau', L('siglo XX', 'segle XX', '20th century'), L('Arquitecto', 'Arquitecte', 'Architect'),
  L('Autor del plan de ciudad jardín de Segur de Calafell, aprobado en 1946, del que nació la gran urbanización.', 'Autor del pla de ciutat jardí de Segur de Calafell, aprovat el 1946, del qual va néixer la gran urbanització.', 'Author of the Segur de Calafell garden-city plan, approved in 1946, from which the great residential area grew.'), False),
 ('p-palau', 'Jaume Palau i Albet', '1935–2000', L('Bioquímico', 'Bioquímic', 'Biochemist'),
  L('Nacido en Calafell, fundó y dirigió el Instituto de Biología Fundamental de la UAB y dirigió el Instituto de Biología de Barcelona del CSIC. Recibió la Medalla Narcís Monturiol en 1986.', 'Nascut a Calafell, va fundar i dirigir l\'Institut de Biologia Fonamental de la UAB i va dirigir l\'Institut de Biologia de Barcelona del CSIC. Va rebre la Medalla Narcís Monturiol el 1986.', 'Born in Calafell, he founded and led the Institute of Fundamental Biology at the Autonomous University of Barcelona and directed the CSIC\'s Barcelona Institute of Biology. He received the Narcís Monturiol Medal in 1986.'), True),
 ('p-santacana', 'Joan Santacana i Mestre', '1948', L('Arqueólogo e historiador', 'Arqueòleg i historiador', 'Archaeologist and historian'),
  L('Nacido en Calafell, dirigió con Joan Sanmartí la excavación y reconstrucción de la Ciudadela Ibérica. Pionero de la didáctica del patrimonio, defendió la primera tesis doctoral sobre el tema en España (1994).', 'Nascut a Calafell, va dirigir amb Joan Sanmartí l\'excavació i la reconstrucció de la Ciutadella Ibèrica. Pioner de la didàctica del patrimoni, va defensar la primera tesi doctoral sobre el tema a l\'Estat (1994).', 'Born in Calafell, he led the excavation and reconstruction of the Iberian Citadel with Joan Sanmartí. A pioneer of heritage education, he defended Spain\'s first doctoral thesis on the subject (1994).'), True),
 ('p-sole', 'Guillem Solé i Pascual', '1979', L('Cantautor y periodista', 'Cantautor i periodista', 'Singer-songwriter and journalist'),
  L('Nacido en Calafell, es la voz y el letrista del grupo de rock Buhos, Disc Català de l\'any de Ràdio 4 en 2016 con «Lluna Plena».', 'Nascut a Calafell, és la veu i el lletrista del grup de rock Buhos, Disc Català de l\'any de Ràdio 4 el 2016 amb «Lluna Plena».', 'Born in Calafell, he is the singer and lyricist of the rock band Buhos, whose "Lluna Plena" was Ràdio 4\'s Catalan Album of the Year in 2016.'), True),
 ('p-pijuan', 'Albert Pijuan i Hereu', '1985', L('Escritor y dramaturgo', 'Escriptor i dramaturg', 'Writer and playwright'),
  L('Nacido en Calafell, su novela «Tsunami» ganó el Pin i Soler (2020), el Finestres y el Premi de la Crítica (2021). En 2024 ganó el Premi Joan Crexells con «La gran substitució».', 'Nascut a Calafell, la seva novel·la «Tsunami» va guanyar el Pin i Soler (2020), el Finestres i el Premi de la Crítica (2021). El 2024 va guanyar el Premi Joan Crexells amb «La gran substitució».', 'Born in Calafell, his novel "Tsunami" won the Pin i Soler prize (2020), the Finestres and the Critics\' Prize (2021). In 2024 he won the Joan Crexells prize for "La gran substitució".'), True),
 ('p-mane', 'Miquel Mañé Gabarró', '2003', L('Gimnasta', 'Gimnasta', 'Gymnast'),
  L('Nacido en Calafell, es triple campeón del mundo de gimnasia aeróbica: Bakú (2021), Pésaro (2024) y Pamplona (2026).', 'Nascut a Calafell, és triple campió del món de gimnàstica aeròbica: Bakú (2021), Pesaro (2024) i Pamplona (2026).', 'Born in Calafell, he is a three-time aerobic gymnastics world champion: Baku (2021), Pesaro (2024) and Pamplona (2026).'), True),
]

def personajes(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    head = pagehead(lang, [(T_('Historia y curiosidades', 'Història i curiositats', 'History and curiosities'), U('historia', lang)), (T_('Personajes', 'Personatges', 'Notable people'), None)],
        T_('Historia', 'Història', 'History'), T_('Personajes de Calafell', 'Personatges de Calafell', 'Notable people of Calafell'),
        T_('Caballeros, poetas, editores, científicos y deportistas que nacieron en Calafell o dejaron aquí su huella, por orden cronológico.', 'Cavallers, poetes, editors, científics i esportistes que van néixer a Calafell o hi van deixar petjada, per ordre cronològic.', 'Knights, poets, publishers, scientists and athletes who were born in Calafell or left their mark here, in chronological order.'),
        'barral', T_('Museo Casa Barral', 'Museu Casa Barral', 'Casa Barral Museum'))
    cards = ''
    for k, n, yrs, role, bio, born in P:
        im = (f'<figure class="vf-person__ph">{img(k, n)}</figure>') if has(k) else f'<div class="vf-person__ph vf-person__ph--none" aria-hidden="true">{E("".join(w[0] for w in n.split()[:2] if w[0].isupper()))}</div>'
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if has(k) else ''
        tag = T_('Nacido/a aquí', 'Nascut/da aquí', 'Born here') if born else T_('Vinculado/a', 'Vinculat/da', 'Linked to the area')
        cards += f'<article class="vf-person" id="{k}">{im}<div><h3>{E(n)}</h3><p class="vf-meta">{yrs} · {E(L3(role, lang))} · <span class="vf-tag">{tag}</span></p><p>{E(L3(bio, lang))}</p>{cr}</div></article>'
    main = band(f'<div class="vf-people">{cards}</div>')
    note = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia y Enciclopèdia Catalana. Esta lista crece: si echas en falta a alguien, ", "Fonts: Viquipèdia i Enciclopèdia Catalana. Aquesta llista creix: si hi trobes a faltar algú, ", "Sources: Catalan Wikipedia and Enciclopèdia Catalana. This list keeps growing: if someone is missing, ")}<a href="{U("voz", lang, "#idea")}">{T_("propónlo", "proposa-ho", "suggest them")}</a>.</p>' +
                more_link(T_('Historia de Calafell', 'Història de Calafell', 'History of Calafell'), U('historia', lang)), soft=True)
    return (T_('Personajes de Calafell', 'Personatges de Calafell', 'Notable people of Calafell') + ' | Calafell Sí',
            T_('Carlos Barral, Joan Nin, Joan Santacana, Albert Pijuan, Miquel Mañé y otros personajes ligados a Calafell y Segur de Calafell.', 'Carlos Barral, Joan Nin, Joan Santacana, Albert Pijuan, Miquel Mañé i altres personatges lligats a Calafell i Segur de Calafell.', 'Carlos Barral, Joan Nin, Joan Santacana, Albert Pijuan, Miquel Mañé and others linked to Calafell and Segur de Calafell.'),
            head + main + note, 'historia')

def deporte_extra(lang): return ''
def transporte_extra(lang): return ''
def aparcar_extra(lang): return ''

def inject(m, extra):
    if not extra: return m
    i = m.find('</section>')
    return m if i < 0 else m[:i + 10] + extra + m[i + 10:]
