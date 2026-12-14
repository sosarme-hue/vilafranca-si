# Agenda, historia, directorio, páginas de participación y legales
from content2 import *  # noqa
import agenda_live as AL
import urllib.parse

EVENTS = [  # (mes es/ca/en, fecha, título, texto, foto)
 (('Enero', 'Gener', 'January'), ('17 de enero', '17 de gener', '17 January'), ('Sant Antoni en Vila-seca', 'Sant Antoni a Vila-seca', 'Sant Antoni in Vila-seca'),
  ('Bendición de animales, carros engalanados y el Cós por las calles de Vila-seca.', 'Benedicció d\'animals, carretel·les guarnides i el Cós pels carrers de Vila-seca.', 'Blessing of animals, decorated carts and the Cós through the streets of Vila-seca.'), 'castell2'),
 (('Febrero', 'Febrer', 'February'), ('Primera semana de febrero', 'Primera setmana de febrer', 'First week of February'), ('Cós Blanc', 'Cós Blanc', 'Cós Blanc'),
  ('La fiesta mayor de invierno de Salou: rúa de carnaval en la que todo el mundo viste de blanco, comparsas y baile.', 'La festa major d\'hivern de Salou: rua de carnaval en què tothom vesteix de blanc, comparses i ball.', 'Salou\'s winter festival: a carnival parade where everyone dresses in white, with troupes and dancing.'), 'passeig'),
 (('Abril', 'Abril', 'April'), ('23 de abril', '23 d\'abril', '23 April'), ('Sant Jordi', 'Sant Jordi', 'Saint George\'s Day'),
  ('Libros y rosas en las calles de Salou y Vila-seca.', 'Llibres i roses als carrers de Salou i Vila-seca.', 'Books and roses in the streets of Salou and Vila-seca.'), None),
 (('Mayo', 'Maig', 'May'), ('Primer fin de semana de mayo', 'Primer cap de setmana de maig', 'First weekend of May'), ('FiM Vila-seca', 'FiM Vila-seca', 'FiM Vila-seca'),
  ('Fira de Música al Carrer: conciertos gratuitos por todo Vila-seca.', 'Fira de Música al Carrer: concerts gratuïts per tot Vila-seca.', 'Street music fair: free concerts all over Vila-seca.'), 'celler'),
 (('Junio', 'Juny', 'June'), ('23 de junio', '23 de juny', '23 June'), ('Revetlla de Sant Joan', 'Revetlla de Sant Joan', 'Saint John\'s Eve'),
  ('Hogueras, petardos y coca en la noche más corta del año, también en la playa.', 'Fogueres, petards i coca la nit més curta de l\'any, també a la platja.', 'Bonfires, fireworks and coca on the shortest night of the year, on the beach too.'), 'llevant'),
 (('Julio', 'Juliol', 'July'), ('25 de julio', '25 de juliol', '25 July'), ('Sant Jaume en La Pineda', 'Sant Jaume a la Pineda', 'Sant Jaume in La Pineda'),
  ('La fiesta de La Pineda, en pleno verano.', 'La festa de la Pineda, en ple estiu.', 'La Pineda\'s festival, in high summer.'), 'pinedabeach'),
 (('Agosto', 'Agost', 'August'), ('3 de agosto', '3 d\'agost', '3 August'), ('Festa Major de Vila-seca', 'Festa Major de Vila-seca', 'Vila-seca Festa Major'),
  ('Fiesta mayor de Sant Esteve en Vila-seca, con cultura popular, conciertos y actos para todas las edades.', 'Festa major de Sant Esteve a Vila-seca, amb cultura popular, concerts i actes per a totes les edats.', 'Vila-seca\'s Festa Major of Sant Esteve, with folk culture, concerts and events for all ages.'), 'castell'),
 (('Agosto', 'Agost', 'August'), ('Semana del 15 de agosto', 'Setmana del 15 d\'agost', 'Week of 15 August'), ('Nits Daurades', 'Nits Daurades', 'Nits Daurades'),
  ('La fiesta mayor de verano de Salou: conciertos, fuegos artificiales y actividades junto al mar.', 'La festa major d\'estiu de Salou: concerts, focs artificials i activitats arran de mar.', 'Salou\'s summer festival: concerts, fireworks and seaside activities.'), 'llarga'),
 (('Septiembre', 'Setembre', 'September'), ('Principios de septiembre', 'Principis de setembre', 'Early September'), ('Festa del Rei Jaume I', 'Festa del Rei Jaume I', 'King Jaume I Festival'),
  ('Salou recuerda la partida de la flota de Jaume I hacia Mallorca en 1229.', 'Salou recorda la partida de la flota de Jaume I cap a Mallorca el 1229.', 'Salou remembers the departure of Jaume I\'s fleet for Majorca in 1229.'), 'jaume'),
 (('Octubre', 'Octubre', 'October'), ('30 de octubre', '30 d\'octubre', '30 October'), ('Festa de la Segregació', 'Festa de la Segregació', 'Segregation Day'),
  ('Fiesta local de Salou que celebra su independencia municipal, conseguida el 30 de octubre de 1989.', 'Festa local de Salou que celebra la seva independència municipal, aconseguida el 30 d\'octubre de 1989.', 'Salou\'s local holiday celebrating its independence as a municipality on 30 October 1989.'), 'torre'),
 (('Octubre', 'Octubre', 'October'), ('Octubre y noviembre', 'Octubre i novembre', 'October and November'), ('Halloween en PortAventura', 'Halloween a PortAventura', 'Halloween at PortAventura'),
  ('El resort se transforma con decoración, pasajes del terror y espectáculos.', 'El resort es transforma amb decoració, passatges del terror i espectacles.', 'The resort transforms with decorations, horror mazes and shows.'), 'portaventura'),
 (('Diciembre', 'Desembre', 'December'), ('Navidad', 'Nadal', 'Christmas'), ('Belén de arena de La Pineda', 'Pessebre de sorra de la Pineda', 'La Pineda sand nativity'),
  ('Desde 1999, un belén esculpido en arena en la playa de La Pineda.', 'Des del 1999, un pessebre esculpit en sorra a la platja de la Pineda.', 'Since 1999, a nativity scene sculpted in sand on La Pineda beach.'), 'pineda2'),
]

def agenda(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    A = T_('Agenda', 'Agenda', 'What\'s on')
    head = pagehead(lang, [(A, None)], A, T_('Agenda de Salou, Vila-seca y La Pineda', 'Agenda de Salou, Vila-seca i la Pineda', 'What\'s on in Salou, Vila-seca and La Pineda'),
        T_('Las grandes citas del año: Cós Blanc, Nits Daurades, Sant Antoni, Festa Major de Vila-seca y más. Las fechas son orientativas: confírmalas siempre en la web de cada Ajuntament.', 'Les grans cites de l\'any: Cós Blanc, Nits Daurades, Sant Antoni, Festa Major de Vila-seca i més. Les dates són orientatives: confirma-les sempre al web de cada Ajuntament.', 'The big dates of the year: Cós Blanc, Nits Daurades, Sant Antoni, Vila-seca\'s Festa Major and more. Dates are approximate: always check each town council\'s website.'),
        'llevant', T_('Platja de Llevant', 'Platja de Llevant', 'Llevant beach'))
    cards = ''
    for mo, d, t, p, ph in EVENTS:
        im = img(ph, tr(t, lang)) if ph and has(ph) else ''
        cr = f'<p class="vf-cr">{credit(ph, lang)}</p>' if ph and has(ph) else ''
        cards += f'<article class="vf-evc">{im}<div class="vf-evc__b"><p class="vf-evc__d">{tr(d, lang)}</p><h3>{tr(t, lang)}</h3><p>{tr(p, lang)}</p></div>{cr}</article>'
    fetched, live = AL.load()
    up = ''
    if live:
        up = band(h2(T_('Próximos eventos en Vila-seca y La Pineda', 'Propers esdeveniments a Vila-seca i la Pineda', 'Coming up in Vila-seca and La Pineda'), 'proximos') + '<p class="vf-src">' + T_('Actualizado cada lunes a partir de la agenda oficial del Ayuntamiento de Vila-seca', 'Actualitzat cada dilluns a partir de l\'agenda oficial de l\'Ajuntament de Vila-seca', 'Updated every Monday from Vila-seca Town Council\'s official listings') + f' ({fetched}). ' + T_('Confirma horarios y entradas en el enlace de cada acto.', 'Confirma horaris i entrades a l\'enllaç de cada acte.', 'Check times and tickets at each event link.') + '</p>' + AL.by_month(lang, live[:40]), soft=True)
    b = band(h2(T_('El año en Salou y Vila-seca', 'L\'any a Salou i Vila-seca', 'The year in Salou and Vila-seca')) + f'<div class="vf-ev">{cards}</div>')
    off = band(h2(T_('Agenda oficial', 'Agenda oficial', 'Official listings')) + info([
        (T_('Ajuntament de Salou', 'Ajuntament de Salou', 'Salou town council'), T_('Agenda municipal y programas de fiestas.', 'Agenda municipal i programes de festes.', 'Municipal events and festival programmes.'), '<a href="https://www.salou.cat" rel="noopener">salou.cat ↗</a>'),
        (T_('Turismo de Salou', 'Turisme de Salou', 'Salou Tourism'), T_('Actividades, espectáculos y eventos para visitantes.', 'Activitats, espectacles i esdeveniments per a visitants.', 'Activities, shows and visitor events.'), '<a href="https://www.visitsalou.eu" rel="noopener">visitsalou.eu ↗</a>'),
        (T_('Ajuntament de Vila-seca', 'Ajuntament de Vila-seca', 'Vila-seca town council'), T_('Agenda de Vila-seca, La Pineda y La Plana.', 'Agenda de Vila-seca, la Pineda i la Plana.', 'Events in Vila-seca, La Pineda and La Plana.'), '<a href="https://www.vila-seca.cat" rel="noopener">vila-seca.cat ↗</a>'),
        (T_('¿Organizas un acto?', 'Organitzes un acte?', 'Organising an event?'), T_('Envíanoslo y lo publicaremos en la agenda.', 'Envia\'ns-el i el publicarem a l\'agenda.', 'Send it to us and we will add it to the listings.'), f'<a href="{U("voz", lang, "#evento")}">' + T_('Proponer un evento →', 'Proposar un esdeveniment →', 'Suggest an event →') + '</a>')]), soft=True)
    return (A + ' · ' + T_('fiestas y eventos', 'festes i esdeveniments', 'festivals and events') + ' | Salou Sí',
            T_('Cós Blanc, Nits Daurades, Festa de la Segregació, Sant Antoni, Festa Major de Vila-seca y más citas en Salou, Vila-seca y La Pineda.', 'Cós Blanc, Nits Daurades, Festa de la Segregació, Sant Antoni, Festa Major de Vila-seca i més cites a Salou, Vila-seca i la Pineda.', 'Cós Blanc, Nits Daurades, Segregation Day, Sant Antoni, Vila-seca\'s Festa Major and more in Salou, Vila-seca and La Pineda.'),
            head + up + b + off, 'agenda')

def historia(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    H = T_('Historia y curiosidades', 'Història i curiositats', 'History & curiosities')
    head = pagehead(lang, [(H, None)], H, T_('Historia de Salou', 'Història de Salou', 'History of Salou'),
        T_('De puerto de Reus y punto de partida de Jaume I a gran destino del Mediterráneo, municipio propio desde 1989.', 'De port de Reus i punt de partida de Jaume I a gran destinació de la Mediterrània, municipi propi des del 1989.', 'From Reus\'s harbour and Jaume I\'s launch point to a great Mediterranean destination, a municipality in its own right since 1989.'),
        'torre', T_('Torre Vella de Salou', 'Torre Vella de Salou', 'Torre Vella, Salou'))
    tl = [('s. I a. C.', T_('Villa romana de Barenys, taller de ánforas junto a la platja de Ponent.', 'Vil·la romana de Barenys, taller d\'àmfores al costat de la platja de Ponent.', 'Roman villa of Barenys, an amphora workshop by Ponent beach.')),
          ('1114', T_('Salou, punto de partida de la cruzada pisano-catalana contra Mallorca.', 'Salou, punt de partida de la croada pisanocatalana contra Mallorca.', 'Salou is the launch point of the Pisan-Catalan crusade against Majorca.')),
          ('1158', T_('Ramon Berenguer IV cede Barenys para repoblarlo.', 'Ramon Berenguer IV cedeix Barenys per repoblar-lo.', 'Ramon Berenguer IV grants Barenys for resettlement.')),
          ('1194', T_('Carta de población de Salou, otorgada por Alfons I.', 'Carta de població de Salou, atorgada per Alfons I.', 'Salou\'s settlement charter, granted by Alfons I.')),
          ('1229', T_('Jaume I reúne la flota que conquista Mallorca.', 'Jaume I reuneix la flota que conquereix Mallorca.', 'Jaume I gathers the fleet that conquers Majorca.')),
          ('1406', T_('Los corsarios saquean y vacían Barenys.', 'Els corsaris saquegen i buiden Barenys.', 'Corsairs sack and empty Barenys.')),
          ('1527', T_('Se levanta la Torre de Barenys tras avistarse la flota de Barbarroja.', 'S\'aixeca la Torre de Barenys després d\'albirar-se la flota de Barba-rossa.', 'The Torre de Barenys is built after Barbarossa\'s fleet is sighted.')),
          ('1530', T_('El arzobispo Pere de Cardona manda construir la Torre Vella.', 'L\'arquebisbe Pere de Cardona fa construir la Torre Vella.', 'Archbishop Pere de Cardona has the Torre Vella built.')),
          ('1641', T_('En la guerra dels Segadors, Salou es tomada a las tropas castellanas.', 'A la guerra dels Segadors, Salou és presa a les tropes castellanes.', 'In the Reapers\' War, Salou is taken from Castilian troops.')),
          ('1673', T_('Vila-seca recibe derechos de ciudad y empieza a hacerse con Salou.', 'Vila-seca rep drets de ciutat i comença a fer-se amb Salou.', 'Vila-seca receives town rights and begins to take over Salou.')),
          ('1766', T_('Se bendice la iglesia de Santa Maria del Mar.', 'Es beneeix l\'església de Santa Maria del Mar.', 'The church of Santa Maria del Mar is blessed.')),
          ('1820', T_('Se construyen la Capitanía y la Nova Duana en el carrer de Barcelona.', 'Es construeixen la Capitania i la Nova Duana al carrer de Barcelona.', 'The Harbour Master\'s Office and New Customs House are built on Carrer de Barcelona.')),
          ('1858', T_('Se inaugura el faro del Cap de Salou.', 'S\'inaugura el far del Cap de Salou.', 'Cap de Salou lighthouse opens.')),
          ('1863', T_('Primeras casetas de baño en la platja de Ponent.', 'Primeres casetes de bany a la platja de Ponent.', 'First bathing huts on Ponent beach.')),
          ('1887', T_('El Carrilet de Reus trae a los primeros veraneantes.', 'El Carrilet de Reus porta els primers estiuejants.', 'The Reus Carrilet brings the first summer visitors.')),
          ('1929', T_('Se inaugura el hotel balneario La Terrassa (derribado en 1979).', 'S\'inaugura l\'hotel balneari La Terrassa (enderrocat el 1979).', 'The La Terrassa spa hotel opens (demolished in 1979).')),
          ('1965', T_('Se levanta el monumento a Jaume I.', 'S\'aixeca el monument a Jaume I.', 'The Jaume I monument goes up.')),
          ('1973', T_('Se inaugura la Font Lluminosa de Carles Buïgas.', 'S\'inaugura la Font Lluminosa de Carles Buïgas.', 'Carles Buïgas\'s Font Lluminosa opens.')),
          ('1975', T_('Cierra el Carrilet de Reus a Salou.', 'Tanca el Carrilet de Reus a Salou.', 'The Reus–Salou Carrilet closes.')),
          ('1981', T_('Primer pasacalles del que será el Cós Blanc.', 'Primera cercavila del que serà el Cós Blanc.', 'First parade of what becomes the Cós Blanc.')),
          ('1989', T_('El 30 de octubre Salou se segrega de Vila-seca.', 'El 30 d\'octubre Salou se segrega de Vila-seca.', 'On 30 October Salou separates from Vila-seca.')),
          ('1995', T_('Abre PortAventura.', 'Obre PortAventura.', 'PortAventura opens.')),
          ('2020', T_('Abre la estación Salou-PortAventura; el tren deja de pasar por el centro.', 'Obre l\'estació Salou-PortAventura; el tren deixa de passar pel centre.', 'Salou-PortAventura station opens; trains no longer run through the centre.')),
          ('2025', T_('Salou, Capital de la Cultura Catalana; reabre renovada la Torre Vella.', 'Salou, Capital de la Cultura Catalana; reobre renovada la Torre Vella.', 'Salou is Capital of Catalan Culture; the renovated Torre Vella reopens.'))]
    a = band('<div class="vf-prose">' + h2(T_('Cronología', 'Cronologia', 'Timeline')) + '<ol class="vf-tl">' + ''.join(f'<li><b>{x}</b>{y}</li>' for x, y in tl) + '</ol></div>')
    cur = [(T_('¿Salauris?', 'Salauris?', 'Salauris?'), T_('El nombre romano de Salou es una hipótesis: ningún resto lo ha confirmado.', 'El nom romà de Salou és una hipòtesi: cap resta no l\'ha confirmat.', 'Salou\'s Roman name is a hypothesis that no find has confirmed.')),
           (T_('Todos de blanco', 'Tots de blanc', 'All in white'), T_('En el Cós Blanc, la rúa de invierno, el código de vestimenta es estricto: de blanco de pies a cabeza.', 'Al Cós Blanc, la rua d\'hivern, el codi de vestimenta és estricte: de blanc de cap a peus.', 'At the Cós Blanc winter parade the dress code is strict: white from head to toe.')),
           (T_('Una fuente gemela', 'Una font bessona', 'A twin fountain'), T_('La Font Lluminosa es del mismo autor que la Font Màgica de Montjuïc.', 'La Font Lluminosa és del mateix autor que la Font Màgica de Montjuïc.', 'The Font Lluminosa was designed by the creator of Barcelona\'s Magic Fountain.')),
           (T_('Vila-seca i Salou', 'Vila-seca i Salou', 'Vila-seca i Salou'), T_('Tras la segregación, el municipio vecino se llamó «Vila-seca i Salou» hasta 1994.', 'Després de la segregació, el municipi veí es va dir «Vila-seca i Salou» fins al 1994.', 'After the split, the neighbouring municipality was called "Vila-seca i Salou" until 1994.'))]
    b = band(h2(T_('Curiosidades', 'Curiositats', 'Curiosities')) + tiles([(k, k, None, p) for k, p in cur], four=True) +
        '<p class="vf-src">' + T_('Fuentes: Viquipèdia, Enciclopèdia Catalana, Diari de Tarragona, Ajuntament de Salou. ¿Ves un error? ', 'Fonts: Viquipèdia, Enciclopèdia Catalana, Diari de Tarragona, Ajuntament de Salou. Hi veus un error? ', 'Sources: Catalan Wikipedia, Enciclopèdia Catalana, Diari de Tarragona, Salou town council. Spotted a mistake? ') + f'<a href="{U("voz", lang)}">' + T_('Avísanos', 'Avisa\'ns', 'Tell us') + '</a>.</p>', soft=True)
    return (T_('Historia y curiosidades de Salou', 'Història i curiositats de Salou', 'History & curiosities of Salou') + ' | Salou Sí',
            T_('Cronología y curiosidades de Salou: Jaume I, la Torre Vella, el puerto de Reus, los chalets del Passeig, la segregación de 1989 y PortAventura.', 'Cronologia i curiositats de Salou: Jaume I, la Torre Vella, el port de Reus, els xalets del Passeig, la segregació del 1989 i PortAventura.', 'Timeline and curiosities of Salou: Jaume I, the Torre Vella, Reus\'s harbour, the Passeig villas, the 1989 split and PortAventura.'),
            head + a + b, 'historia')

def directorio(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    D_ = ui('dir', lang)
    head = pagehead(lang, [(D_, None)], D_, T_('Directorio de Salou, Vila-seca y La Pineda', 'Directori de Salou, Vila-seca i la Pineda', 'Salou, Vila-seca & La Pineda directory'),
        T_(f'{len(F)} negocios y servicios comprobados con datos de Google Maps en diciembre de 2026. Hemos descartado los cerrados y los dudosos.', f'{len(F)} negocis i serveis comprovats amb dades de Google Maps el desembre de 2026. Hem descartat els tancats i els dubtosos.', f'{len(F)} businesses and services checked against Google Maps data in December 2026. We have left out closed and doubtful ones.'))
    secs = [('comer', 'nav_comer'), ('dormir', 'nav_dormir'), ('vino', 'nav_vino'), ('comprar', 'nav_comprar'), ('salud', 'salud'), ('visitar', 'nav_visitar')]
    grp = band(tiles([(ui(lab, lang), ui(lab, lang), U(sk, lang), ' · '.join(sublab(s, lang) for s in subs_of(sk))) for sk, lab in secs]))
    b = band(listing(lang, F, [s for s in SUB], page=60), soft=True)
    return (T_('Directorio de negocios de Salou, Vila-seca y La Pineda', 'Directori de negocis de Salou, Vila-seca i la Pineda', 'Business directory of Salou, Vila-seca and La Pineda') + ' | Salou Sí',
            T_('Restaurantes, hoteles, ocio, comercios, salud y profesionales de Salou, Vila-seca y La Pineda, con buscador, filtros por zona y mapa.', 'Restaurants, hotels, lleure, comerços, salut i professionals de Salou, Vila-seca i la Pineda, amb cercador, filtres per zona i mapa.', 'Restaurants, hotels, leisure, shops, health and professionals in Salou, Vila-seca and La Pineda, with search, area filters and a map.'),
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
    return (title or h1) + ' | Salou Sí', desc or lead, head + body, active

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
    return simple(lang, 'voz', T_('Tu opinión', 'La teva opinió', 'Your voice'), T_('Tu voz en Salou Sí', 'La teva veu a Salou Sí', 'Your voice in Salou Sí'),
        T_('Esta guía la hacemos entre todos. Cada aportación se revisa antes de publicarse.', 'Aquesta guia la fem entre tots. Cada aportació es revisa abans de publicar-se.', 'We make this guide together. Every contribution is reviewed before it is published.'), b)

def anade(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band(okmsg(lang) + '<div class="vf-prose"><p>' + T_('La ficha básica es gratuita: nombre, dirección, teléfono, web, categoría y mapa, en castellano, catalán e inglés. Si tu negocio ya aparece, puedes verificarlo para añadir fotos, horarios y una descripción propia.', 'La fitxa bàsica és gratuïta: nom, adreça, telèfon, web, categoria i mapa, en castellà, català i anglès. Si el teu negoci ja hi apareix, pots verificar-lo per afegir-hi fotos, horaris i una descripció pròpia.', 'The basic listing is free: name, address, phone, website, category and map, in Spanish, Catalan and English. If your business is already listed, you can verify it to add photos, opening hours and your own description.') + '</p></div>' +
        form(lang, 'alta', [('negocio', T_('Nombre del negocio', 'Nom del negoci', 'Business name'), 'text', True), ('direccion', T_('Dirección', 'Adreça', 'Address'), 'text', True), ('telefono', T_('Teléfono', 'Telèfon', 'Phone'), 'tel', False), ('webn', T_('Web o redes', 'Web o xarxes', 'Website or social media'), 'text', False), ('categoria', T_('Tipo de negocio', 'Tipus de negoci', 'Type of business'), 'text', True), ('mensaje', T_('Descripción y horario', 'Descripció i horari', 'Description and opening hours'), 'textarea', False), ('email', T_('Correo de contacto', 'Correu de contacte', 'Contact email'), 'email', True)], T_('Enviar solicitud', 'Envia la sol·licitud', 'Send request')) +
        more_link(T_('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), U('servicios', lang)))
    return simple(lang, 'anade', T_('Añade tu negocio', 'Afegeix el teu negoci', 'Add your business'), T_('Añade tu negocio a Salou Sí', 'Afegeix el teu negoci a Salou Sí', 'Add your business to Salou Sí'),
        T_('Gratis y en tres idiomas. Revisamos cada ficha antes de publicarla.', 'Gratis i en tres idiomes. Revisem cada fitxa abans de publicar-la.', 'Free and in three languages. We review every listing before publishing it.'), b)

def colabora(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band(okmsg(lang) + '<div class="vf-prose"><p>' + T_('Salou Sí forma parte de una red de guías ciudadanas. Buscamos vecinos que conozcan la ciudad, fotógrafos que cedan imágenes con licencia libre, entidades que quieran difundir sus actividades y negocios locales que quieran apoyar el proyecto.', 'Salou Sí forma part d\'una xarxa de guies ciutadanes. Busquem veïns que coneguin la ciutat, fotògrafs que cedeixin imatges amb llicència lliure, entitats que vulguin difondre les seves activitats i negocis locals que vulguin donar suport al projecte.', 'Salou Sí is part of a network of citizen guides. We are looking for residents who know the town, photographers willing to share images under a free licence, local groups that want to promote their activities and local businesses that want to support the project.') + '</p></div>' +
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
    return simple(lang, 'servicios', T_('Servicios para negocios', 'Serveis per a negocis', 'Services for businesses'), T_('Servicios digitales para empresas', 'Serveis digitals per a empreses', 'Digital services for businesses'), T_('Web propia, ficha destacada y promoción local para negocios de Salou.', 'Web pròpia, fitxa destacada i promoció local per a negocis de Salou.', 'Websites, featured listings and local promotion for Salou businesses.'), b)

def acerca(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose"><p>' + T_('Salou Sí es una guía independiente y ciudadana de Salou, Vila-seca y La Pineda, parte de la red de guías locales Sí (Sitges, Vilanova i la Geltrú, Sant Cugat, Castelldefels y otras). No es la web de ningún ayuntamiento: cuando algo es oficial, enlazamos directamente a la fuente.', 'Salou Sí és una guia independent i ciutadana de Salou, Vila-seca i la Pineda, part de la xarxa de guies locals Sí (Sitges, Vilanova i la Geltrú, Sant Cugat, Castelldefels i d\'altres). No és el web de cap ajuntament: quan alguna cosa és oficial, enllacem directament a la font.', 'Salou Sí is an independent, citizen-run guide to Salou, Vila-seca and La Pineda and part of the Sí network of local guides (Sitges, Vilanova i la Geltrú, Sant Cugat, Castelldefels and more). It is not a town council website: whenever something is official, we link straight to the source.') + '</p>' +
        h2(T_('Cómo trabajamos', 'Com treballem', 'How we work')) + '<ul>' + ''.join(f'<li>{x}</li>' for x in [
            T_('Los datos del directorio se han comprobado con Google Maps en diciembre de 2026; hemos descartado negocios cerrados, sin dirección completa o con datos dudosos.', 'Les dades del directori s\'han comprovat amb Google Maps el desembre de 2026; hem descartat negocis tancats, sense adreça completa o amb dades dubtoses.', 'Directory data was checked against Google Maps in December 2026; we left out closed businesses and those with incomplete addresses or doubtful details.'),
            T_('Las fotos son de Wikimedia Commons y Unsplash, con su autor y licencia.', 'Les fotos són de Wikimedia Commons i Unsplash, amb el seu autor i llicència.', 'Photos come from Wikimedia Commons and Unsplash, credited with author and licence.'),
            T_('No cobramos por aparecer en la guía ni por las opiniones.', 'No cobrem per aparèixer a la guia ni per les opinions.', 'We do not charge for being listed or for reviews.'),
            T_('Cualquier persona puede proponer correcciones; las revisamos antes de publicarlas.', 'Qualsevol persona pot proposar correccions; les revisem abans de publicar-les.', 'Anyone can suggest corrections, which we review before publishing.')]) + '</ul>' +
        h2(T_('Quién está detrás', 'Qui hi ha al darrere', 'Who is behind it')) + '<p>' + T_('Creada y administrada por Alejandro Rosás Navarro.', 'Creada i administrada per Alejandro Rosás Navarro.', 'Created and run by Alejandro Rosás Navarro.') + f' <a href="{U("voz", lang)}">' + T_('Escríbenos', 'Escriu-nos', 'Write to us') + '</a>.</p></div>')
    return simple(lang, 'acerca', T_('Quiénes somos', 'Qui som', 'About us'), T_('Quiénes somos', 'Qui som', 'About us'), T_('Una guía hecha por y para la gente de Salou, Vila-seca y La Pineda.', 'Una guia feta per i per a la gent de Salou, Vila-seca i la Pineda.', 'A guide made by and for the people of Salou, Vila-seca and La Pineda.'), b)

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
        T_('Titular del sitio web salou.si: Alejandro Rosás Navarro. Contacto a través del formulario de', 'Titular del lloc web salou.si: Alejandro Rosás Navarro. Contacte a través del formulari de', 'Owner of the website salou.si: Alejandro Rosás Navarro. Contact via the') + f' <a href="{U("voz", lang)}">' + T_('Tu opinión', 'La teva opinió', 'Your voice') + '</a>' + T_('.', '.', ' form.'),
        T_('Salou Sí es una guía informativa independiente, sin relación con el Ajuntament de Salou ni con el de Vila-seca ni con los negocios que aparecen en ella, salvo que se indique.', 'Salou Sí és una guia informativa independent, sense relació amb l\'Ajuntament de Salou ni amb el de Vila-seca ni amb els negocis que hi apareixen, llevat que s\'indiqui.', 'Salou Sí is an independent information guide with no connection to the Salou or Vila-seca town councils or to the businesses listed, unless stated.'),
        T_('Procuramos que la información sea correcta y esté actualizada, pero horarios, precios y fechas pueden cambiar. Confirma siempre los datos importantes con el negocio o la fuente oficial.', 'Procurem que la informació sigui correcta i estigui actualitzada, però horaris, preus i dates poden canviar. Confirma sempre les dades importants amb el negoci o la font oficial.', 'We try to keep the information accurate and up to date, but opening hours, prices and dates can change. Always confirm important details with the business or the official source.'),
        T_('Los textos están bajo licencia CC BY-NC 4.0. Las fotografías mantienen la licencia de sus autores, indicada junto a cada imagen y en la página de créditos.', 'Els textos estan sota llicència CC BY-NC 4.0. Les fotografies mantenen la llicència dels seus autors, indicada al costat de cada imatge i a la pàgina de crèdits.', 'Text is licensed under CC BY-NC 4.0. Photographs keep their authors\' licences, shown next to each image and on the credits page.'),
        T_('Si tu negocio aparece y prefieres no estar, solicita la baja y la retiraremos.', 'Si el teu negoci hi apareix i prefereixes no ser-hi, sol·licita la baixa i la retirarem.', 'If your business is listed and you would rather it were not, ask for removal and we will take it down.')]) + '</div>')
    return simple(lang, 'legal', T_('Legal', 'Legal', 'Legal'), T_('Aviso legal', 'Avís legal', 'Legal notice'), T_('Quién es responsable de esta web y cómo se puede usar su contenido.', 'Qui és responsable d\'aquest web i com se\'n pot fer servir el contingut.', 'Who is responsible for this website and how its content may be used.'), b)

def privacidad(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose">' + ''.join('<p>' + x + '</p>' for x in [
        T_('Responsable: Alejandro Rosás Navarro, titular de salou.si.', 'Responsable: Alejandro Rosás Navarro, titular de salou.si.', 'Data controller: Alejandro Rosás Navarro, owner of salou.si.'),
        T_('Qué datos recogemos: solo los que nos envías en los formularios (nombre, correo, teléfono y mensaje).', 'Quines dades recollim: només les que ens envies als formularis (nom, correu, telèfon i missatge).', 'What we collect: only what you send us through the forms (name, email, phone and message).'),
        T_('Para qué: responder a tu mensaje y, si es el caso, publicar o corregir la ficha o el evento. Base legal: tu consentimiento.', 'Per a què: respondre el teu missatge i, si escau, publicar o corregir la fitxa o l\'esdeveniment. Base legal: el teu consentiment.', 'Purpose: to reply to your message and, where relevant, publish or correct the listing or event. Legal basis: your consent.'),
        T_('Estadísticas de visitas: si aceptas las cookies, Google Analytics 4 registra de forma agregada las páginas que visitas, el tipo de dispositivo y la zona aproximada. Base legal: tu consentimiento, que puedes retirar en la página de cookies. Proveedor: Google Ireland Ltd.', 'Estadístiques de visites: si acceptes les galetes, Google Analytics 4 registra de manera agregada les pàgines que visites, el tipus de dispositiu i la zona aproximada. Base legal: el teu consentiment, que pots retirar a la pàgina de galetes. Proveïdor: Google Ireland Ltd.', 'Visit statistics: if you accept cookies, Google Analytics 4 records in aggregate the pages you visit, your device type and approximate area. Legal basis: your consent, which you can withdraw on the cookies page. Provider: Google Ireland Ltd.'),
        T_('No cedemos tus datos a terceros ni los usamos para publicidad. Los conservamos el tiempo necesario para atender tu petición.', 'No cedim les teves dades a tercers ni les fem servir per a publicitat. Les conservem el temps necessari per atendre la teva petició.', 'We do not share your data with third parties or use it for advertising. We keep it only as long as needed to handle your request.'),
        T_('Puedes pedir acceso, rectificación o supresión de tus datos desde el formulario de contacto. También puedes reclamar ante la Agencia Española de Protección de Datos.', 'Pots demanar accés, rectificació o supressió de les teves dades des del formulari de contacte. També pots reclamar davant l\'Agència Espanyola de Protecció de Dades.', 'You can request access, correction or deletion of your data through the contact form, and you may complain to the Spanish Data Protection Agency.')]) + '</div>')
    return simple(lang, 'privacidad', T_('Legal', 'Legal', 'Legal'), T_('Política de privacidad', 'Política de privacitat', 'Privacy policy'), T_('Qué datos tratamos y para qué.', 'Quines dades tractem i per a què.', 'What data we process and why.'), b)

def cookies(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    b = band('<div class="vf-prose">' + ''.join('<p>' + x + '</p>' for x in [
        T_('Usamos Google Analytics 4 para contar visitas y saber qué páginas se leen más. Solo se activa si pulsas «Aceptar» en el aviso de cookies; si lo rechazas o no eliges, no se carga nada de Google Analytics.', 'Fem servir Google Analytics 4 per comptar visites i saber quines pàgines es llegeixen més. Només s\'activa si prems «Acceptar» a l\'avís de galetes; si el rebutges o no tries, no es carrega res de Google Analytics.', 'We use Google Analytics 4 to count visits and see which pages are read most. It only runs if you press «Accept» in the cookie notice; if you reject it or make no choice, nothing from Google Analytics is loaded.'),
        T_('Cookies de Google Analytics (proveedor: Google Ireland Ltd.): _ga, que distingue visitantes de forma anónima, y _ga_<ID>, que mantiene la sesión. Duran hasta 2 años. Google puede tratar los datos fuera de la UE con las garantías del Marco de Privacidad de Datos UE-EE. UU. No usamos cookies de publicidad.', 'Galetes de Google Analytics (proveïdor: Google Ireland Ltd.): _ga, que distingeix visitants de manera anònima, i _ga_<ID>, que manté la sessió. Duren fins a 2 anys. Google pot tractar les dades fora de la UE amb les garanties del Marc de Privadesa de Dades UE-EUA. No fem servir galetes de publicitat.', 'Google Analytics cookies (provider: Google Ireland Ltd.): _ga, which tells visitors apart anonymously, and _ga_<ID>, which keeps the session. They last up to 2 years. Google may process the data outside the EU under the EU-US Data Privacy Framework. We do not use advertising cookies.'),
        T_('Tu elección se guarda en el navegador durante 6 meses (cookie técnica ssi_consent y almacenamiento local).', 'La teva elecció es desa al navegador durant 6 mesos (galeta tècnica ssi_consent i emmagatzematge local).', 'Your choice is stored in your browser for 6 months (technical cookie ssi_consent and local storage).'),
        T_('El navegador guarda durante 30 minutos la previsión del tiempo de la portada (almacenamiento local, no cookies) para no repetir la consulta.', 'El navegador desa durant 30 minuts la previsió del temps de la portada (emmagatzematge local, no galetes) per no repetir la consulta.', 'Your browser stores the homepage weather forecast for 30 minutes (local storage, not cookies) to avoid repeating the request.'),
        T_('Los mapas cargan teselas de OpenStreetMap y los enlaces a Google Maps abren el servicio de Google, con sus propias políticas.', 'Els mapes carreguen tessel·les d\'OpenStreetMap i els enllaços a Google Maps obren el servei de Google, amb les seves pròpies polítiques.', 'Maps load tiles from OpenStreetMap, and links to Google Maps open Google\'s service, which has its own policies.')]) + '<p><button type="button" class="ssi-btn ssi-btn--sea" style="color:#fff;border:0;border-radius:999px;padding:.6em 1.3em;cursor:pointer" onclick="window.ssiConsentOpen&&ssiConsentOpen()">' + T_('Cambiar mi elección de cookies', 'Canviar la meva elecció de galetes', 'Change my cookie choice') + '</button></p></div>')
    return simple(lang, 'cookies', T_('Legal', 'Legal', 'Legal'), T_('Política de cookies', 'Política de galetes', 'Cookie policy'), T_('Qué cookies usamos y cómo cambiar tu elección.', 'Quines galetes fem servir i com canviar la teva elecció.', 'Which cookies we use and how to change your choice.'), b)

def creditos(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    rows = ''
    for k, i in sorted(IMG.items()):
        if not has(k): continue
        rows += f'<tr><td><img src="{i["src"]}" alt="" loading="lazy" style="width:96px;height:64px;object-fit:cover;border-radius:6px"></td><td><a href="{E(i["page"])}" rel="noopener">{E(i["title"].replace("File:", "") if i["lic"] != "Unsplash" else "Unsplash")}</a></td><td>{E(i["artist"])}</td><td>{E(i["lic"])}</td></tr>'
    b = band(f'<table class="vf-table"><thead><tr><th></th><th>{T_("Imagen", "Imatge", "Image")}</th><th>{T_("Autor", "Autor", "Author")}</th><th>{T_("Licencia", "Llicència", "Licence")}</th></tr></thead><tbody>{rows}</tbody></table>')
    return simple(lang, 'creditos', T_('Legal', 'Legal', 'Legal'), T_('Créditos de las fotos', 'Crèdits de les fotos', 'Photo credits'), T_('Gracias a quienes comparten sus fotos con licencias libres en Wikimedia Commons y Unsplash.', 'Gràcies a qui comparteix les seves fotos amb llicències lliures a Wikimedia Commons i Unsplash.', 'Thanks to everyone who shares their photos under free licences on Wikimedia Commons and Unsplash.'), b)

def event_page(e, lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    A = T_('Agenda', 'Agenda', 'What\'s on')
    t = AL.title(e, lang); ab = AL.abstract(e, lang)
    place = e.get('place') or ''
    q = place.replace(' · ', ', ')
    head = pagehead(lang, [(A, U('agenda', lang)), (t, None)], T_('Agenda · Vila-seca y La Pineda', 'Agenda · Vila-seca i la Pineda', 'What\'s on · Vila-seca and La Pineda'), t, E(AL.when(e, lang)))
    rows = [(T_('Cuándo', 'Quan', 'When'), E(AL.when(e, lang)))]
    if place:
        rows.append((T_('Dónde', 'On', 'Where'), E(place) + f' · <a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(q)}" rel="noopener">{T_("Cómo llegar", "Com arribar-hi", "Directions")} ↗</a>'))
    dl = '<dl class="vf-evd" style="display:grid;grid-template-columns:max-content 1fr;gap:6px 16px;margin:0 0 18px">' + ''.join(f'<dt style="font-weight:700">{k}</dt><dd style="margin:0">{v}</dd>' for k, v in rows) + '</dl>'
    body = (f'<p>{E(ab)}</p>' if ab else '')
    src = '<p class="vf-src">' + T_('Fuente: agenda oficial del Ayuntamiento de Vila-seca (texto original en catalán, traducido por Salou Sí). Confirma horarios, precios y entradas en la ', 'Font: agenda oficial de l\'Ajuntament de Vila-seca. Confirma horaris, preus i entrades a la ', 'Source: Vila-seca Town Council\'s official listings (original in Catalan, translated by Salou Sí). Check times, prices and tickets on the ') + f'<a href="{E(e["url"])}" rel="noopener">{T_("ficha oficial", "fitxa oficial", "official page")} ↗</a>.</p>'
    back = f'<p><a href="{U("agenda", lang)}#proximos">← {T_("Toda la agenda", "Tota l’agenda", "All events")}</a></p>'
    m = head + band(dl + body + src + back)
    desc = (ab or t)[:155]
    return (f'{t} · {AL.when(e, lang)} | Salou Sí', desc, m, 'agenda')
