# Secciones principales: Visitar, Dormir, Comer y beber, Playas y ocio, Tiendas y negocios
from fichas import *  # noqa

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]

# ---------------- VISITAR ----------------
def visitar(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    head = pagehead(lang, [(T_('Visitar', 'Visitar', 'Visit'), None)], T_('Visitar', 'Visitar', 'Visit'),
        T_('Qué ver en Salou', 'Què veure a Salou', 'What to see in Salou'),
        T_('Playas de arena fina, un paseo marítimo con chalets de los años veinte, una torre contra piratas del siglo XVI, calas escondidas en el Cap de Salou y, a un paso, PortAventura. Y al lado, Vila-seca y La Pineda.',
           'Platges de sorra fina, un passeig marítim amb xalets dels anys vint, una torre contra pirates del segle XVI, cales amagades al Cap de Salou i, a tocar, PortAventura. I al costat, Vila-seca i la Pineda.',
           'Fine-sand beaches, a seafront promenade lined with 1920s villas, a 16th-century tower built against pirates, hidden coves on Cap de Salou and, right next door, PortAventura. Plus Vila-seca and La Pineda.'),
        'passeig', T_('Passeig Jaume I de Salou', 'Passeig Jaume I de Salou', 'Passeig Jaume I, Salou'),
        chips=[(T_('Imprescindibles', 'Imprescindibles', 'Must-sees'), '#imprescindibles'), (T_('Ruta a pie', 'Ruta a peu', 'Walking route'), '#ruta'),
               (T_('Fiestas', 'Festes', 'Festivals'), '#fiestas'), (T_('Vila-seca y La Pineda', 'Vila-seca i la Pineda', 'Vila-seca & La Pineda'), '#vilaseca'),
               (T_('Alrededores', 'Voltants', 'Nearby'), '#alrededores'), (T_('Información turística', 'Informació turística', 'Tourist information'), '#info')])
    from content4 import sight_cards
    imp = band(h2(T_('Imprescindibles: una ficha completa para cada lugar', 'Imprescindibles: una fitxa completa per a cada lloc', 'Must-sees: a full guide to each place'), 'imprescindibles') + sight_cards(lang, area='visitar'))
    ruta = band(h2(T_('Una ruta a pie de punta a punta (3 horas)', 'Una ruta a peu de punta a punta (3 hores)', 'A walk from end to end (3 hours)'), 'ruta') +
        '<ol class="vf-tl">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in [
            (T_('Torre Vella', 'Torre Vella', 'Torre Vella'), T_('Empieza en el núcleo antiguo, junto a la torre de 1530 y la iglesia de Santa Maria del Mar.', 'Comença al nucli antic, al costat de la torre del 1530 i l\'església de Santa Maria del Mar.', 'Start in the old core, by the 1530 tower and the church of Santa Maria del Mar.')),
            (T_('Port esportiu', 'Port esportiu', 'Marina'), T_('Baja al puerto deportivo y al espigón, con vistas a toda la bahía.', 'Baixa al port esportiu i a l\'espigó, amb vistes a tota la badia.', 'Walk down to the marina and the breakwater for views across the bay.')),
            (T_('Passeig Jaume I', 'Passeig Jaume I', 'Passeig Jaume I'), T_('Recorre el paseo entre palmeras: monumento a Jaume I y chalets de Domènec Sugrañes.', 'Recorre el passeig entre palmeres: monument a Jaume I i xalets de Domènec Sugrañes.', 'Stroll the palm-lined promenade: the Jaume I monument and Domènec Sugrañes\'s villas.')),
            (T_('Font Lluminosa', 'Font Lluminosa', 'Font Lluminosa'), T_('Si es temporada y ya anochece, quédate al espectáculo de agua, luz y música.', 'Si és temporada i ja es fa fosc, queda\'t a l\'espectacle d\'aigua, llum i música.', 'In season, after dark, stay for the water, light and music show.')),
            (T_('Platja dels Capellans', 'Platja dels Capellans', 'Capellans beach'), T_('Al final del paseo empieza el Camí de Ronda.', 'Al final del passeig comença el Camí de Ronda.', 'The Camí de Ronda starts at the end of the promenade.')),
            (T_('Cala dels Llenguadets y Platja Llarga', 'Cala dels Llenguadets i Platja Llarga', 'Cala dels Llenguadets and Platja Llarga'), T_('Calas entre rocas y pinos; buen sitio para un baño.', 'Cales entre roques i pins; bon lloc per a un bany.', 'Coves among rocks and pines, good for a swim.')),
            (T_('Cala Crancs y el faro', 'Cala Crancs i el far', 'Cala Crancs and the lighthouse'), T_('Termina en la cala más fotografiada de Salou, cerca del faro de 1858.', 'Acaba a la cala més fotografiada de Salou, a prop del far del 1858.', 'Finish at Salou\'s most photographed cove, near the 1858 lighthouse.')),
        ]) + '</ol>')
    fiestas = band(h2(T_('Fiestas de Salou', 'Festes de Salou', 'Salou\'s festivals'), 'fiestas') +
        f'<div class="vf-prose"><p>{T_("Salou celebra dos fiestas mayores: en invierno, el Cós Blanc, a primeros de febrero, una gran rúa de carnaval en la que todo el mundo viste de blanco; en verano, las Nits Daurades, la semana del 15 de agosto, con conciertos, fuegos y actividades en la playa. En septiembre se recuerda a Jaume I y su partida hacia Mallorca, y el 30 de octubre se celebra la Festa de la Segregació, el día en que Salou se convirtió en municipio en 1989.", "Salou celebra dues festes majors: a l’hivern, el Cós Blanc, a primers de febrer, una gran rua de carnaval en què tothom vesteix de blanc; a l’estiu, les Nits Daurades, la setmana del 15 d’agost, amb concerts, focs i activitats a la platja. Al setembre es recorda Jaume I i la seva partida cap a Mallorca, i el 30 d’octubre se celebra la Festa de la Segregació, el dia que Salou es va convertir en municipi el 1989.", "Salou has two main festivals: in winter, the Cós Blanc in early February, a big carnival parade where everyone dresses in white; in summer, the Nits Daurades in the week of 15 August, with concerts, fireworks and beach activities. In September the town remembers Jaume I and his departure for Majorca, and on 30 October it celebrates the Festa de la Segregació, the day Salou became a municipality in 1989.")}</p></div>' +
        more_link(T_('Ver la agenda del año', 'Veure l\'agenda de l\'any', 'See the year\'s calendar'), U('agenda', lang)))
    vs = band(h2(T_('Vila-seca y La Pineda, al lado', 'Vila-seca i la Pineda, al costat', 'Vila-seca and La Pineda, next door'), 'vilaseca') +
        f'<p>{T_("Salou fue parte de Vila-seca hasta 1989. Hoy son dos municipios, pero se viven como uno: el castillo y el casco antiguo de Vila-seca, las playas de La Pineda y Aquopolis están a diez minutos.", "Salou va ser part de Vila-seca fins al 1989. Avui són dos municipis, però es viuen com un de sol: el castell i el nucli antic de Vila-seca, les platges de la Pineda i Aquopolis són a deu minuts.", "Salou was part of Vila-seca until 1989. Today they are two municipalities, but they work as one: Vila-seca\'s castle and old quarter, La Pineda\'s beaches and Aquopolis are ten minutes away.")}</p>' +
        sight_cards(lang, area='vilaseca') + more_link(T_('Toda la sección Vila-seca y La Pineda', 'Tota la secció Vila-seca i la Pineda', 'The full Vila-seca & La Pineda section'), U('vilaseca', lang)), soft=True)
    alr = band(h2(T_('Alrededores', 'Voltants', 'Nearby'), 'alrededores') + sights(lang, [
        ('tarraco', T_('Tarragona romana', 'Tarragona romana', 'Roman Tarragona'), T_('A unos 12 km', 'A uns 12 km', 'About 12 km away'),
         T_('El anfiteatro frente al mar, el circo, las murallas y la catedral de Tarraco, Patrimonio Mundial de la UNESCO desde 2000. Se llega en tren o en bus en 20 minutos.', 'L\'amfiteatre davant del mar, el circ, les muralles i la catedral de Tàrraco, Patrimoni Mundial de la UNESCO des del 2000. S\'hi arriba amb tren o bus en 20 minuts.', 'The seafront amphitheatre, the circus, the walls and the cathedral of Tarraco, a UNESCO World Heritage Site since 2000, 20 minutes away by train or bus.'), None),
        ('reus', T_('Reus modernista', 'Reus modernista', 'Modernista Reus'), T_('A unos 10 km', 'A uns 10 km', 'About 10 km away'),
         T_('La ciudad natal de Gaudí, con la Casa Navàs, el Gaudí Centre y una de las rutas modernistas más ricas de Cataluña. Antiguamente, su puerto era Salou.', 'La ciutat natal de Gaudí, amb la Casa Navàs, el Gaudí Centre i una de les rutes modernistes més riques de Catalunya. Antigament, el seu port era Salou.', 'Gaudí\'s home town, with Casa Navàs, the Gaudí Centre and one of Catalonia\'s richest Modernista routes. Historically, Salou was its port.'), None),
        ('cambrils', T_('Cambrils y su puerto', 'Cambrils i el seu port', 'Cambrils and its harbour'), T_('A unos 6 km', 'A uns 6 km', 'About 6 km away'),
         T_('Puerto pesquero con fama gastronómica: arroces, pescado de lonja y paseo marítimo. Se llega en bici por el paseo de la costa.', 'Port pesquer amb fama gastronòmica: arrossos, peix de llotja i passeig marítim. S\'hi arriba en bici pel passeig de la costa.', 'A fishing harbour famous for its food: rice dishes, fresh fish and a seafront promenade. You can cycle there along the coast.'), None),
    ]))
    inf = band(h2(T_('Información turística', 'Informació turística', 'Tourist information'), 'info') + info([
        (T_('Oficina de Turismo de Salou', 'Oficina de Turisme de Salou', 'Salou Tourist Office'), 'Passeig de Jaume I, 4 · <a href="tel:+34977350102">977 35 01 02</a>',
         T_('Planos, información de playas, actividades y fiestas. Horario ampliado en verano.', 'Plànols, informació de platges, activitats i festes. Horari ampliat a l\'estiu.', 'Maps, beach information, activities and festivals. Longer opening hours in summer.'),
         '<a href="https://www.visitsalou.eu" rel="noopener">visitsalou.eu ↗</a>'),
        (T_('Turismo de Vila-seca y La Pineda', 'Turisme de Vila-seca i la Pineda', 'Vila-seca & La Pineda Tourism'), T_('Ajuntament de Vila-seca', 'Ajuntament de Vila-seca', 'Vila-seca town council'),
         T_('Información de La Pineda, el castillo, rutas y agenda de Vila-seca.', 'Informació de la Pineda, el castell, rutes i agenda de Vila-seca.', 'Information on La Pineda, the castle, routes and events in Vila-seca.'),
         '<a href="https://www.vila-seca.cat" rel="noopener">vila-seca.cat ↗</a>'),
    ]) + h2(T_('Museos, espacios culturales y servicios municipales', 'Museus, espais culturals i serveis municipals', 'Museums, cultural venues and town services')) +
        listing(lang, sec_items('visitar'), None, cta=False, show_zone=False), soft=True)
    main = head + imp + ruta + fiestas + vs + alr + inf
    return (T_('Qué ver en Salou · Visitar', 'Què veure a Salou · Visitar', 'What to see in Salou · Visit') + ' | Salou Sí',
            T_('Passeig Jaume I, Font Lluminosa, Torre Vella, Camí de Ronda y calas, faro, playas, PortAventura, Vila-seca y La Pineda: qué ver en Salou.', 'Passeig Jaume I, Font Lluminosa, Torre Vella, Camí de Ronda i cales, far, platges, PortAventura, Vila-seca i la Pineda: què veure a Salou.', 'Passeig Jaume I, Font Lluminosa, Torre Vella, the Camí de Ronda and coves, lighthouse, beaches, PortAventura, Vila-seca and La Pineda: what to see in Salou.'),
            main, 'visitar')

# ---------------- secciones con listado ----------------
def seccion(lang, key, sec, eyebrow, h1, lead, photo, alt, intro='', after='', extra_items=None, title=None, desc=None, page=60):
    items = sec_items(sec) + (extra_items or [])
    head = pagehead(lang, [(eyebrow, None)], eyebrow, h1, lead, photo, alt)
    main = head + (intro or '') + band(listing(lang, items, subs_of(sec), page=page)) + (after or '')
    return (title or h1) + ' | Salou Sí', desc or lead, main, key

def vsnote(lang, what):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    return (f'<p class="ssi-more"><a href="{U("vilaseca", lang)}">' + T_(f'Incluye {what[0]} de Vila-seca y La Pineda: usa el filtro de zona o ve a su sección →', f'Inclou {what[1]} de Vila-seca i la Pineda: fes servir el filtre de zona o ves a la seva secció →', f'Includes {what[2]} in Vila-seca and La Pineda: use the area filter or visit their section →') + '</a></p>')

def dormir(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band(vsnote(lang, ('hoteles', 'hotels', 'hotels')) +
        '<div class="vf-prose"><p>' + T_('Salou es una de las capitales hoteleras del Mediterráneo: grandes hoteles junto a la playa, apartamentos turísticos, campings y los hoteles temáticos de PortAventura. Muchos cierran entre noviembre y marzo, así que fuera de temporada conviene comprobar que estén abiertos. En julio, agosto y en Semana Santa, reserva con antelación. Todo alojamiento turístico en Cataluña debe mostrar su número de registro (HUT, HG…) y cobra la tasa turística por persona y noche.',
        'Salou és una de les capitals hoteleres de la Mediterrània: grans hotels a primera línia, apartaments turístics, càmpings i els hotels temàtics de PortAventura. Molts tanquen entre novembre i març, així que fora de temporada convé comprovar que siguin oberts. Al juliol, a l\'agost i per Setmana Santa, reserva amb antelació. Tot allotjament turístic a Catalunya ha de mostrar el número de registre (HUT, HG…) i cobra la taxa turística per persona i nit.',
        'Salou is one of the Mediterranean\'s great hotel towns: big beachfront hotels, holiday apartments, campsites and PortAventura\'s themed hotels. Many close between November and March, so check before travelling out of season. Book ahead for July, August and Easter. Every tourist accommodation in Catalonia must display its registration number (HUT, HG…) and charges the tourist tax per person per night.') + '</p></div>')
    return seccion(lang, 'dormir', 'dormir', T_('Dormir', 'Dormir', 'Stay'), T_('Dónde dormir en Salou, Vila-seca y La Pineda', 'On dormir a Salou, Vila-seca i la Pineda', 'Where to stay in Salou, Vila-seca and La Pineda'),
        T_('Hoteles de playa, apartamentos, campings y los hoteles de PortAventura. Datos comprobados en Google Maps en diciembre de 2026.', 'Hotels de platja, apartaments, càmpings i els hotels de PortAventura. Dades comprovades a Google Maps el desembre de 2026.', 'Beach hotels, apartments, campsites and PortAventura\'s hotels. Details checked on Google Maps in December 2026.'),
        'llevant', T_('Platja de Llevant y hoteles de Salou', 'Platja de Llevant i hotels de Salou', 'Llevant beach and Salou\'s hotels'), intro=intro)

def comer(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band(vsnote(lang, ('restaurantes', 'restaurants', 'restaurants')) +
        h2(T_('Qué comer en la Costa Daurada', 'Què menjar a la Costa Daurada', 'What to eat on the Costa Daurada')) +
        tiles([(T_('Mar', 'Mar', 'Sea'), T_('Arroces y fideuà', 'Arrossos i fideuà', 'Rice dishes and fideuà'), None, T_('Arroz negro, arroz a banda, paella marinera y fideuà con alioli: la base de cualquier comida frente al mar.', 'Arròs negre, arròs a banda, paella marinera i fideuà amb allioli: la base de qualsevol dinar davant del mar.', 'Black rice, arroz a banda, seafood paella and fideuà with aioli: the basis of any seaside lunch.')),
               (T_('Invierno', 'Hivern', 'Winter'), T_('Calçots y romesco', 'Calçots i romesco', 'Calçots and romesco'), None, T_('De enero a marzo, las calçotadas con salsa romesco son tradición en todo el Camp de Tarragona.', 'De gener a març, les calçotades amb salsa romesco són tradició a tot el Camp de Tarragona.', 'From January to March, calçotadas (grilled spring onions) with romesco sauce are a Camp de Tarragona tradition.')),
               (T_('Producto', 'Producte', 'Produce'), T_('Avellanas y aceite', 'Avellanes i oli', 'Hazelnuts and olive oil'), None, T_('Avellana de Reus y aceite de oliva de la DOP Siurana, en postres, salsas y tostadas.', 'Avellana de Reus i oli d\'oliva de la DOP Siurana, en postres, salses i torrades.', 'Reus hazelnuts and Siurana PDO olive oil, in desserts, sauces and toast.')),
               (T_('Para beber', 'Per beure', 'To drink'), T_('Vermut de Reus y vinos de la zona', 'Vermut de Reus i vins de la zona', 'Reus vermouth and local wines'), None, T_('Reus es la capital del vermut; muy cerca están el Priorat, Montsant y la DO Tarragona.', 'Reus és la capital del vermut; molt a prop hi ha el Priorat, Montsant i la DO Tarragona.', 'Reus is the capital of vermouth, with the Priorat, Montsant and Tarragona wine regions close by.'))], four=True))
    return seccion(lang, 'comer', 'comer', T_('Comer y beber', 'Menjar i beure', 'Eat & drink'), T_('Comer y beber en Salou', 'Menjar i beure a Salou', 'Eating and drinking in Salou'),
        T_('Arroces frente al mar, cocina mediterránea, tapas, pizzerías, cafés y bares de copas. Elige un tipo para afinar la búsqueda.', 'Arrossos davant del mar, cuina mediterrània, tapes, pizzeries, cafès i bars de copes. Tria un tipus per afinar la cerca.', 'Seaside rice dishes, Mediterranean cooking, tapas, pizzerias, cafés and cocktail bars. Pick a type to narrow your search.'),
        'capellans', T_('Platja dels Capellans', 'Platja dels Capellans', 'Capellans beach'), intro=intro)

def vino(lang):
    """Playas y ocio (la clave interna 'vino' se mantiene por compatibilidad)"""
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band('<div class="vf-prose"><p>' + T_('Salou vive del mar y del ocio: cinco playas urbanas y una docena de calas, el puerto deportivo con excursiones en barco, motos de agua y paddle surf, y a dos pasos PortAventura World, Aquopolis, karts, parques de aventura y bolera. Aquí tienes todas las empresas de ocio y náutica del directorio.',
        'Salou viu del mar i de l\'oci: cinc platges urbanes i una dotzena de cales, el port esportiu amb excursions en vaixell, motos d\'aigua i pàdel surf, i a tocar PortAventura World, Aquopolis, karts, parcs d\'aventura i bitlles. Aquí tens totes les empreses d\'oci i nàutica del directori.',
        'Salou lives off the sea and leisure: five town beaches and a dozen coves, a marina with boat trips, jet skis and paddleboarding, and right next door PortAventura World, Aquopolis, go-karts, adventure parks and bowling. Here are all the leisure and water-sports businesses in the directory.') + '</p></div>' +
        figs(lang, [('llarga', 'Platja Llarga', 'Platja Llarga'), ('crancs', 'Cala Crancs', 'Cala Crancs'), ('portaventura', 'PortAventura Park', 'PortAventura Park')]) +
        h2(T_('Las playas, de oeste a este', 'Les platges, d\'oest a est', 'The beaches, west to east'), 'playas') +
        tiles([('Ponent', T_('Platja de Ponent', 'Platja de Ponent', 'Ponent beach'), None, T_('Alrededor de 1 km hasta Cambrils, junto al paseo de Miramar. Tranquila y familiar.', 'Al voltant d\'1 km fins a Cambrils, al costat del passeig de Miramar. Tranquil·la i familiar.', 'About 1 km to Cambrils along the Miramar promenade. Calm and family-friendly.')),
               ('Llevant', T_('Platja de Llevant', 'Platja de Llevant', 'Llevant beach'), None, T_('La playa del centro, frente al Passeig Jaume I, con todos los servicios y deportes náuticos.', 'La platja del centre, davant del Passeig Jaume I, amb tots els serveis i esports nàutics.', 'The town-centre beach in front of Passeig Jaume I, with every facility and water sports.')),
               ('Capellans', T_('Capellans y Llenguadets', 'Capellans i Llenguadets', 'Capellans & Llenguadets'), None, T_('Playa pequeña entre hoteles y, al lado, una cala recogida entre rocas.', 'Platja petita entre hotels i, al costat, una cala recollida entre roques.', 'A small beach between hotels and, next to it, a sheltered rocky cove.')),
               ('Cap Salou', T_('Platja Llarga y calas', 'Platja Llarga i cales', 'Platja Llarga & the coves'), None, T_('Pinos, agua transparente y las calas del cabo: Crancs, Font, Penya Tallada, Vinya.', 'Pins, aigua transparent i les cales del cap: Crancs, Font, Penya Tallada, Vinya.', 'Pines, clear water and the cape\'s coves: Crancs, Font, Penya Tallada, Vinya.'))], four=True) +
        more_link(T_('Ficha completa de las playas', 'Fitxa completa de les platges', 'Full beach guide'), U('visitar', lang) + L_slug('playas', lang)))
    return seccion(lang, 'vino', 'vino', T_('Playas y ocio', 'Platges i lleure', 'Beaches & fun'), T_('Playas, mar y ocio en Salou', 'Platges, mar i lleure a Salou', 'Beaches, sea and fun in Salou'),
        T_('Playas y calas, barcos y deportes náuticos, PortAventura, parques acuáticos y actividades para toda la familia.', 'Platges i cales, vaixells i esports nàutics, PortAventura, parcs aquàtics i activitats per a tota la família.', 'Beaches and coves, boats and water sports, PortAventura, water parks and activities for the whole family.'),
        'crancs', T_('Cala Crancs, en el Cap de Salou', 'Cala Crancs, al Cap de Salou', 'Cala Crancs on Cap de Salou'), intro=intro)

def L_slug(key, lang):
    from sights import SIGHTS
    s = next(x for x in SIGHTS if x['key'] == key)
    return s['slug'][LI[lang]] + '/'

def comprar(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    intro = band(tiles([
        (T_('Mercados', 'Mercats', 'Markets'), T_('Mercados municipales y semanales', 'Mercats municipals i setmanals', 'Covered and weekly markets'), U('mercado', lang), T_('El Mercat Municipal de Salou, el de Vila-seca y los mercadillos semanales.', 'El Mercat Municipal de Salou, el de Vila-seca i els mercats setmanals.', 'Salou\'s and Vila-seca\'s covered markets and the weekly street markets.')),
        (T_('Comercio', 'Comerç', 'Shopping'), T_('Calles comerciales', 'Carrers comercials', 'Shopping streets'), None, T_('Carrer de Barcelona, carrer Major, la zona del Passeig Jaume I y, en Vila-seca, el centro comercial Port Halley junto a PortAventura.', 'Carrer de Barcelona, carrer Major, la zona del Passeig Jaume I i, a Vila-seca, el centre comercial Port Halley al costat de PortAventura.', 'Carrer de Barcelona, Carrer Major, the Passeig Jaume I area and, in Vila-seca, the Port Halley shopping centre by PortAventura.')),
        (T_('Coche', 'Cotxe', 'Car'), T_('Dónde aparcar', 'On aparcar', 'Parking'), U('aparcar', lang), T_('Zona azul, aparcamientos y consejos para verano.', 'Zona blava, aparcaments i consells per a l\'estiu.', 'Blue zone, car parks and summer tips.')),
        (T_('Salud', 'Salut', 'Health'), T_('Farmacias, dentistas y más', 'Farmàcies, dentistes i més', 'Pharmacies, dentists and more'), U('salud', lang), T_('Los servicios sanitarios tienen su propia sección.', 'Els serveis sanitaris tenen la seva pròpia secció.', 'Health services have their own section.'))], four=True))
    return seccion(lang, 'comprar', 'comprar', T_('Tiendas y negocios', 'Botigues i negocis', 'Shops & businesses'), T_('Tiendas y negocios en Salou', 'Botigues i negocis a Salou', 'Shops and businesses in Salou'),
        T_('Las tiendas y los negocios de Salou, Vila-seca y La Pineda: moda y calzado, joyerías, regalos y souvenirs, supermercados, panaderías, ferreterías y hogar, telefonía, estancos, belleza, gimnasios, academias, inmobiliarias y talleres.', 'Les botigues i els negocis de Salou, Vila-seca i la Pineda: moda i calçat, joieries, regals i records, supermercats, forns, ferreteries i llar, telefonia, estancs, bellesa, gimnasos, acadèmies, immobiliàries i tallers.', 'Shops and businesses in Salou, Vila-seca and La Pineda: fashion and shoes, jewellers, gifts and souvenirs, supermarkets, bakeries, hardware and home, phones, tobacconists, beauty, gyms, schools, estate agents and garages.'),
        'xalet', T_('Chalet del Passeig Jaume I', 'Xalet del Passeig Jaume I', 'Villa on Passeig Jaume I'), intro=intro, page=60)
