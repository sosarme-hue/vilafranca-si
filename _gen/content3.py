# Agenda, historia, directorio, páginas de participación y legales
from content2 import *  # noqa
import agenda_live as AL

EVENTS = [  # (mes es/ca/en, fecha, título, texto, foto)
 (('Enero', 'Gener', 'January'), ('5 de enero', '5 de gener', '5 January'), ('Cabalgatas de Reyes', 'Cavalcades de Reis', 'Three Kings parades'),
  ('Los Reyes llegan a Calafell Poble, a la Platja y, por mar, a Segur de Calafell.', 'Els Reis arriben a Calafell Poble, a la Platja i, per mar, a Segur de Calafell.', 'The Three Kings arrive in Calafell Poble, at the beach and, by sea, in Segur de Calafell.'), 'port2'),
 (('Enero', 'Gener', 'January'), ('Enero', 'Gener', 'January'), ('Els Tres Tombs', 'Els Tres Tombs', 'Els Tres Tombs'),
  ('Desfile de caballos y carruajes en honor de Sant Antoni.', 'Desfilada de cavalls i carruatges en honor de Sant Antoni.', 'Parade of horses and carriages in honour of Sant Antoni.'), None),
 (('Febrero', 'Febrer', 'February'), ('Principios de febrero', 'Principis de febrer', 'Early February'), ('Festa Major de la Candelera', 'Festa Major de la Candelera', 'Candelera Festa Major'),
  ('La fiesta mayor pequeña, en honor de la Mare de Déu de la Cova, con gegants y cultura popular.', 'La festa major petita, en honor de la Mare de Déu de la Cova, amb gegants i cultura popular.', 'The minor festival honouring Our Lady of the Cave, with giants and folk culture.'), 'gegants'),
 (('Febrero', 'Febrer', 'February'), ('Febrero o marzo', 'Febrer o març', 'February or March'), ('Carnaval Xurigué', 'Carnaval Xurigué', 'Xurigué Carnival'),
  ('Rúas y comparsas por Calafell Platja.', 'Rues i comparses per Calafell Platja.', 'Parades and costume troupes through Calafell Platja.'), None),
 (('Marzo', 'Març', 'March'), ('Marzo', 'Març', 'March'), ('Xatonada popular', 'Xatonada popular', 'Communal xató'),
  ('La gran comida popular del xató, el plato del Penedès marítimo.', 'El gran dinar popular del xató, el plat del Penedès marítim.', 'The big communal meal of xató, the signature dish of the coastal Penedès.'), 'xato'),
 (('Abril', 'Abril', 'April'), ('Abril o mayo', 'Abril o maig', 'April or May'), ('Calafell Family Weekend', 'Calafell Family Weekend', 'Calafell Family Weekend'),
  ('Un fin de semana de actividades para familias en la playa y los museos.', 'Un cap de setmana d\'activitats per a famílies a la platja i els museus.', 'A weekend of family activities on the beach and at the museums.'), 'platja'),
 (('Junio', 'Juny', 'June'), ('29 de junio', '29 de juny', '29 June'), ('Festa Major de Sant Pere', 'Festa Major de Sant Pere', 'Sant Pere Festa Major'),
  ('La fiesta mayor de la Platja, con procesión marinera y el homenaje a los pescadores.', 'La festa major de la Platja, amb processó marinera i l\'homenatge als pescadors.', 'The beach festival, with a procession at sea and a tribute to the fishermen.'), 'santpere'),
 (('Julio', 'Juliol', 'July'), ('Julio', 'Juliol', 'July'), ('Festival Terra Ibèrica', 'Festival Terra Ibèrica', 'Terra Ibèrica Festival'),
  ('Recreación histórica en la Ciudadela Ibérica: vida cotidiana, oficios y combates de los iberos.', 'Recreació històrica a la Ciutadella Ibèrica: vida quotidiana, oficis i combats dels ibers.', 'Historical re-enactment at the Iberian Citadel: daily life, crafts and battles of the Iberians.'), 'ciutadella'),
 (('Agosto', 'Agost', 'August'), ('Agosto', 'Agost', 'August'), ('Cantada de havaneres', 'Cantada d\'havaneres', 'Havaneres singing'),
  ('Canciones de taberna marinera y ron cremat junto al mar.', 'Cançons de taverna marinera i rom cremat arran de mar.', 'Sea shanties and flaming rum by the sea.'), 'havaneres'),
 (('Agosto', 'Agost', 'August'), ('Agosto', 'Agost', 'August'), ('Nits al Castell', 'Nits al Castell', 'Nights at the Castle'),
  ('Conciertos y espectáculos nocturnos en el castillo de la Santa Creu.', 'Concerts i espectacles nocturns al castell de la Santa Creu.', 'Night-time concerts and shows at Santa Creu castle.'), 'castell2'),
 (('Septiembre', 'Setembre', 'September'), ('Principios de septiembre', 'Principis de setembre', 'Early September'), ('Mercat Medieval', 'Mercat Medieval', 'Medieval Market'),
  ('Paradas, oficios y espectáculos en las calles del pueblo, al pie del castillo.', 'Parades, oficis i espectacles als carrers del poble, al peu del castell.', 'Stalls, crafts and shows in the village streets below the castle.'), 'carrermajor'),
 (('Septiembre', 'Setembre', 'September'), ('Septiembre', 'Setembre', 'September'), ('Festa Major de la Santa Creu', 'Festa Major de la Santa Creu', 'Santa Creu Festa Major'),
  ('La fiesta mayor de Calafell Poble.', 'La festa major de Calafell Poble.', 'Calafell Poble\'s main festival.'), 'santacreu'),
 (('Septiembre', 'Setembre', 'September'), ('Finales de septiembre', 'Finals de setembre', 'Late September'), ('Festa Major de Sant Miquel de Segur', 'Festa Major de Sant Miquel de Segur', 'Sant Miquel Festa Major, Segur'),
  ('La fiesta mayor de Segur de Calafell.', 'La festa major de Segur de Calafell.', 'Segur de Calafell\'s festival.'), 'santmiquel'),
 (('Diciembre', 'Desembre', 'December'), ('Diciembre', 'Desembre', 'December'), ('Navidad en Calafell', 'Nadal a Calafell', 'Christmas in Calafell'),
  ('Pare Noel en el mercado, el Follet entremaliat en los escaparates, Fem cagar el tió y fiesta de fin de año en la plaça de Catalunya.', 'Pare Noel al mercat, el Follet entremaliat als aparadors, Fem cagar el tió i festa de cap d\'any a la plaça de Catalunya.', 'Father Christmas at the market, the mischievous elf in shop windows, the Tió log and New Year\'s Eve party on Plaça de Catalunya.'), None),
]

def agenda(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    A = T_('Agenda', 'Agenda', 'What\'s on')
    head = pagehead(lang, [(A, None)], A, T_('Agenda de Calafell y Segur', 'Agenda de Calafell i Segur', 'What\'s on in Calafell and Segur'),
        T_('Los próximos actos, actualizados cada lunes desde la agenda oficial del Ayuntamiento, y las grandes citas del año: la Candelera, Sant Pere, el Mercado Medieval, la Santa Creu y Sant Miquel.', 'Els propers actes, actualitzats cada dilluns des de l\'agenda oficial de l\'Ajuntament, i les grans cites de l\'any: la Candelera, Sant Pere, el Mercat Medieval, la Santa Creu i Sant Miquel.', 'Upcoming events, updated every Monday from the town council\'s official listings, plus the big dates of the year: the Candelera, Sant Pere, the Medieval Market, Santa Creu and Sant Miquel.'),
        'havaneres', T_('Cantada de havaneres', 'Cantada d\'havaneres', 'Havaneres singing'))
    cards = ''
    for mo, d, t, p, ph in EVENTS:
        im = img(ph, tr(t, lang)) if ph and has(ph) else ''
        cr = f'<p class="vf-cr">{credit(ph, lang)}</p>' if ph and has(ph) else ''
        cards += f'<article class="vf-evc">{im}<div class="vf-evc__b"><p class="vf-evc__d">{tr(d, lang)}</p><h3>{tr(t, lang)}</h3><p>{tr(p, lang)}</p></div>{cr}</article>'
    fetched, live = AL.load()
    up = ''
    if live:
        up = band(h2(T_('Próximos actos en Calafell', 'Propers actes a Calafell', 'Coming up in Calafell'), 'proximos') + '<p class="vf-src">' + T_('Actualizado cada lunes a partir de la agenda oficial del Ayuntamiento de Calafell y de visit.calafell.cat', 'Actualitzat cada dilluns a partir de l\'agenda oficial de l\'Ajuntament de Calafell i de visit.calafell.cat', 'Updated every Monday from Calafell Town Council\'s official listings and visit.calafell.cat') + f' ({fetched}). ' + T_('Confirma horarios y entradas en el enlace de cada acto.', 'Confirma horaris i entrades a l\'enllaç de cada acte.', 'Check times and tickets at each event link.') + '</p>' + AL.by_month(lang, live[:40]), soft=True)
    b = band(h2(T_('El año en Calafell', 'L\'any a Calafell', 'The year in Calafell')) + f'<div class="vf-ev">{cards}</div>' + '<p class="vf-src">' + T_('Fechas orientativas: confírmalas cada año en calafell.cat.', 'Dates orientatives: confirma-les cada any a calafell.cat.', 'Dates are approximate: check calafell.cat each year.') + '</p>')
    off = band(h2(T_('Agenda oficial', 'Agenda oficial', 'Official listings')) + info([
        (T_('Ajuntament de Calafell', 'Ajuntament de Calafell', 'Calafell town council'), T_('Agenda municipal, programas de fiestas y Nadal.', 'Agenda municipal, programes de festes i Nadal.', 'Municipal events, festival programmes and Christmas.'), '<a href="https://www.calafell.cat/activitats/agenda" rel="noopener">calafell.cat ↗</a>'),
        (T_('Visita Calafell', 'Visita Calafell', 'Visit Calafell'), T_('Visitas guiadas, actividades y eventos para visitantes.', 'Visites guiades, activitats i esdeveniments per a visitants.', 'Guided tours, activities and visitor events.'), '<a href="https://visit.calafell.cat/events/" rel="noopener">visit.calafell.cat ↗</a>'),
        (T_('¿Organizas un acto?', 'Organitzes un acte?', 'Organising an event?'), T_('Envíanoslo y lo publicaremos en la agenda.', 'Envia\'ns-el i el publicarem a l\'agenda.', 'Send it to us and we will add it to the listings.'), f'<a href="{U("voz", lang, "#evento")}">' + T_('Proponer un evento →', 'Proposar un esdeveniment →', 'Suggest an event →') + '</a>')]))
    return (A + ' · ' + T_('fiestas y eventos', 'festes i esdeveniments', 'festivals and events') + ' | Calafell Sí',
            T_('Próximos actos en Calafell y Segur de Calafell, actualizados cada semana, y las fiestas del año: Candelera, Sant Pere, Mercado Medieval, Santa Creu y Sant Miquel.', 'Propers actes a Calafell i Segur de Calafell, actualitzats cada setmana, i les festes de l\'any: Candelera, Sant Pere, Mercat Medieval, Santa Creu i Sant Miquel.', 'Upcoming events in Calafell and Segur de Calafell, updated weekly, plus the year\'s festivals: Candelera, Sant Pere, the Medieval Market, Santa Creu and Sant Miquel.'),
            head + up + b + off, 'agenda')

def historia(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    H = T_('Historia y curiosidades', 'Història i curiositats', 'History & curiosities')
    head = pagehead(lang, [(H, None)], H, T_('Historia de Calafell', 'Història de Calafell', 'History of Calafell'),
        T_('De los neandertales de la Cova Foradada y los iberos de les Toixoneres al castillo de 1037, los pescadores de la Platja y la ciudad jardín de Segur.', 'Dels neandertals de la Cova Foradada i els ibers de les Toixoneres al castell del 1037, els pescadors de la Platja i la ciutat jardí de Segur.', 'From the Neanderthals of Cova Foradada and the Iberians of Les Toixoneres to the 1037 castle, the fishermen of the Platja and the Segur garden city.'),
        'histcastell', T_('El castillo de Calafell en una imagen antigua', 'El castell de Calafell en una imatge antiga', 'Calafell castle in an old photograph'))
    tl = [(T_('Hace 39.000 años', 'Fa 39.000 anys', '39,000 years ago'), T_('Neandertales trabajan una garra de águila en la Cova Foradada.', 'Neandertals treballen una urpa d\'àliga a la Cova Foradada.', 'Neanderthals work an eagle talon at Cova Foradada.')),
          (T_('Hace 22.000 años', 'Fa 22.000 anys', '22,000 years ago'), T_('Cazadores ocupan la Balma de la Graiera.', 'Caçadors ocupen la Balma de la Graiera.', 'Hunters occupy the Balma de la Graiera rock shelter.')),
          (T_('s. VI a. C.', 's. VI aC', '6th c. BC'), T_('Los cosetanos fundan el poblado de les Toixoneres.', 'Els cossetans funden el poblat de les Toixoneres.', 'The Cossetani found the Les Toixoneres settlement.')),
          (T_('Fin s. III a. C.', 'Final s. III aC', 'Late 3rd c. BC'), T_('Abandono del poblado ibérico; llegan los romanos (villa del Vilarenc).', 'Abandonament del poblat ibèric; arriben els romans (vil·la del Vilarenc).', 'The Iberian settlement is abandoned; the Romans arrive (El Vilarenc villa).')),
          ('1037', T_('El conde de Barcelona concede el castillo de Calafell a Bernat Otger.', 'El comte de Barcelona concedeix el castell de Calafell a Bernat Otger.', 'The Count of Barcelona grants Calafell castle to Bernat Otger.')),
          ('1189', T_('Primera mención de la iglesia de la Santa Creu.', 'Primera menció de l\'església de la Santa Creu.', 'First mention of the church of Santa Creu.')),
          ('1238', T_('Primera noticia de la iglesia de Santa Maria y Sant Miquel de Segur.', 'Primera notícia de l\'església de Santa Maria i Sant Miquel de Segur.', 'First record of the church of Santa Maria and Sant Miquel de Segur.')),
          ('1378', T_('El fogatge cuenta solo cuatro hogares en Segur.', 'El fogatjament compta només quatre focs a Segur.', 'The hearth census counts only four households in Segur.')),
          (T_('h. 1640', 'c. 1640', 'c. 1640'), T_('El castillo es destruido en la Guerra dels Segadors; en 1671 está en ruinas.', 'El castell és destruït a la Guerra dels Segadors; el 1671 és en ruïnes.', 'The castle is destroyed in the Reapers\' War; by 1671 it lies in ruins.')),
          (T_('Fin s. XVIII', 'Final s. XVIII', 'Late 18th c.'), T_('Los pescadores se instalan en la playa: nace Calafell Platja.', 'Els pescadors s\'instal·len a la platja: neix Calafell Platja.', 'Fishermen settle on the beach: Calafell Platja is born.')),
          ('1922', T_('Nace el poeta Joan Nin i Romeu.', 'Neix el poeta Joan Nin i Romeu.', 'Poet Joan Nin i Romeu is born.')),
          ('1935', T_('La Santa Creu del castillo deja de ser parroquia.', 'La Santa Creu del castell deixa de ser parròquia.', 'The castle church of Santa Creu ceases to be the parish.')),
          ('1936', T_('Se queman la imagen de la Mare de Déu de la Cova y la iglesia de Sant Miquel de Segur.', 'Es cremen la imatge de la Mare de Déu de la Cova i l\'església de Sant Miquel de Segur.', 'The image of Our Lady of the Cave and the church of Sant Miquel de Segur are burned.')),
          ('1946-1947', T_('Plan de ciudad jardín de Segur (Manuel Baldrich) y apeadero del tren.', 'Pla de ciutat jardí de Segur (Manuel Baldrich) i baixador del tren.', 'Segur garden-city plan (Manuel Baldrich) and railway halt.')),
          ('1954', T_('Carlos Barral se casa en Calafell.', 'Carlos Barral es casa a Calafell.', 'Carlos Barral marries in Calafell.')),
          ('1977', T_('Abre Port Segur-Calafell.', 'Obre Port Segur-Calafell.', 'Port Segur-Calafell opens.')),
          ('1980', T_('Empiezan las excavaciones de la Ciudadela Ibérica.', 'Comencen les excavacions de la Ciutadella Ibèrica.', 'Excavations begin at the Iberian Citadel.')),
          ('1992-1994', T_('Reconstrucción de la Ciudadela Ibérica.', 'Reconstrucció de la Ciutadella Ibèrica.', 'Reconstruction of the Iberian Citadel.')),
          ('1996', T_('Abre el CAP de Calafell.', 'Obre el CAP de Calafell.', 'Calafell health centre opens.')),
          ('1997', T_('Unos excursionistas descubren la Cova Foradada.', 'Uns excursionistes descobreixen la Cova Foradada.', 'Hikers discover Cova Foradada.')),
          ('2004', T_('Abre el Museo Casa Barral.', 'Obre el Museu Casa Barral.', 'Casa Barral Museum opens.')),
          ('2006', T_('Calafell obtiene el sello de Destino de Turismo Familiar.', 'Calafell obté el segell de Destinació de Turisme Familiar.', 'Calafell earns the Family Tourism Destination seal.')),
          ('2019', T_('Science Advances publica la garra neandertal de la Cova Foradada.', 'Science Advances publica l\'urpa neandertal de la Cova Foradada.', 'Science Advances publishes the Neanderthal talon from Cova Foradada.')),
          ('2024', T_('Calafell supera los 31.500 habitantes.', 'Calafell supera els 31.500 habitants.', 'Calafell passes 31,500 residents.'))]
    a = band('<div class="vf-prose">' + h2(T_('Cronología', 'Cronologia', 'Timeline')) + '<ol class="vf-tl">' + ''.join(f'<li><b>{x}</b>{y}</li>' for x, y in tl) + '</ol></div>')
    cur = [(T_('Terrossos y popets', 'Terrossos i popets', 'Clods and octopuses'), T_('Los del pueblo son «terrossos» y los de la playa, «migos» o «popets».', 'Els del poble són «terrossos» i els de la platja, «migos» o «popets».', 'Villagers are "terrossos" (clods) and beach folk "migos" or "popets" (little octopuses).')),
           (T_('La playa del biberón', 'La platja del biberó', 'The baby-bottle beach'), T_('Así se conoce la playa de Calafell por su agua tranquila y poco profunda.', 'Així es coneix la platja de Calafell per l\'aigua tranquil·la i poc fonda.', 'Calafell beach earned this nickname for its calm, shallow water.')),
           (T_('Sin puerto', 'Sense port', 'No harbour'), T_('Hasta 1977 las barcas se varaban en la arena con la «maquinilla», hoy en La Confraria.', 'Fins al 1977 les barques es varaven a la sorra amb la «maquinilla», avui a La Confraria.', 'Until 1977 boats were hauled up the sand with the "maquinilla" winch, now at La Confraria.')),
           (T_('La más grande', 'La més gran', 'The biggest'), T_('Segur llegó a presentarse como la urbanización más grande de Europa: unos 100 km de calles.', 'Segur es va arribar a presentar com la urbanització més gran d\'Europa: uns 100 km de carrers.', 'Segur came to be billed as Europe\'s largest residential development: some 100 km of streets.'))]
    b = band(h2(T_('Curiosidades', 'Curiositats', 'Curiosities')) + tiles([(k, k, None, p) for k, p in cur], four=True) +
        '<p class="vf-src">' + T_('Fuentes: Viquipèdia, Enciclopèdia Catalana, Inventari del Patrimoni Arquitectònic de Catalunya, Ajuntament de Calafell y visit.calafell.cat. ¿Ves un error? ', 'Fonts: Viquipèdia, Enciclopèdia Catalana, Inventari del Patrimoni Arquitectònic de Catalunya, Ajuntament de Calafell i visit.calafell.cat. Hi veus un error? ', 'Sources: Catalan Wikipedia, Enciclopèdia Catalana, Catalan Architectural Heritage Inventory, Calafell Town Council and visit.calafell.cat. Spotted a mistake? ') + f'<a href="{U("voz", lang)}">' + T_('Avísanos', 'Avisa\'ns', 'Tell us') + '</a>.</p>')
    return (T_('Historia y curiosidades de Calafell', 'Història i curiositats de Calafell', 'History & curiosities of Calafell') + ' | Calafell Sí',
            T_('Historia de Calafell en capítulos: neandertales, iberos, el castillo de la Santa Creu, los pescadores, Carlos Barral y la ciudad jardín de Segur.', 'Història de Calafell en capítols: neandertals, ibers, el castell de la Santa Creu, els pescadors, Carlos Barral i la ciutat jardí de Segur.', 'Calafell\'s history in chapters: Neanderthals, Iberians, Santa Creu castle, the fishermen, Carlos Barral and the Segur garden city.'),
            head + a + b, 'historia')

def directorio(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    D_ = ui('dir', lang)
    head = pagehead(lang, [(D_, None)], D_, T_('Directorio de Calafell y Segur de Calafell', 'Directori de Calafell i Segur de Calafell', 'Calafell & Segur de Calafell directory'),
        T_(f'{len(F)} negocios y servicios comprobados con datos de Google Maps en diciembre de 2026. Hemos descartado los cerrados y los dudosos.', f'{len(F)} negocis i serveis comprovats amb dades de Google Maps el desembre de 2026. Hem descartat els tancats i els dubtosos.', f'{len(F)} businesses and services checked against Google Maps data in December 2026. Closed and doubtful entries have been left out.'))
    secs = [('comer', 'nav_comer'), ('dormir', 'nav_dormir'), ('vino', 'nav_vino'), ('comprar', 'nav_comprar'), ('salud', 'salud'), ('visitar', 'nav_visitar')]
    grp = band(tiles([(ui(lab, lang), ui(lab, lang), U(sk, lang), ' · '.join(sublab(s, lang) for s in subs_of(sk))) for sk, lab in secs]))
    b = band(listing(lang, F, [s for s in SUB], page=60), soft=True)
    return (T_('Directorio de negocios de Calafell y Segur de Calafell', 'Directori de negocis de Calafell i Segur de Calafell', 'Business directory of Calafell and Segur de Calafell') + ' | Calafell Sí',
            T_('Restaurantes, hoteles, ocio, comercios, salud y profesionales de Calafell y Segur de Calafell, con buscador, filtros por zona y mapa.', 'Restaurants, hotels, lleure, comerços, salut i professionals de Calafell i Segur de Calafell, amb cercador, filtres per zona i mapa.', 'Restaurants, hotels, leisure, shops, health and professionals in Calafell and Segur de Calafell, with search, area filters and a map.'),
            head + grp + b, None)

# ---------- formularios ----------
def form(lang, kind, fields, button):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    h = f'<form class="vf-form" method="post" action="/enviar.php"><input type="hidden" name="tipo" value="{kind}"><input type="hidden" name="lang" value="{lang}">'
    h += '<label class="vf-hp" aria-hidden="true">Web<input type="text" name="web_hp" tabindex="-1" autocomplete="off"></label>'
    for name, label, typ, req in fields:
        r = ' required' if req else ''
        if typ == 'textarea': h += f'<label>{label}<textarea name="{name}" rows="5"{r}></textarea></label>'
        else: h += f'<label>{label}<input type="{typ}" name="{name}"{r}></label>'
    h += '<label style="font-weight:400;display:flex;gap:8px;align-items:flex-start"><input type="checkbox" required style="margin-top:4px"> <span>' + T_('He leído la', 'He llegit la', 'I have read the') + f' <a href="{U("privacidad", lang)}">' + T_('política de privacidad', 'política de privacitat', 'privacy policy') + '</a>.</span></label>'
    h += f'<button type="submit">{button}</button></form>'
    return h

def okmsg(lang):
    return '<div class="vf-ok vf-hide" id="vf-ok">' + t3('Gracias. Hemos recibido tu mensaje y lo revisaremos pronto.', 'Gràcies. Hem rebut el teu missatge i el revisarem aviat.', 'Thank you. We have received your message and will review it soon.', lang) + '</div><script>if(location.search.indexOf("ok=1")>-1)document.getElementById("vf-ok").classList.remove("vf-hide")</script>'

def simple(lang, key, eyebrow, h1, lead, body, title=None, desc=None, active=None, photo=None, alt=''):
    head = pagehead(lang, [(eyebrow, None)], eyebrow, h1, lead, photo, alt)
    return (title or h1) + ' | Calafell Sí', desc or lead, head + body, active

def voz(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    N = T_('Nombre', 'Nom', 'Name'); M = T_('Correo electrónico', 'Correu electrònic', 'Email')
    b = band(okmsg(lang) + tiles([(T_('Fichas', 'Fitxes', 'Listings'), T_('Corrige o verifica una ficha', 'Corregeix o verifica una fitxa', 'Correct or verify a listing'), '#ficha', T_('Horarios, teléfono, cierre o baja.', 'Horaris, telèfon, tancament o baixa.', 'Opening hours, phone, closure or removal.')),
        (T_('Agenda', 'Agenda', 'Events'), T_('Propón un evento', 'Proposa un esdeveniment', 'Suggest an event'), '#evento', T_('Fiestas, conciertos, ferias y actividades.', 'Festes, concerts, fires i activitats.', 'Festivals, concerts, fairs and activities.')),
        (T_('Ideas', 'Idees', 'Ideas'), T_('Propón una idea', 'Proposa una idea', 'Suggest an idea'), '#idea', T_('¿Qué falta en la guía?', 'Què falta a la guia?', 'What is missing from the guide?'))]) +
        h2(T_('Corrige, verifica o da de baja una ficha', 'Corregeix, verifica o dona de baixa una fitxa', 'Correct, verify or remove a listing'), 'ficha') +
        form(lang, 'ficha', [('negocio', T_('Negocio', 'Negoci', 'Business'), 'text', True), ('mensaje', T_('¿Qué hay que cambiar?', 'Què cal canviar?', 'What needs changing?'), 'textarea', True), ('nombre', N, 'text', False), ('email', M, 'email', True)], T_('Enviar', 'Envia', 'Send')) +
        h2(T_('Propón un evento', 'Proposa un esdeveniment', 'Suggest an event'), 'evento') +
        form(lang, 'evento', [('evento', T_('Nombre del evento', 'Nom de l\'esdeveniment', 'Event name'), 'text', True), ('fecha', T_('Fecha y lugar', 'Data i lloc', 'Date and place'), 'text', True), ('mensaje', T_('Descripción y enlace', 'Descripció i enllaç', 'Description and link'), 'textarea', True), ('email', M, 'email', True)], T_('Enviar evento', 'Envia l\'esdeveniment', 'Send event')) +
        h2(T_('Propón una idea', 'Proposa una idea', 'Suggest an idea'), 'idea') +
        form(lang, 'idea', [('mensaje', T_('Tu idea', 'La teva idea', 'Your idea'), 'textarea', True), ('nombre', N, 'text', False), ('email', M, 'email', False)], T_('Enviar idea', 'Envia la idea', 'Send idea')))
    return simple(lang, 'voz', T_('Tu opinión', 'La teva opinió', 'Your voice'), T_('Tu voz en Calafell Sí', 'La teva veu a Calafell Sí', 'Your voice in Calafell Sí'),
        T_('Esta guía la hacemos entre todos. Cada aportación se revisa antes de publicarse.', 'Aquesta guia la fem entre tots. Cada aportació es revisa abans de publicar-se.', 'We make this guide together. Every contribution is reviewed before it is published.'), b)

def anade(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band(okmsg(lang) + '<div class="vf-prose"><p>' + T_('La ficha básica es gratuita: nombre, dirección, teléfono, web, categoría y mapa, en castellano, catalán e inglés. Si tu negocio ya aparece, puedes verificarlo para añadir fotos, horarios y una descripción propia.', 'La fitxa bàsica és gratuïta: nom, adreça, telèfon, web, categoria i mapa, en castellà, català i anglès. Si el teu negoci ja hi apareix, pots verificar-lo per afegir-hi fotos, horaris i una descripció pròpia.', 'The basic listing is free: name, address, phone, website, category and map, in Spanish, Catalan and English. If your business is already listed, you can verify it to add photos, opening hours and your own description.') + '</p></div>' +
        form(lang, 'alta', [('negocio', T_('Nombre del negocio', 'Nom del negoci', 'Business name'), 'text', True), ('direccion', T_('Dirección', 'Adreça', 'Address'), 'text', True), ('telefono', T_('Teléfono', 'Telèfon', 'Phone'), 'tel', False), ('webn', T_('Web o redes', 'Web o xarxes', 'Website or social media'), 'text', False), ('categoria', T_('Tipo de negocio', 'Tipus de negoci', 'Type of business'), 'text', True), ('mensaje', T_('Descripción y horario', 'Descripció i horari', 'Description and opening hours'), 'textarea', False), ('email', T_('Correo de contacto', 'Correu de contacte', 'Contact email'), 'email', True)], T_('Enviar solicitud', 'Envia la sol·licitud', 'Send request')) +
        more_link(T_('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), U('servicios', lang)))
    return simple(lang, 'anade', T_('Añade tu negocio', 'Afegeix el teu negoci', 'Add your business'), T_('Añade tu negocio a Calafell Sí', 'Afegeix el teu negoci a Calafell Sí', 'Add your business to Calafell Sí'),
        T_('Gratis y en tres idiomas. Revisamos cada ficha antes de publicarla.', 'Gratis i en tres idiomes. Revisem cada fitxa abans de publicar-la.', 'Free and in three languages. We review every listing before publishing it.'), b)

def colabora(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band(okmsg(lang) + '<div class="vf-prose"><p>' + T_('Calafell Sí forma parte de una red de guías ciudadanas. Buscamos vecinos que conozcan la ciudad, fotógrafos que cedan imágenes con licencia libre, entidades que quieran difundir sus actividades y negocios locales que quieran apoyar el proyecto.', 'Calafell Sí forma part d\'una xarxa de guies ciutadanes. Busquem veïns que coneguin la ciutat, fotògrafs que cedeixin imatges amb llicència lliure, entitats que vulguin difondre les seves activitats i negocis locals que vulguin donar suport al projecte.', 'Calafell Sí is part of a network of citizen guides. We are looking for residents who know the town, photographers willing to share images under a free licence, local groups that want to promote their activities and local businesses that want to support the project.') + '</p></div>' +
        form(lang, 'colabora', [('nombre', T_('Nombre', 'Nom', 'Name'), 'text', True), ('mensaje', T_('¿Cómo te gustaría colaborar?', 'Com t\'agradaria col·laborar?', 'How would you like to help?'), 'textarea', True), ('email', T_('Correo electrónico', 'Correu electrònic', 'Email'), 'email', True)], T_('Enviar', 'Envia', 'Send')))
    return simple(lang, 'colabora', T_('Colabora', 'Col·labora', 'Get involved'), T_('Colabora con el proyecto', 'Col·labora amb el projecte', 'Collaborate with the project'), T_('Socios, colaboradores y entidades para hacer crecer la guía.', 'Socis, col·laboradors i entitats per fer créixer la guia.', 'Partners, contributors and local groups to help the guide grow.'), b)

def servicios(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band(okmsg(lang) + tiles([
        (T_('Ficha destacada', 'Fitxa destacada', 'Featured listing'), T_('Más visibilidad', 'Més visibilitat', 'More visibility'), None, T_('Fotos, horario, descripción en tres idiomas y posición destacada en tu categoría.', 'Fotos, horari, descripció en tres idiomes i posició destacada a la teva categoria.', 'Photos, opening hours, a description in three languages and a featured spot in your category.')),
        (T_('Web propia', 'Web pròpia', 'Your own website'), T_('Diseño y mantenimiento', 'Disseny i manteniment', 'Design and upkeep'), None, T_('Webs rápidas y sencillas para comercios, restaurantes y profesionales.', 'Webs ràpides i senzilles per a comerços, restaurants i professionals.', 'Fast, simple websites for shops, restaurants and professionals.')),
        (T_('Google', 'Google', 'Google'), T_('Ficha de Google Business', 'Fitxa de Google Business', 'Google Business Profile'), None, T_('Revisamos y mejoramos tu perfil para que te encuentren en Maps.', 'Revisem i millorem el teu perfil perquè et trobin a Maps.', 'We review and improve your profile so people find you on Maps.')),
        (T_('Promoción local', 'Promoció local', 'Local promotion'), T_('Red de guías Sí', 'Xarxa de guies Sí', 'Sí guides network'), None, T_('Difusión en la agenda y en las guías de los municipios vecinos.', 'Difusió a l\'agenda i a les guies dels municipis veïns.', 'Promotion in the listings and in neighbouring towns\' guides.'))], four=True) +
        form(lang, 'servicios', [('negocio', T_('Negocio', 'Negoci', 'Business'), 'text', True), ('mensaje', T_('¿Qué necesitas?', 'Què necessites?', 'What do you need?'), 'textarea', True), ('email', T_('Correo electrónico', 'Correu electrònic', 'Email'), 'email', True), ('telefono', T_('Teléfono (opcional)', 'Telèfon (opcional)', 'Phone (optional)'), 'tel', False)], T_('Pedir información', 'Demana informació', 'Request information')))
    return simple(lang, 'servicios', T_('Servicios para negocios', 'Serveis per a negocis', 'Services for businesses'), T_('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), T_('Web propia, ficha destacada y promoción local para negocios de Calafell.', 'Web pròpia, fitxa destacada i promoció local per a negocis de Calafell.', 'Websites, featured listings and local promotion for Calafell businesses.'), b)

def acerca(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose"><p>' + T_('Calafell Sí es una guía independiente y ciudadana de Calafell y Segur de Calafell, parte de la red de guías locales Sí (Sitges, Vilanova i la Geltrú, Sant Cugat, Castelldefels y otras). No es la web de ningún ayuntamiento: cuando algo es oficial, enlazamos directamente a la fuente.', 'Calafell Sí és una guia independent i ciutadana de Calafell i Segur de Calafell, part de la xarxa de guies locals Sí (Sitges, Vilanova i la Geltrú, Sant Cugat, Castelldefels i d\'altres). No és el web de cap ajuntament: quan alguna cosa és oficial, enllacem directament a la font.', 'Calafell Sí is an independent, citizen-run guide to Calafell and Segur de Calafell and part of the Sí network of local guides (Sitges, Vilanova i la Geltrú, Sant Cugat, Castelldefels and more). It is not a town council website: whenever something is official, we link straight to the source.') + '</p>' +
        h2(T_('Cómo trabajamos', 'Com treballem', 'How we work')) + '<ul>' + ''.join(f'<li>{x}</li>' for x in [
            T_('Los datos del directorio se han comprobado con Google Maps en diciembre de 2026; hemos descartado negocios cerrados, sin dirección completa o con datos dudosos.', 'Les dades del directori s\'han comprovat amb Google Maps el desembre de 2026; hem descartat negocis tancats, sense adreça completa o amb dades dubtoses.', 'Directory data was checked against Google Maps in December 2026; we left out closed businesses and those with incomplete addresses or doubtful details.'),
            T_('Las fotos son de Wikimedia Commons y Unsplash, con su autor y licencia.', 'Les fotos són de Wikimedia Commons i Unsplash, amb el seu autor i llicència.', 'Photos come from Wikimedia Commons and Unsplash, credited with author and licence.'),
            T_('No cobramos por aparecer en la guía ni por las opiniones.', 'No cobrem per aparèixer a la guia ni per les opinions.', 'We do not charge for being listed or for reviews.'),
            T_('Cualquier persona puede proponer correcciones; las revisamos antes de publicarlas.', 'Qualsevol persona pot proposar correccions; les revisem abans de publicar-les.', 'Anyone can suggest corrections, which we review before publishing.')]) + '</ul>' +
        h2(T_('Quién está detrás', 'Qui hi ha al darrere', 'Who is behind it')) + '<p>' + T_('Creada y administrada por Alejandro Rosás Navarro.', 'Creada i administrada per Alejandro Rosás Navarro.', 'Created and run by Alejandro Rosás Navarro.') + f' <a href="{U("voz", lang)}">' + T_('Escríbenos', 'Escriu-nos', 'Write to us') + '</a>.</p></div>')
    return simple(lang, 'acerca', T_('Quiénes somos', 'Qui som', 'About us'), T_('Quiénes somos', 'Qui som', 'About us'), T_('Una guía hecha por y para la gente de Calafell y Segur de Calafell.', 'Una guia feta per i per a la gent de Calafell i Segur de Calafell.', 'A guide made by and for the people of Calafell and Segur de Calafell.'), b)

def normas(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    items = [T_('Habla de tu experiencia real y reciente.', 'Parla de la teva experiència real i recent.', 'Share your own real, recent experience.'),
             T_('Respeto: sin insultos, discriminación ni datos personales de terceros.', 'Respecte: sense insults, discriminació ni dades personals de tercers.', 'Be respectful: no insults, discrimination or other people\'s personal data.'),
             T_('Nada de publicidad encubierta ni opiniones a cambio de dinero o regalos.', 'Res de publicitat encoberta ni opinions a canvi de diners o regals.', 'No disguised advertising or reviews in exchange for money or gifts.'),
             T_('Si tienes relación con el negocio, dilo.', 'Si tens relació amb el negoci, digues-ho.', 'If you are connected to the business, say so.'),
             T_('Revisamos cada aportación y podemos no publicarla si no cumple estas normas.', 'Revisem cada aportació i podem no publicar-la si no compleix aquestes normes.', 'We review every contribution and may decline to publish it if it breaks these rules.')]
    b = band('<div class="vf-prose"><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>')
    return simple(lang, 'normas', T_('Normas', 'Normes', 'Guidelines'), T_('Normas de la comunidad', 'Normes de la comunitat', 'Community guidelines'), T_('Cinco reglas para que la guía sea útil y fiable.', 'Cinc regles perquè la guia sigui útil i fiable.', 'Five rules to keep the guide useful and trustworthy.'), b)

def legal(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose">' + ''.join('<p>' + x + '</p>' for x in [
        T_('Titular del sitio web calafell.si: Alejandro Rosás Navarro. Contacto a través del formulario de', 'Titular del lloc web calafell.si: Alejandro Rosás Navarro. Contacte a través del formulari de', 'Owner of the website calafell.si: Alejandro Rosás Navarro. Contact via the') + f' <a href="{U("voz", lang)}">' + T_('Tu opinión', 'La teva opinió', 'Your voice') + '</a>' + T_('.', '.', ' form.'),
        T_('Calafell Sí es una guía informativa independiente, sin relación con el Ajuntament de Calafell ni con los negocios que aparecen en ella, salvo que se indique.', 'Calafell Sí és una guia informativa independent, sense relació amb l\'Ajuntament de Calafell ni amb els negocis que hi apareixen, llevat que s\'indiqui.', 'Calafell Sí is an independent information guide with no connection to Calafell Town Council or to the businesses listed, unless stated.'),
        T_('Procuramos que la información sea correcta y esté actualizada, pero horarios, precios y fechas pueden cambiar. Confirma siempre los datos importantes con el negocio o la fuente oficial.', 'Procurem que la informació sigui correcta i estigui actualitzada, però horaris, preus i dates poden canviar. Confirma sempre les dades importants amb el negoci o la font oficial.', 'We try to keep the information accurate and up to date, but opening hours, prices and dates can change. Always confirm important details with the business or the official source.'),
        T_('Los textos están bajo licencia CC BY-NC 4.0. Las fotografías mantienen la licencia de sus autores, indicada junto a cada imagen y en la página de créditos.', 'Els textos estan sota llicència CC BY-NC 4.0. Les fotografies mantenen la llicència dels seus autors, indicada al costat de cada imatge i a la pàgina de crèdits.', 'Text is licensed under CC BY-NC 4.0. Photographs keep their authors\' licences, shown next to each image and on the credits page.'),
        T_('Si tu negocio aparece y prefieres no estar, solicita la baja y la retiraremos.', 'Si el teu negoci hi apareix i prefereixes no ser-hi, sol·licita la baixa i la retirarem.', 'If your business is listed and you would rather it were not, ask for removal and we will take it down.')]) + '</div>')
    return simple(lang, 'legal', T_('Legal', 'Legal', 'Legal'), T_('Aviso legal', 'Avís legal', 'Legal notice'), T_('Quién es responsable de esta web y cómo se puede usar su contenido.', 'Qui és responsable d\'aquest web i com se\'n pot fer servir el contingut.', 'Who is responsible for this website and how its content may be used.'), b)

def privacidad(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose">' + ''.join('<p>' + x + '</p>' for x in [
        T_('Responsable: Alejandro Rosás Navarro, titular de calafell.si.', 'Responsable: Alejandro Rosás Navarro, titular de calafell.si.', 'Data controller: Alejandro Rosás Navarro, owner of calafell.si.'),
        T_('Qué datos recogemos: solo los que nos envías en los formularios (nombre, correo, teléfono y mensaje).', 'Quines dades recollim: només les que ens envies als formularis (nom, correu, telèfon i missatge).', 'What we collect: only what you send us through the forms (name, email, phone and message).'),
        T_('Para qué: responder a tu mensaje y, si es el caso, publicar o corregir la ficha o el evento. Base legal: tu consentimiento.', 'Per a què: respondre el teu missatge i, si escau, publicar o corregir la fitxa o l\'esdeveniment. Base legal: el teu consentiment.', 'Purpose: to reply to your message and, where relevant, publish or correct the listing or event. Legal basis: your consent.'),
        T_('No cedemos tus datos a terceros ni los usamos para publicidad. Los conservamos el tiempo necesario para atender tu petición.', 'No cedim les teves dades a tercers ni les fem servir per a publicitat. Les conservem el temps necessari per atendre la teva petició.', 'We do not share your data with third parties or use it for advertising. We keep it only as long as needed to handle your request.'),
        T_('Puedes pedir acceso, rectificación o supresión de tus datos desde el formulario de contacto. También puedes reclamar ante la Agencia Española de Protección de Datos.', 'Pots demanar accés, rectificació o supressió de les teves dades des del formulari de contacte. També pots reclamar davant l\'Agència Espanyola de Protecció de Dades.', 'You can request access, correction or deletion of your data through the contact form, and you may complain to the Spanish Data Protection Agency.')]) + '</div>')
    return simple(lang, 'privacidad', T_('Legal', 'Legal', 'Legal'), T_('Política de privacidad', 'Política de privacitat', 'Privacy policy'), T_('Qué datos tratamos y para qué.', 'Quines dades tractem i per a què.', 'What data we process and why.'), b)

def cookies(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose">' + ''.join('<p>' + x + '</p>' for x in [
        T_('Esta web no usa cookies de analítica ni de publicidad.', 'Aquest web no fa servir galetes d\'analítica ni de publicitat.', 'This website does not use analytics or advertising cookies.'),
        T_('El navegador guarda durante 30 minutos la previsión del tiempo de la portada (almacenamiento local, no cookies) para no repetir la consulta.', 'El navegador desa durant 30 minuts la previsió del temps de la portada (emmagatzematge local, no galetes) per no repetir la consulta.', 'Your browser stores the homepage weather forecast for 30 minutes (local storage, not cookies) to avoid repeating the request.'),
        T_('Los mapas cargan teselas de OpenStreetMap y los enlaces a Google Maps abren el servicio de Google, con sus propias políticas.', 'Els mapes carreguen tessel·les d\'OpenStreetMap i els enllaços a Google Maps obren el servei de Google, amb les seves pròpies polítiques.', 'Maps load tiles from OpenStreetMap, and links to Google Maps open Google\'s service, which has its own policies.')]) + '</div>')
    return simple(lang, 'cookies', T_('Legal', 'Legal', 'Legal'), T_('Política de cookies', 'Política de galetes', 'Cookie policy'), T_('Sin cookies de seguimiento.', 'Sense galetes de seguiment.', 'No tracking cookies.'), b)

def creditos(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    rows = ''
    for k, i in sorted(IMG.items()):
        if not has(k): continue
        rows += f'<tr><td><img src="{i["src"]}" alt="" loading="lazy" style="width:96px;height:64px;object-fit:cover;border-radius:6px"></td><td><a href="{E(i["page"])}" rel="noopener">{E(i["title"].replace("File:", "") if i["lic"] != "Unsplash" else "Unsplash")}</a></td><td>{E(i["artist"])}</td><td>{E(i["lic"])}</td></tr>'
    b = band(f'<table class="vf-table"><thead><tr><th></th><th>{T_("Imagen", "Imatge", "Image")}</th><th>{T_("Autor", "Autor", "Author")}</th><th>{T_("Licencia", "Llicència", "Licence")}</th></tr></thead><tbody>{rows}</tbody></table>')
    return simple(lang, 'creditos', T_('Legal', 'Legal', 'Legal'), T_('Créditos de las fotos', 'Crèdits de les fotos', 'Photo credits'), T_('Gracias a quienes comparten sus fotos con licencias libres en Wikimedia Commons y Unsplash.', 'Gràcies a qui comparteix les seves fotos amb llicències lliures a Wikimedia Commons i Unsplash.', 'Thanks to everyone who shares their photos under free licences on Wikimedia Commons and Unsplash.'), b)
