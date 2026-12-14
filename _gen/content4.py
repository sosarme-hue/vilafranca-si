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
 ('orig', L('Salauris, s\'Alou y la villa romana', 'Salauris, s\'Alou i la vil·la romana', 'Salauris, s\'Alou and the Roman villa'), 'ponent', [
  L('El origen del nombre es incierto. La explicación tradicional lo hace venir de «s\'Alou», el alodio o tierra libre (en la Edad Media se escribía en latín «Alodio»); los filólogos Alcover, Moll y Coromines prefieren relacionarlo con «Salauris», una población que solo cita un texto tardío del siglo IV, la Ora Maritima de Avieno, situada vagamente entre Tarraco y Barcino.',
    'L\'origen del nom és incert. L\'explicació tradicional el fa venir de «s\'Alou», l\'alou o terra lliure (a l\'edat mitjana s\'escrivia en llatí «Alodio»); els filòlegs Alcover, Moll i Coromines prefereixen relacionar-lo amb «Salauris», una població que només cita un text tardà del segle IV, l\'Ora Maritima d\'Avié, situada vagament entre Tàrraco i Bàrcino.',
    'The origin of the name is uncertain. The traditional explanation derives it from "s\'Alou", an allodium or freehold (written "Alodio" in medieval Latin); the philologists Alcover, Moll and Coromines prefer to link it to "Salauris", a place mentioned only in a late 4th-century text, Avienus\'s Ora Maritima, vaguely located between Tarraco and Barcino.'),
  L('Ningún hallazgo ha confirmado que Salauris existiera, ni que hubiera un poblado ibérico o romano en el centro de Salou. Lo que sí está documentado es la villa romana de Barenys, cerca de la platja de Ponent, ocupada desde finales del siglo I a. C. hasta el siglo II d. C. Era un taller de cerámica: fabricaba materiales de construcción y ánforas para exportar el vino del Camp de Tarragona, y conserva restos de un patio con columnas y un horno circular. En el término de Vila-seca apareció otra villa, la del Mosaico de los Peces.',
    'Cap troballa no ha confirmat que Salauris existís, ni que hi hagués un poblat ibèric o romà al centre de Salou. El que sí que està documentat és la vil·la romana de Barenys, a prop de la platja de Ponent, ocupada des de finals del segle I aC fins al segle II dC. Era un taller de ceràmica: fabricava materials de construcció i àmfores per exportar el vi del Camp de Tarragona, i conserva restes d\'un pati amb columnes i un forn circular. Al terme de Vila-seca va aparèixer una altra vil·la, la del Mosaic dels Peixos.',
    'No find has confirmed that Salauris existed, nor that there was an Iberian or Roman settlement in central Salou. What is documented is the Roman villa of Barenys near Ponent beach, occupied from the late 1st century BC to the 2nd century AD. It was a pottery workshop that made building materials and amphorae to export the wine of the Camp de Tarragona, and it keeps remains of a colonnaded courtyard and a circular kiln. Another villa, that of the Fish Mosaic, was found in Vila-seca.'),
  L('Con la conquista musulmana, a partir del siglo VIII, la costa se fue despoblando, y durante siglos fue tierra de frontera.',
    'Amb la conquesta musulmana, a partir del segle VIII, la costa es va anar despoblant, i durant segles va ser terra de frontera.',
    'After the Muslim conquest from the 8th century, the coast gradually emptied and for centuries it was frontier land.')]),
 ('jaume', L('1229: la flota de Jaume I', '1229: la flota de Jaume I', '1229: Jaume I\'s fleet'), 'jaume', [
  L('Con el avance catalán del siglo XII, Salou volvió a la historia: en 1114 fue punto de partida de la cruzada pisano-catalana contra la taifa de Mallorca. En 1194 Alfons I el Cast otorgó carta de población a favor de Ximeno d\'Artusella y, desde 1211, la jurisdicción pasó al arzobispo de Tarragona. Gracias a su puerto natural, protegido por el cabo, Salou se convirtió en uno de los puertos importantes de la Corona de Aragón.',
    'Amb l\'avenç català del segle XII, Salou va tornar a la història: el 1114 va ser punt de partida de la croada pisanocatalana contra la taifa de Mallorca. El 1194 Alfons I el Cast va atorgar carta de població a favor de Ximeno d\'Artusella i, des del 1211, la jurisdicció va passar a l\'arquebisbe de Tarragona. Gràcies al seu port natural, protegit pel cap, Salou es va convertir en un dels ports importants de la Corona d\'Aragó.',
    'With the Catalan advance of the 12th century Salou returned to history: in 1114 it was the starting point of the Pisan-Catalan crusade against the Taifa of Majorca. In 1194 Alfons I the Chaste granted a settlement charter to Ximeno d\'Artusella and from 1211 jurisdiction passed to the Archbishop of Tarragona. Thanks to its natural harbour, sheltered by the cape, Salou became one of the important ports of the Crown of Aragon.'),
  L('Los mercaderes de Barcelona, Tarragona y Tortosa sufrían los ataques de los corsarios de Mallorca y pidieron ayuda al rey. El 6 de septiembre de 1229 Jaume I concentró aquí, junto con Cambrils y Tarragona, la gran flota que zarpó a conquistar la isla al gobernador almohade Abu Yahya. Es el episodio que da nombre al paseo marítimo, que recuerda el monumento de 1965 y que Salou celebra cada septiembre con la Festa del Rei Jaume I.',
    'Els mercaders de Barcelona, Tarragona i Tortosa patien els atacs dels corsaris de Mallorca i van demanar ajuda al rei. El 6 de setembre de 1229 Jaume I va concentrar aquí, juntament amb Cambrils i Tarragona, la gran flota que va salpar a conquerir l\'illa al governador almohade Abu Yahya. És l\'episodi que dona nom al passeig marítim, que recorda el monument del 1965 i que Salou celebra cada setembre amb la Festa del Rei Jaume I.',
    'Merchants from Barcelona, Tarragona and Tortosa suffered attacks by Majorcan corsairs and asked the king for help. On 6 September 1229 Jaume I gathered here, together with Cambrils and Tarragona, the great fleet that sailed to take the island from its Almohad governor Abu Yahya. The episode gives the promenade its name, is recalled by the 1965 monument and is celebrated every September at the Festa del Rei Jaume I.')]),
 ('barenys', L('Barenys, el pueblo que desapareció', 'Barenys, el poble que va desaparèixer', 'Barenys, the village that vanished'), '', [
  L('Entre Salou y Cambrils hubo un pueblo hoy desaparecido: Barenys. En 1158 el conde Ramon Berenguer IV y el arzobispo Bernat Tort cedieron su término a Ramon de Ribes y a su esposa Sibil·la para que lo repoblaran, y en 1194 ya tenía iglesia propia.',
    'Entre Salou i Cambrils hi va haver un poble avui desaparegut: Barenys. El 1158 el comte Ramon Berenguer IV i l\'arquebisbe Bernat Tort en van cedir el terme a Ramon de Ribes i a la seva esposa Sibil·la perquè el repoblessin, i el 1194 ja tenia església pròpia.',
    'Between Salou and Cambrils there was a village that no longer exists: Barenys. In 1158 Count Ramon Berenguer IV and Archbishop Bernat Tort granted its land to Ramon de Ribes and his wife Sibil·la to resettle it, and by 1194 it had its own church.'),
  L('Sin defensas naturales en el golfo de Sant Jordi, Barenys sufrió una y otra vez ataques por mar. A mediados del siglo XIV ya estaba casi despoblado, y en 1406 un saqueo de corsarios norteafricanos, el «saqueig de Barenys», lo vació del todo. Hoy su nombre sobrevive en el barranco, en la villa romana y en la Torre de Barenys, levantada en 1527.',
    'Sense defenses naturals al golf de Sant Jordi, Barenys va patir una vegada i una altra atacs per mar. A mitjan segle XIV ja era gairebé despoblat, i el 1406 un saqueig de corsaris nord-africans, el «saqueig de Barenys», el va buidar del tot. Avui el seu nom sobreviu al barranc, a la vil·la romana i a la Torre de Barenys, aixecada el 1527.',
    'With no natural defences on the Gulf of Sant Jordi, Barenys was attacked from the sea again and again. By the mid-14th century it was almost deserted, and in 1406 a raid by North African corsairs, the "sack of Barenys", emptied it completely. Its name survives in the ravine, the Roman villa and the Torre de Barenys, built in 1527.')]),
 ('pirates', L('Piratas, torres y guerras', 'Pirates, torres i guerres', 'Pirates, towers and wars'), 'torre', [
  L('Los ataques por mar marcaron la vida de la costa durante siglos. En 1384 se instaló en Salou un vigía permanente, el fraile Guillem de Sanmartí. En 1527, tras avistarse la flota de Barbarroja, se levantó la Torre de Barenys, y en 1530 el arzobispo Pere de Cardona mandó construir la Torre Vella para defender el puerto. Aun así, los corsarios volvieron en 1543, 1547, 1549, 1550, 1552, 1558, 1562, 1563, 1582, 1584 y 1587.',
    'Els atacs per mar van marcar la vida de la costa durant segles. El 1384 es va instal·lar a Salou un guaita permanent, el frare Guillem de Sanmartí. El 1527, després que s\'albirés la flota de Barba-rossa, es va aixecar la Torre de Barenys, i el 1530 l\'arquebisbe Pere de Cardona va fer construir la Torre Vella per defensar el port. Tot i així, els corsaris van tornar el 1543, 1547, 1549, 1550, 1552, 1558, 1562, 1563, 1582, 1584 i 1587.',
    'Raids from the sea shaped life on the coast for centuries. In 1384 a permanent lookout, the friar Guillem de Sanmartí, was stationed in Salou. In 1527, after Barbarossa\'s fleet was sighted, the Torre de Barenys was built, and in 1530 Archbishop Pere de Cardona had the Torre Vella built to defend the harbour. Even so, corsairs came back in 1543, 1547, 1549, 1550, 1552, 1558, 1562, 1563, 1582, 1584 and 1587.'),
  L('La Torre Vella conserva por fuera su aspecto original y, sobre la puerta, el escudo de su promotor; el edificio anexo es en buena parte del siglo XVIII.',
    'La Torre Vella conserva per fora el seu aspecte original i, damunt la porta, l\'escut del seu promotor; l\'edifici annex és en bona part del segle XVIII.',
    'The Torre Vella keeps its original exterior and, above the door, its builder\'s coat of arms; the adjoining building is largely 18th-century.'),
  L('En la guerra dels Segadors, durante el asedio de Tarragona de 1641, Salou fue tomada a las tropas castellanas el 9 de mayo. En 1649 el general Juan de Garay obligó a los de Reus a derribar las fortificaciones de Salou para que no pudieran usarlas los somatenes catalanes ni sus aliados franceses. En 1673 el arzobispado dio derechos de ciudad a Vila-seca, que fue haciéndose con Salou y su puerto: el origen de una dependencia que duró hasta 1989.',
    'A la guerra dels Segadors, durant el setge de Tarragona del 1641, Salou va ser presa a les tropes castellanes el 9 de maig. El 1649 el general Juan de Garay va obligar els reusencs a enderrocar les fortificacions de Salou perquè no les poguessin fer servir els sometents catalans ni els seus aliats francesos. El 1673 l\'arquebisbat va donar drets de ciutat a Vila-seca, que es va anar fent amb Salou i el seu port: l\'origen d\'una dependència que va durar fins al 1989.',
    'In the Reapers\' War, during the 1641 siege of Tarragona, Salou was taken from Castilian troops on 9 May. In 1649 General Juan de Garay forced the people of Reus to pull down Salou\'s fortifications so that neither the Catalan militias nor their French allies could use them. In 1673 the archdiocese granted town rights to Vila-seca, which gradually took over Salou and its harbour: the origin of a dependence that lasted until 1989.')]),
 ('port', L('El puerto de Reus', 'El port de Reus', 'The port of Reus'), 'port', [
  L('En el siglo XVIII y a comienzos del XIX el puerto vivió su época dorada como salida al mar de Reus, entonces una de las ciudades más dinámicas de Cataluña. Por aquí salían hacia Europa y América el vino, el aguardiente y los frutos secos del Camp. De esa época son la iglesia de Santa Maria del Mar, bendecida en 1766, y la Capitanía y la Nova Duana, levantadas en 1820 en el carrer de Barcelona.',
    'Al segle XVIII i a començament del XIX el port va viure la seva època daurada com a sortida al mar de Reus, aleshores una de les ciutats més dinàmiques de Catalunya. Per aquí sortien cap a Europa i Amèrica el vi, l\'aiguardent i els fruits secs del Camp. D\'aquesta època són l\'església de Santa Maria del Mar, beneïda el 1766, i la Capitania i la Nova Duana, aixecades el 1820 al carrer de Barcelona.',
    'In the 18th and early 19th centuries the harbour enjoyed its golden age as the sea outlet of Reus, then one of Catalonia\'s most dynamic towns. Wine, brandy and nuts from the Camp were shipped from here to Europe and the Americas. The church of Santa Maria del Mar, blessed in 1766, and the Harbour Master\'s Office and New Customs House, built in 1820 on Carrer de Barcelona, date from this period.'),
  L('Con el auge del puerto de Tarragona, a lo largo del siglo XIX el de Salou entró en decadencia y llegó a prohibirse su actividad comercial. Hoy es un puerto deportivo, y la Societat de Pescadors de Santa Maria del Mar mantiene viva la «calada de les maalles de Sant Pere», la pesca tradicional con arte de playa.',
    'Amb l\'auge del port de Tarragona, al llarg del segle XIX el de Salou va entrar en decadència i se\'n va arribar a prohibir l\'activitat comercial. Avui és un port esportiu, i la Societat de Pescadors de Santa Maria del Mar manté viva la «calada de les maalles de Sant Pere», la pesca tradicional amb art de platja.',
    'As the port of Tarragona grew, Salou\'s harbour declined through the 19th century and its commercial activity was eventually banned. Today it is a marina, and the Santa Maria del Mar Fishermen\'s Society keeps alive the "calada de les maalles de Sant Pere", traditional beach-seine fishing.')]),
 ('tur', L('Casetas de baño, faro y Carrilet', 'Casetes de bany, far i Carrilet', 'Bathing huts, lighthouse and Carrilet'), 'far', [
  L('Cuando el comercio se apagó, llegaron los bañistas. En 1858 se encendió el faro del Cap de Salou, en 1863 se autorizaron las primeras casetas de baño en la platja de Ponent y en 1865 entró en servicio la estación del ferrocarril.',
    'Quan el comerç es va apagar, van arribar els banyistes. El 1858 es va encendre el far del Cap de Salou, el 1863 es van autoritzar les primeres casetes de bany a la platja de Ponent i el 1865 va entrar en servei l\'estació del ferrocarril.',
    'When trade faded, the bathers arrived. The Cap de Salou lighthouse was lit in 1858, the first bathing huts on Ponent beach were authorised in 1863, and the railway station opened in 1865.'),
  L('Reus había soñado durante décadas con una línea propia hasta su puerto: hubo proyectos en 1802, 1833, 1857, 1859, 1866 y 1875 que no salieron adelante. Finalmente la Compañía Reusense de Tranvías, fundada en 1881, empezó las obras en 1886 e inauguró en 1887 el «Carrilet» de Reus a Salou. Nació para mercancías, pero se hizo famoso por llevar a la playa a las familias de Reus: en los años sesenta lo usaban miles de personas cada fin de semana.',
    'Reus havia somiat durant dècades amb una línia pròpia fins al seu port: hi va haver projectes el 1802, 1833, 1857, 1859, 1866 i 1875 que no van tirar endavant. Finalment la Companyia Reusenca de Tramvies, fundada el 1881, va començar les obres el 1886 i va inaugurar el 1887 el «Carrilet» de Reus a Salou. Va néixer per a mercaderies, però es va fer famós per portar a la platja les famílies de Reus: als anys seixanta el feien servir milers de persones cada cap de setmana.',
    'For decades Reus had dreamed of its own line to its harbour: projects in 1802, 1833, 1857, 1859, 1866 and 1875 all came to nothing. Finally the Reus Tramway Company, founded in 1881, began work in 1886 and in 1887 opened the "Carrilet" from Reus to Salou. It was built for freight but became famous for taking Reus families to the beach: in the 1960s thousands of people used it every weekend.'),
  L('El coche acabó con él: la línea cerró en 1975. La antigua estación del Carrilet se ha rehabilitado como centro educativo y a su lado se exhibe una locomotora de vapor.',
    'El cotxe el va acabar: la línia va tancar el 1975. L\'antiga estació del Carrilet s\'ha rehabilitat com a centre educatiu i al seu costat s\'exhibeix una locomotora de vapor.',
    'The car finished it off: the line closed in 1975. The old Carrilet station has been restored as an educational centre, with a steam locomotive on display beside it.')]),
 ('xalets', L('Los chalets del Passeig y la Terrassa', 'Els xalets del Passeig i la Terrassa', 'The Passeig villas and La Terrassa'), 'xalet', [
  L('En los años veinte las familias acomodadas de Reus, las principales usuarias de la playa, empezaron a urbanizar el frente marítimo. Se levantaron los chalets modernistas y novecentistas del Passeig Jaume I, como los xalets Bonet, Loperena, Marisol-Solimar, Llevat, Miarnau y Banús, muchos obra de Domènec Sugrañes, arquitecto y colaborador de Gaudí.',
    'Als anys vint les famílies benestants de Reus, les principals usuàries de la platja, van començar a urbanitzar el front marítim. Es van aixecar els xalets modernistes i noucentistes del Passeig Jaume I, com els xalets Bonet, Loperena, Marisol-Solimar, Llevat, Miarnau i Banús, molts obra de Domènec Sugrañes, arquitecte i col·laborador de Gaudí.',
    'In the 1920s well-off families from Reus, the beach\'s main users, began to develop the seafront. The Modernista and Noucentista villas of Passeig Jaume I went up, such as the Bonet, Loperena, Marisol-Solimar, Llevat, Miarnau and Banús villas, many designed by Domènec Sugrañes, an architect who worked with Gaudí.'),
  L('Detrás estaba una sociedad, «Oliveró, Laporte i Companyia», luego «Urbanización de Salou S.A.», que compraba terrenos, urbanizaba y construía. En 1929 levantó el hotel balneario La Terrassa, el gran símbolo del Salou de veraneo, que fue derribado en 1979.',
    'Al darrere hi havia una societat, «Oliveró, Laporte i Companyia», després «Urbanización de Salou S.A.», que comprava terrenys, urbanitzava i construïa. El 1929 va aixecar l\'hotel balneari La Terrassa, el gran símbol del Salou d\'estiueig, que va ser enderrocat el 1979.',
    'Behind it was a company, "Oliveró, Laporte i Companyia", later "Urbanización de Salou S.A.", which bought land, laid out streets and built. In 1929 it put up the spa hotel La Terrassa, the great symbol of summer Salou, demolished in 1979.')]),
 ('boom', L('Los años del gran turismo', 'Els anys del gran turisme', 'The mass-tourism years'), 'llevant', [
  L('A partir de los años sesenta llegó el turismo internacional y Salou creció como pocas poblaciones de la costa: hoteles, apartamentos y campings transformaron el litoral, del Cap de Salou a la platja de Ponent. En 1965 se levantó el monumento a Jaume I, convertido en símbolo del Salou contemporáneo.',
    'A partir dels anys seixanta va arribar el turisme internacional i Salou va créixer com poques poblacions de la costa: hotels, apartaments i càmpings van transformar el litoral, del Cap de Salou a la platja de Ponent. El 1965 es va aixecar el monument a Jaume I, convertit en símbol del Salou contemporani.',
    'From the 1960s international tourism arrived and Salou grew like few places on the coast: hotels, apartments and campsites transformed the shoreline from Cap de Salou to Ponent beach. In 1965 the monument to Jaume I went up and became the symbol of modern Salou.'),
  L('En 1973 se inauguró la Font Lluminosa, obra del ingeniero Carles Buïgas, autor también de la Font Màgica de Montjuïc. Sus juegos de agua y luz suman unas 210 combinaciones: verlas todas llevaría más de cinco horas.',
    'El 1973 es va inaugurar la Font Lluminosa, obra de l\'enginyer Carles Buïgas, autor també de la Font Màgica de Montjuïc. Els seus jocs d\'aigua i llum sumen unes 210 combinacions: veure-les totes duria més de cinc hores.',
    'In 1973 the Font Lluminosa opened, designed by the engineer Carles Buïgas, who also created Montjuïc\'s Magic Fountain. Its water and light shows add up to some 210 combinations: seeing them all would take more than five hours.')]),
 ('seg', L('1989: Salou, municipio', '1989: Salou, municipi', '1989: Salou becomes a municipality'), 'passeig', [
  L('Salou perteneció a Vila-seca durante siglos. Hubo intentos de separación durante el siglo XX (en 1936 un comité declaró la independencia, revocada en 1937), pero el movimiento decisivo nació en los años setenta. En 1980 se empezaron a recoger firmas; en 1983 un dictamen del Consejo de Estado dio la razón a los segregacionistas, aunque en 1984 la Generalitat denegó la petición.',
    'Salou va pertànyer a Vila-seca durant segles. Hi va haver intents de separació durant el segle XX (el 1936 un comitè va declarar la independència, revocada el 1937), però el moviment decisiu va néixer als anys setanta. El 1980 es van començar a recollir signatures; el 1983 un dictamen del Consell d\'Estat va donar la raó als segregacionistes, tot i que el 1984 la Generalitat va denegar la petició.',
    'Salou belonged to Vila-seca for centuries. There were attempts to break away in the 20th century (in 1936 a committee declared independence, revoked in 1937), but the decisive movement began in the 1970s. Signatures were collected from 1980; in 1983 an opinion of Spain\'s Council of State backed the separatists, although in 1984 the Generalitat turned the request down.'),
  L('El 30 de octubre de 1989 el Tribunal Supremo reconoció la segregación y Salou se convirtió en municipio. Desde entonces el 30 de octubre es fiesta local, la Festa de la Segregació. El municipio vecino se llamó «Vila-seca i Salou» hasta 1994.',
    'El 30 d\'octubre de 1989 el Tribunal Suprem va reconèixer la segregació i Salou es va convertir en municipi. Des d\'aleshores el 30 d\'octubre és festa local, la Festa de la Segregació. El municipi veí es va dir «Vila-seca i Salou» fins al 1994.',
    'On 30 October 1989 Spain\'s Supreme Court recognised the separation and Salou became a municipality. Ever since, 30 October has been a local holiday, the Festa de la Segregació. The neighbouring municipality kept the name "Vila-seca i Salou" until 1994.'),
  L('En 1995 abrió PortAventura, entre Salou y Vila-seca, y la zona se convirtió en uno de los grandes destinos de ocio de Europa. En 2020 se inauguró la estación Salou-PortAventura y el tren dejó de cruzar el centro. Hoy Salou tiene unos 31.500 habitantes empadronados.',
    'El 1995 va obrir PortAventura, entre Salou i Vila-seca, i la zona es va convertir en una de les grans destinacions d\'oci d\'Europa. El 2020 es va inaugurar l\'estació Salou-PortAventura i el tren va deixar de travessar el centre. Avui Salou té uns 31.500 habitants empadronats.',
    'In 1995 PortAventura opened between Salou and Vila-seca and the area became one of Europe\'s major leisure destinations. In 2020 Salou-PortAventura station opened and trains stopped running through the centre. Today Salou has about 31,500 registered residents.')]),
 ('avui', L('Fiestas y cultura de hoy', 'Festes i cultura d\'avui', 'Festivals and culture today'), 'torre2', [
  L('El Cós Blanc, la fiesta mayor de invierno, nació en 1981, cuando una comisión de fiestas organizó un pequeño pasacalles en el que se lanzaban recortes de periódico en lugar de confeti. Desde 1995 lo organiza el Ayuntamiento, y desde 2024 la rúa, en la que todo el mundo va de blanco, recorre el Passeig Jaume I.',
    'El Cós Blanc, la festa major d\'hivern, va néixer el 1981, quan una comissió de festes va organitzar una petita cercavila en què es llançaven retalls de diari en lloc de confeti. Des del 1995 l\'organitza l\'Ajuntament, i des del 2024 la rua, en què tothom va de blanc, recorre el Passeig Jaume I.',
    'The Cós Blanc, the winter festival, began in 1981, when a festival committee organised a small parade where people threw scraps of newspaper instead of confetti. The Town Council has run it since 1995, and since 2024 the parade, where everyone dresses in white, has followed Passeig Jaume I.'),
  L('La Torre Vella es hoy el centro de arte de la ciudad y acoge el Museu de l\'Esmalt Contemporani, creado en 1990 y uno de los pocos museos de Europa dedicados al esmalte artístico. En 2025 se renovaron sus espacios interiores, coincidiendo con el año en que Salou fue Capital de la Cultura Catalana, con cientos de actos a lo largo del año.',
    'La Torre Vella és avui el centre d\'art de la ciutat i acull el Museu de l\'Esmalt Contemporani, creat el 1990 i un dels pocs museus d\'Europa dedicats a l\'esmalt artístic. El 2025 se\'n van renovar els espais interiors, coincidint amb l\'any en què Salou va ser Capital de la Cultura Catalana, amb centenars d\'actes al llarg de l\'any.',
    'The Torre Vella is now the town\'s art centre and houses the Museu de l\'Esmalt Contemporani, founded in 1990 and one of the few museums in Europe devoted to artistic enamel. Its interior was renovated in 2025, the year Salou was Capital of Catalan Culture, with hundreds of events over the year.')]),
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
