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
from hist_data import HIST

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
