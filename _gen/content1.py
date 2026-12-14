# Secciones principales: Visitar, Dormir, Comer y beber, Vino y cava, Comprar y servicios
from fichas import *  # noqa

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]

# ---------------- VISITAR ----------------
def visitar(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    head = pagehead(lang, [(T_('Visitar', 'Visitar', 'Visit'), None)], T_('Visitar', 'Visitar', 'Visit'),
        T_('Qué ver en Vilafranca del Penedès', 'Què veure a Vilafranca del Penedès', 'What to see in Vilafranca del Penedès'),
        T_('Un casco antiguo gótico y modernista que se recorre a pie, el museo del vino de Cataluña, la plaza de los castells y, alrededor, un mar de viñas. Todo a 50 minutos de Barcelona en tren.',
           'Un nucli antic gòtic i modernista que es recorre a peu, el museu del vi de Catalunya, la plaça dels castells i, al voltant, un mar de vinyes. Tot a 50 minuts de Barcelona amb tren.',
           'A Gothic and Modernista old town you can walk end to end, Catalonia\'s wine museum, the square where the human towers rise and, all around, a sea of vineyards. All 50 minutes from Barcelona by train.'),
        'f-placajaume', T_('Plaça de Jaume I con el Palau Baltà y la basílica de Santa Maria', 'Plaça de Jaume I amb el Palau Baltà i la basílica de Santa Maria', 'Plaça de Jaume I with Palau Baltà and the basilica of Santa Maria'),
        chips=[(T_('Imprescindibles', 'Imprescindibles', 'Must-sees'), '#imprescindibles'), (T_('Ruta a pie', 'Ruta a peu', 'Walking route'), '#ruta'),
               (T_('Fiestas y castells', 'Festes i castells', 'Festivals & castells'), '#fiestas'), (T_('Alrededores', 'Voltants', 'Nearby'), '#alrededores'),
               (T_('Museos', 'Museus', 'Museums'), '#museos'), (T_('Información turística', 'Informació turística', 'Tourist information'), '#info'),
               (T_('Planifica tu visita', 'Planifica la visita', 'Plan your visit') + ' →', U('planifica', lang)), (T_('Castells y tradiciones', 'Castells i tradicions', 'Castells & traditions') + ' →', U('castells', lang)),
               (T_('Enoturismo', 'Enoturisme', 'Wine tourism') + ' →', U('enoturismo', lang))])
    S = [
     ('vinseum', 'VINSEUM · ' + T_('Museo de las Culturas del Vino', 'Museu de les Cultures del Vi', 'Museum of Wine Cultures'), T_('Plaça de Jaume I, 1-7', 'Plaça de Jaume I, 1-7', 'Plaça de Jaume I, 1-7'),
      T_('Ocupa el antiguo Palau Reial, donde murió el rey Pere el Gran en 1285. Cuenta la historia del vino en Cataluña, tiene arte y arqueología, y una terraza con catas de vinos del Penedès.',
         'Ocupa l\'antic Palau Reial, on va morir el rei Pere el Gran el 1285. Explica la història del vi a Catalunya, té art i arqueologia, i una terrassa amb tasts de vins del Penedès.',
         'Housed in the old Royal Palace, where King Peter the Great died in 1285. It tells the story of wine in Catalonia, has art and archaeology collections, and a terrace with Penedès wine tastings.'), UF('vinseum-museu-de-les-cultures-del-vi-de-catalunya', lang)),
     ('basilica', T_('Basílica de Santa Maria', 'Basílica de Santa Maria', 'Basilica of Santa Maria'), T_('Plaça de Santa Maria', 'Plaça de Santa Maria', 'Plaça de Santa Maria'),
      T_('Gran templo gótico, consagrado en 1484, con campanario visitable. Su fachada da a la plaza donde se levantan los castells de las grandes diadas.',
         'Gran temple gòtic, consagrat el 1484, amb campanar visitable. La façana dona a la plaça on s\'aixequen els castells de les grans diades.',
         'A large Gothic church consecrated in 1484, with a bell tower you can visit. Its façade faces the square where the human towers rise on the great festival days.'), None),
     ('ajunt', T_('Plaça de la Vila y Casa de la Vila', 'Plaça de la Vila i Casa de la Vila', 'Plaça de la Vila and Town Hall'), T_('Carrer de la Cort, 14', 'Carrer de la Cort, 14', 'Carrer de la Cort, 14'),
      T_('El corazón castellero de Vilafranca: aquí se cargan los castells de Sant Fèlix y de Tots Sants frente al Ajuntament. Los sábados, el mercado llena la plaza.',
         'El cor casteller de Vilafranca: aquí es carreguen els castells de Sant Fèlix i de Tots Sants davant de l\'Ajuntament. Els dissabtes, el mercat omple la plaça.',
         'The heart of castell culture: the towers of Sant Fèlix and All Saints are built here in front of the town hall. On Saturdays the market fills the square.'), None),
     ('f-monument', T_('Monumento a los Castellers', 'Monument als Castellers', 'Castellers Monument'), T_('Plaça de Jaume I', 'Plaça de Jaume I', 'Plaça de Jaume I'),
      T_('Escultura de bronce de Josep Cañas (1963) que representa un castell humano. Es la foto de recuerdo más popular de la ciudad.',
         'Escultura de bronze de Josep Cañas (1963) que representa un castell humà. És la foto de record més popular de la ciutat.',
         'A bronze sculpture by Josep Cañas (1963) depicting a human tower: the town\'s favourite souvenir photo.'), None),
     ('f-casafesta', T_('Casa de la Festa Major', 'Casa de la Festa Major', 'Festa Major House'), T_('Plaça Vall del Castell, 10', 'Plaça Vall del Castell, 10', 'Plaça Vall del Castell, 10'),
      T_('Exposición permanente con los gigantes, el Drac, l\'Àliga y las figuras del séquito de la Festa Major, declarada Fiesta Patrimonial de Interés Nacional en 1991.',
         'Exposició permanent amb els gegants, el Drac, l\'Àliga i les figures del seguici de la Festa Major, declarada Festa Patrimonial d\'Interès Nacional el 1991.',
         'A permanent display of the giants, the Dragon, the Eagle and the other figures of the Festa Major procession, declared a Heritage Festival of National Interest in 1991.'), UF('casa-de-la-festa-major-de-vilafranca', lang)),
     ('f-santfrancesc', T_('Iglesia y convento de Sant Francesc', 'Església i convent de Sant Francesc', 'Church and convent of Sant Francesc'), T_('Rambla de Sant Francesc', 'Rambla de Sant Francesc', 'Rambla de Sant Francesc'),
      T_('Gótico de los siglos XIII y XIV, con sepulcros de la nobleza penedesenca. Abre en visitas guiadas y actos culturales.',
         'Gòtic dels segles XIII i XIV, amb sepulcres de la noblesa penedesenca. Obre en visites guiades i actes culturals.',
         '13th and 14th-century Gothic, with tombs of the Penedès nobility. It opens for guided visits and cultural events.'), None),
     ('rambla', T_('Las Ramblas y el modernismo', 'Les Rambles i el modernisme', 'The Ramblas and Modernisme'), T_('Rambla de Nostra Senyora y Rambla de Sant Francesc', 'Rambla de Nostra Senyora i Rambla de Sant Francesc', 'Rambla de Nostra Senyora and Rambla de Sant Francesc'),
      T_('Paseo de terrazas y comercios con casas modernistas y noucentistas, como el Fòrum Berger Balaguer, y el monumento al filólogo vilafranquino Manuel Milà i Fontanals.',
         'Passeig de terrasses i botigues amb cases modernistes i noucentistes, com el Fòrum Berger Balaguer, i el monument al filòleg vilafranquí Manuel Milà i Fontanals.',
         'A promenade of café terraces and shops lined with Modernista and Noucentista houses, such as the Fòrum Berger Balaguer, plus the monument to local philologist Manuel Milà i Fontanals.'), UF('forum-berger-balaguer', lang)),
     ('f-carme', T_('Convento del Carme', 'Convent del Carme', 'Carme Convent'), T_('Centro histórico', 'Centre històric', 'Old town'),
      T_('Antiguo convento carmelita en el casco antiguo; su claustro y su iglesia se usan para conciertos y exposiciones.',
         'Antic convent carmelità al nucli antic; el claustre i l\'església s\'utilitzen per a concerts i exposicions.',
         'A former Carmelite convent in the old town whose cloister and church host concerts and exhibitions.'), None),
     ('f-santpau', T_('Ermita de Sant Pau', 'Ermita de Sant Pau', 'Sant Pau Hermitage'), T_('Afueras, camino de Sant Pau', 'Afores, camí de Sant Pau', 'Outskirts, Sant Pau path'),
      T_('Pequeña ermita románica en un cerro entre viñas, con vistas a Vilafranca y a Montserrat. Paseo corto a pie o en bici desde el centro.',
         'Petita ermita romànica en un turó entre vinyes, amb vistes a Vilafranca i a Montserrat. Passeig curt a peu o en bici des del centre.',
         'A small Romanesque hermitage on a hill among vineyards, with views over Vilafranca and Montserrat. A short walk or bike ride from the centre.'), None),
    ]
    from content4 import sight_cards
    imp = band(h2(T_('Imprescindibles: una ficha completa para cada lugar', 'Imprescindibles: una fitxa completa per a cada lloc', 'Must-sees: a full guide to each place'), 'imprescindibles') + sight_cards(lang))
    ruta = band(h2(T_('Una ruta a pie por el centro (2 horas)', 'Una ruta a peu pel centre (2 hores)', 'A walk through the centre (2 hours)'), 'ruta') +
        '<ol class="vf-tl">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in [
            (T_('Estación de tren', 'Estació de tren', 'Train station'), T_('Sal hacia la Rambla de Nostra Senyora; en cinco minutos estás en el centro.', 'Surt cap a la Rambla de Nostra Senyora; en cinc minuts ets al centre.', 'Head up to Rambla de Nostra Senyora; you will be in the centre in five minutes.')),
            (T_('Oficina de Turismo', 'Oficina de Turisme', 'Tourist Office'), T_('Carrer Hermenegild Clascar, 2: planos, visitas guiadas y entradas.', 'Carrer Hermenegild Clascar, 2: plànols, visites guiades i entrades.', 'Carrer Hermenegild Clascar, 2: maps, guided tours and tickets.')),
            (T_('Plaça de Jaume I', 'Plaça de Jaume I', 'Plaça de Jaume I'), T_('Monumento a los Castellers, Palau Baltà y la entrada del Vinseum.', 'Monument als Castellers, Palau Baltà i l\'entrada del Vinseum.', 'Castellers Monument, Palau Baltà and the Vinseum entrance.')),
            (T_('Basílica de Santa Maria', 'Basílica de Santa Maria', 'Basilica of Santa Maria'), T_('Entra en la nave gótica y, si está abierto, sube al campanario.', 'Entra a la nau gòtica i, si és obert, puja al campanar.', 'Step into the Gothic nave and, if it is open, climb the bell tower.')),
            (T_('Plaça de la Vila', 'Plaça de la Vila', 'Plaça de la Vila'), T_('La plaza castellera, con la Casa de la Vila y sus porches.', 'La plaça castellera, amb la Casa de la Vila i els porxos.', 'The castells square, with the town hall and its arcades.')),
            (T_('Casa de la Festa Major y Mercat de la Carn', 'Casa de la Festa Major i Mercat de la Carn', 'Festa Major House and Meat Market'), T_('En la plaça Vall del Castell, a dos pasos.', 'A la plaça Vall del Castell, a dos passos.', 'On Plaça Vall del Castell, just around the corner.')),
            (T_('Las Ramblas', 'Les Rambles', 'The Ramblas'), T_('Termina con un vermut o un cava en una terraza.', 'Acaba amb un vermut o un cava en una terrassa.', 'Finish with a vermouth or a glass of cava on a terrace.')),
        ]) + '</ol>')
    fiestas = band(h2(T_('Fiestas y castells', 'Festes i castells', 'Festivals and castells'), 'fiestas') +
        f'<div class="vf-prose"><p>{T_("Vilafranca es una de las capitales mundiales de los castells, las torres humanas declaradas Patrimonio Inmaterial de la Humanidad por la UNESCO en 2010. Los Castellers de Vilafranca, la colla de camisa verde, ensayan en Cal Figarot y actúan en las grandes diadas de la plaça de la Vila.", "Vilafranca és una de les capitals mundials dels castells, declarats Patrimoni Immaterial de la Humanitat per la UNESCO el 2010. Els Castellers de Vilafranca, la colla de camisa verda, assagen a Cal Figarot i actuen a les grans diades de la plaça de la Vila.", "Vilafranca is one of the world capitals of castells, the human towers inscribed by UNESCO as Intangible Cultural Heritage in 2010. The Castellers de Vilafranca, the green-shirted team, rehearse at Cal Figarot and perform at the great festival days in Plaça de la Vila.")}</p>'
        f'<p>{T_("La Festa Major de Sant Fèlix (del 29 de agosto al 2 de septiembre) llena las calles de bailes populares, gigantes, el Drac y l’Àliga, la Moixiganga y los diables; el 30 de agosto es la gran Diada castellera. La otra cita clave es la Diada de Tots Sants, el 1 de noviembre.", "La Festa Major de Sant Fèlix (del 29 d’agost al 2 de setembre) omple els carrers de balls populars, gegants, el Drac i l’Àliga, la Moixiganga i els diables; el 30 d’agost és la gran Diada castellera. L’altra cita clau és la Diada de Tots Sants, l’1 de novembre.", "The Festa Major of Sant Fèlix (29 August to 2 September) fills the streets with folk dances, giants, the Dragon and the Eagle, the Moixiganga and fire-running devils; 30 August is the big castells day. The other key date is All Saints\' Day, 1 November.")}</p></div>' +
        figs(lang, [('castells2', T_('Castellers de Vilafranca', 'Castellers de Vilafranca', 'Castellers de Vilafranca'), T_('Castellers de Vilafranca', 'Castellers de Vilafranca', 'Castellers de Vilafranca')),
                    ('gitanes', T_('Ball de gitanes en la Festa Major', 'Ball de gitanes a la Festa Major', 'Gypsy dance at the Festa Major'), T_('Ball de gitanes', 'Ball de gitanes', 'Ball de gitanes (folk dance)')),
                    ('f-moixiganga', T_('La Moixiganga de Vilafranca', 'La Moixiganga de Vilafranca', 'The Moixiganga of Vilafranca'), 'Moixiganga'),
                    ('f-gegants', T_('Gigantes de Vilafranca', 'Gegants de Vilafranca', 'Vilafranca giants'), T_('Gigantes en la Casa de la Festa Major', 'Gegants a la Casa de la Festa Major', 'Giants at the Festa Major House')),
                    ('f-drac', T_('El Drac de Vilafranca', 'El Drac de Vilafranca', 'The Vilafranca Dragon'), T_('El Drac', 'El Drac', 'The Dragon')),
                    ('f-aliga', T_('L\'Àliga de Vilafranca', 'L\'Àliga de Vilafranca', 'The Vilafranca Eagle'), T_('L\'Àliga', 'L\'Àliga', 'The Eagle'))]) +
        more_link(T_('Ver la agenda del año', 'Veure l\'agenda de l\'any', 'See the year\'s calendar'), U('agenda', lang)))
    alr = band(h2(T_('Alrededores', 'Voltants', 'Nearby'), 'alrededores') + sights(lang, [
        ('f-olerdola', T_('Conjunto monumental de Olèrdola', 'Conjunt monumental d\'Olèrdola', 'Olèrdola monumental site'), T_('A unos 6 km', 'A uns 6 km', 'About 6 km away'),
         T_('Ciudad fortificada sobre un risco con murallas romanas, iglesia prerrománica y tumbas medievales. Forma parte del Museu d\'Arqueologia de Catalunya.', 'Ciutat fortificada dalt d\'un cingle amb muralles romanes, església preromànica i tombes medievals. Forma part del Museu d\'Arqueologia de Catalunya.', 'A fortified hilltop town with Roman walls, a pre-Romanesque church and medieval rock-cut tombs, part of the Archaeology Museum of Catalonia.'), None),
        ('f-vinyesprim', T_('Viñedos del Penedès', 'Vinyes del Penedès', 'Penedès vineyards'), T_('Subirats, Pacs, Santa Fe, Font-rubí…', 'Subirats, Pacs, Santa Fe, Font-rubí…', 'Subirats, Pacs, Santa Fe, Font-rubí…'),
         T_('Caminos rurales señalizados entre viñas, masías y bodegas; preciosos en primavera y durante la vendimia, de agosto a octubre.', 'Camins rurals senyalitzats entre vinyes, masies i cellers; preciosos a la primavera i durant la verema, d\'agost a octubre.', 'Signposted country lanes among vineyards, farmhouses and wineries, at their best in spring and during the grape harvest from August to October.'), U('vino', lang)),
        ('u-cava', T_('Sant Sadurní d\'Anoia, capital del cava', 'Sant Sadurní d\'Anoia, capital del cava', 'Sant Sadurní d\'Anoia, home of cava'), T_('A unos 12 km', 'A uns 12 km', 'About 12 km away'),
         T_('Cavas históricas con visitas a sus bodegas subterráneas. Se llega en tren R4 en diez minutos.', 'Caves històriques amb visites als cellers subterranis. S\'hi arriba amb tren R4 en deu minuts.', 'Historic cava houses with tours of their underground cellars, ten minutes away on the R4 train.'), U('vino', lang)),
    ]))
    mus = band(h2(T_('Museos y espacios culturales', 'Museus i espais culturals', 'Museums and cultural venues'), 'museos') + listing(lang, sec_items('visitar'), None, cta=False, show_zone=False), soft=True)
    inf = band(h2(T_('Información turística', 'Informació turística', 'Tourist information'), 'info') + info([
        (T_('Oficina de Turismo de Vilafranca', 'Oficina de Turisme de Vilafranca', 'Vilafranca Tourist Office'), 'Carrer Hermenegild Clascar, 2 · <a href="tel:+34938181254">93 818 12 54</a>',
         T_('De lunes a sábado, de 9.30 a 13.30 y de 15 a 18 h. Domingos y festivos, de 10 a 13 h. Cerrada el 25 y 26 de diciembre y el 1 y 6 de enero (consulta cambios en su web).', 'De dilluns a dissabte, de 9.30 a 13.30 i de 15 a 18 h. Diumenges i festius, de 10 a 13 h. Tancada el 25 i 26 de desembre i l\'1 i 6 de gener (consulta canvis al seu web).', 'Monday to Saturday 9.30am–1.30pm and 3–6pm; Sundays and public holidays 10am–1pm. Closed 25–26 December and 1 and 6 January (check their website for changes).'),
         '<a href="https://www.turismevilafranca.com" rel="noopener">turismevilafranca.com ↗</a>'),
        (T_('Enoturismo Penedès', 'Enoturisme Penedès', 'Penedès wine tourism'), 'Carrer de Sant Bernat, 16 · <a href="tel:+34938170160">93 817 01 60</a>',
         T_('El Consorcio de Promoción Turística del Penedès informa de bodegas visitables, rutas y actividades de toda la DO.', 'El Consorci de Promoció Turística del Penedès informa de cellers visitables, rutes i activitats de tota la DO.', 'The Penedès Tourism Board has information on wineries open to visitors, routes and activities across the region.'),
         '<a href="https://www.penedesturisme.cat" rel="noopener">penedesturisme.cat ↗</a>'),
    ]))
    main = head + imp + ruta + fiestas + alr + mus + inf
    return (T_('Qué ver en Vilafranca del Penedès · Visitar', 'Què veure a Vilafranca del Penedès · Visitar', 'What to see in Vilafranca del Penedès · Visit') + ' | Vilafranca Sí',
            T_('Vinseum, basílica de Santa Maria, plaça de la Vila, castells, ruta a pie por el centro y alrededores de Vilafranca del Penedès.', 'Vinseum, basílica de Santa Maria, plaça de la Vila, castells, ruta a peu pel centre i voltants de Vilafranca del Penedès.', 'Vinseum, basilica of Santa Maria, Plaça de la Vila, human towers, a walking route and day trips around Vilafranca del Penedès.'), main, 'visitar')

# ---------------- secciones con listado ----------------
def seccion(lang, key, sec, eyebrow, h1, lead, photo, alt, intro='', after='', extra_items=None, title=None, desc=None, page=60):
    items = sec_items(sec) + (extra_items or [])
    head = pagehead(lang, [(eyebrow, None)], eyebrow, h1, lead, photo, alt)
    main = head + (intro or '') + band(listing(lang, items, subs_of(sec), page=page)) + (after or '')
    return (title or h1) + ' | Vilafranca Sí', desc or lead, main, key

def dormir(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band(f'<p class="ssi-more"><a href="{U("vino", lang)}">' + T_('¿Buscas dormir entre viñas? Mira también las bodegas con alojamiento →', 'Busques dormir entre vinyes? Mira també els cellers amb allotjament →', 'Want to sleep among the vines? See wineries with rooms too →') + '</a></p>' +
        '<div class="vf-prose"><p>' + T_('Vilafranca tiene pocos hoteles, casi todos a un paseo del centro y de la estación, y muchas casas rurales y masías en los pueblos de alrededor. En Festa Major (finales de agosto), Fira del Gall (diciembre) y en vendimia conviene reservar con antelación. Todos los alojamientos turísticos en Cataluña deben mostrar su número de registro (HUT, HB, PB…).',
        'Vilafranca té pocs hotels, gairebé tots a tocar del centre i de l\'estació, i moltes cases rurals i masies als pobles del voltant. Per Festa Major (finals d\'agost), Fira del Gall (desembre) i durant la verema convé reservar amb antelació. Tots els allotjaments turístics a Catalunya han de mostrar el número de registre (HUT, HB, PB…).',
        'Vilafranca has only a handful of hotels, nearly all within walking distance of the centre and the station, plus plenty of rural houses and farmhouses in the surrounding villages. Book ahead for the Festa Major (late August), the Fira del Gall (December) and harvest time. Every tourist accommodation in Catalonia must display its registration number (HUT, HB, PB…).') + '</p></div>')
    return seccion(lang, 'dormir', 'dormir', T_('Dormir', 'Dormir', 'Stay'), T_('Dónde dormir en Vilafranca del Penedès', 'On dormir a Vilafranca del Penedès', 'Where to stay in Vilafranca del Penedès'),
        T_('Hoteles en el centro, pensiones y turismo rural entre viñedos. Datos comprobados en Google Maps en diciembre de 2026.', 'Hotels al centre, pensions i turisme rural entre vinyes. Dades comprovades a Google Maps el desembre de 2026.', 'Central hotels, guest houses and rural stays among the vineyards. Details checked on Google Maps in December 2026.'),
        'u-hotel', T_('Habitación de hotel', 'Habitació d\'hotel', 'Hotel room'), intro=intro)

def comer(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band(f'<p class="ssi-more ssi-more--night"><a href="{U("vino", lang)}">' + T_('¿Buscas vinos y cava? Ver Vino y cava →', 'Busques vins i cava? Veure Vi i cava →', 'Looking for wine and cava? See Wine & cava →') + '</a></p>' +
        h2(T_('Qué comer en el Penedès', 'Què menjar al Penedès', 'What to eat in the Penedès')) +
        tiles([(T_('Navidad', 'Nadal', 'Christmas'), T_('Gall del Penedès', 'Gall del Penedès', 'Penedès rooster'), None, T_('El gallo de plumaje rojizo y cresta grande, criado al aire libre, protagonista de la Fira del Gall antes de Navidad.', 'El gall de plomatge rogenc i cresta grossa, criat a l\'aire lliure, protagonista de la Fira del Gall abans de Nadal.', 'A free-range rooster with reddish plumage and a large comb, the star of the Fira del Gall just before Christmas.')),
               (T_('Invierno', 'Hivern', 'Winter'), 'Xató', None, T_('Ensalada de escarola con bacalao, anchoas y aceitunas, aliñada con una salsa de almendras, avellanas y ñora. Típica del Penedès y el Garraf.', 'Amanida d\'escarola amb bacallà, anxoves i olives, amanida amb una salsa d\'ametlla, avellana i nyora. Típica del Penedès i el Garraf.', 'Endive salad with salt cod, anchovies and olives, dressed with an almond, hazelnut and dried-pepper sauce. Typical of the Penedès and Garraf.')),
               (T_('Siempre', 'Sempre', 'All year'), T_('Vermut y cava', 'Vermut i cava', 'Vermouth and cava'), None, T_('El aperitivo del sábado tras el mercado, con una copa de cava o un vermut de la zona.', 'L\'aperitiu del dissabte després del mercat, amb una copa de cava o un vermut de la zona.', 'The Saturday aperitif after the market, with a glass of cava or a local vermouth.')),
               (T_('Dulce', 'Dolç', 'Sweet'), T_('Coca de recapte y mató', 'Coca de recapte i mató', 'Coca de recapte and mató'), None, T_('Coca salada con escalivada y requesón fresco con miel: los encontrarás en hornos y en el mercado.', 'Coca salada amb escalivada i mató amb mel: els trobaràs als forns i al mercat.', 'A savoury flatbread with roasted vegetables, and fresh curd cheese with honey, both easy to find at bakeries and the market.'))], four=True))
    return seccion(lang, 'comer', 'comer', T_('Comer y beber', 'Menjar i beure', 'Eat & drink'), T_('Comer y beber en Vilafranca', 'Menjar i beure a Vilafranca', 'Eating and drinking in Vilafranca'),
        T_('Cocina catalana y de mercado, tapas y vermut, cafés y bares. Elige un tipo para afinar la búsqueda.', 'Cuina catalana i de mercat, tapes i vermut, cafès i bars. Tria un tipus per afinar la cerca.', 'Catalan and market cooking, tapas and vermouth, cafés and bars. Pick a type to narrow your search.'),
        'f-mercatnadal', T_('Mercado navideño en la plaça Jaume I', 'Mercat de Nadal a la plaça Jaume I', 'Christmas market on Plaça Jaume I'), intro=intro)

def vino(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    eno = band(tiles([(T_('Guía', 'Guia', 'Guide'), T_('Enoturismo en el Penedès', 'Enoturisme al Penedès', 'Penedès wine tourism'), U('enoturismo', lang),
                       T_('Bodegas visitables, catas, rutas, idiomas, transporte, restaurantes y alojamientos entre viñas: 15 páginas para organizar tu visita.',
                          'Cellers visitables, tastos, rutes, idiomes, transport, restaurants i allotjaments entre vinyes: 15 pàgines per organitzar la visita.',
                          'Wineries to visit, tastings, routes, languages, transport, restaurants and vineyard stays: 15 pages to plan your trip.'))]), soft=True)
    intro = eno + band('<div class="vf-prose"><p>' + T_('Vilafranca es la capital de la DO Penedès y está a diez minutos de Sant Sadurní d\'Anoia, capital del cava. La comarca vive de la viña desde hace siglos: xarel·lo, macabeu y parellada son las uvas blancas de siempre, y hoy muchas bodegas trabajan en ecológico. Aquí tienes bodegas y cavas que reciben visitas, y vinotecas para comprar o tomar una copa en la ciudad.',
        'Vilafranca és la capital de la DO Penedès i és a deu minuts de Sant Sadurní d\'Anoia, capital del cava. La comarca viu de la vinya des de fa segles: xarel·lo, macabeu i parellada són els raïms blancs de sempre, i avui molts cellers treballen en ecològic. Aquí tens cellers i caves que reben visites, i vinateries per comprar o fer una copa a la ciutat.',
        'Vilafranca is the capital of the Penedès wine region and ten minutes from Sant Sadurní d\'Anoia, the home of cava. The area has lived off the vine for centuries: xarel·lo, macabeu and parellada are the classic white grapes, and many wineries now farm organically. Here are wineries and cava houses that welcome visitors, plus wine shops and bars in town.') + '</p></div>' +
        figs(lang, [('f-vinyestardor', T_('Viñas en otoño', 'Vinyes a la tardor', 'Vineyards in autumn'), T_('Viñas en otoño, Alt Penedès', 'Vinyes a la tardor, Alt Penedès', 'Autumn vineyards, Alt Penedès')),
                    ('f-vinyesprim', T_('Viñas en primavera', 'Vinyes a la primavera', 'Vineyards in spring'), T_('El Penedès en primavera', 'El Penedès a la primavera', 'The Penedès in spring')),
                    ('f-amfores', T_('Ánforas en el Vinseum', 'Àmfores al Vinseum', 'Amphorae at the Vinseum'), T_('Ánforas del Vinseum', 'Àmfores del Vinseum', 'Amphorae at the Vinseum'))]) +
        h2(T_('Consejos para visitar bodegas', 'Consells per visitar cellers', 'Tips for visiting wineries')) +
        tiles([(T_('Reserva', 'Reserva', 'Book'), T_('Casi siempre con cita', 'Gairebé sempre amb cita', 'Almost always by appointment'), None, T_('La mayoría de visitas y catas se reservan en la web de la bodega; los fines de semana se llenan.', 'La majoria de visites i tastos es reserven al web del celler; els caps de setmana s\'omplen.', 'Most tours and tastings are booked on the winery\'s website, and weekends fill up.')),
               (T_('Moverse', 'Moure\'s', 'Getting around'), T_('Sin coche, también', 'Sense cotxe, també', 'No car? No problem'), None, T_('El tren R4 para en Sant Sadurní, Lavern, La Granada y Vilafranca. Hay rutas en bici eléctrica y visitas con transporte.', 'El tren R4 para a Sant Sadurní, Lavern, La Granada i Vilafranca. Hi ha rutes en bici elèctrica i visites amb transport.', 'The R4 train stops at Sant Sadurní, Lavern, La Granada and Vilafranca, and there are e-bike routes and tours with transport.')),
               (T_('Temporada', 'Temporada', 'Season'), T_('La vendimia', 'La verema', 'Harvest'), None, T_('De agosto a octubre muchas bodegas organizan actividades de vendimia; el resto del año, catas y maridajes.', 'D\'agost a octubre molts cellers organitzen activitats de verema; la resta de l\'any, tastos i maridatges.', 'From August to October many wineries run harvest activities; the rest of the year, tastings and food pairings.')),
               (T_('Responsable', 'Responsable', 'Responsibly'), T_('Si conduces, no bebas', 'Si condueixes, no beguis', 'Don\'t drink and drive'), None, T_('Usa la escupidera en las catas o elige a alguien que conduzca.', 'Fes servir l\'escopidora als tastos o tria algú que condueixi.', 'Use the spittoon at tastings or choose a designated driver.'))], four=True))
    return seccion(lang, 'vino', 'vino', T_('Vino y cava', 'Vi i cava', 'Wine & cava'), T_('Vino y cava en Vilafranca y el Penedès', 'Vi i cava a Vilafranca i el Penedès', 'Wine and cava in Vilafranca and the Penedès'),
        T_('Bodegas y caves que se pueden visitar, enoturismo, vinotecas y bares de vino.', 'Cellers i caves que es poden visitar, enoturisme, vinateries i bars de vins.', 'Wineries and cava houses you can visit, wine tourism, wine shops and wine bars.'),
        'vinyes', T_('Campos y viñas de Vilafranca del Penedès', 'Camps i vinyes de Vilafranca del Penedès', 'Fields and vineyards around Vilafranca del Penedès'), intro=intro + __import__('wwp').box(lang))

def comprar(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band(tiles([
        (T_('Sábados', 'Dissabtes', 'Saturdays'), T_('El mercado de los sábados', 'El mercat dels dissabtes', 'The Saturday market'), U('mercado', lang), T_('Uno de los mercados al aire libre más grandes de Cataluña, por las plazas y calles del centro.', 'Un dels mercats a l\'aire lliure més grans de Catalunya, per les places i carrers del centre.', 'One of the largest open-air markets in Catalonia, spread across the squares and streets of the centre.')),
        (T_('Comercio', 'Comerç', 'Shopping'), T_('Calles comerciales', 'Carrers comercials', 'Shopping streets'), None, T_('Carrer de la Parellada, carrer Sant Joan, carrer del General Cortijo y las Ramblas concentran el comercio de proximidad.', 'El carrer de la Parellada, el carrer Sant Joan, el carrer del General Cortijo i les Rambles concentren el comerç de proximitat.', 'Carrer de la Parellada, Carrer Sant Joan, Carrer del General Cortijo and the Ramblas are the main high streets.')),
        (T_('Coche', 'Cotxe', 'Car'), T_('Dónde aparcar', 'On aparcar', 'Parking'), U('aparcar', lang), T_('Aparcamientos públicos y de pago cerca del centro.', 'Aparcaments públics i de pagament a prop del centre.', 'Public and paid car parks near the centre.')),
        (T_('Salud', 'Salut', 'Health'), T_('Farmacias, dentistas y más', 'Farmàcies, dentistes i més', 'Pharmacies, dentists and more'), U('salud', lang), T_('Los servicios sanitarios tienen su propia sección.', 'Els serveis sanitaris tenen la seva pròpia secció.', 'Health services have their own section.'))], four=True))
    return seccion(lang, 'comprar', 'comprar', T_('Comprar y servicios', 'Comprar i serveis', 'Shopping & services'), T_('Comprar y servicios en Vilafranca', 'Comprar i serveis a Vilafranca', 'Shopping and services in Vilafranca'),
        T_('Mercados, alimentación, moda, hogar, belleza, deporte, academias, profesionales, inmobiliarias y talleres.', 'Mercats, alimentació, moda, llar, bellesa, esport, acadèmies, professionals, immobiliàries i tallers.', 'Markets, food shops, fashion, home, beauty, sport, schools, professionals, estate agents and garages.'),
        'f-rambla', T_('Rambla de Sant Francesc en Navidad', 'Rambla de Sant Francesc per Nadal', 'Rambla de Sant Francesc at Christmas'), intro=intro, page=60)
