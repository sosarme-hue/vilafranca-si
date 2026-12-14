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
        im = f'<a href="{u}" tabindex="-1" aria-hidden="true">{img(k, n, card=True)}</a>' if k else ''
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if k else ''
        h += (f'<article class="vf-sight">{im}<div class="vf-sight__b"><h3><a href="{u}">{E(n)}</a></h3><p class="vf-meta">{E(L3(s["kind"], lang))} · {E(L3(s["addr"], lang))}</p>'
              f'<p>{E(L3(s["lead"], lang))}</p><p class="ssi-more"><a href="{u}">{T_("Leer la ficha completa", "Llegeix la fitxa completa", "Read the full guide")} →</a></p></div>{cr}</article>')
    return f'<div class="vf-sights">{h}</div>'

def sight_page(s, lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    n = L3(s['name'], lang)
    ph = first_photo(s)
    vs = s['area'] == 'vilaseca'
    parent = (T_('El Port', 'El Port', 'The Harbour') if vs else T_('Visitar', 'Visitar', 'Visit'))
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
    back = (T_('Volver a El Port', 'Torna a El Port', 'Back to the Harbour') if vs else T_('Volver a Qué ver en Cambrils', 'Torna a Què veure a Cambrils', 'Back to What to see in Cambrils'))
    rel = band(h2(T_('Más lugares para visitar', 'Més llocs per visitar', 'More places to visit')) + sight_cards(lang, exclude=s['key'], area=s['area']) + more_link(back, U(s['area'], lang)))
    src = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia, Inventari del Patrimoni Arquitectònic de Catalunya, Museu d'Història de Cambrils, Ajuntament de Cambrils y Cambrils Turisme.", "Fonts: Viquipèdia, Inventari del Patrimoni Arquitectònic de Catalunya, Museu d'Història de Cambrils, Ajuntament de Cambrils i Cambrils Turisme.", "Sources: Catalan Wikipedia, Catalan Architectural Heritage Inventory, Cambrils History Museum, Cambrils town council and Cambrils Turisme.")} <a href="{U("voz", lang)}">{T_("¿Ves un error? Avísanos", "Hi veus un error? Avisa\'ns", "Spotted a mistake? Tell us")}</a>.</p>')
    town = 'el Port de Cambrils' if vs else 'Cambrils'
    title = f'{n} · ' + T_(f'Qué ver en {town}', f'Què veure a {town}', f'What to see in {town}') + ' | Cambrils Sí'
    return title, L3(s['lead'], lang)[:155], head + art + gal + rel + src, s['area']

# ---------------- HISTORIA (capítulos) ----------------
HIST = [
 ('origenes', L('Del Neolítico a los romanos', 'Del neolític als romans', 'From the Neolithic to the Romans'), 'llosa', [
  L('El término de Cambrils está habitado desde hace miles de años. En el yacimiento del Cavet, junto a la playa del mismo nombre, se encontraron restos de un poblado neolítico, y en 2018 aparecieron restos ibéricos bajo el castillo de Vilafortuny. En época romana, la costa quedaba a pocas horas de Tarraco, la capital de la Hispania Citerior.',
    'El terme de Cambrils està habitat des de fa milers d\'anys. Al jaciment del Cavet, al costat de la platja del mateix nom, s\'hi van trobar restes d\'un poblat neolític, i el 2018 van aparèixer restes ibèriques sota el castell de Vilafortuny. En època romana, la costa quedava a poques hores de Tarraco, la capital de la Hispània Citerior.',
    'People have lived in Cambrils for thousands of years. At the Cavet site, beside the beach of the same name, remains of a Neolithic village were found, and in 2018 Iberian remains turned up beneath Vilafortuny castle. In Roman times the coast lay a few hours from Tarraco, capital of Hispania Citerior.'),
  L('De esa época es la villa romana de la Llosa, una explotación agrícola junto al mar habitada del siglo I a.C. al IV d.C. Se descubrió en 1980, y en 1992 se encontraron allí unos bronces que hoy se exponen en el Molí de les Tres Eres.',
    'D\'aquella època és la vil·la romana de la Llosa, una explotació agrícola arran de mar habitada del segle I aC al IV dC. Es va descobrir el 1980, i el 1992 s\'hi van trobar uns bronzes que avui s\'exposen al Molí de les Tres Eres.',
    'From that era comes the Roman villa of La Llosa, a seaside farming estate inhabited from the 1st century BC to the 4th century AD. It was discovered in 1980, and in 1992 bronzes were found there that are now on display at the Tres Eres Mill.')]),
 ('nombre', L('Un nombre misterioso', 'Un nom misteriós', 'A mysterious name'), None, [
  L('Nadie sabe con certeza de dónde viene el nombre de Cambrils. Unos lo relacionan con un topónimo árabe, Qámrila; otros con una raíz prerromana de origen pirenaico o ibérico. El filólogo Joan Coromines proponía que viene de «cambra», en el sentido de cámara o almacén. El debate sigue abierto.',
    'Ningú no sap amb certesa d\'on ve el nom de Cambrils. Uns el relacionen amb un topònim àrab, Qámrila; d\'altres amb una arrel preromana d\'origen pirinenc o ibèric. El filòleg Joan Coromines proposava que ve de «cambra», en el sentit de magatzem. El debat continua obert.',
    'No one knows for sure where the name Cambrils comes from. Some link it to an Arabic place name, Qámrila; others to a pre-Roman root of Pyrenean or Iberian origin. The philologist Joan Coromines suggested it comes from "cambra", meaning a chamber or storehouse. The debate remains open.')]),
 ('vila', L('La villa medieval y la flota de Jaume I', 'La vila medieval i la flota de Jaume I', 'The medieval town and James I\'s fleet'), 'vila', [
  L('Cambrils aparece documentado en 1152, cuando el conde Ramon Berenguer IV concedió el lugar a Ponç de Regomir para repoblarlo, y en febrero de 1155 recibió la carta de población. Vilafortuny, al este, fue un señorío aparte, adjudicado a Guillem de Fortuny.',
    'Cambrils apareix documentat el 1152, quan el comte Ramon Berenguer IV va concedir el lloc a Ponç de Regomir per repoblar-lo, i el febrer del 1155 va rebre la carta de població. Vilafortuny, a l\'est, va ser una senyoria a part, adjudicada a Guillem de Fortuny.',
    'Cambrils is first recorded in 1152, when Count Ramon Berenguer IV granted the place to Ponç de Regomir to resettle it, and in February 1155 it received its settlement charter. Vilafortuny, to the east, was a separate lordship granted to Guillem de Fortuny.'),
  L('En 1229 parte de la flota de Jaume I zarpó de su playa hacia la conquista de Mallorca, y en 1286 el puerto se usó para reunir la flota contra Menorca. En 1359 la villa se amuralló. En 1520 una revuelta de los vecinos consiguió que Cambrils volviera a depender directamente del rey, y en 1622 Montbrió se separó como municipio propio.',
    'El 1229 part de la flota de Jaume I va salpar de la seva platja cap a la conquesta de Mallorca, i el 1286 el port es va fer servir per reunir la flota contra Menorca. El 1359 la vila es va emmurallar. El 1520 una revolta dels veïns va aconseguir que Cambrils tornés a dependre directament del rei, i el 1622 Montbrió es va separar com a municipi propi.',
    'In 1229 part of James I\'s fleet sailed from its beach to conquer Majorca, and in 1286 the harbour was used to gather the fleet against Minorca. In 1359 the town was walled. In 1520 a residents\' revolt returned Cambrils to direct royal rule, and in 1622 Montbrió split off as a municipality of its own.')]),
 ('setge', L('El asedio de 1640', 'El setge del 1640', 'The siege of 1640'), 'portal', [
  L('Al comienzo de la Guerra dels Segadors, el ejército de Felipe IV, al mando del marqués de los Vélez, salió de Tortosa el 8 de diciembre de 1640 con unos 23.000 infantes, 3.000 jinetes y 24 cañones camino de Barcelona. Cambrils, defendido por unos cientos de hombres bajo el mando de Antoni d\'Armengol, barón de Rocafort, le cerró el paso del 12 al 14 de diciembre.',
    'A l\'inici de la Guerra dels Segadors, l\'exèrcit de Felip IV, comandat pel marquès de los Vélez, va sortir de Tortosa el 8 de desembre de 1640 amb uns 23.000 infants, 3.000 genets i 24 canons camí de Barcelona. Cambrils, defensat per uns centenars d\'homes sota el comandament d\'Antoni d\'Armengol, baró de Rocafort, li va barrar el pas del 12 al 14 de desembre.',
    'At the start of the Reapers\' War, Philip IV\'s army under the Marquis of Los Vélez left Tortosa on 8 December 1640 with some 23,000 infantry, 3,000 cavalry and 24 cannon, bound for Barcelona. Cambrils, defended by a few hundred men under Antoni d\'Armengol, Baron of Rocafort, blocked its path from 12 to 14 December.'),
  L('Tras la rendición, las tropas ejecutaron a buena parte de los defensores: según las fuentes, entre 600 y 1.000 muertos. Los cuerpos quedaron colgados de las murallas hasta que en 1641 Josep Margarit ordenó descolgarlos. Cada diciembre Cambrils recuerda a sus víctimas.',
    'Després de la rendició, les tropes van executar bona part dels defensors: segons les fonts, entre 600 i 1.000 morts. Els cossos van quedar penjats de les muralles fins que el 1641 Josep Margarit va ordenar despenjar-los. Cada desembre Cambrils recorda les seves víctimes.',
    'After the surrender, the troops executed many of the defenders: between 600 and 1,000 died, according to the sources. The bodies were left hanging from the walls until Josep Margarit ordered them taken down in 1641. Every December Cambrils remembers its dead.')]),
 ('mar', L('La Marina, la torre y el temporal de 1911', 'La Marina, la torre i el temporal del 1911', 'The fishing quarter, the tower and the 1911 storm'), 'torreport', [
  L('Junto al mar fue creciendo la Marina, el barrio de pescadores, separado de la Vila por huertos. Para protegerlo de los piratas, en 1664 se empezó la Torre del Port. Los siglos siguientes trajeron guerras: la ocupación francesa de 1811 y las guerras carlistas, con combates en 1874.',
    'Arran de mar va anar creixent la Marina, el barri de pescadors, separat de la Vila per horts. Per protegir-lo dels pirates, el 1664 es va començar la Torre del Port. Els segles següents van portar guerres: l\'ocupació francesa del 1811 i les guerres carlines, amb combats el 1874.',
    'By the sea grew the fishing quarter, separated from the farming town by orchards. To protect it from pirates, work on the harbour tower began in 1664. The following centuries brought war: the French occupation of 1811 and the Carlist wars, with fighting in 1874.'),
  L('El 31 de enero de 1911 un temporal sorprendió a la flota: se hundieron cinco barcas y murieron quince cambrilenses. Aquella tragedia llevó a reclamar un puerto de refugio, que se construyó entre 1933 y 1947.',
    'El 31 de gener de 1911 un temporal va sorprendre la flota: es van enfonsar cinc barques i van morir quinze cambrilencs. Aquella tragèdia va portar a reclamar un port de refugi, que es va construir entre el 1933 i el 1947.',
    'On 31 January 1911 a storm caught the fleet at sea: five boats sank and fifteen local people died. The tragedy led to calls for a harbour of refuge, built between 1933 and 1947.')]),
 ('campo', L('Aceite, vino y avellanas', 'Oli, vi i avellanes', 'Olive oil, wine and hazelnuts'), 'agricola', [
  L('Durante siglos Cambrils vivió de la tierra tanto como del mar. En 1902 se fundó la Cooperativa Agrícola, que en 1921 estrenó la bodega modernista de Bernardí Martorell, hoy Museu Agrícola. Su aceite tiene la denominación de origen Siurana. En el siglo XIX, Salvador Samà, marqués de Marianao, levantó el jardín romántico del Parc Samà con una fortuna hecha en Cuba.',
    'Durant segles Cambrils va viure de la terra tant com del mar. El 1902 es va fundar la Cooperativa Agrícola, que el 1921 va estrenar el celler modernista de Bernardí Martorell, avui Museu Agrícola. El seu oli té la denominació d\'origen Siurana. Al segle XIX, Salvador Samà, marquès de Marianao, va aixecar el jardí romàntic del Parc Samà amb una fortuna feta a Cuba.',
    'For centuries Cambrils lived off the land as much as the sea. The Agricultural Cooperative was founded in 1902 and in 1921 opened its Modernista winery by Bernardí Martorell, now the Agricultural Museum. Its olive oil carries the Siurana PDO. In the 19th century Salvador Samà, Marquis of Marianao, built the romantic Parc Samà garden with a fortune made in Cuba.')]),
 ('turismo', L('Turismo y capital gastronómica', 'Turisme i capital gastronòmica', 'Tourism and food capital'), 'port', [
  L('Desde mediados de los años sesenta, el turismo transformó Cambrils: hoteles, apartamentos, campings y urbanizaciones llenaron la costa de Vilafortuny a la Llosa. En 1964 se fundó el Club Nàutic. Las fondas del Port se convirtieron en restaurantes de fama, como Casa Gatell, con estrella Michelin de 1974 a 2003, y Cambrils se ganó el nombre de capital gastronómica de la Costa Daurada.',
    'Des de mitjan anys seixanta, el turisme va transformar Cambrils: hotels, apartaments, càmpings i urbanitzacions van omplir la costa de Vilafortuny a la Llosa. El 1964 es va fundar el Club Nàutic. Les fondes del Port es van convertir en restaurants de fama, com Casa Gatell, amb estrella Michelin del 1974 al 2003, i Cambrils es va guanyar el nom de capital gastronòmica de la Costa Daurada.',
    'From the mid-1960s tourism transformed Cambrils: hotels, apartments, campsites and estates filled the coast from Vilafortuny to La Llosa. The Club Nàutic was founded in 1964. The harbour inns became famous restaurants, such as Casa Gatell, which held a Michelin star from 1974 to 2003, and Cambrils earned its name as the food capital of the Costa Daurada.'),
  L('La ciudad también ha vivido días duros: las riadas de la riera d\'Alforja del 10 de octubre de 1994 y del 22 de octubre de 2019, y el atentado de la madrugada del 18 de agosto de 2017 en el paseo marítimo, en el que murió una vecina. Hoy Cambrils tiene unos 37.000 habitantes (2025), estación en el corredor del Mediterráneo desde 2020 y una vida que dura todo el año.',
    'La ciutat també ha viscut dies durs: les rierades de la riera d\'Alforja del 10 d\'octubre de 1994 i del 22 d\'octubre de 2019, i l\'atemptat de la matinada del 18 d\'agost de 2017 al passeig marítim, en què va morir una veïna. Avui Cambrils té uns 37.000 habitants (2025), estació al corredor del Mediterrani des del 2020 i una vida que dura tot l\'any.',
    'The town has also lived through hard days: the Alforja stream floods of 10 October 1994 and 22 October 2019, and the attack on the seafront in the early hours of 18 August 2017, in which a local woman was killed. Today Cambrils has about 37,000 residents (2025), a station on the Mediterranean corridor since 2020 and a life that lasts all year.')]),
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
 ('p-regomir', 'Ponç de Regomir', L('siglo XII', 'segle XII', '12th century'), L('Repoblador', 'Repoblador', 'Settler lord'),
  L('En 1152 recibió del conde Ramon Berenguer IV el lugar de Cambrils para repoblarlo. Es el primer nombre ligado a la historia documentada de la villa.', 'El 1152 va rebre del comte Ramon Berenguer IV el lloc de Cambrils per repoblar-lo. És el primer nom lligat a la història documentada de la vila.', 'In 1152 he received Cambrils from Count Ramon Berenguer IV to resettle it. His is the first name linked to the town\'s recorded history.'), False),
 ('p-armengol', 'Antoni d\'Armengol', L('siglo XVII', 'segle XVII', '17th century'), L('Defensor de Cambrils', 'Defensor de Cambrils', 'Defender of Cambrils'),
  L('Barón de Rocafort, dirigió la defensa de Cambrils durante el asedio de diciembre de 1640 frente al ejército del marqués de los Vélez.', 'Baró de Rocafort, va dirigir la defensa de Cambrils durant el setge de desembre del 1640 davant l\'exèrcit del marquès de los Vélez.', 'Baron of Rocafort, he led the defence of Cambrils during the December 1640 siege against the Marquis of Los Vélez\'s army.'), False),
 ('p-foix', 'Andreu Foix', '† 1723', L('Canónigo', 'Canonge', 'Canon'),
  L('Arcediano y canónigo de la catedral de Barcelona, consiguió en 1681 un cañón, balas y pólvora para defender la Torre del Port de su pueblo natal.', 'Ardiaca i canonge de la catedral de Barcelona, va aconseguir el 1681 un canó, bales i pólvora per defensar la Torre del Port del seu poble natal.', 'Archdeacon and canon of Barcelona cathedral, in 1681 he obtained a cannon, shot and powder to defend the harbour tower of his home town.'), True),
 ('p-borras', 'Joan Borràs i Grisola', '1719–c.1795', L('Militar, eclesiástico y escritor', 'Militar, eclesiàstic i escriptor', 'Soldier, cleric and writer'),
  L('Nacido en Cambrils, estudió Derecho en Cervera, fue oficial en la conquista de Nápoles y Sicilia, secretario de la embajada napolitana en Madrid y, desde 1758, capellán de honor del rey de Nápoles.', 'Nascut a Cambrils, va estudiar Dret a Cervera, va ser oficial a la conquesta de Nàpols i Sicília, secretari de l\'ambaixada napolitana a Madrid i, des del 1758, capellà d\'honor del rei de Nàpols.', 'Born in Cambrils, he studied law at Cervera, served as an officer in the conquest of Naples and Sicily, was secretary to the Neapolitan embassy in Madrid and, from 1758, honorary chaplain to the King of Naples.'), True),
 ('p-gimbernat', 'Antoni de Gimbernat i Arbós', '1734–1816', L('Cirujano y anatomista', 'Cirurgià i anatomista', 'Surgeon and anatomist'),
  L('Nacido en Cambrils, describió el ligamento que lleva su nombre y una técnica para operar la hernia crural. Fue cirujano de cámara de Carlos III y dirigió el Colegio de Cirugía de San Carlos de Madrid. Tiene un monumento en su pueblo y un retrato en la Galería de Catalanes Ilustres de Barcelona.', 'Nascut a Cambrils, va descriure el lligament que porta el seu nom i una tècnica per operar l\'hèrnia crural. Va ser cirurgià de cambra de Carles III i va dirigir el Col·legi de Cirurgia de San Carlos de Madrid. Té un monument al seu poble i un retrat a la Galeria de Catalans Il·lustres de Barcelona.', 'Born in Cambrils, he described the ligament that bears his name and a technique for operating on femoral hernias. He was surgeon to Charles III and headed the San Carlos College of Surgery in Madrid. He has a monument in his home town and a portrait in Barcelona\'s Gallery of Illustrious Catalans.'), True),
 ('p-sama', 'Salvador Samà i Torrens', '1861–1933', L('Marqués de Marianao', 'Marquès de Marianao', 'Marquis of Marianao'),
  L('Heredero de una familia enriquecida en Cuba, también con el tráfico de esclavos, mandó construir entre 1881 y 1887 el jardín romántico del Parc Samà, hoy bien cultural de interés nacional.', 'Hereu d\'una família enriquida a Cuba, també amb el tràfic d\'esclaus, va fer construir entre el 1881 i el 1887 el jardí romàntic del Parc Samà, avui bé cultural d\'interès nacional.', 'Heir to a family enriched in Cuba, partly through the slave trade, he had the romantic Parc Samà garden built between 1881 and 1887; it is now a listed national monument.'), False),
 ('p-vidal', 'Francesc Vidal i Barraquer', '1868–1943', L('Cardenal', 'Cardenal', 'Cardinal'),
  L('Nacido en Cambrils, fue obispo de Solsona, arzobispo de Tarragona desde 1919 y cardenal desde 1921. Durante la Guerra Civil se exilió y murió en Friburgo (Suiza) sin poder volver.', 'Nascut a Cambrils, va ser bisbe de Solsona, arquebisbe de Tarragona des del 1919 i cardenal des del 1921. Durant la Guerra Civil es va exiliar i va morir a Friburg (Suïssa) sense poder tornar.', 'Born in Cambrils, he was Bishop of Solsona, Archbishop of Tarragona from 1919 and a cardinal from 1921. He went into exile during the Civil War and died in Fribourg, Switzerland, without being able to return.'), True),
 ('p-martorell', 'Bernardí Martorell i Puig', '1877–1937', L('Arquitecto', 'Arquitecte', 'Architect'),
  L('Discípulo de Gaudí, proyectó la bodega cooperativa de Cambrils, estrenada en 1921 y hoy Museu Agrícola.', 'Deixeble de Gaudí, va projectar el celler cooperatiu de Cambrils, estrenat el 1921 i avui Museu Agrícola.', 'A disciple of Gaudí, he designed the Cambrils cooperative winery, opened in 1921 and now the Agricultural Museum.'), False),
 ('p-olive', 'Enric Olivé Martínez', '1914–2004', L('Alcalde de Tarragona', 'Alcalde de Tarragona', 'Mayor of Tarragona'),
  L('Nacido en Cambrils, fue alcalde de Tarragona.', 'Nascut a Cambrils, va ser alcalde de Tarragona.', 'Born in Cambrils, he was mayor of Tarragona.'), True),
 ('p-pedrell', 'Joan Pedrell', L('siglo XX', 'segle XX', '20th century'), L('Cocinero', 'Cuiner', 'Chef'),
  L('Tercera generación de la familia Gatell, dirigió con su esposa Fanni Pallejà Casa Gatell, el restaurante del Port fundado en 1914, que tuvo estrella Michelin de 1974 a 2003 y cerró en 2011.', 'Tercera generació de la família Gatell, va dirigir amb la seva esposa Fanni Pallejà Casa Gatell, el restaurant del Port fundat el 1914, que va tenir estrella Michelin del 1974 al 2003 i va tancar el 2011.', 'Third generation of the Gatell family, he ran Casa Gatell with his wife Fanni Pallejà; the harbour restaurant, founded in 1914, held a Michelin star from 1974 to 2003 and closed in 2011.'), True),
 ('p-carod', 'Josep-Lluís Carod-Rovira', '1952', L('Político', 'Polític', 'Politician'),
  L('Nacido en Cambrils, fue presidente de Esquerra Republicana de Catalunya y vicepresidente del Gobierno de la Generalitat.', 'Nascut a Cambrils, va ser president d\'Esquerra Republicana de Catalunya i vicepresident del Govern de la Generalitat.', 'Born in Cambrils, he led Esquerra Republicana de Catalunya and served as Vice-President of the Catalan Government.'), True),
 ('p-cervantes', 'Iván Cervantes', '1982', L('Piloto de enduro', 'Pilot d\'enduro', 'Enduro rider'),
  L('Nacido en Cambrils, fue el primer catalán campeón del mundo de enduro y ganó cuatro títulos mundiales (2005, 2006, 2007 y 2009), además del mundial indoor de 2009, todos con KTM.', 'Nascut a Cambrils, va ser el primer català campió del món d\'enduro i va guanyar quatre títols mundials (2005, 2006, 2007 i 2009), a més del mundial indoor del 2009, tots amb KTM.', 'Born in Cambrils, he was the first Catalan enduro world champion, winning four world titles (2005, 2006, 2007 and 2009) plus the 2009 indoor world title, all with KTM.'), True),
]

def personajes(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    head = pagehead(lang, [(T_('Historia y curiosidades', 'Història i curiositats', 'History and curiosities'), U('historia', lang)), (T_('Personajes', 'Personatges', 'Notable people'), None)],
        T_('Historia', 'Història', 'History'), T_('Personajes de Cambrils', 'Personatges de Cambrils', 'Notable people of Cambrils'),
        T_('Repobladores, defensores, cirujanos, cardenales, cocineros y deportistas que nacieron en Cambrils o dejaron aquí su huella, por orden cronológico.', 'Repobladors, defensors, cirurgians, cardenals, cuiners i esportistes que van néixer a Cambrils o hi van deixar petjada, per ordre cronològic.', 'Settlers, defenders, surgeons, cardinals, chefs and athletes who were born in Cambrils or left their mark here, in chronological order.'),
        'vila', T_('Plaça de la Vila', 'Plaça de la Vila', 'Plaça de la Vila'))
    cards = ''
    for k, n, yrs, role, bio, born in P:
        im = (f'<figure class="vf-person__ph">{img(k, n)}</figure>') if has(k) else f'<div class="vf-person__ph vf-person__ph--none" aria-hidden="true">{E("".join(w[0] for w in n.split()[:2] if w[0].isupper()))}</div>'
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if has(k) else ''
        tag = T_('Nacido/a aquí', 'Nascut/da aquí', 'Born here') if born else T_('Vinculado/a', 'Vinculat/da', 'Linked to the area')
        cards += f'<article class="vf-person" id="{k}">{im}<div><h3>{E(n)}</h3><p class="vf-meta">{yrs} · {E(L3(role, lang))} · <span class="vf-tag">{tag}</span></p><p>{E(L3(bio, lang))}</p>{cr}</div></article>'
    main = band(f'<div class="vf-people">{cards}</div>')
    note = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia y Enciclopèdia Catalana. Esta lista crece: si echas en falta a alguien, ", "Fonts: Viquipèdia i Enciclopèdia Catalana. Aquesta llista creix: si hi trobes a faltar algú, ", "Sources: Catalan Wikipedia and Enciclopèdia Catalana. This list keeps growing: if someone is missing, ")}<a href="{U("voz", lang, "#idea")}">{T_("propónlo", "proposa-ho", "suggest them")}</a>.</p>' +
                more_link(T_('Historia de Cambrils', 'Història de Cambrils', 'History of Cambrils'), U('historia', lang)), soft=True)
    return (T_('Personajes de Cambrils', 'Personatges de Cambrils', 'Notable people of Cambrils') + ' | Cambrils Sí',
            T_('Antoni de Gimbernat, el cardenal Vidal i Barraquer, Josep-Lluís Carod-Rovira, Iván Cervantes y otros personajes ligados a Cambrils.', 'Antoni de Gimbernat, el cardenal Vidal i Barraquer, Josep-Lluís Carod-Rovira, Iván Cervantes i altres personatges lligats a Cambrils.', 'Antoni de Gimbernat, Cardinal Vidal i Barraquer, Josep-Lluís Carod-Rovira, Iván Cervantes and others linked to Cambrils.'),
            head + main + note, 'historia')

def deporte_extra(lang): return ''
def transporte_extra(lang): return ''
def aparcar_extra(lang): return ''

def inject(m, extra):
    if not extra: return m
    i = m.find('</section>')
    return m if i < 0 else m[:i + 10] + extra + m[i + 10:]
