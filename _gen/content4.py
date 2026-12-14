# Páginas ampliadas: fichas de monumentos, historia, personajes, deporte, transporte y aparcamientos
from kit import *  # noqa
from sights import SIGHTS, L

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]

def sight_url(s, lang):
    return U('visitar', lang) + s['slug'][LI[lang]] + '/'

def first_photo(s):
    return next((k for k in s['photos'] if has(k)), None)

def sight_cards(lang, exclude=None):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    h = ''
    for s in SIGHTS:
        if s['key'] == exclude: continue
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
    head = pagehead(lang, [(T_('Visitar', 'Visitar', 'Visit'), U('visitar', lang)), (n, None)], L3(s['kind'], lang), n, E(L3(s['lead'], lang)), ph, n)
    facts = ''.join(f'<div><dt>{E(L3(a, lang))}</dt><dd>{E(L3(b, lang))}</dd></div>' for a, b in s['facts'])
    lat, lon = s['ll']
    osm = f'https://www.openstreetmap.org/?mlat={lat}&amp;mlon={lon}#map=18/{lat}/{lon}'
    gm = f'https://www.google.com/maps/search/?api=1&amp;query={lat},{lon}'
    side = (f'<aside class="vf-facts"><h2 class="ssi-h2 ssi-h2--sm">{T_("Datos prácticos", "Dades pràctiques", "Key facts")}</h2><dl>'
            f'<div><dt>{T_("Dirección", "Adreça", "Address")}</dt><dd>{E(L3(s["addr"], lang))}</dd></div>{facts}</dl>'
            f'<p class="vf-facts__links"><a href="{gm}" rel="noopener">Google Maps ↗</a> · <a href="{osm}" rel="noopener">OpenStreetMap ↗</a>'
            + (f' · <a href="{s["link"]}" rel="noopener">{T_("Web oficial", "Web oficial", "Official website")} ↗</a>' if s.get('link') else '')
            + (f'</p><p class="vf-facts__links"><a href="{UF(s["fic"], lang)}">{T_("Ficha con horarios y opiniones", "Fitxa amb horaris i opinions", "Listing with hours and reviews")} →</a>' if s.get('fic') else '')
            + '</p></aside>')
    body = ''.join(f'<p>{E(L3(p, lang))}</p>' for p in s['body'])
    art = band(f'<div class="vf-sightpage">{side}<div class="vf-sightpage__txt">{body}</div></div>')
    more = [k for k in s['photos'] if has(k) and k != ph]
    gal = band(h2(T_('Fotos', 'Fotos', 'Photos')) + figs(lang, [(k, n, E(IMG[k].get('title', n).rsplit('.', 1)[0])) for k in more]), soft=True) if more else ''
    rel = band(h2(T_('Más lugares para visitar', 'Més llocs per visitar', 'More places to visit')) + sight_cards(lang, exclude=s['key']) +
               more_link(T_('Volver a Qué ver en Vilafranca del Penedès', 'Torna a Què veure a Vilafranca del Penedès', 'Back to What to see in Vilafranca del Penedès'), U('visitar', lang)))
    src = band(f'<p class="vf-src">{T_("Fuentes: Inventari del Patrimoni Arquitectònic de Catalunya, Viquipèdia, Enciclopèdia Catalana, Ajuntament y Turisme de Vilafranca.", "Fonts: Inventari del Patrimoni Arquitectònic de Catalunya, Viquipèdia, Enciclopèdia Catalana, Ajuntament i Turisme de Vilafranca.", "Sources: Catalan Architectural Heritage Inventory, Catalan Wikipedia, Enciclopèdia Catalana, Vilafranca Town Council and Tourist Office.")} <a href="{U("voz", lang)}">{T_("¿Ves un error? Avísanos", "Hi veus un error? Avisa\'ns", "Spotted a mistake? Tell us")}</a>.</p>')
    title = f'{n} · ' + T_('Qué ver en Vilafranca del Penedès', 'Què veure a Vilafranca del Penedès', 'What to see in Vilafranca del Penedès')
    return title, L3(s['lead'], lang)[:155], head + art + gal + rel + src, 'visitar'

# ---------------- HISTORIA (capítulos) ----------------
HIST = [
 ('orig', L('Antes de Vilafranca: Olèrdola y la Via Augusta', 'Abans de Vilafranca: Olèrdola i la Via Augusta', 'Before Vilafranca: Olèrdola and the Via Augusta'), 'f-olerdola', [
  L('La llanura del Penedès estuvo habitada por los íberos cossetanos, y los romanos la cruzaron con la Via Augusta, la gran calzada que unía Roma con Gades (Cádiz). En el término de Vilafranca se han encontrado restos de villas romanas dedicadas, ya entonces, al cultivo de la vid.',
    'La plana del Penedès va estar habitada pels ibers cossetans, i els romans la van travessar amb la Via Augusta, la gran calçada que unia Roma amb Gades (Cadis). Al terme de Vilafranca s\'han trobat restes de vil·les romanes dedicades, ja aleshores, al conreu de la vinya.',
    'The Penedès plain was home to the Iberian Cossetani, and the Romans crossed it with the Via Augusta, the great road linking Rome with Gades (Cádiz). Remains of Roman villas devoted, even then, to growing vines have been found around Vilafranca.'),
  L('En la Alta Edad Media el centro del territorio era Olèrdola, una fortaleza sobre un risco que fue la capital de la marca fronteriza del Penedès frente a al-Ándalus. Cuando la frontera se alejó hacia el sur, la gente prefirió bajar al llano, más fértil y mejor comunicado.',
    'A l\'alta edat mitjana el centre del territori era Olèrdola, una fortalesa dalt d\'un cingle que va ser la capital de la marca fronterera del Penedès davant d\'al-Àndalus. Quan la frontera es va allunyar cap al sud, la gent va preferir baixar a la plana, més fèrtil i més ben comunicada.',
    'In the early Middle Ages the centre of the territory was Olèrdola, a fortress on a crag that served as capital of the Penedès frontier march facing al-Andalus. When the frontier moved south, people preferred to come down to the plain, which was more fertile and better connected.')]),
 ('fund', L('Siglo XII: nace una «villa franca»', 'Segle XII: neix una «vila franca»', '12th century: a "free town" is born'), 'f-muralla', [
  L('Vilafranca se fundó entre 1108 y 1151, en tiempos de los condes de Barcelona Ramon Berenguer III y Ramon Berenguer IV, junto al antiguo camino romano. Para atraer pobladores se les concedieron franquicias: quedaban libres de ciertos impuestos y servidumbres feudales. De ahí el nombre, «villa franca».',
    'Vilafranca es va fundar entre el 1108 i el 1151, en temps dels comtes de Barcelona Ramon Berenguer III i Ramon Berenguer IV, al costat de l\'antic camí romà. Per atreure pobladors se\'ls van concedir franqueses: quedaven lliures de certs impostos i servituds feudals. D\'aquí el nom, «vila franca».',
    'Vilafranca was founded between 1108 and 1151, under the Counts of Barcelona Ramon Berenguer III and Ramon Berenguer IV, beside the old Roman road. Settlers were drawn with privileges that freed them from certain feudal taxes and duties: hence the name "free town".'),
  L('En 1191 el rey Alfonso el Casto confirmó por escrito estas libertades. La villa dependía directamente del rey, tuvo pronto un mercado semanal y una feria, y creció dentro de una muralla cuyo trazado siguen hoy las Ramblas. Pronto se convirtió en la capital de la vegueria del Penedès.',
    'El 1191 el rei Alfons el Cast va confirmar per escrit aquestes llibertats. La vila depenia directament del rei, aviat va tenir mercat setmanal i fira, i va créixer dins una muralla el traçat de la qual segueixen avui les Rambles. Aviat es va convertir en la capital de la vegueria del Penedès.',
    'In 1191 King Alfonso the Chaste confirmed these liberties in writing. The town answered directly to the king, soon had a weekly market and a fair, and grew inside a wall whose line the Ramblas follow today. It quickly became the capital of the Penedès vegueria (administrative district).')]),
 ('med', L('La villa real: reyes, Cortes y gótico', 'La vila reial: reis, Corts i gòtic', 'The royal town: kings, parliaments and Gothic'), 'vinseum', [
  L('Los reyes de la Corona de Aragón residieron a menudo en Vilafranca. Jaume I convocó aquí una asamblea de paz y tregua en 1218, y el 11 de noviembre de 1285 el rey Pere el Gran murió en el Palau Reial, hoy sede del Vinseum, cuando se preparaba para atacar Mallorca. Fue enterrado en el monasterio de Santes Creus.',
    'Els reis de la Corona d\'Aragó van residir sovint a Vilafranca. Jaume I hi va convocar una assemblea de pau i treva el 1218, i l\'11 de novembre de 1285 el rei Pere el Gran va morir al Palau Reial, avui seu del Vinseum, quan es preparava per atacar Mallorca. Va ser enterrat al monestir de Santes Creus.',
    'The kings of the Crown of Aragon often stayed in Vilafranca. James I held a Peace and Truce assembly here in 1218, and on 11 November 1285 King Peter the Great died in the Royal Palace, now the Vinseum, while preparing to attack Majorca. He was buried at Santes Creus monastery.'),
  L('Los siglos XIII y XIV fueron de esplendor: se levantaron el convento de Sant Francesc, la capilla de Sant Joan de los Hospitalarios (1307) y la gran iglesia de Santa Maria, consagrada en 1489. Las Cortes de Cataluña se reunieron en Vilafranca en 1353 y varias veces más hasta 1558. La peste negra de 1348 y el «mal any primer» de 1333 golpearon duramente a la población.',
    'Els segles XIII i XIV van ser d\'esplendor: es van aixecar el convent de Sant Francesc, la capella de Sant Joan dels Hospitalers (1307) i la gran església de Santa Maria, consagrada el 1489. Les Corts de Catalunya es van reunir a Vilafranca el 1353 i diverses vegades més fins al 1558. La pesta negra del 1348 i «lo mal any primer» del 1333 van colpejar durament la població.',
    'The 13th and 14th centuries were a golden age: the convent of Sant Francesc, the Hospitallers\' chapel of Sant Joan (1307) and the great church of Santa Maria, consecrated in 1489, were all built. The Catalan Corts met in Vilafranca in 1353 and several more times up to 1558. The Black Death of 1348 and the famine year of 1333 hit the population hard.'),
  L('En 1461 se firmó la Concordia de Vilafranca, por la que el rey Juan II aceptaba las condiciones de las instituciones catalanas. Su incumplimiento desembocó en la guerra civil catalana (1462–1472), que dejó la villa empobrecida.',
    'El 1461 es va signar la Concòrdia de Vilafranca, per la qual el rei Joan II acceptava les condicions de les institucions catalanes. El seu incompliment va desembocar en la guerra civil catalana (1462–1472), que va deixar la vila empobrida.',
    'In 1461 the Concord of Vilafranca was signed, under which King John II accepted the conditions set by the Catalan institutions. Its breach led to the Catalan Civil War (1462–1472), which left the town impoverished.')]),
 ('mod', L('Guerras y recuperación (siglos XVI–XVIII)', 'Guerres i recuperació (segles XVI–XVIII)', 'Wars and recovery (16th–18th centuries)'), 'basilica', [
  L('En la Edad Moderna Vilafranca siguió siendo mercado y capital comarcal. Sufrió la guerra dels Segadors (1640–1652) y, en la guerra de Sucesión, fue ocupada por las tropas borbónicas en 1713–1714. Con el decreto de Nueva Planta perdió la vegueria y pasó a ser cabeza de un corregimiento (1716).',
    'A l\'edat moderna Vilafranca va continuar sent mercat i capital comarcal. Va patir la guerra dels Segadors (1640–1652) i, a la guerra de Successió, va ser ocupada per les tropes borbòniques el 1713–1714. Amb el decret de Nova Planta va perdre la vegueria i va passar a ser cap d\'un corregiment (1716).',
    'In the early modern period Vilafranca remained a market town and district capital. It suffered during the Reapers\' War (1640–1652) and, in the War of the Spanish Succession, was occupied by Bourbon troops in 1713–1714. Under the Nueva Planta decrees it lost its vegueria and became the seat of a corregimiento (1716).'),
  L('El siglo XVIII trajo la expansión de la viña y del comercio de aguardiente hacia América. En 1735 se hundió la bóveda de Santa Maria y el campanario se reconstruyó en 1775. En 1808, durante la guerra del Francés, la villa fue saqueada y la Junta Superior de Cataluña residió aquí un tiempo.',
    'El segle XVIII va portar l\'expansió de la vinya i del comerç d\'aiguardent cap a Amèrica. El 1735 es va enfonsar la volta de Santa Maria i el campanar es va reconstruir el 1775. El 1808, durant la guerra del Francès, la vila va ser saquejada i la Junta Superior de Catalunya hi va residir un temps.',
    'The 18th century brought the spread of vineyards and a brandy trade with the Americas. In 1735 the vault of Santa Maria collapsed, and the bell tower was rebuilt in 1775. In 1808, during the Peninsular War, the town was sacked, and the Supreme Junta of Catalonia sat here for a time.')]),
 ('xix', L('Siglo XIX: el tren, la filoxera y el renacer del vino', 'Segle XIX: el tren, la fil·loxera i el renaixement del vi', '19th century: the railway, phylloxera and the wine revival'), 'estacio', [
  L('En 1854 el cólera mató a unas 800 personas de los 12.000 habitantes. La desamortización de 1835 cambió el mapa urbano: el convento de Sant Francesc pasó a ser hospital y en el solar de los capuchinos se abrió el cementerio (1839). En 1865 llegó el ferrocarril de Martorell a Tarragona, que unió Vilafranca con Barcelona.',
    'El 1854 el còlera va matar unes 800 persones dels 12.000 habitants. La desamortització del 1835 va canviar el mapa urbà: el convent de Sant Francesc va passar a ser hospital i al solar dels caputxins s\'hi va obrir el cementiri (1839). El 1865 va arribar el ferrocarril de Martorell a Tarragona, que va unir Vilafranca amb Barcelona.',
    'In 1854 cholera killed some 800 of the town\'s 12,000 inhabitants. The 1835 disentailment reshaped the town: the convent of Sant Francesc became a hospital and the cemetery opened on the old Capuchin site (1839). In 1865 the Martorell–Tarragona railway arrived, linking Vilafranca with Barcelona.'),
  L('Mientras la filoxera arrasaba Francia, el vino del Penedès vivió una edad de oro. Pero la plaga llegó a la comarca hacia 1887 y destruyó casi todas las viñas. La replantación con pie americano, apoyada por la Estació de Viticultura i Enologia fundada en Vilafranca en 1902, y el auge del cava transformaron el paisaje en el mar de viñas blancas que vemos hoy.',
    'Mentre la fil·loxera arrasava França, el vi del Penedès va viure una edat d\'or. Però la plaga va arribar a la comarca cap al 1887 i va destruir gairebé totes les vinyes. La replantació amb peu americà, amb el suport de l\'Estació de Viticultura i Enologia fundada a Vilafranca el 1902, i l\'auge del cava van transformar el paisatge en el mar de vinyes blanques que veiem avui.',
    'While phylloxera devastated France, Penedès wine enjoyed a golden age. But the plague reached the district around 1887 and destroyed almost every vineyard. Replanting on American rootstock, backed by the Viticulture and Oenology Station founded in Vilafranca in 1902, and the rise of cava turned the landscape into the sea of white-grape vineyards seen today.'),
  L('Fue también el siglo de la Renaixença: vilafranquinos como Manuel Milà i Fontanals, su hermano Pau, Llorens i Barba o los hermanos Vidal i de Valenciano fueron figuras clave de la cultura catalana.',
    'Va ser també el segle de la Renaixença: vilafranquins com Manuel Milà i Fontanals, el seu germà Pau, Llorens i Barba o els germans Vidal i de Valenciano van ser figures clau de la cultura catalana.',
    'It was also the century of the Catalan Renaixença: Vilafranca natives such as Manuel Milà i Fontanals, his brother Pau, Llorens i Barba and the Vidal i de Valenciano brothers were key figures of Catalan culture.')]),
 ('xx', L('Siglo XX: modernismo, guerra y crecimiento', 'Segle XX: modernisme, guerra i creixement', '20th century: Modernisme, war and growth'), 'f-rambla', [
  L('Con la riqueza del vino llegó el modernismo. El arquitecto local Santiago Güell i Grau, arquitecto municipal y alcalde en 1909 y 1922, firmó la fachada de la Casa de la Vila, el mercado de gallinas, la Casa Miró o el Asil Inglada Via. En 1903–1905 se levantó la fachada neogótica de Santa Maria, y en 1920 el templo fue declarado basílica.',
    'Amb la riquesa del vi va arribar el modernisme. L\'arquitecte local Santiago Güell i Grau, arquitecte municipal i alcalde el 1909 i el 1922, va signar la façana de la Casa de la Vila, el mercat de gallines, la Casa Miró o l\'Asil Inglada Via. El 1903–1905 es va aixecar la façana neogòtica de Santa Maria, i el 1920 el temple va ser declarat basílica.',
    'Wine money brought Modernisme. Local architect Santiago Güell i Grau, municipal architect and mayor in 1909 and 1922, designed the Town Hall façade, the poultry market, Casa Miró and the Asil Inglada Via. The neo-Gothic front of Santa Maria went up in 1903–1905, and in 1920 the church was made a basilica.'),
  L('En los años veinte se corrió en las carreteras de los alrededores el Gran Premio Penya Rhin de automovilismo. En 1934 un incendio arrasó el interior de Santa Maria, y la Guerra Civil (1936–1939) trajo bombardeos, la destrucción de patrimonio religioso y la represión de posguerra.',
    'Als anys vint es va córrer a les carreteres dels voltants el Gran Premi Penya Rhin d\'automobilisme. El 1934 un incendi va arrasar l\'interior de Santa Maria, i la Guerra Civil (1936–1939) va portar bombardeigs, la destrucció de patrimoni religiós i la repressió de postguerra.',
    'In the 1920s the Penya Rhin motor-racing Grand Prix was run on the surrounding roads. In 1934 a fire gutted the interior of Santa Maria, and the Civil War (1936–1939) brought bombing, the destruction of religious heritage and post-war repression.'),
  L('Desde los años cincuenta Vilafranca creció con la llegada de familias de toda España, nuevos barrios (l\'Espirall, la Girada, el Molí d\'en Rovira) y la industria del cava y del vino. Hoy tiene unos 41.000 habitantes y es la capital del Alt Penedès y sede de la DO Penedès.',
    'Des dels anys cinquanta Vilafranca va créixer amb l\'arribada de famílies de tot l\'Estat, nous barris (l\'Espirall, la Girada, el Molí d\'en Rovira) i la indústria del cava i del vi. Avui té uns 41.000 habitants i és la capital de l\'Alt Penedès i seu de la DO Penedès.',
    'From the 1950s Vilafranca grew with families arriving from all over Spain, new neighbourhoods (l\'Espirall, la Girada, el Molí d\'en Rovira) and the cava and wine industry. Today it has about 41,000 inhabitants and is the capital of Alt Penedès and home of the DO Penedès.')]),
 ('cast', L('Castells y Festa Major: una ciudad que se construye hacia arriba', 'Castells i Festa Major: una ciutat que es construeix cap amunt', 'Castells and the Festa Major: a town that builds upwards'), 'castells', [
  L('La Festa Major de Sant Fèlix tiene raíces medievales: el Drac de Vilafranca está documentado en 1601 y es la figura de bestiario más antigua conservada de Cataluña. Gigantes, Àliga, Diables, Moixiganga, Gitanes, Bastons, Cercolets, Pastorets… forman uno de los séquitos festivos más ricos del país. La fiesta fue declarada Fiesta Patrimonial de Interés Nacional en 1991.',
    'La Festa Major de Sant Fèlix té arrels medievals: el Drac de Vilafranca està documentat el 1601 i és la figura de bestiari més antiga conservada de Catalunya. Gegants, Àliga, Diables, Moixiganga, Gitanes, Bastons, Cercolets, Pastorets… formen un dels seguicis festius més rics del país. La festa va ser declarada Festa Patrimonial d\'Interès Nacional el 1991.',
    'The Festa Major of Sant Fèlix has medieval roots: the Vilafranca Dragon is recorded in 1601 and is the oldest surviving festival beast in Catalonia. Giants, Eagle, Devils, Moixiganga, Gypsies, stick dancers, Cercolets and Pastorets make up one of the richest festival processions in the country. It was declared a Heritage Festival of National Interest in 1991.'),
  L('Los castells llegaron a Vilafranca desde el Camp de Tarragona en el siglo XIX. En 1948 se fundaron los Castellers de Vilafranca, la colla verde, que en las décadas de 1990 y 2000 descargó por primera vez algunos de los castells más difíciles de la historia. Después llegaron los Falcons (1959), los Xicots (1982) y la Colla Jove Xiquets (2010), disuelta en 2025. En 2010 la UNESCO declaró los castells Patrimonio Inmaterial de la Humanidad.',
    'Els castells van arribar a Vilafranca des del Camp de Tarragona al segle XIX. El 1948 es van fundar els Castellers de Vilafranca, la colla verda, que a les dècades del 1990 i el 2000 va descarregar per primera vegada alguns dels castells més difícils de la història. Després van arribar els Falcons (1959), els Xicots (1982) i la Colla Jove Xiquets (2010), dissolta el 2025. El 2010 la UNESCO va declarar els castells Patrimoni Immaterial de la Humanitat.',
    'Castells reached Vilafranca from the Camp de Tarragona in the 19th century. In 1948 the Castellers de Vilafranca, the green-shirted team, were founded; in the 1990s and 2000s they completed some of the hardest towers ever built for the first time. The Falcons (1959), Xicots (1982) and Colla Jove Xiquets (2010, dissolved in 2025) followed. In 2010 UNESCO inscribed castells as Intangible Cultural Heritage of Humanity.')]),
]

from hist_extra import EXTRA as _HX, NEW as _HN, CRONO
HIST = [(k, t, ph, list(ps) + _HX.get(k, [])) for k, t, ph, ps in HIST]
for _k, _t, _ph, _ps, _after in _HN:
    _i = next((i for i, h in enumerate(HIST) if h[0] == _after), len(HIST) - 1)
    HIST.insert(_i + 1, (_k, _t, _ph, _ps))

def crono(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    rows = ''.join(f'<li><b>{E(y)}</b><span>{E(L3(t, lang))}</span></li>' for y, t in CRONO)
    return band(h2(T_('Cronología', 'Cronologia', 'Timeline'), 'crono') + f'<ol class="vf-crono">{rows}</ol>', soft=True)

def historia_chapters(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    toc = '<ol class="vf-toc">' + ''.join(f'<li><a href="#{k}">{E(L3(t, lang))}</a></li>' for k, t, _, _ in HIST) + \
          f'<li><a href="#crono">{T_("Cronología", "Cronologia", "Timeline")}</a></li><li><a href="{U("personajes", lang)}">{T_("Personajes ilustres", "Personatges il·lustres", "Notable people")} →</a></li></ol>'
    h = band(h2(T_('La historia, capítulo a capítulo', 'La història, capítol a capítol', 'The story, chapter by chapter')) + toc, soft=True)
    for i, (k, t, ph, ps) in enumerate(HIST):
        f = fig(ph, L3(t, lang), E(L3(t, lang)), lang) if has(ph) else ''
        h += band(h2(E(L3(t, lang)), k) + f'<div class="vf-chapter">{f}' + ''.join(f'<p>{E(L3(p, lang))}</p>' for p in ps) + '</div>', soft=bool(i % 2))
    return h + crono(lang)

# ---------------- PERSONAJES ----------------
P = [
 ('p-pere3', 'Pere el Gran', '1240–1285', L('Rey de la Corona de Aragón', 'Rei de la Corona d\'Aragó', 'King of the Crown of Aragon'),
  L('Conquistó Sicilia en 1282 y resistió la cruzada francesa contra Cataluña. Murió en el Palau Reial de Vilafranca el 11 de noviembre de 1285. No nació aquí, pero su muerte une para siempre su nombre al de la villa.',
    'Va conquerir Sicília el 1282 i va resistir la croada francesa contra Catalunya. Va morir al Palau Reial de Vilafranca l\'11 de novembre de 1285. No hi va néixer, però la seva mort uneix per sempre el seu nom al de la vila.',
    'He conquered Sicily in 1282 and held off the French crusade against Catalonia. He died in Vilafranca\'s Royal Palace on 11 November 1285. He was not born here, but his death ties his name to the town for ever.'), False),
 ('p-raffols', 'Maria Ràfols i Bruna', '1781–1853', L('Religiosa, cofundadora de las Hermanas de la Caridad de Santa Ana', 'Religiosa, cofundadora de les Germanes de la Caritat de Santa Anna', 'Nun, co-founder of the Sisters of Charity of St Anne'),
  L('Hija de un molinero, en 1804 viajó a Zaragoza con otras once mujeres para organizar el hospital de Nuestra Señora de Gracia. Fue la primera superiora de la congregación y atendió a heridos y presos durante los Sitios de Zaragoza. Fue beatificada en 1994.',
    'Filla d\'un moliner, el 1804 va viatjar a Saragossa amb onze dones més per organitzar l\'hospital de Nuestra Señora de Gracia. Va ser la primera superiora de la congregació i va atendre ferits i presos durant els Setges de Saragossa. Va ser beatificada el 1994.',
    'A miller\'s daughter, in 1804 she travelled to Zaragoza with eleven other women to organise the hospital of Nuestra Señora de Gracia. She was the congregation\'s first superior and cared for the wounded and prisoners during the Sieges of Zaragoza. She was beatified in 1994.'), True),
 ('p-paumila', 'Pau Milà i Fontanals', '1810–1883', L('Pintor y maestro de artistas', 'Pintor i mestre d\'artistes', 'Painter and teacher of artists'),
  L('Se formó en la Llotja y en Roma con los pintores nazarenos y difundió en Cataluña el romanticismo purista. Catedrático de teoría del arte en la Escuela de Bellas Artes de Barcelona, fue un dinamizador clave de la cultura catalana del siglo XIX.',
    'Es va formar a la Llotja i a Roma amb els pintors natzarens i va difondre a Catalunya el romanticisme purista. Catedràtic de teoria de l\'art a l\'Escola de Belles Arts de Barcelona, va ser un dinamitzador clau de la cultura catalana del segle XIX.',
    'Trained at the Llotja and in Rome among the Nazarene painters, he brought purist Romanticism to Catalonia. As professor of art theory at the Barcelona School of Fine Arts he was a driving force of 19th-century Catalan culture.'), True),
 ('p-mila', 'Manuel Milà i Fontanals', '1818–1884', L('Filólogo, padre de la Renaixença', 'Filòleg, pare de la Renaixença', 'Philologist, father of the Renaixença'),
  L('Catedrático de literatura en la Universidad de Barcelona, fue maestro de Marcelino Menéndez Pelayo y uno de los fundadores de la filología románica en España. Restauró los Juegos Florales en 1859. Tiene monumento en la Rambla de Sant Francesc y está enterrado en el cementerio de Vilafranca.',
    'Catedràtic de literatura a la Universitat de Barcelona, va ser mestre de Marcelino Menéndez Pelayo i un dels fundadors de la filologia romànica a l\'Estat. Va restaurar els Jocs Florals el 1859. Té monument a la Rambla de Sant Francesc i està enterrat al cementiri de Vilafranca.',
    'Professor of literature at the University of Barcelona, he taught Marcelino Menéndez Pelayo and was one of the founders of Romance philology in Spain. He revived the Floral Games in 1859. He has a monument on Rambla de Sant Francesc and is buried in Vilafranca cemetery.'), True),
 ('p-llorens', 'Francesc Xavier Llorens i Barba', '1820–1872', L('Filósofo', 'Filòsof', 'Philosopher'),
  L('Fundó con Ramon Martí d\'Eixalà la Escuela de Filosofía de Barcelona. Su filosofía del sentido común, basada en la observación y la psicología, marcó profundamente el pensamiento catalán. Fue profesor de Torras i Bages.',
    'Va fundar amb Ramon Martí d\'Eixalà l\'Escola de Filosofia de Barcelona. La seva filosofia del sentit comú, basada en l\'observació i la psicologia, va marcar profundament el pensament català. Va ser professor de Torras i Bages.',
    'With Ramon Martí d\'Eixalà he founded the Barcelona School of Philosophy. His common-sense philosophy, grounded in observation and psychology, left a deep mark on Catalan thought. Torras i Bages was among his students.'), True),
 ('p-morgades', 'Josep Morgades i Gili', '1826–1901', L('Obispo de Vic y de Barcelona', 'Bisbe de Vic i de Barcelona', 'Bishop of Vic and Barcelona'),
  L('Obispo de Vic (1882–1899) y de Barcelona (1899–1901). Impulsó la restauración del monasterio de Ripoll, fundó el Museo Episcopal de Vic y defendió el uso del catalán en la predicación.',
    'Bisbe de Vic (1882–1899) i de Barcelona (1899–1901). Va impulsar la restauració del monestir de Ripoll, va fundar el Museu Episcopal de Vic i va defensar l\'ús del català en la predicació.',
    'Bishop of Vic (1882–1899) and Barcelona (1899–1901). He drove the restoration of Ripoll monastery, founded the Episcopal Museum of Vic and defended the use of Catalan in preaching.'), True),
 ('p-gvidal', 'Gaietà Vidal i de Valenciano', '1834–1893', L('Escritor y catedrático', 'Escriptor i catedràtic', 'Writer and professor'),
  L('Con su hermano Eduard fue uno de los primeros novelistas de la Renaixença. Catedrático de geografía histórica en la Universidad de Barcelona, presidió la Academia de Buenas Letras entre 1889 y 1893 y fue secretario de la primera junta del Ateneu Barcelonès.',
    'Amb el seu germà Eduard va ser un dels primers novel·listes de la Renaixença. Catedràtic de geografia històrica a la Universitat de Barcelona, va presidir l\'Acadèmia de Bones Lletres entre el 1889 i el 1893 i va ser secretari de la primera junta de l\'Ateneu Barcelonès.',
    'With his brother Eduard he was one of the first novelists of the Renaixença. Professor of historical geography at the University of Barcelona, he presided over the Academy of Good Letters from 1889 to 1893 and was secretary of the Ateneu Barcelonès\'s first board.'), True),
 ('p-evidal', 'Eduard Vidal i de Valenciano', '1838–1899', L('Dramaturgo y político', 'Dramaturg i polític', 'Playwright and politician'),
  L('Autor de teatro y libretos de zarzuela, militante republicano y miembro de la Academia de Buenas Letras desde 1898. Escribió también con el seudónimo Isidro Llauradó.',
    'Autor de teatre i llibrets de sarsuela, militant republicà i membre de l\'Acadèmia de Bones Lletres des del 1898. També va escriure amb el pseudònim Isidro Llauradó.',
    'Author of plays and zarzuela librettos, a republican activist and member of the Academy of Good Letters from 1898. He also wrote as Isidro Llauradó.'), True),
 ('p-torras', 'Josep Torras i Bages', '1846–1916', L('Obispo de Vic, pensador', 'Bisbe de Vic, pensador', 'Bishop of Vic, thinker'),
  L('Nacido en Les Cabanyes, estudió en Vilafranca, donde vivía su familia en Cal Gomà, hoy biblioteca que lleva su nombre. Su libro La tradició catalana (1892) fue básico para el catalanismo conservador. Pagó el Santo Entierro de Llimona de la cripta de Santa Maria.',
    'Nascut a les Cabanyes, va estudiar a Vilafranca, on vivia la seva família a Cal Gomà, avui la biblioteca que porta el seu nom. El seu llibre La tradició catalana (1892) va ser bàsic per al catalanisme conservador. Va pagar l\'Enterrament de Llimona de la cripta de Santa Maria.',
    'Born in Les Cabanyes, he studied in Vilafranca, where his family lived at Cal Gomà, now the library that bears his name. His book La tradició catalana (1892) was a cornerstone of conservative Catalanism. He paid for Llimona\'s Entombment in the crypt of Santa Maria.'), False),
 ('p-guell', 'Santiago Güell i Grau', '1869–1955', L('Arquitecto y alcalde', 'Arquitecte i alcalde', 'Architect and mayor'),
  L('Arquitecto municipal (1893–1904 y 1910–1918) y alcalde en 1909 y 1922. Su obra, del eclecticismo al modernismo y el noucentisme, define la imagen de Vilafranca: la Casa de la Vila, el mercado de gallinas (hoy Casa de la Festa Major), la Casa Miró, la Farmàcia Guasch, Mascaró o el Asil Inglada Via.',
    'Arquitecte municipal (1893–1904 i 1910–1918) i alcalde el 1909 i el 1922. La seva obra, de l\'eclecticisme al modernisme i el noucentisme, defineix la imatge de Vilafranca: la Casa de la Vila, el mercat de gallines (avui Casa de la Festa Major), la Casa Miró, la Farmàcia Guasch, Mascaró o l\'Asil Inglada Via.',
    'Municipal architect (1893–1904 and 1910–1918) and mayor in 1909 and 1922. His work, ranging from eclecticism through Modernisme to Noucentisme, defines Vilafranca\'s look: the Town Hall, the poultry market (now the Festa Major House), Casa Miró, Farmàcia Guasch, Mascaró and the Asil Inglada Via.'), True),
 ('p-dors', 'Eugeni d\'Ors', '1881–1954', L('Escritor y filósofo, creador del noucentisme', 'Escriptor i filòsof, creador del noucentisme', 'Writer and philosopher, founder of Noucentisme'),
  L('Nacido en Barcelona, con su Glosari dio nombre e ideas al noucentisme. Pasó sus últimos años en el Penedès y está enterrado en el cementerio de Vilafranca.',
    'Nascut a Barcelona, amb el seu Glosari va donar nom i idees al noucentisme. Va passar els darrers anys al Penedès i està enterrat al cementiri de Vilafranca.',
    'Born in Barcelona, he gave Noucentisme its name and ideas through his Glosari. He spent his last years in the Penedès and is buried in Vilafranca cemetery.'), False),
 ('p-via', 'Ferran Via i Freixas', '1884–1970', L('Pianista', 'Pianista', 'Pianist'),
  L('Alumno predilecto de Enric Granados, debutó en París en 1911 y dio conciertos por toda Europa. Desde 1920 vivió en Lyon, donde fue profesor y luego director de la Escuela de Arte.',
    'Deixeble predilecte d\'Enric Granados, va debutar a París el 1911 i va fer concerts arreu d\'Europa. Des del 1920 va viure a Lió, on va ser professor i després director de l\'Escola d\'Art.',
    'Enric Granados\'s favourite pupil, he made his Paris debut in 1911 and performed across Europe. From 1920 he lived in Lyon, where he taught and later directed the School of Art.'), True),
 ('p-bonet', 'Albert Bonet i Marrugat', '1894–1974', L('Sacerdote y escritor', 'Sacerdot i escriptor', 'Priest and writer'),
  L('Doctor en teología y filosofía y canónigo de Barcelona, fundó la Federació de Joves Cristians de Catalunya, el gran movimiento juvenil católico de los años treinta.',
    'Doctor en teologia i filosofia i canonge de Barcelona, va fundar la Federació de Joves Cristians de Catalunya, el gran moviment juvenil catòlic dels anys trenta.',
    'A doctor of theology and philosophy and canon of Barcelona, he founded the Federation of Young Christians of Catalonia, the great Catholic youth movement of the 1930s.'), True),
 ('p-calvet', 'Ferran Calvet i Prats', '1903–1988', L('Bioquímico', 'Bioquímic', 'Biochemist'),
  L('Doctor por Oxford, trabajó en Múnich con el Nobel Heinrich Wieland. Fue catedrático de química orgánica en Santiago de Compostela y el primer catedrático de bioquímica de la Universidad de Barcelona. Su hermana Dolors Calvet fue pianista, compositora y poeta.',
    'Doctor per Oxford, va treballar a Munic amb el Nobel Heinrich Wieland. Va ser catedràtic de química orgànica a Santiago de Compostel·la i el primer catedràtic de bioquímica de la Universitat de Barcelona. La seva germana Dolors Calvet va ser pianista, compositora i poeta.',
    'With a doctorate from Oxford, he worked in Munich with Nobel laureate Heinrich Wieland. He held the chair of organic chemistry in Santiago de Compostela and became the first professor of biochemistry at the University of Barcelona. His sister Dolors Calvet was a pianist, composer and poet.'), True),
 ('p-saavedra', 'Anna Maria de Saavedra i de Macià', '1905–2001', L('Escritora y maestra', 'Escriptora i mestra', 'Writer and teacher'),
  L('Licenciada en Filosofía y Letras en 1930, enseñó catalán y latín en el Institut Escola de la Generalitat entre 1932 y 1939. Escribió poesía, ensayo y obras pedagógicas.',
    'Llicenciada en Filosofia i Lletres el 1930, va ensenyar català i llatí a l\'Institut Escola de la Generalitat entre el 1932 i el 1939. Va escriure poesia, assaig i obres pedagògiques.',
    'She graduated in Arts in 1930 and taught Catalan and Latin at the Generalitat\'s Institut Escola from 1932 to 1939. She wrote poetry, essays and teaching books.'), True),
 ('p-grases', 'Pere Grases i González', '1909–2004', L('Humanista y bibliógrafo', 'Humanista i bibliògraf', 'Humanist and bibliographer'),
  L('Exiliado tras la Guerra Civil, se instaló en Venezuela, donde se convirtió en el gran estudioso de Andrés Bello y de la historia del libro venezolano. Es una figura clave del exilio cultural catalán en América.',
    'Exiliat després de la Guerra Civil, es va instal·lar a Veneçuela, on es va convertir en el gran estudiós d\'Andrés Bello i de la història del llibre veneçolà. És una figura clau de l\'exili cultural català a Amèrica.',
    'Exiled after the Civil War, he settled in Venezuela, where he became the leading scholar of Andrés Bello and of the history of the Venezuelan book. He is a key figure of the Catalan cultural exile in the Americas.'), True),
 ('p-marcal', 'Fra Marçal de Vilafranca', '1917–1936', L('Fraile capuchino, beato', 'Frare caputxí, beat', 'Capuchin friar, Blessed'),
  L('Carles Canyes i Santacana estudiaba para fraile capuchino cuando fue asesinado en Barcelona el 20 de agosto de 1936. Fue beatificado en 2015 con los mártires capuchinos de Cataluña.',
    'Carles Canyes i Santacana estudiava per a frare caputxí quan va ser assassinat a Barcelona el 20 d\'agost de 1936. Va ser beatificat el 2015 amb els màrtirs caputxins de Catalunya.',
    'Carles Canyes i Santacana was training as a Capuchin friar when he was killed in Barcelona on 20 August 1936. He was beatified in 2015 with the Capuchin martyrs of Catalonia.'), True),
 ('p-callejo', 'Lluís Callejo i Creus', '1930–1987', L('Ingeniero y compositor electroacústico', 'Enginyer i compositor electroacústic', 'Engineer and electroacoustic composer'),
  L('Ingeniero industrial especializado en electrónica, dirigió coros en su juventud y, desde 1968, con Josep Maria Mestres Quadreny, fue pionero de la música electroacústica en Cataluña.',
    'Enginyer industrial especialitzat en electrònica, va dirigir corals de jove i, des del 1968, amb Josep Maria Mestres Quadreny, va ser pioner de la música electroacústica a Catalunya.',
    'An industrial engineer specialising in electronics, he conducted choirs as a young man and, from 1968, with Josep Maria Mestres Quadreny, pioneered electroacoustic music in Catalonia.'), True),
 ('p-soler', 'Josep Soler i Sardà', '1935–2022', L('Compositor', 'Compositor', 'Composer'),
  L('Uno de los grandes compositores catalanes del siglo XX, autor de numerosas óperas y obras sinfónicas. Recibió el Premio Nacional de Música (2009), el Premi Nacional de Música de Catalunya (2001) y el Premio Tomás Luis de Victoria (2011). Está enterrado en Vilafranca.',
    'Un dels grans compositors catalans del segle XX, autor de nombroses òperes i obres simfòniques. Va rebre el Premio Nacional de Música (2009), el Premi Nacional de Música de Catalunya (2001) i el Premi Tomás Luis de Victoria (2011). Està enterrat a Vilafranca.',
    'One of the great Catalan composers of the 20th century, author of many operas and symphonic works. He received Spain\'s National Music Prize (2009), the Catalan National Music Prize (2001) and the Tomás Luis de Victoria Prize (2011). He is buried in Vilafranca.'), True),
]

def personajes(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    head = pagehead(lang, [(T_('Historia y curiosidades', 'Història i curiositats', 'History and curiosities'), U('historia', lang)), (T_('Personajes', 'Personatges', 'Notable people'), None)],
        T_('Historia', 'Història', 'History'), T_('Personajes ilustres de Vilafranca del Penedès', 'Personatges il·lustres de Vilafranca del Penedès', 'Notable people of Vilafranca del Penedès'),
        T_('Reyes, filósofos, artistas, científicos y religiosos que nacieron en Vilafranca o dejaron su huella en ella, por orden cronológico.',
           'Reis, filòsofs, artistes, científics i religiosos que van néixer a Vilafranca o hi van deixar petjada, per ordre cronològic.',
           'Kings, philosophers, artists, scientists and religious figures who were born in Vilafranca or left their mark on it, in chronological order.'),
        'f-monument', T_('Monumento a los Castellers', 'Monument als Castellers', 'Castellers Monument'))
    cards = ''
    for k, n, yrs, role, bio, born in P:
        im = (f'<figure class="vf-person__ph">{img(k, n)}</figure>') if has(k) else f'<div class="vf-person__ph vf-person__ph--none" aria-hidden="true">{E("".join(w[0] for w in n.split()[:2] if w[0].isupper()))}</div>'
        cr = f'<p class="vf-cr">{credit(k, lang)}</p>' if has(k) else ''
        tag = T_('Nacido/a en Vilafranca', 'Nascut/da a Vilafranca', 'Born in Vilafranca') if born else T_('Vinculado/a a Vilafranca', 'Vinculat/da a Vilafranca', 'Linked to Vilafranca')
        cards += f'<article class="vf-person" id="{k}">{im}<div><h3>{E(n)}</h3><p class="vf-meta">{yrs} · {E(L3(role, lang))} · <span class="vf-tag">{tag}</span></p><p>{E(L3(bio, lang))}</p>{cr}</div></article>'
    main = band(f'<div class="vf-people">{cards}</div>')
    note = band(f'<p class="vf-src">{T_("Fuentes: Viquipèdia, Enciclopèdia Catalana y Ajuntament de Vilafranca. Esta lista crece: si echas en falta a alguien, ", "Fonts: Viquipèdia, Enciclopèdia Catalana i Ajuntament de Vilafranca. Aquesta llista creix: si hi trobes a faltar algú, ", "Sources: Catalan Wikipedia, Enciclopèdia Catalana and Vilafranca Town Council. This list keeps growing: if someone is missing, ")}<a href="{U("voz", lang)}">{T_("cuéntanoslo", "explica-ho", "tell us")}</a>.</p>' +
                more_link(T_('Historia de Vilafranca del Penedès', 'Història de Vilafranca del Penedès', 'History of Vilafranca del Penedès'), U('historia', lang)), soft=True)
    return (T_('Personajes ilustres de Vilafranca del Penedès', 'Personatges il·lustres de Vilafranca del Penedès', 'Notable people of Vilafranca del Penedès'),
            T_('Milà i Fontanals, Maria Ràfols, Santiago Güell, Josep Soler y otros personajes clave de la historia de Vilafranca del Penedès.', 'Milà i Fontanals, Maria Ràfols, Santiago Güell, Josep Soler i altres personatges clau de la història de Vilafranca del Penedès.', 'Milà i Fontanals, Maria Ràfols, Santiago Güell, Josep Soler and other key figures in the history of Vilafranca del Penedès.'),
            head + main + note, 'historia')

# ---------------- DEPORTE / TRANSPORTE / APARCAR (bloques extra) ----------------
def deporte_extra(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    inst = info([
     (T_('Complex Aquàtic', 'Complex Aquàtic', 'Aquatic Centre'), T_('Antic Camí de Sant Martí, 12. Piscinas cubiertas y de verano, gimnasio municipal, actividades dirigidas y cursos de natación para todas las edades.', 'Antic Camí de Sant Martí, 12. Piscines cobertes i d\'estiu, gimnàs municipal, activitats dirigides i cursos de natació per a totes les edats.', 'Antic Camí de Sant Martí, 12. Indoor and summer pools, municipal gym, classes and swimming courses for all ages.')),
     (T_('Zona Esportiva (Sant Julià)', 'Zona Esportiva (Sant Julià)', 'Sports Zone (Sant Julià)'), T_('Campos de fútbol de césped artificial y natural, pistas de atletismo y el Pavelló Poliesportiu Nou, junto a la avenida de Catalunya.', 'Camps de futbol de gespa artificial i natural, pistes d\'atletisme i el Pavelló Poliesportiu Nou, al costat de l\'avinguda de Catalunya.', 'Artificial and natural grass football pitches, athletics track and the new sports hall, next to Avinguda de Catalunya.')),
     (T_('Pabellones', 'Pavellons', 'Sports halls'), T_('Pavelló d\'Hoquei con pista cubierta anexa, Pavelló Firal (también de uso deportivo), Pavelló Nou y Pavelló Joan Marquès.', 'Pavelló d\'Hoquei amb pista coberta annexa, Pavelló Firal (també d\'ús esportiu), Pavelló Nou i Pavelló Joan Marquès.', 'Hockey hall with an adjoining covered court, the Fair Hall (also used for sport), the New Hall and the Joan Marquès hall.')),
     (T_('Campo de l\'Espirall', 'Camp de l\'Espirall', 'L\'Espirall pitch'), T_('Lo gestiona el Club Futbol Base Marc Bartra, la escuela de fútbol que lleva el nombre del jugador internacional criado en el Penedès.', 'El gestiona el Club Futbol Base Marc Bartra, l\'escola de futbol que porta el nom del jugador internacional criat al Penedès.', 'Run by Club Futbol Base Marc Bartra, the football school named after the international player raised in the Penedès.')),
    ])
    clubs = tiles([
     (T_('Hockey patines', 'Hoquei patins', 'Roller hockey'), 'Club Patí Vilafranca', None, T_('El deporte con más tradición de la ciudad, con equipos en categorías nacionales y una gran cantera.', 'L\'esport amb més tradició de la ciutat, amb equips a categories estatals i una gran pedrera.', 'The town\'s most traditional sport, with teams in national leagues and a big youth academy.')),
     (T_('Fútbol', 'Futbol', 'Football'), 'FC Vilafranca · Fundació Atlètic Vilafranca', None, T_('Fútbol base y senior en la Zona Esportiva.', 'Futbol base i sènior a la Zona Esportiva.', 'Youth and senior football at the Sports Zone.')),
     (T_('Tenis', 'Tennis', 'Tennis'), 'Club Tennis Vilafranca', None, T_('Fundado en 1970, con instalaciones en el Pla dels Cavalls (Pacs del Penedès): 11 pistas, squash y piscinas. Organiza un torneo internacional ATP desde 1995.', 'Fundat el 1970, amb instal·lacions al Pla dels Cavalls (Pacs del Penedès): 11 pistes, esquaix i piscines. Organitza un torneig internacional ATP des del 1995.', 'Founded in 1970, with grounds at Pla dels Cavalls (Pacs del Penedès): 11 courts, squash and pools. It has hosted an international ATP tournament since 1995.')),
     (T_('Castells', 'Castells', 'Castells'), T_('Castellers, Xicots y Falcons', 'Castellers, Xicots i Falcons', 'Castellers, Xicots and Falcons'), None, T_('También es deporte: Castellers de Vilafranca, Xicots y Falcons ensayan varias tardes a la semana y aceptan gente nueva.', 'També és esport: Castellers de Vilafranca, Xicots i Falcons assagen diverses tardes a la setmana i accepten gent nova.', 'It is a sport too: Castellers de Vilafranca, Xicots and Falcons rehearse several evenings a week and welcome newcomers.')),
    ], four=True)
    aire = info([
     (T_('Correr y caminar', 'Córrer i caminar', 'Running and walking'), T_('La subida a la ermita de Sant Pau (unos 45 minutos desde el centro) y los caminos rurales entre viñas hacia Pacs, Sant Miquel d\'Olèrdola o la Granada.', 'La pujada a l\'ermita de Sant Pau (uns 45 minuts des del centre) i els camins rurals entre vinyes cap a Pacs, Sant Miquel d\'Olèrdola o la Granada.', 'The climb to Sant Pau hermitage (about 45 minutes from the centre) and country tracks through vineyards towards Pacs, Sant Miquel d\'Olèrdola or La Granada.')),
     (T_('Bicicleta', 'Bicicleta', 'Cycling'), T_('El Penedès es llano y está lleno de pistas entre viñas: hay rutas de enoturismo en bici y el Garraf queda a media hora.', 'El Penedès és pla i ple de pistes entre vinyes: hi ha rutes d\'enoturisme en bici i el Garraf queda a mitja hora.', 'The Penedès is flat and criss-crossed with vineyard tracks: there are wine-touring bike routes, and the Garraf hills are half an hour away.')),
     (T_('Un poco de historia', 'Una mica d\'història', 'A bit of history'), T_('En los años veinte se disputó en las carreteras entre Vilafranca, Santa Margarida i els Monjos y la Múnia el Gran Premio Penya Rhin de automovilismo.', 'Als anys vint es va disputar a les carreteres entre Vilafranca, Santa Margarida i els Monjos i la Múnia el Gran Premi Penya Rhin d\'automobilisme.', 'In the 1920s the Penya Rhin motor-racing Grand Prix was held on the roads between Vilafranca, Santa Margarida i els Monjos and La Múnia.')),
    ])
    return (band(h2(T_('Instalaciones municipales', 'Instal·lacions municipals', 'Municipal facilities'), 'instalaciones') + inst) +
            band(h2(T_('Clubes con historia', 'Clubs amb història', 'Clubs with history'), 'clubes') + clubs, soft=True) +
            band(h2(T_('Deporte al aire libre', 'Esport a l\'aire lliure', 'Outdoor sport'), 'aire-libre') + aire +
                 f'<p class="vf-src">{T_("Inscripciones y horarios de las instalaciones municipales en", "Inscripcions i horaris de les instal·lacions municipals a", "Registration and opening times for municipal facilities at")} <a href="https://www.vilafranca.cat" rel="noopener">vilafranca.cat ↗</a></p>'))

def transporte_extra(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    bus = ('<div class="vf-lines">' + ''.join(f'<div class="vf-line" style="--c:{c}"><b>{n}</b><p>{E(d)}</p></div>' for c, n, d in [
        ('#C62828', T_('Línea 1 · roja', 'Línia 1 · vermella', 'Line 1 · red'), T_('Hospital Comarcal, estación de autobuses, centro sociosanitario Ricard Fortuny y otros puntos de la ciudad.', 'Hospital Comarcal, estació d\'autobusos, centre sociosanitari Ricard Fortuny i altres punts de la ciutat.', 'District Hospital, bus station, Ricard Fortuny care centre and other stops around town.')),
        ('#2E7D32', T_('Línea 2 · verde', 'Línia 2 · verda', 'Line 2 · green'), T_('Hospital Comarcal, estación de tren, Zona Esportiva y otros puntos.', 'Hospital Comarcal, estació de tren, Zona Esportiva i altres punts.', 'District Hospital, train station, Sports Zone and other stops.')),
        ('#1565C0', T_('Línea 3 · azul', 'Línia 3 · blava', 'Line 3 · blue'), T_('Hospital Comarcal, centro, estaciones de autobús y tren, y otros puntos.', 'Hospital Comarcal, centre, estacions d\'autobús i tren, i altres punts.', 'District Hospital, town centre, bus and train stations, and other stops.')),
    ]) + '</div>')
    inter = info([
     ('Hispano Igualadina', T_('Barcelona (Sants y Universitat), Igualada, Montserrat, Valls, Reus, Montblanc y las Terres de l\'Ebre, además de los pueblos del Alt Penedès (Sant Martí Sarroca, Pontons, Mediona, la Granada…).', 'Barcelona (Sants i Universitat), Igualada, Montserrat, Valls, Reus, Montblanc i les Terres de l\'Ebre, a més dels pobles de l\'Alt Penedès (Sant Martí Sarroca, Pontons, Mediona, la Granada…).', 'Barcelona (Sants and Universitat), Igualada, Montserrat, Valls, Reus, Montblanc and the Ebro lands, plus Alt Penedès villages (Sant Martí Sarroca, Pontons, Mediona, La Granada…).')),
     ('La Plana', T_('Vilanova i la Geltrú y Sitges: la conexión con la costa del Garraf.', 'Vilanova i la Geltrú i Sitges: la connexió amb la costa del Garraf.', 'Vilanova i la Geltrú and Sitges: the link with the Garraf coast.')),
     ('ALSA', T_('Tarragona, Valencia, Alicante y Andalucía (Granada, Málaga, Sevilla, Córdoba, Almería).', 'Tarragona, València, Alacant i Andalusia (Granada, Màlaga, Sevilla, Còrdova, Almeria).', 'Tarragona, Valencia, Alicante and Andalusia (Granada, Málaga, Seville, Córdoba, Almería).')),
     ('Nitbus', T_('Autobuses nocturnos a Barcelona por la costa: N30 (Vilafranca–Vilanova–Sitges–Barcelona) y N31 (vía Cubelles).', 'Autobusos nocturns a Barcelona per la costa: N30 (Vilafranca–Vilanova–Sitges–Barcelona) i N31 (via Cubelles).', 'Night buses to Barcelona along the coast: N30 (Vilafranca–Vilanova–Sitges–Barcelona) and N31 (via Cubelles).')),
    ])
    tren = info([
     (T_('Rodalies R4', 'Rodalies R4', 'Rodalies R4'), T_('La estación está en la plaça de l\'Estació. La R4 va de Sant Vicenç de Calders a Manresa pasando por Sant Sadurní, Martorell y Barcelona (Sants, plaça de Catalunya). Trenes cada 30 minutos aproximadamente.', 'L\'estació és a la plaça de l\'Estació. L\'R4 va de Sant Vicenç de Calders a Manresa passant per Sant Sadurní, Martorell i Barcelona (Sants, plaça de Catalunya). Trens cada 30 minuts aproximadament.', 'The station is on Plaça de l\'Estació. The R4 runs from Sant Vicenç de Calders to Manresa via Sant Sadurní, Martorell and Barcelona (Sants, Plaça de Catalunya). Trains roughly every 30 minutes.')),
     (T_('Desde 1865', 'Des del 1865', 'Since 1865'), T_('El tren llegó con la línea de Martorell a Tarragona. Las obras del AVE soterraron las vías y dejaron espacio para una futura rambla y una nueva estación.', 'El tren va arribar amb la línia de Martorell a Tarragona. Les obres de l\'AVE van soterrar les vies i van deixar espai per a una futura rambla i una nova estació.', 'The railway arrived with the Martorell–Tarragona line. High-speed rail works put the tracks underground, freeing space for a future boulevard and a new station.')),
     (T_('Alta velocidad', 'Alta velocitat', 'High-speed rail'), T_('La línea Madrid–Barcelona–Francia pasa bajo la ciudad, pero los trenes de alta velocidad no paran. Está prevista una estación entre Vilafranca y la Granada.', 'La línia Madrid–Barcelona–França passa sota la ciutat, però els trens d\'alta velocitat no hi paren. Està prevista una estació entre Vilafranca i la Granada.', 'The Madrid–Barcelona–France line runs beneath the town, but high-speed trains do not stop. A station is planned between Vilafranca and La Granada.')),
    ])
    car = info([
     ('AP-7', T_('Autopista del Mediterráneo, salida Vilafranca. Barcelona a unos 45 minutos y Tarragona a unos 40.', 'Autopista de la Mediterrània, sortida Vilafranca. Barcelona a uns 45 minuts i Tarragona a uns 40.', 'Mediterranean motorway, Vilafranca exit. Barcelona about 45 minutes, Tarragona about 40.')),
     ('N-340', T_('La antigua carretera de Barcelona a Tarragona, que sigue el trazado de la Via Augusta.', 'L\'antiga carretera de Barcelona a Tarragona, que segueix el traçat de la Via Augusta.', 'The old Barcelona–Tarragona road, following the line of the Via Augusta.')),
     ('C-15', T_('Une el Garraf (Vilanova i la Geltrú) con Igualada pasando por Vilafranca.', 'Uneix el Garraf (Vilanova i la Geltrú) amb Igualada passant per Vilafranca.', 'Links the Garraf coast (Vilanova i la Geltrú) with Igualada via Vilafranca.')),
    ])
    return (band(h2(T_('Tren', 'Tren', 'Train'), 'tren') + tren) +
            band(h2(T_('Bus urbano: tres líneas', 'Bus urbà: tres línies', 'Town buses: three lines'), 'bus-urbano') + f'<p>{T_("Vilafranca se recorre bien a pie, pero tres líneas de autobús urbano unen los barrios con el Hospital Comarcal, las estaciones y el centro.", "Vilafranca es recorre bé a peu, però tres línies d\'autobús urbà uneixen els barris amb l\'Hospital Comarcal, les estacions i el centre.", "Vilafranca is easy to walk, but three town bus lines connect the neighbourhoods with the District Hospital, the stations and the centre.")}</p>' + bus, soft=True) +
            band(h2(T_('Autobuses interurbanos', 'Autobusos interurbans', 'Intercity buses'), 'interurbano') + f'<p>{T_("La estación de autobuses está en la Rambla de la Girada.", "L\'estació d\'autobusos és a la Rambla de la Girada.", "The bus station is on Rambla de la Girada.")}</p>' + inter) +
            band(h2(T_('Carreteras', 'Carreteres', 'Roads'), 'carreteras') + car, soft=True))

def aparcar_extra(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    tips = info([
     (T_('Si vienes de visita', 'Si véns de visita', 'If you are visiting'), T_('Lo más cómodo es aparcar en el Saba de la plaça del Penedès, junto a la estación: en cinco minutos a pie estás en la plaça de Jaume I.', 'El més còmode és aparcar al Saba de la plaça del Penedès, al costat de l\'estació: en cinc minuts a peu ets a la plaça de Jaume I.', 'The easiest option is the Saba car park on Plaça del Penedès, next to the station: Plaça de Jaume I is five minutes\' walk away.')),
     (T_('Gratis y a diez minutos', 'Gratis i a deu minuts', 'Free, ten minutes away'), T_('Los aparcamientos de superficie de las afueras del centro (l\'Espiga, Llevant, Pati de la Serra, Pla del Diable) son gratuitos y suelen tener sitio entre semana.', 'Els aparcaments en superfície dels afores del centre (l\'Espiga, Llevant, Pati de la Serra, Pla del Diable) són gratuïts i solen tenir lloc entre setmana.', 'The surface car parks on the edge of the centre (l\'Espiga, Llevant, Pati de la Serra, Pla del Diable) are free and usually have space on weekdays.')),
     (T_('Coche eléctrico', 'Cotxe elèctric', 'Electric cars'), T_('Hay puntos de recarga en el aparcamiento de la plaça del Penedès y en varios puntos municipales. Consulta el mapa actualizado en electromaps o en la app de tu operador.', 'Hi ha punts de recàrrega a l\'aparcament de la plaça del Penedès i en diversos punts municipals. Consulta el mapa actualitzat a electromaps o a l\'app del teu operador.', 'There are chargers in the Plaça del Penedès car park and at several municipal points. Check an up-to-date map on Electromaps or your provider\'s app.')),
     (T_('Autocaravanas', 'Autocaravanes', 'Motorhomes'), T_('No se puede pernoctar en el centro. Pregunta en la Oficina de Turismo por las zonas habilitadas más cercanas.', 'No s\'hi pot pernoctar al centre. Pregunta a l\'Oficina de Turisme per les zones habilitades més properes.', 'Overnight stays are not allowed in the centre. Ask the Tourist Office about the nearest designated areas.')),
     (T_('Movilidad reducida', 'Mobilitat reduïda', 'Reduced mobility'), T_('Hay plazas reservadas en los aparcamientos y en las calles cercanas a los equipamientos. Con la tarjeta de aparcamiento puedes acceder a algunas zonas restringidas.', 'Hi ha places reservades als aparcaments i als carrers propers als equipaments. Amb la targeta d\'aparcament pots accedir a algunes zones restringides.', 'There are reserved spaces in car parks and on streets near public buildings. Blue-badge holders can enter some restricted areas.')),
     (T_('Bicis y motos', 'Bicis i motos', 'Bikes and motorbikes'), T_('Hay aparcabicis en la estación, en las Ramblas y en los equipamientos; las motos tienen zonas señalizadas en el centro.', 'Hi ha aparcabicis a l\'estació, a les Rambles i als equipaments; les motos tenen zones senyalitzades al centre.', 'There are bike racks at the station, on the Ramblas and at public buildings; motorbikes have marked bays in the centre.')),
    ])
    return band(h2(T_('Consejos para aparcar', 'Consells per aparcar', 'Parking tips'), 'consejos') + tips, soft=True)

def inject(m, extra):
    i = m.find('</section>')
    return m if i < 0 else m[:i + 10] + extra + m[i + 10:]
