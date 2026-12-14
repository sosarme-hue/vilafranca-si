# Barrios de Vilafranca del Penedès: índice y una página por barrio
import re
from kit import *  # noqa
from sights import L
from fichas import F, listing

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

# streets: palabras para reconocer los negocios del directorio que están en las calles principales del barrio
BARRIS = [
 dict(key='centre', fest=L('La Festa Major de Sant Fèlix (29 y 30 de agosto) tiene su escenario principal aquí: la plaça de la Vila, la de Sant Joan y la de Jaume I acogen los castells, las bajadas, los bailes y el bestiario. En diciembre, la Fira del Gall llena las Ramblas y el centro.', "La Festa Major de Sant Fèlix (29 i 30 d'agost) té l'escenari principal aquí: la plaça de la Vila, la de Sant Joan i la de Jaume I acullen els castells, les baixades, els balls i el bestiari. Al desembre, la Fira del Gall omple les Rambles i el centre.", 'The Festa Major of Sant Fèlix (29 and 30 August) has its main stage here: Plaça de la Vila, Plaça de Sant Joan and Plaça de Jaume I host the castells, processions, dances and festival beasts. In December the Fira del Gall fair fills the Ramblas and the centre.'), c=(41.3462, 1.699), slug=L('centro', 'centre', 'old-town'), name=L('Centro', 'Centre', 'Old town (Centre)'),
  where=L('El corazón de la ciudad, dentro del anillo de las Ramblas', 'El cor de la ciutat, dins l\'anella de les Rambles', 'The heart of town, inside the ring of the Ramblas'),
  photos=['f-placajaume', 'f-casavila', 'p-ajunt', 'f-mercat', 'p-santjoanpl', 'f-rambla'],
  lead=L('La antigua villa amurallada y su primer ensanche: aquí están la basílica, el Vinseum, la Casa de la Vila, los mercados y casi todo el comercio de proximidad.',
         'L\'antiga vila emmurallada i el seu primer eixample: aquí hi ha la basílica, el Vinseum, la Casa de la Vila, els mercats i gairebé tot el comerç de proximitat.',
         'The old walled town and its first expansion: home to the basilica, the Vinseum, the town hall, the markets and most of the local shops.'),
  body=[
   L('El barrio del Centro es la Vilafranca original. Las Ramblas de Nostra Senyora, de Sant Francesc y de Sant Josep siguen el trazado de la muralla medieval, derribada en el siglo XIX, y dentro de ese anillo se conserva la trama de calles estrechas de la villa fundada en el siglo XII. Es el barrio con más edificios de valor histórico y arquitectónico de la ciudad.',
     'El barri del Centre és la Vilafranca original. Les Rambles de Nostra Senyora, de Sant Francesc i de Sant Josep segueixen el traçat de la muralla medieval, enderrocada al segle XIX, i dins aquesta anella es conserva la trama de carrers estrets de la vila fundada al segle XII. És el barri amb més edificis de valor històric i arquitectònic de la ciutat.',
     'The Centre is the original Vilafranca. The Ramblas de Nostra Senyora, de Sant Francesc and de Sant Josep follow the line of the medieval wall, pulled down in the 19th century, and inside that ring survives the tight street plan of the town founded in the 12th century. It is the district with the most historic and architecturally important buildings.'),
   L('La vida gira en torno a tres plazas. La plaça de la Vila, con la Casa de la Vila, acoge cada sábado el gran mercado semanal; la plaça de Jaume I reúne la basílica de Santa Maria, el Palau Reial (hoy Vinseum) y el monumento a los castellers; y la plaça de la Constitució, porticada, es el punto de encuentro de las terrazas. Entre ellas, las calles de la Parellada, la Cort, els Ferrers o Santa Clara concentran tiendas de toda la vida, pastelerías, librerías y restaurantes.',
     'La vida gira al voltant de tres places. La plaça de la Vila, amb la Casa de la Vila, acull cada dissabte el gran mercat setmanal; la plaça de Jaume I reuneix la basílica de Santa Maria, el Palau Reial (avui Vinseum) i el monument als castellers; i la plaça de la Constitució, porticada, és el punt de trobada de les terrasses. Entre elles, els carrers de la Parellada, la Cort, els Ferrers o Santa Clara concentren botigues de tota la vida, pastisseries, llibreries i restaurants.',
     'Life revolves around three squares. Plaça de la Vila, with the town hall, hosts the big Saturday market; Plaça de Jaume I brings together the basilica of Santa Maria, the Royal Palace (now the Vinseum) and the castellers monument; and the arcaded Plaça de la Constitució is where the café terraces gather. Between them, Carrer de la Parellada, la Cort, els Ferrers and Santa Clara are lined with long-standing shops, pastry shops, bookshops and restaurants.'),
   L('Aquí está también buena parte de la vida social y cultural: el teatro Cal Bolet, el Casal, el Casino, fundado en 1876, y el CAP Centre. Durante la Festa Major de Sant Fèlix, a finales de agosto, la plaça de Sant Joan, la de la Vila y la de Jaume I se llenan con los castells, los bailes y el bestiario.',
     'Aquí hi ha també bona part de la vida social i cultural: el teatre Cal Bolet, el Casal, el Casino, fundat el 1876, i el CAP Centre. Durant la Festa Major de Sant Fèlix, a finals d\'agost, la plaça de Sant Joan, la de la Vila i la de Jaume I s\'omplen amb els castells, els balls i el bestiari.',
     'Much of the town\'s social and cultural life is here too: the Cal Bolet theatre, the Casal, the Casino (founded in 1876) and the CAP Centre health centre. During the Festa Major of Sant Fèlix at the end of August, Plaça de Sant Joan, Plaça de la Vila and Plaça de Jaume I fill with castells, dances and the festival beasts.'),
   L('Para vivir es un barrio cómodo a pie, con todo cerca y a pocos minutos de la estación, aunque con poco aparcamiento y calles peatonales o de acceso restringido. Abundan los pisos en edificios antiguos y casas de pueblo rehabilitadas.',
     'Per viure-hi és un barri còmode a peu, amb tot a prop i a pocs minuts de l\'estació, tot i que amb poc aparcament i carrers de vianants o d\'accés restringit. Abunden els pisos en edificis antics i les cases de poble rehabilitades.',
     'As a place to live it is easy on foot, with everything close by and the station a few minutes away, though parking is scarce and many streets are pedestrian or access-restricted. Housing is mostly flats in older buildings and restored townhouses.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), L('Ramblas, Parellada, la Cort, els Ferrers, Santa Clara', 'Rambles, Parellada, la Cort, els Ferrers, Santa Clara', 'Ramblas, Parellada, la Cort, els Ferrers, Santa Clara')),
         (L('Plazas', 'Places', 'Squares'), L('de la Vila, de Jaume I, de la Constitució, de Sant Joan', 'de la Vila, de Jaume I, de la Constitució, de Sant Joan', 'de la Vila, de Jaume I, de la Constitució, de Sant Joan')),
         (L('Servicios', 'Serveis', 'Services'), L('Casa de la Vila, CAP Centre, mercados, teatro Cal Bolet', 'Casa de la Vila, CAP Centre, mercats, teatre Cal Bolet', 'Town hall, CAP Centre, markets, Cal Bolet theatre')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Pasear, comprar, comer y vivir sin coche', 'Passejar, comprar, menjar i viure sense cotxe', 'Strolling, shopping, eating out and car-free living'))],
  sights=['basilica', 'vinseum', 'placa-vila', 'placa-jaume', 'palau-balta', 'sant-joan', 'sant-francesc', 'cal-figarot', 'ramblas'],
  streets=['Parellada', 'Rambla de Sant Francesc', 'Rambla de Nostra Senyora', 'Rambla de Sant Josep', 'Ferrers', 'Constitució', 'Carrer de la Palma', 'Carrer de la Cort', 'Carrer de la Font', 'Santa Clara', 'Jaume I', 'Plaça de Sant Joan', 'Carrer de Sant Joan', 'Plaça de la Vila', 'Carrer del Casal', 'Carrer del Coll', 'Cal Bolet', 'Santa Maria']),

 dict(key='santjulia', fest=L('En junio se celebra la Festa del Barri de Sant Julià, organizada por la Associació Veïnal de Sant Julià, con conciertos en la plaça de la Sardana y actividades como las jornadas de puertas abiertas en el rocódromo del Centre Excursionista del Penedès. El barrio tiene su propia águila festiva, presentada en la fiesta de 2015. A finales de agosto, la Capta de la Festa Major para en la plaça de la Sardana.', "Al juny se celebra la Festa del Barri de Sant Julià, organitzada per l'Associació Veïnal de Sant Julià, amb concerts a la plaça de la Sardana i activitats com les portes obertes al rocòdrom del Centre Excursionista del Penedès. El barri té la seva pròpia àliga festiva, presentada a la festa del 2015. A finals d'agost, la Capta de la Festa Major s'atura a la plaça de la Sardana.", "In June the Festa del Barri de Sant Julià is held, organised by the Sant Julià residents' association, with concerts in Plaça de la Sardana and activities such as open days at the Centre Excursionista del Penedès climbing wall. The district has its own festival eagle, presented at the 2015 festival. At the end of August the Festa Major collection parade (Capta) stops in Plaça de la Sardana."), c=(41.347, 1.6905), slug=L('sant-julia', 'sant-julia', 'sant-julia'), name=L('Sant Julià', 'Sant Julià', 'Sant Julià'),
  where=L('Al oeste del centro, hasta la zona deportiva', 'A l\'oest del centre, fins a la zona esportiva', 'West of the centre, out to the sports grounds'),
  photos=['p-santjulia', 'p-rellotgesj', 'p-aligasj'],
  lead=L('El segundo barrio más poblado de Vilafranca, con el parque de Sant Julià, el Pla del Diable y toda la zona deportiva municipal.',
         'El segon barri més poblat de Vilafranca, amb el parc de Sant Julià, el Pla del Diable i tota la zona esportiva municipal.',
         'Vilafranca\'s second most populous district, with Sant Julià park, the Pla del Diable and the whole municipal sports area.'),
  body=[
   L('Sant Julià creció hacia poniente a partir del antiguo arrabal que se formó junto a la villa amurallada, y conserva en la calle de Sant Julià un conjunto de casas de los siglos XVIII y XIX, las llamadas casas «de comparet», catalogadas en el inventario del patrimonio. Hoy es un barrio grande y muy vivo, el segundo con más habitantes de la ciudad.',
     'Sant Julià va créixer cap a ponent a partir de l\'antic raval que es va formar al costat de la vila emmurallada, i conserva al carrer de Sant Julià un conjunt de cases dels segles XVIII i XIX, les anomenades cases «de comparet», catalogades a l\'inventari del patrimoni. Avui és un barri gran i molt viu, el segon amb més habitants de la ciutat.',
     'Sant Julià grew westward from the old suburb that formed beside the walled town, and Carrer de Sant Julià still has a group of 18th- and 19th-century terraced houses listed in the heritage inventory. Today it is a large, lively district, the second most populous in town.'),
   L('Sus ejes son la avinguda de Catalunya y la calle de Sant Fèlix. El parque de Sant Julià y el Pla del Diable son sus grandes espacios abiertos, y al final del barrio está la zona deportiva: campos de fútbol, pistas, pabellones y piscina, donde entrenan buena parte de los clubes de la ciudad.',
     'Els seus eixos són l\'avinguda de Catalunya i el carrer de Sant Fèlix. El parc de Sant Julià i el Pla del Diable són els seus grans espais oberts, i al final del barri hi ha la zona esportiva: camps de futbol, pistes, pavellons i piscina, on entrenen bona part dels clubs de la ciutat.',
     'Its main streets are Avinguda de Catalunya and Carrer de Sant Fèlix. Sant Julià park and the Pla del Diable are its big open spaces, and at the edge of the district lies the sports area: football pitches, courts, sports halls and a pool where many of the town\'s clubs train.'),
   L('El barrio tiene una fuerte identidad propia, con fiesta y entidades de barrio; su águila, el Àliga de Sant Julià, sale en acontecimientos como la Fira del Gall. Para vivir combina bloques de pisos y casas, con servicios y escuelas cerca y salida rápida hacia la avinguda de Tarragona.',
     'El barri té una forta identitat pròpia, amb festa i entitats de barri; la seva àliga, l\'Àliga de Sant Julià, surt en esdeveniments com la Fira del Gall. Per viure-hi combina blocs de pisos i cases, amb serveis i escoles a prop i sortida ràpida cap a l\'avinguda de Tarragona.',
     'The district has a strong identity of its own, with a neighbourhood festival and associations; its eagle figure, the Àliga de Sant Julià, appears at events such as the Fira del Gall. Housing mixes apartment blocks and houses, with services and schools nearby and quick access to Avinguda de Tarragona.'),
   L('Según los historiadores locales, el origen de Vilafranca podría estar en esta zona, alrededor de la antigua Torre Dela, junto a la Via Augusta, aunque el emplazamiento exacto no se conoce. En los años sesenta y primeros setenta, con la llegada de nuevos vecinos y la construcción de bloques, una parte del barrio fue conocida popularmente como «el barri del Vaticà». En 2004 Sant Julià tenía unos 6.100 habitantes, cerca de una quinta parte de la ciudad.', "Segons els historiadors locals, l'origen de Vilafranca podria ser en aquesta zona, al voltant de l'antiga Torre Dela, al costat de la Via Augusta, tot i que l'emplaçament exacte no se sap. Als anys seixanta i primers setanta, amb l'arribada de nous veïns i la construcció de blocs, una part del barri va ser coneguda popularment com «el barri del Vaticà». El 2004 Sant Julià tenia uns 6.100 habitants, prop d'una cinquena part de la ciutat.", 'Local historians suggest Vilafranca may have begun in this area, around the old Torre Dela beside the Via Augusta, although the exact site is unknown. In the 1960s and early 1970s, as new residents arrived and apartment blocks went up, part of the district was popularly known as "el barri del Vaticà". In 2004 Sant Julià had about 6,100 residents, close to a fifth of the town.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), L('Avinguda de Catalunya, carrer de Sant Fèlix', 'Avinguda de Catalunya, carrer de Sant Fèlix', 'Avinguda de Catalunya, Carrer de Sant Fèlix')),
         (L('Espacios verdes', 'Espais verds', 'Green spaces'), L('Parque de Sant Julià, Pla del Diable', 'Parc de Sant Julià, Pla del Diable', 'Sant Julià park, Pla del Diable')),
         (L('Servicios', 'Serveis', 'Services'), L('Zona deportiva municipal, escuelas', 'Zona esportiva municipal, escoles', 'Municipal sports area, schools')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Familias y gente que hace deporte', 'Famílies i gent que fa esport', 'Families and sporty people'))],
  sights=[], streets=['Catalunya', 'Sant Fèlix', 'Pla del Diable', 'Carrer de Sant Julià']),

 dict(key='espirall', fest=L('El barrio celebra sus propias fiestas en julio, con pregón incluido, y suele cerrar el calendario de fiestas de barrio de la ciudad. A finales de agosto, la Capta de la Festa Major, que recorre los barrios anunciando la fiesta, para en la plaça del Doctor Bonet.', "El barri celebra les seves pròpies festes al juliol, amb pregó inclòs, i sol tancar el calendari de festes de barri de la ciutat. A finals d'agost, la Capta de la Festa Major, que recorre els barris anunciant la festa, s'atura a la plaça del Doctor Bonet.", 'The district holds its own festival in July, complete with an opening speech, and usually closes the town\'s season of district festivals. At the end of August the Festa Major collection parade (Capta), which tours the districts announcing the festival, stops in Plaça del Doctor Bonet.'), c=(41.3545, 1.703), slug=L('espirall', 'espirall', 'espirall'), name=L('L\'Espirall', 'L\'Espirall', 'L\'Espirall'),
  where=L('Al norte de la ciudad', 'Al nord de la ciutat', 'In the north of town'),
  photos=['p-hospital'],
  lead=L('El barrio de los grandes servicios: el Hospital Comarcal de l\'Alt Penedès, el CAP Nord, los Mossos d\'Esquadra, los bomberos y el espacio joven La NAU.',
         'El barri dels grans serveis: l\'Hospital Comarcal de l\'Alt Penedès, el CAP Nord, els Mossos d\'Esquadra, els bombers i l\'espai jove La NAU.',
         'The district of the big public services: the Alt Penedès regional hospital, the CAP Nord health centre, the Mossos d\'Esquadra police, the fire station and La NAU youth centre.'),
  body=[
   L('L\'Espirall ocupa el norte de Vilafranca y es, sobre todo, un barrio residencial de bloques de pisos y calles amplias. Su nombre aparece en la calle de l\'Espirall y en el campo de fútbol municipal del barrio.',
     'L\'Espirall ocupa el nord de Vilafranca i és, sobretot, un barri residencial de blocs de pisos i carrers amples. El seu nom apareix al carrer de l\'Espirall i al camp de futbol municipal del barri.',
     'L\'Espirall covers the north of Vilafranca and is above all a residential district of apartment blocks and wide streets. Its name lives on in Carrer de l\'Espirall and the district\'s municipal football ground.'),
   L('Aquí se concentran servicios que dan cobertura a toda la comarca: el Hospital Comarcal de l\'Alt Penedès, el CAP Vilafranca Nord, la comisaría de los Mossos d\'Esquadra y el parque de bomberos. Para los jóvenes está La NAU, el espacio joven municipal. En este barrio está también el cementerio de la ciudad.',
     'Aquí es concentren serveis que donen cobertura a tota la comarca: l\'Hospital Comarcal de l\'Alt Penedès, el CAP Vilafranca Nord, la comissaria dels Mossos d\'Esquadra i el parc de bombers. Per als joves hi ha La NAU, l\'espai jove municipal. En aquest barri hi ha també el cementiri de la ciutat.',
     'Services for the whole county are concentrated here: the Alt Penedès regional hospital, the CAP Vilafranca Nord health centre, the Mossos d\'Esquadra police station and the fire station. Young people have La NAU, the municipal youth centre. The town cemetery is also in this district.'),
   L('Es una buena opción para quien busca un piso más amplio y asequible que en el centro, con aparcamiento más fácil y salida directa hacia la carretera de Sant Sadurní y la autopista.',
     'És una bona opció per a qui busca un pis més ampli i assequible que al centre, amb aparcament més fàcil i sortida directa cap a la carretera de Sant Sadurní i l\'autopista.',
     'It is a good choice for anyone looking for a roomier, more affordable flat than in the centre, with easier parking and direct access to the Sant Sadurní road and the motorway.'),
   L("En 2004 L'Espirall era, junto con el Poble Nou y Sant Julià, uno de los tres barrios más poblados de Vilafranca. Es un barrio con mucho tejido vecinal, que se nota en sus fiestas de verano.", "El 2004 l'Espirall era, juntament amb el Poble Nou i Sant Julià, un dels tres barris més poblats de Vilafranca. És un barri amb molt teixit veïnal, que es nota a les festes d'estiu.", "In 2004 L'Espirall was, with Poble Nou and Sant Julià, one of Vilafranca's three most populous districts. It has a strong community life, which shows in its summer festival.")],
  facts=[(L('Servicios', 'Serveis', 'Services'), L('Hospital Comarcal, CAP Nord, Mossos, bomberos', 'Hospital Comarcal, CAP Nord, Mossos, bombers', 'Regional hospital, CAP Nord, police, fire station')),
         (L('Jóvenes', 'Joves', 'Young people'), L('Espacio joven La NAU', 'Espai jove La NAU', 'La NAU youth centre')),
         (L('Deporte', 'Esport', 'Sport'), L('Campo de fútbol municipal de l\'Espirall', 'Camp de futbol municipal de l\'Espirall', 'L\'Espirall municipal football ground')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Pisos amplios y aparcamiento fácil', 'Pisos amplis i aparcament fàcil', 'Roomier flats and easy parking'))],
  sights=[], streets=['Espirall', 'Pelegrina', 'Cabanyes', 'Francesc Candel', 'Hospital Comarcal']),

 dict(key='poblenou', fest=L('La Associació de Veïns del Poble Nou organiza la fiesta del barrio y actividades durante el año. A finales de agosto, la Capta de la Festa Major, que recorre los barrios anunciando la fiesta, para en el parque del Tívoli.', "L'Associació de Veïns del Poble Nou organitza la festa del barri i activitats durant l'any. A finals d'agost, la Capta de la Festa Major, que recorre els barris anunciant la festa, s'atura al parc del Tívoli.", 'The Poble Nou residents\' association organises the district festival and events through the year. At the end of August the Festa Major collection parade (Capta), which tours the districts announcing the festival, stops in Tívoli park.'), c=(41.3415, 1.696), slug=L('poble-nou', 'poble-nou', 'poble-nou'), name=L('Poble Nou', 'Poble Nou', 'Poble Nou'),
  where=L('Al sur del centro, alrededor del parque del Tívoli', 'Al sud del centre, al voltant del parc del Tívoli', 'South of the centre, around Tívoli park'),
  photos=['p-tivoli', 'p-amalia'],
  lead=L('El barrio más poblado de Vilafranca, con el parque del Tívoli y la larga calle de Amàlia Soler llena de comercios.',
         'El barri més poblat de Vilafranca, amb el parc del Tívoli i el llarg carrer d\'Amàlia Soler ple de comerços.',
         'Vilafranca\'s most populous district, with Tívoli park and the long, shop-lined Carrer d\'Amàlia Soler.'),
  body=[
   L('Poble Nou nació, como indica su nombre, como el «pueblo nuevo» que se extendió al sur de la villa histórica cuando la ciudad desbordó sus murallas. Hoy es el barrio con más habitantes de Vilafranca.',
     'El Poble Nou va néixer, com indica el seu nom, com el poble nou que es va estendre al sud de la vila històrica quan la ciutat va desbordar les muralles. Avui és el barri amb més habitants de Vilafranca.',
     'Poble Nou ("new village") began, as its name suggests, as the new quarter that spread south of the historic town once the town outgrew its walls. Today it is the district with the most residents.'),
   L('Su columna vertebral es la calle de Amàlia Soler, una de las más largas de la ciudad, con decenas de comercios, bares, panaderías y servicios. En la calle se conservan casas entre medianeras de principios del siglo XX catalogadas como patrimonio. El gran pulmón verde es el parque del Tívoli, junto a la calle del Bisbe Morgades, con zona de juegos y mucha sombra en verano.',
     'La seva columna vertebral és el carrer d\'Amàlia Soler, un dels més llargs de la ciutat, amb desenes de comerços, bars, forns i serveis. Al carrer es conserven cases entre mitgeres de principis del segle XX catalogades com a patrimoni. El gran pulmó verd és el parc del Tívoli, al costat del carrer del Bisbe Morgades, amb zona de jocs i molta ombra a l\'estiu.',
     'Its backbone is Carrer d\'Amàlia Soler, one of the longest streets in town, with dozens of shops, bars, bakeries and services. Early-20th-century terraced houses along it are listed as heritage. The main green space is Tívoli park, by Carrer del Bisbe Morgades, with a playground and plenty of summer shade.'),
   L('Es un barrio de vida cotidiana, con escuelas, comercio de barrio y buena conexión a pie con el centro y la estación. El parque del 1 d\'Octubre lo une con La Girada.',
     'És un barri de vida quotidiana, amb escoles, comerç de barri i bona connexió a peu amb el centre i l\'estació. El parc de l\'1 d\'Octubre l\'uneix amb la Girada.',
     'It is an everyday, lived-in district with schools, local shops and an easy walk to the centre and the station. The 1 d\'Octubre park links it with La Girada.'),
   L('El barrio tuvo un velódromo, construido en 1935 y derribado en 1964, cuando el crecimiento urbano de aquellos años llenó de calles y bloques los antiguos terrenos. La Associació de Veïns del Poble Nou se fundó en 1977, en plena llegada de la democracia, y sigue organizando actividades y la fiesta del barrio. En 2004 el Poble Nou tenía casi 8.000 habitantes, cerca de una cuarta parte de toda Vilafranca.', "El barri va tenir un velòdrom, construït el 1935 i enderrocat el 1964, quan el creixement urbà d'aquells anys va omplir de carrers i blocs els antics terrenys. L'Associació de Veïns del Poble Nou es va fundar el 1977, en plena arribada de la democràcia, i continua organitzant activitats i la festa del barri. El 2004 el Poble Nou tenia gairebé 8.000 habitants, prop d'una quarta part de tot Vilafranca.", "The district once had a velodrome, built in 1935 and demolished in 1964, when the urban growth of those years covered the old grounds with streets and blocks. The Poble Nou residents' association was founded in 1977, just as democracy returned, and still organises activities and the district festival. In 2004 Poble Nou had almost 8,000 residents, close to a quarter of all Vilafranca.")],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), L('Amàlia Soler, Bisbe Morgades', 'Amàlia Soler, Bisbe Morgades', 'Amàlia Soler, Bisbe Morgades')),
         (L('Espacios verdes', 'Espais verds', 'Green spaces'), L('Parque del Tívoli, parque del 1 d\'Octubre', 'Parc del Tívoli, parc de l\'1 d\'Octubre', 'Tívoli park, 1 d\'Octubre park')),
         (L('Población', 'Població', 'Population'), L('El barrio más poblado de la ciudad', 'El barri més poblat de la ciutat', 'The most populous district')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Familias y comercio de barrio', 'Famílies i comerç de barri', 'Families and local shopping'))],
  sights=[], streets=['Amàlia Soler', 'Bisbe Morgades', 'Carrer de Moja', 'Maria Manent']),

 dict(key='clotes', fest=L('A finales de agosto, la Capta de la Festa Major para en la calle de Torrelles de Foix. En 2026 el Ayuntamiento empezó en Les Clotes su programa de visitas de proximidad del alcalde a los barrios.', "A finals d'agost, la Capta de la Festa Major s'atura al carrer de Torrelles de Foix. El 2026 l'Ajuntament va començar a les Clotes el seu programa de visites de proximitat de l'alcalde als barris.", 'At the end of August the Festa Major collection parade (Capta) stops on Carrer de Torrelles de Foix. In 2026 the town council launched its programme of mayoral neighbourhood visits in Les Clotes.'), c=(41.35, 1.6958), slug=L('les-clotes', 'les-clotes', 'les-clotes'), name=L('Les Clotes', 'Les Clotes', 'Les Clotes'),
  where=L('Al noroeste del centro', 'Al nord-oest del centre', 'North-west of the centre'),
  photos=['p-escorxador', 'p-calgoma'],
  lead=L('Un barrio pegado al centro, con la biblioteca Torras i Bages, el antiguo Escorxador y las plazas de la Verema y del Gas.',
         'Un barri tocant al centre, amb la biblioteca Torras i Bages, l\'antic Escorxador i les places de la Verema i del Gas.',
         'A district right next to the centre, with the Torras i Bages library, the old slaughterhouse (Escorxador) and the Verema and Gas squares.'),
  body=[
   L('Les Clotes se extiende justo al noroeste del casco antiguo. Es un barrio compacto y céntrico, donde la calle Balcó de les Clotes es la más transitada y concentra buena parte del movimiento diario.',
     'Les Clotes s\'estén just al nord-oest del nucli antic. És un barri compacte i cèntric, on el carrer Balcó de les Clotes és el més transitat i concentra bona part del moviment diari.',
     'Les Clotes lies just north-west of the old town. It is a compact, central district where Balcó de les Clotes is the busiest street and carries much of the daily bustle.'),
   L('Junto al barrio, en Cal Gomà (plaça de l\'Oli), está la Biblioteca Torras i Bages, una de las bibliotecas municipales. En el barrio está el antiguo Escorxador (matadero municipal) de la calle de l\'Escorxador, un edificio catalogado cuyo patio se ha convertido en espacio de restauración y encuentro. Las plazas de la Verema y del Gas, esta última con nombre heredado de la antigua fábrica de gas, son los espacios abiertos del barrio.',
     'Tocant al barri, a Cal Gomà (plaça de l\'Oli), hi ha la Biblioteca Torras i Bages, una de les biblioteques municipals. Al barri hi ha l\'antic Escorxador municipal del carrer de l\'Escorxador, un edifici catalogat el pati del qual s\'ha convertit en espai de restauració i trobada. Les places de la Verema i del Gas, aquesta última amb nom heretat de l\'antiga fàbrica de gas, són els espais oberts del barri.',
     'Right next to the district, in Cal Gomà (Plaça de l\'Oli), is the Torras i Bages library, one of the town\'s public libraries. In the district itself is the old municipal slaughterhouse on Carrer de l\'Escorxador, a listed building whose courtyard has become a place to eat and meet. Plaça de la Verema and Plaça del Gas, the latter named after the old gasworks, are the district\'s open spaces.'),
   L('Para vivir ofrece la cercanía del centro con algo más de calma y pisos de varias épocas.',
     'Per viure-hi ofereix la proximitat del centre amb una mica més de calma i pisos de diverses èpoques.',
     'As a place to live it offers the closeness of the centre with a little more calm and flats from several periods.')],
  facts=[(L('Calle principal', 'Carrer principal', 'Main street'), L('Balcó de les Clotes', 'Balcó de les Clotes', 'Balcó de les Clotes')),
         (L('Plazas', 'Places', 'Squares'), L('de la Verema, del Gas', 'de la Verema, del Gas', 'de la Verema, del Gas')),
         (L('Equipamientos', 'Equipaments', 'Facilities'), L('Antiguo Escorxador; Biblioteca Torras i Bages al lado', 'Antic Escorxador; Biblioteca Torras i Bages al costat', 'Old Escorxador; Torras i Bages library next door')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Vivir cerca del centro con más calma', 'Viure a prop del centre amb més calma', 'Living close to the centre, but quieter'))],
  sights=[], streets=['Clotes', 'Escorxador', 'Verema', 'Plaça del Gas', 'Torrelles de Foix']),

 dict(key='barceloneta', fest=L('A finales de agosto, la Capta de la Festa Major para en la calle de Barba i Roca.', "A finals d'agost, la Capta de la Festa Major s'atura al carrer de Barba i Roca.", 'At the end of August the Festa Major collection parade (Capta) stops on Carrer de Barba i Roca.'), c=(41.348, 1.7062), slug=L('barceloneta-sant-magi', 'barceloneta-sant-magi', 'barceloneta-sant-magi'), name=L('Barceloneta - Sant Magí', 'Barceloneta - Sant Magí', 'Barceloneta - Sant Magí'),
  where=L('Al este del centro, alrededor de la estación', 'A l\'est del centre, al voltant de l\'estació', 'East of the centre, around the station'),
  photos=['estacio'],
  lead=L('El barrio de la estación de tren, con el aparcamiento de Cal Rodina y la salida natural hacia Barcelona.',
         'El barri de l\'estació de tren, amb l\'aparcament de Cal Rodina i la sortida natural cap a Barcelona.',
         'The railway station district, with the Cal Rodina car park and the natural way out towards Barcelona.'),
  body=[
   L('La Barceloneta y Sant Magí forman el barrio que rodea la estación de Vilafranca del Penedès, al otro lado de la Rambla respecto al casco antiguo. La calle de la Muralla de Sant Magí recuerda que por aquí pasaba el recinto amurallado.',
     'La Barceloneta i Sant Magí formen el barri que envolta l\'estació de Vilafranca del Penedès, a l\'altra banda de la Rambla respecte al nucli antic. El carrer de la Muralla de Sant Magí recorda que per aquí passava el recinte emmurallat.',
     'Barceloneta and Sant Magí make up the district around Vilafranca del Penedès station, across the Rambla from the old town. Carrer de la Muralla de Sant Magí recalls that the town wall once ran here.'),
   L('La estación de la línea R4 de Rodalies, con trenes frecuentes a Barcelona y Sant Vicenç de Calders, marca el carácter del barrio: mucha gente que trabaja fuera vive aquí. El aparcamiento de Cal Rodina, junto a las vías, es el más práctico para dejar el coche y coger el tren. La plaça de l\'Estació y la avinguda de Barcelona tienen bares, cafeterías y comercios.',
     'L\'estació de la línia R4 de Rodalies, amb trens freqüents a Barcelona i Sant Vicenç de Calders, marca el caràcter del barri: molta gent que treballa fora viu aquí. L\'aparcament de Cal Rodina, al costat de les vies, és el més pràctic per deixar el cotxe i agafar el tren. La plaça de l\'Estació i l\'avinguda de Barcelona tenen bars, cafeteries i comerços.',
     'The station on Rodalies line R4, with frequent trains to Barcelona and Sant Vicenç de Calders, sets the tone: many people who work elsewhere live here. The Cal Rodina car park beside the tracks is the handiest place to leave the car and take the train. Plaça de l\'Estació and Avinguda de Barcelona have bars, cafés and shops.'),
   L('Es una de las mejores zonas para quien se desplaza a diario a Barcelona, y está a un paso del centro histórico.',
     'És una de les millors zones per a qui es desplaça cada dia a Barcelona, i és a un pas del centre històric.',
     'It is one of the best areas for daily commuters to Barcelona, and only a short walk from the historic centre.')],
  facts=[(L('Transporte', 'Transport', 'Transport'), L('Estación de Rodalies R4', 'Estació de Rodalies R4', 'Rodalies R4 station')),
         (L('Aparcamiento', 'Aparcament', 'Parking'), L('Cal Rodina, junto a la estación', 'Cal Rodina, al costat de l\'estació', 'Cal Rodina, next to the station')),
         (L('Ejes', 'Eixos', 'Main streets'), L('Plaça de l\'Estació, avinguda de Barcelona, Muralla de Sant Magí', 'Plaça de l\'Estació, avinguda de Barcelona, Muralla de Sant Magí', 'Plaça de l\'Estació, Avinguda de Barcelona, Muralla de Sant Magí')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Quien trabaja en Barcelona', 'Qui treballa a Barcelona', 'Barcelona commuters'))],
  sights=[], streets=['Estació', 'Sant Magí', 'Av. de Barcelona', 'Avinguda de Barcelona', 'Barba i Roca']),

 dict(key='girada', fest=L('La Associació de Comerciants de La Girada organiza actividades en la rambla, como la castañada de otoño. A finales de agosto, la Capta de la Festa Major para en la rambla de la Girada.', "L'Associació de Comerciants de la Girada organitza activitats a la rambla, com la castanyada de tardor. A finals d'agost, la Capta de la Festa Major s'atura a la rambla de la Girada.", "The La Girada traders' association organises events on the rambla, such as the autumn chestnut festival. At the end of August the Festa Major collection parade (Capta) stops on the Rambla de la Girada."), c=(41.3372, 1.702), slug=L('la-girada', 'la-girada', 'la-girada'), name=L('La Girada', 'La Girada', 'La Girada'),
  where=L('Al sureste, junto a la estación de autobuses', 'Al sud-est, al costat de l\'estació d\'autobusos', 'South-east, by the bus station'),
  photos=['p-busvf', 'f-vinyesprim'],
  lead=L('Uno de los barrios más nuevos de Vilafranca, con la estación de autobuses, la larga rambla de la Girada y el parque del 1 d\'Octubre.',
         'Un dels barris més nous de Vilafranca, amb l\'estació d\'autobusos, la llarga rambla de la Girada i el parc de l\'1 d\'Octubre.',
         'One of Vilafranca\'s newest districts, with the bus station, the long Rambla de la Girada and the 1 d\'Octubre park.'),
  body=[
   L('La Girada es uno de los barrios de creación más reciente. Se ha construido alrededor de la rambla de la Girada, un paseo largo y ancho con comercios, terrazas y servicios a ambos lados, que se ha convertido en uno de los ejes comerciales de la ciudad.',
     'La Girada és un dels barris de creació més recent. S\'ha construït al voltant de la rambla de la Girada, un passeig llarg i ample amb comerços, terrasses i serveis a banda i banda, que s\'ha convertit en un dels eixos comercials de la ciutat.',
     'La Girada is one of the most recently built districts. It has grown up around the Rambla de la Girada, a long, broad promenade lined with shops, terraces and services that has become one of the town\'s main shopping streets.'),
   L('Aquí está la estación de autobuses, de donde salen las líneas interurbanas hacia Barcelona, el aeropuerto, Igualada, Sant Sadurní y el resto del Penedès, además de los autobuses urbanos. El parque del 1 d\'Octubre, gran espacio verde del barrio, lo conecta con el Poble Nou.',
     'Aquí hi ha l\'estació d\'autobusos, d\'on surten les línies interurbanes cap a Barcelona, l\'aeroport, Igualada, Sant Sadurní i la resta del Penedès, a més dels autobusos urbans. El parc de l\'1 d\'Octubre, gran espai verd del barri, el connecta amb el Poble Nou.',
     'The bus station is here, with intercity routes to Barcelona, the airport, Igualada, Sant Sadurní and the rest of the Penedès, plus the town buses. The 1 d\'Octubre park, the district\'s main green space, links it with Poble Nou.'),
   L('Abundan los edificios de pisos modernos, muchos con ascensor y garaje, y es una de las zonas preferidas por las parejas jóvenes y las familias que llegan a Vilafranca. Desde aquí se sale enseguida hacia el campo y las viñas.',
     'Abunden els edificis de pisos moderns, molts amb ascensor i garatge, i és una de les zones preferides per les parelles joves i les famílies que arriben a Vilafranca. Des d\'aquí se surt de seguida cap al camp i les vinyes.',
     'Modern apartment buildings, many with lifts and garages, are the norm, and it is a favourite with young couples and families moving to Vilafranca. The countryside and vineyards are just beyond.'),
   L('Su crecimiento es muy reciente: en 2004 La Girada tenía unos 1.900 habitantes, solo un 5 % de la ciudad, y desde entonces ha sido uno de los barrios donde más viviendas nuevas se han construido.', "El seu creixement és molt recent: el 2004 la Girada tenia uns 1.900 habitants, només un 5 % de la ciutat, i des d'aleshores ha estat un dels barris on més habitatges nous s'han construït.", 'Its growth is very recent: in 2004 La Girada had about 1,900 residents, just 5% of the town, and since then it has been one of the districts with the most new housing.')],
  facts=[(L('Ejes', 'Eixos', 'Main streets'), L('Rambla de la Girada, avinguda Mediterrània', 'Rambla de la Girada, avinguda Mediterrània', 'Rambla de la Girada, Avinguda Mediterrània')),
         (L('Transporte', 'Transport', 'Transport'), L('Estación de autobuses', 'Estació d\'autobusos', 'Bus station')),
         (L('Espacios verdes', 'Espais verds', 'Green spaces'), L('Parque del 1 d\'Octubre', 'Parc de l\'1 d\'Octubre', '1 d\'Octubre park')),
         (L('Ideal para', 'Ideal per a', 'Best for'), L('Pisos nuevos con garaje', 'Pisos nous amb garatge', 'New flats with parking'))],
  sights=[], streets=['Girada', 'Mediterrània', '1 d\'Octubre']),

 dict(key='moli', c=(41.3428, 1.706), slug=L('moli-d-en-rovira', 'moli-d-en-rovira', 'moli-d-en-rovira'), name=L('Molí d\'en Rovira', 'Molí d\'en Rovira', 'Molí d\'en Rovira'),
  where=L('En el extremo de la ciudad, junto a La Girada', 'A l\'extrem de la ciutat, tocant a la Girada', 'On the edge of town, next to La Girada'),
  photos=['f-vinyestardor'],
  lead=L('Un barrio de carácter industrial, con la calle del Comerç y sus bonitas fachadas, que linda con La Girada.',
         'Un barri de caràcter industrial, amb el carrer del Comerç i les seves façanes boniques, que limita amb la Girada.',
         'A district with an industrial character, home to Carrer del Comerç and its handsome façades, bordering La Girada.'),
  body=[
   L('El Molí d\'en Rovira toma el nombre de un antiguo molino y del núcleo que se formó a su alrededor, que todavía figura como uno de los vecindarios del municipio. Es un barrio con mucha actividad industrial y de talleres.',
     'El Molí d\'en Rovira pren el nom d\'un antic molí i del nucli que es va formar al seu voltant, que encara figura com un dels veïnats del municipi. És un barri amb molta activitat industrial i de tallers.',
     'Molí d\'en Rovira takes its name from an old mill and the hamlet that grew around it, still listed as one of the municipality\'s outlying settlements. It is a district with plenty of industry and workshops.'),
   L('Su calle principal, la del Comerç, destaca por sus fachadas, que recuerdan el pasado obrero e industrial de esta parte de Vilafranca. Linda con La Girada, de donde le llegan los servicios y la estación de autobuses.',
     'El seu carrer principal, el del Comerç, destaca per les façanes, que recorden el passat obrer i industrial d\'aquesta part de Vilafranca. Limita amb la Girada, d\'on li arriben els serveis i l\'estació d\'autobusos.',
     'Its main street, Carrer del Comerç, stands out for its façades, a reminder of the working-class, industrial past of this part of Vilafranca. It borders La Girada, which provides services and the bus station.')],
  facts=[(L('Calle principal', 'Carrer principal', 'Main street'), L('Carrer del Comerç', 'Carrer del Comerç', 'Carrer del Comerç')),
         (L('Carácter', 'Caràcter', 'Character'), L('Industrial y de talleres', 'Industrial i de tallers', 'Industry and workshops')),
         (L('Limita con', 'Limita amb', 'Borders'), L('La Girada', 'La Girada', 'La Girada'))],
  sights=[], streets=['Comerç']),
]

VEINATS = L('Además de los barrios del casco urbano, el término municipal incluye pequeños vecindarios rodeados de viñas: Cal Salines, El Bordellet, el Molí d\'en Rovira y Pere Pau. En Pere Pau se conservan casas de payés tradicionales y, desde 2026, un mural dedicado a los Castellers de Vilafranca.',
              'A més dels barris del nucli urbà, el terme municipal inclou petits veïnats envoltats de vinyes: Cal Salines, El Bordellet, el Molí d\'en Rovira i Pere Pau. A Pere Pau es conserven cases de pagès tradicionals i, des del 2026, un mural dedicat als Castellers de Vilafranca.',
              'Besides the districts of the town proper, the municipality includes small hamlets among the vineyards: Cal Salines, El Bordellet, Molí d\'en Rovira and Pere Pau. Pere Pau keeps traditional farmhouses and, since 2026, a mural dedicated to the Castellers de Vilafranca.')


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
              f'<p>{E(L3(b["lead"], lang))}</p><p class="ssi-more"><a href="{u}">{T_("Conocer el barrio", "Coneix el barri", "Explore the district")} →</a></p></div>{cr}</article>')
    return f'<div class="vf-sights">{h}</div>'


import math
def _d(a, b):
    return math.hypot((a[0] - b[0]) * 111320, (a[1] - b[1]) * 83600)

def barri_of(x):
    """Barrio aproximado de una ficha: primero por calle, si no por cercanía (máx. 700 m)."""
    st = (x.get('street') or '').lower()
    for b in BARRIS:
        if any(w.lower() in st for w in b['streets']): return b['key']
    if not x.get('lat'): return None
    p = (float(x['lat']), float(x['lon']))
    best = min(BARRIS, key=lambda b: _d(p, b['c']))
    return best['key'] if _d(p, best['c']) <= 700 else None

SERV = ['farm', 'publ', 'clinic', 'park', 'mercat', 'cult', 'edu']

def barri_biz(b):
    out = [x for x in F if barri_of(x) == b['key']]
    out.sort(key=lambda x: -(x.get('votes') or 0))
    return out

PLACA_VILA = (41.3467, 1.6981); ESTACIO = (41.3448, 1.7032); BUS = (41.3378, 1.7015)
def walk(a, b):
    return max(1, round(_d(a, b) * 1.3 / 80))

def bmap(lang, cur=None, pts=None, z=14, sm=False):
    import json as _j
    P = [[b['c'][0], b['c'][1], L3(b['name'], lang), barri_url(b, lang), 1 if b['key'] == cur else 0] for b in BARRIS]
    P += pts or []
    c = next((b['c'] for b in BARRIS if b['key'] == cur), (41.3452, 1.6990))
    return f'<div class="vf-bmap{" vf-bmap--sm" if sm else ""}" data-c="{c[0]},{c[1]}" data-z="{z}" data-pts=\'{E(_j.dumps(P, ensure_ascii=False))}\' role="img" aria-label="Mapa"></div>'

def barri_page(b, lang):
    from content4 import SIGHTS, sight_url
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    n = L3(b['name'], lang)
    ph = first_photo(b)
    head = pagehead(lang, [(T_('Vivir', 'Viure', 'Living'), U('vivir', lang)), (T_('Barrios', 'Barris', 'Neighbourhoods'), U('barrios', lang)), (n, None)],
                    L3(b['where'], lang), n + ' · Vilafranca del Penedès', E(L3(b['lead'], lang)), ph, n)
    facts = ''.join(f'<div><dt>{E(L3(a, lang))}</dt><dd>{E(L3(c, lang))}</dd></div>' for a, c in b['facts'])
    sl = [s for s in SIGHTS if s['key'] in b['sights']]
    if sl:
        facts += f'<div><dt>{T_("Qué ver", "Què veure", "What to see")}</dt><dd>' + ', '.join(f'<a href="{sight_url(s, lang)}">{E(L3(s["name"], lang))}</a>' for s in sl) + '</dd></div>'
    side = f'<aside class="vf-facts"><h2 class="ssi-h2 ssi-h2--sm">{T_("Lo esencial", "L\'essencial", "At a glance")}</h2><dl>{facts}</dl></aside>'
    body = ''.join(f'<p>{E(L3(p, lang))}</p>' for p in b['body'])
    art = band(f'<div class="vf-sightpage">{side}<div class="vf-sightpage__txt">{body}</div></div>')
    more = [k for k in b['photos'] if has(k) and k != ph]
    gal = band(h2(T_('Fotos', 'Fotos', 'Photos')) + figs(lang, [(k, n, E(IMG[k].get('title', n).rsplit('.', 1)[0])) for k in more]), soft=True) if more else ''
    biz = barri_biz(b)
    serv = [x for x in biz if x['sub'] in SERV]
    shops = [x for x in biz if x['sub'] not in SERV]
    pts = [[float(x['lat']), float(x['lon']), E(x['name']), UF(x['slug'], lang), 2] for x in serv if x.get('lat')]
    wk = (f'<ul class="vf-walk"><li>{T_("A pie hasta la plaça de la Vila", "A peu fins a la plaça de la Vila", "Walk to Plaça de la Vila")}: <b>~{walk(b["c"], PLACA_VILA)} min</b></li>'
          f'<li>{T_("Hasta la estación de tren", "Fins a l\'estació de tren", "To the train station")}: <b>~{walk(b["c"], ESTACIO)} min</b></li>'
          f'<li>{T_("Hasta la estación de autobuses", "Fins a l\'estació d\'autobusos", "To the bus station")}: <b>~{walk(b["c"], BUS)} min</b></li></ul>'
          f'<p class="vf-src">{T_("Tiempos aproximados desde el centro del barrio. Líneas de autobús urbano y horarios en", "Temps aproximats des del centre del barri. Línies d\'autobús urbà i horaris a", "Approximate times from the middle of the district. Town bus lines and timetables on")} <a href="{U("transporte", lang)}">{T_("Transporte", "Transport", "Transport")}</a>.</p>')
    mp = band(h2(T_(f'Mapa de {n}', f'Mapa de {n}', f'Map of {n}')) + bmap(lang, b['key'], pts, z=15) +
              f'<p class="vf-src">{T_("Situación aproximada del barrio. Los puntos verdes son los servicios del barrio.", "Situació aproximada del barri. Els punts verds són els serveis del barri.", "Approximate location of the district. Green dots are local services.")}</p>' +
              h2(T_('Cómo moverse', 'Com moure\'s', 'Getting around')) + wk)
    fe = band(h2(T_('Fiestas y vida de barrio', 'Festes i vida de barri', 'Festivals and community life')) + f'<div class="vf-prose"><p>{E(L3(b["fest"], lang))}</p></div>', soft=True) if b.get('fest') else ''
    sv = band(h2(T_(f'Servicios en {n}', f'Serveis a {n}', f'Services in {n}')) + listing(lang, serv, None, page=24, show_zone=False, cta=False)) if serv else ''
    bz = band(h2(T_(f'Comercios, restaurantes y negocios en {n}', f'Comerços, restaurants i negocis a {n}', f'Shops, restaurants and businesses in {n}')) +
              f'<p class="vf-src">{T_("Asignación aproximada según la calle y la ubicación en el mapa.", "Assignació aproximada segons el carrer i la ubicació al mapa.", "Approximate, based on street and map location.")}</p>' +
              listing(lang, shops, None, page=24, show_zone=False, cta=False)) if shops else ''
    rel = band(h2(T_('Otros barrios', 'Altres barris', 'Other districts')) + barri_cards(lang, exclude=b['key']) +
               more_link(T_('Volver a Barrios de Vilafranca del Penedès', 'Torna a Barris de Vilafranca del Penedès', 'Back to Neighbourhoods of Vilafranca del Penedès'), U('barrios', lang)))
    src = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia, Inventari del Patrimoni Arquitectònic de Catalunya y Ajuntament de Vilafranca del Penedès.", "Fonts: Viquipèdia, Inventari del Patrimoni Arquitectònic de Catalunya i Ajuntament de Vilafranca del Penedès.", "Sources: Catalan Wikipedia, Catalan Architectural Heritage Inventory and Vilafranca del Penedès Town Council.")} <a href="{U("voz", lang)}">{T_("¿Ves un error? Avísanos", "Hi veus un error? Avisa\'ns", "Spotted a mistake? Tell us")}</a>.</p>')
    title = n + ' · ' + T_('Barrios de Vilafranca del Penedès', 'Barris de Vilafranca del Penedès', 'Neighbourhoods of Vilafranca del Penedès')
    return title, L3(b['lead'], lang)[:155], head + art + mp + fe + gal + sv + bz + rel + src, 'vivir'


def barrios_index_body(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = ('<div class="vf-prose"><p>' + T_(
        'Vilafranca del Penedès se divide en ocho barrios: el Centro histórico, Sant Julià, L\'Espirall, Poble Nou, Les Clotes, Barceloneta - Sant Magí, La Girada y el Molí d\'en Rovira. Cada uno tiene su carácter: del casco medieval al barrio de la estación, de los grandes servicios del norte a los pisos nuevos de La Girada. Entra en cada uno para ver cómo es, qué hay y qué negocios encontrarás.',
        'Vilafranca del Penedès es divideix en vuit barris: el Centre històric, Sant Julià, l\'Espirall, el Poble Nou, les Clotes, Barceloneta - Sant Magí, la Girada i el Molí d\'en Rovira. Cadascun té el seu caràcter: del nucli medieval al barri de l\'estació, dels grans serveis del nord als pisos nous de la Girada. Entra a cadascun per veure com és, què hi ha i quins negocis hi trobaràs.',
        'Vilafranca del Penedès is divided into eight districts: the historic Centre, Sant Julià, L\'Espirall, Poble Nou, Les Clotes, Barceloneta - Sant Magí, La Girada and Molí d\'en Rovira. Each has its own character, from the medieval core to the station district and from the big public services in the north to the new flats of La Girada. Open each one to see what it is like, what is there and which businesses you will find.') + '</p></div>')
    mapa = band(h2(T_('Mapa de Vilafranca del Penedès por barrios', 'Mapa de Vilafranca del Penedès per barris', 'Map of Vilafranca del Penedès by district')) + bmap(lang, None, None, z=14) +
                f'<p class="vf-src">{T_("Pulsa un barrio para ver su página. Situación aproximada.", "Prem un barri per veure la seva pàgina. Situació aproximada.", "Tap a district to open its page. Approximate locations.")}</p>')
    return (band(intro) + mapa + band(barri_cards(lang)) +
            band(h2(T_('Vecindarios del término', 'Veïnats del terme', 'Outlying hamlets')) + figs(lang, [('p-perepau', 'Pere Pau', 'Pere Pau')]) + f'<div class="vf-prose"><p>{E(L3(VEINATS, lang))}</p></div>', soft=True) +
            band(f'<p class="vf-src">{T_("En el directorio puedes filtrar los negocios por zona (centro, norte, sur, este y oeste).", "Al directori pots filtrar els negocis per zona (centre, nord, sud, est i oest).", "In the directory you can filter businesses by area (centre, north, south, east and west).")} <a href="{U("directorio", lang)}">{T_("Ir al directorio", "Ves al directori", "Go to the directory")} →</a></p>'))
