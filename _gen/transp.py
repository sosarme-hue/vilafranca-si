# Ampliación de Transporte y Aparcar: ubicaciones (Google Maps, dic. 2026) y fuentes oficiales
import json
from kit import *  # noqa
from vsite import LI

def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]
def L3(x, lang): return x if isinstance(x, str) else x[LI[lang]]
GM = 'https://www.google.com/maps?cid='

# (nombre, dirección, lat, lon, cid, nota(es,ca,en), web)
TRANS = [
 (("Tren", "Tren", "Train"), [
  ("Estació de Salou-PortAventura", ("Junto a PortAventura, acceso por la avenida Pere Molas", "Al costat de PortAventura, accés per l'avinguda Pere Molas", "Next to PortAventura, access from Avinguda Pere Molas"), 41.0884374, 1.1460483, "4766282863060002181",
   ("Rodalies R16, R17 y RT2. Es la estación de Salou desde 2020.", "Rodalies R16, R17 i RT2. És l'estació de Salou des del 2020.", "Rodalies R16, R17 and RT2. Salou's station since 2020."), "https://rodalies.gencat.cat/"),
  ("Estació de Vila-seca", ("Vila-seca, línea de Reus", "Vila-seca, línia de Reus", "Vila-seca, Reus line"), 41.1128193, 1.1503788, "2883626539654466719",
   ("Trenes regionales hacia Reus, Lleida y Barcelona por Reus.", "Trens regionals cap a Reus, Lleida i Barcelona per Reus.", "Regional trains to Reus, Lleida and Barcelona via Reus."), "https://www.renfe.com/"),
 ]),
 (("Autobús", "Autobús", "Bus"), [
  ("Estació d'autobusos de Salou", ("Centro, junto a la calle Carles Roig", "Centre, al costat del carrer de Carles Roig", "Town centre, by Carrer de Carles Roig"), 41.0741411, 1.1397849, "14252303177666564096",
   ("Salidas de Plana hacia Tarragona, Reus, Cambrils, aeropuertos y Barcelona.", "Sortides de Plana cap a Tarragona, Reus, Cambrils, aeroports i Barcelona.", "Plana departures to Tarragona, Reus, Cambrils, the airports and Barcelona."), "https://www.busplana.com/"),
  ("Parada Pg. de Jaume I (Patronat de Turisme)", ("Passeig de Jaume I, delante de la oficina de turismo", "Passeig de Jaume I, davant de l'oficina de turisme", "Passeig de Jaume I, outside the tourist office"), 41.075249, 1.134223, "5046357458327816659",
   ("Parada del frente marítimo.", "Parada del front marítim.", "Seafront stop."), None),
  ("Parada Carles Buïgas, 43", ("Carrer de Carles Buïgas, 43", "Carrer de Carles Buïgas, 43", "Carrer de Carles Buïgas, 43"), 41.0718508, 1.1499999, "3086788274156109191",
   ("Zona hotelera, hacia La Pineda y PortAventura.", "Zona hotelera, cap a la Pineda i PortAventura.", "Hotel area, towards La Pineda and PortAventura."), None),
  ("Parada PortAventura", ("Entrada del resort", "Entrada del resort", "Resort entrance"), 41.0871327, 1.1459429, "16151091446559174863",
   ("Junto a la estación de tren.", "Al costat de l'estació de tren.", "Next to the railway station."), None),
  ("Parada Plana La Pineda", ("Passeig de Pau Casals, 45, La Pineda", "Passeig de Pau Casals, 45, la Pineda", "Passeig de Pau Casals, 45, La Pineda"), 41.0713708, 1.1793483, "2009619196062705739",
   ("Paseo marítimo de La Pineda.", "Passeig marítim de la Pineda.", "La Pineda seafront."), None),
 ]),
 (("Taxi", "Taxi", "Taxi"), [
  ("Taxi Salou (central)", ("Tel. 977 38 50 50", "Tel. 977 38 50 50", "Tel. +34 977 38 50 50"), 41.0786765, 1.1415651, "14947130484139566523",
   ("Servicio 24 h, vehículos de 6 plazas y uno adaptado.", "Servei 24 h, vehicles de 6 places i un d'adaptat.", "24-hour service, 6-seat vehicles and one accessible car."), "http://www.saloutaxi.es/"),
  ("Parada Font Lluminosa", ("Carrer de Rembrandt Van Rijn", "Carrer de Rembrandt Van Rijn", "Carrer de Rembrandt Van Rijn"), 41.072696, 1.1444065, "4910413201619476347", None, None),
  ("Parada Via Roma", ("Via Roma, 32", "Via Roma, 32", "Via Roma, 32"), 41.0803109, 1.1366139, "3908841753155472921", None, None),
 ]),
 (("Información y bici", "Informació i bici", "Information and bikes"), [
  ("Oficina de Turisme de Salou", ("Passeig de Jaume I, 4", "Passeig de Jaume I, 4", "Passeig de Jaume I, 4"), 41.0754771, 1.1334947, "17649310561080472526", ("Tel. 977 35 01 02.", "Tel. 977 35 01 02.", "Tel. +34 977 35 01 02."), None),
  ("Oficina de Turisme Plaça d'Europa", ("Plaça d'Europa", "Plaça d'Europa", "Plaça d'Europa"), 41.0772916, 1.1438874, "16255927876092676323", None, None),
  ("Oficina de Turisme de La Pineda", ("Passeig de Pau Casals, 118", "Passeig de Pau Casals, 118", "Passeig de Pau Casals, 118"), 41.0817488, 1.1839663, "12649186142252199117", ("Tel. 977 37 30 37.", "Tel. 977 37 30 37.", "Tel. +34 977 37 30 37."), None),
  ("Parada del tren turístico (puerto)", ("Puerto deportivo de Salou", "Port esportiu de Salou", "Salou marina"), 41.0752837, 1.1329708, "13770378790271760097", ("Funciona en temporada.", "Funciona en temporada.", "Runs in season."), None),
  ("Bike Rent Salou", ("Passeig de Jaume I, 14, local 5", "Passeig de Jaume I, 14, local 5", "Passeig de Jaume I, 14, unit 5"), 41.0750028, 1.1368668, "6586172727349357545", ("Alquiler de bicicletas.", "Lloguer de bicicletes.", "Bike rental."), "https://bikerentsalou.com/"),
  ("Drac Beach Rent", ("Plaça d'Europa, 11", "Plaça d'Europa, 11", "Plaça d'Europa, 11"), 41.07708, 1.1450105, "7478943738366273805", ("Bicis, motos y scooters para movilidad reducida.", "Bicis, motos i scooters per a mobilitat reduïda.", "Bikes, motorbikes and mobility scooters."), "http://www.dracbeach.com/"),
 ]),
]

PARK = [
 (("Aparcamientos de pago en el centro", "Aparcaments de pagament al centre", "Paid car parks in the centre"), [
  ("Pàrquing APK2 Platja de Llevant", ("Carrer de Logronyo, s/n", "Carrer de Logronyo, s/n", "Carrer de Logronyo, s/n"), 41.075028, 1.148361, "13722391840308095359",
   ("Subterráneo, vigilado 24 h, ascensor y plazas para personas con movilidad reducida.", "Subterrani, vigilat 24 h, ascensor i places per a persones amb mobilitat reduïda.", "Underground, 24-hour security, lift and accessible spaces."), "https://apk2gestion.com/es/parking/playa-de-levante"),
  ("Parking Saba Corona d'Aragó", ("Plaça Corona d'Aragó, Carrer de Navarra", "Plaça Corona d'Aragó, Carrer de Navarra", "Plaça Corona d'Aragó, Carrer de Navarra"), 41.0757578, 1.1461436, "15381904684860989668",
   ("Abierto 24 h, altura máxima 2,10 m, reserva online.", "Obert 24 h, alçada màxima 2,10 m, reserva en línia.", "Open 24 h, max height 2.10 m, online booking."), "https://www.saba.es/es/parking-salou/parking-saba-corona-de-aragon"),
  ("Pàrquing Passeig de Jaume I, 29", ("Passeig de Jaume I, 29", "Passeig de Jaume I, 29", "Passeig de Jaume I, 29"), 41.0736079, 1.1414654, "3145581792716812591",
   ("En pleno paseo marítimo.", "En ple passeig marítim.", "Right on the seafront promenade."), None),
 ]),
 (("Explanadas y zonas sin zona azul", "Esplanades i zones sense zona blava", "Open lots and free areas"), [
  ("Aparcament gratuït Carles Roig (Ponent)", ("Carrer de Carles Roig, límite con Cambrils", "Carrer de Carles Roig, límit amb Cambrils", "Carrer de Carles Roig, by the Cambrils boundary"), 41.0762913, 1.1212167, "120727120486696970",
   ("Explanada gratuita, a 5 minutos de la platja de Ponent.", "Esplanada gratuïta, a 5 minuts de la platja de Ponent.", "Free lot, 5 minutes from Ponent beach."), None),
  ("Aparcament Pla de Maset", ("Carrer de Torremolinos, 263", "Carrer de Torremolinos, 263", "Carrer de Torremolinos, 263"), 41.0700444, 1.1556794, "15311385448711833006",
   ("Cerca de Capellans y Llenguadets.", "A prop de Capellans i Llenguadets.", "Near Capellans and Llenguadets."), None),
  ("Pàrquing Avinguda Pompeu Fabra", ("Avinguda de Pompeu Fabra", "Avinguda de Pompeu Fabra", "Avinguda de Pompeu Fabra"), 41.0733956, 1.1536147, "11281531786157556145", None, None),
  ("Aparcament Carrer de Berlín", ("Carrer de Berlín, 27", "Carrer de Berlín, 27", "Carrer de Berlín, 27"), 41.0781226, 1.1363879, "11600262984610547429", ("Centro, cerca de la calle Barcelona.", "Centre, a prop del carrer de Barcelona.", "Centre, near Carrer de Barcelona."), None),
  ("Aparcament Cap Salou", ("Carrer de la Cala de la Font, 35", "Carrer de la Cala de la Font, 35", "Carrer de la Cala de la Font, 35"), 41.056921, 1.1621449, "3161035346283328663",
   ("Para las calas del Cap de Salou; se llena pronto en verano.", "Per a les cales del Cap de Salou; s'omple aviat a l'estiu.", "For the Cap de Salou coves; fills early in summer."), None),
 ]),
 (("La Pineda y PortAventura", "La Pineda i PortAventura", "La Pineda and PortAventura"), [
  ("Aparcament La Pineda", ("Carrer de Victòria dels Àngels, 3", "Carrer de Victòria dels Àngels, 3", "Carrer de Victòria dels Àngels, 3"), 41.0819365, 1.1857439, "7140435272807461170", ("Cerca de la playa y Aquopolis.", "A prop de la platja i Aquopolis.", "Near the beach and Aquopolis."), None),
  ("Àrea d'estacionament del Racó", ("Platja del Racó, La Pineda", "Platja del Racó, la Pineda", "Racó beach, La Pineda"), 41.0685788, 1.1777044, "9189666811350134222", None, None),
  ("Aparcamiento PortAventura y Ferrari Land", ("Avinguda de l'Alcalde Pere Molas, s/n", "Avinguda de l'Alcalde Pere Molas, s/n", "Avinguda de l'Alcalde Pere Molas, s/n"), 41.0829388, 1.1505818, "3793818929654881159",
   ("De pago por día; tarifas en la web oficial.", "De pagament per dia; tarifes a la web oficial.", "Paid per day; rates on the official website."), "https://www.portaventuraworld.com/"),
 ]),
 (("Autocaravanas, autocares y coche eléctrico", "Autocaravanes, autocars i cotxe elèctric", "Motorhomes, coaches and electric cars"), [
  ("Parking Salou (autocares, camiones y caravanas)", ("Camí de les Pasquales", "Camí de les Pasquales", "Camí de les Pasquales"), 41.0781831, 1.149281, "3067756223742920803", ("Tel. 977 35 29 02.", "Tel. 977 35 29 02.", "Tel. +34 977 35 29 02."), "http://www.parkingsalou.com/"),
  ("Camping La Pineda de Salou", ("Ctra. de la Costa Tarragona–Salou, km 5", "Ctra. de la Costa Tarragona–Salou, km 5", "Coast road Tarragona–Salou, km 5"), 41.088364, 1.182352, "10096502474734297687", ("Con estación de servicio para autocaravanas.", "Amb estació de servei per a autocaravanes.", "With a motorhome service point."), "http://www.campinglapineda.com/"),
  ("Tesla Supercharger Vila-seca", ("Av. Pere Molas, 36, Vila-seca", "Av. Pere Molas, 36, Vila-seca", "Av. Pere Molas, 36, Vila-seca"), 41.0962381, 1.1504292, "7427835946483375318", ("Carga rápida.", "Càrrega ràpida.", "Fast charging."), "https://tesla.com/charge"),
  ("Punto de recarga Etecnic (Av. Pau Casals)", ("Av. de Pau Casals, 19A", "Av. de Pau Casals, 19A", "Av. de Pau Casals, 19A"), 41.0841246, 1.1262476, "15725297744437207164", None, None),
  ("Punto de recarga Etecnic (Illes Balears)", ("Carrer de les Illes Balears, 6", "Carrer de les Illes Balears, 6", "Carrer de les Illes Balears, 6"), 41.076072, 1.133521, "9825670491091772194", None, None),
 ]),
]

SRC_T = [
 (("Rodalies de Catalunya: horarios e incidencias", "Rodalies de Catalunya: horaris i incidències", "Rodalies de Catalunya: timetables and disruptions"), "https://rodalies.gencat.cat/"),
 (("Renfe", "Renfe", "Renfe"), "https://www.renfe.com/"),
 (("Autocares Plana: líneas y horarios", "Autocars Plana: línies i horaris", "Plana coaches: routes and timetables"), "https://www.busplana.com/"),
 (("Mou-te (Generalitat): planificador de transporte público", "Mou-te (Generalitat): planificador de transport públic", "Mou-te (Catalan government): public transport planner"), "https://mou-te.gencat.cat/"),
 (("Aeropuerto de Reus (Aena)", "Aeroport de Reus (Aena)", "Reus Airport (Aena)"), "https://www.aena.es/es/reus.html"),
 (("Taxi Salou", "Taxi Salou", "Taxi Salou"), "http://www.saloutaxi.es/"),
 (("Ajuntament de Salou", "Ajuntament de Salou", "Salou Town Council"), "https://www.salou.cat/"),
]
SRC_P = [
 (("Ajuntament de Salou: zona azul, ordenanzas y cortes de tráfico", "Ajuntament de Salou: zona blava, ordenances i talls de trànsit", "Salou Town Council: pay-and-display, bylaws and road closures"), "https://www.salou.cat/"),
 (("Ajuntament de Vila-seca (La Pineda)", "Ajuntament de Vila-seca (la Pineda)", "Vila-seca Town Council (La Pineda)"), "https://vila-seca.cat/"),
 (("Servei Català de Trànsit: estado del tráfico", "Servei Català de Trànsit: estat del trànsit", "Catalan Traffic Service: live traffic"), "https://transit.gencat.cat/"),
 (("DGT: información de tráfico", "DGT: informació de trànsit", "DGT: traffic information"), "https://www.dgt.es/"),
]

def _section(lang, groups, intro_h, src):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    pts, html = [], ''
    for gt, items in groups:
        rows = ''
        for name, addr, la, lo, cid, note, web in items:
            pts.append([la, lo, E(name), GM + cid, 2])
            links = f'<a href="{GM}{cid}" rel="noopener" target="_blank">{T_("Ver en el mapa", "Veure al mapa", "View on map")} ↗</a>'
            if web: links += f' · <a href="{E(web)}" rel="noopener" target="_blank">{T_("Web oficial", "Web oficial", "Official website")} ↗</a>'
            rows += f'<li><b>{E(name)}</b><br><span style="color:#5a6b78">{E(L3(addr, lang))}</span>' + (f'<br>{E(L3(note, lang))}' if note else '') + f'<br><small>{links}</small></li>'
        html += f'<div><h3>{E(L3(gt, lang))}</h3><ul style="list-style:none;padding:0;margin:0;display:grid;gap:12px">{rows}</ul></div>'
    lat = sum(p[0] for p in pts) / len(pts); lon = sum(p[1] for p in pts) / len(pts)
    mp = f"<div class=\"vf-bmap\" data-c=\"{lat:.5f},{lon:.5f}\" data-z=\"13\" data-pts='{json.dumps(pts, ensure_ascii=False).replace(chr(39), '&#39;')}'></div>"
    lk = '<ul class="vf-links">' + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{E(L3(t, lang))} ↗</a></li>' for t, u in src) + '</ul>'
    note = T_('Ubicaciones comprobadas en Google Maps en diciembre de 2026. Horarios, tarifas y líneas cambian: confírmalos en la fuente oficial.',
              'Ubicacions comprovades a Google Maps el desembre del 2026. Horaris, tarifes i línies canvien: confirma-ho a la font oficial.',
              'Locations checked on Google Maps in December 2026. Times, rates and routes change: confirm them with the official source.')
    return (band(h2(intro_h, 'ubicaciones') + mp + f'<p class="vf-src">{note}</p>' + f'<div class="vf-info">{html}</div>', soft=True)
            + band('<div class="vf-prose">' + h2(T_('Fuentes oficiales', 'Fonts oficials', 'Official sources')) + lk + '</div>'))

def transporte_extra(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    more = band('<div class="vf-prose">' + h2(T_('Guías prácticas', 'Guies pràctiques', 'Practical guides')) + '<ul class="vf-links">' + ''.join(
        f'<li><a href="{u}">{E(t)}</a></li>' for t, u in _guides(lang, ['bcn', 'reus', 'topa', 'nocar'], ['train', 'bus'])) + '</ul></div>')
    return _section(lang, TRANS, T_('Estaciones, paradas, taxis y oficinas de turismo', 'Estacions, parades, taxis i oficines de turisme', 'Stations, stops, taxis and tourist offices'), SRC_T) + more

def aparcar_extra(lang):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    more = band('<div class="vf-prose">' + h2(T_('Guías prácticas', 'Guies pràctiques', 'Practical guides')) + '<ul class="vf-links">' + ''.join(
        f'<li><a href="{u}">{E(t)}</a></li>' for t, u in _guides(lang, ['freepark', 'nocar', 'mobility'], ['parking'])) + '</ul></div>')
    return _section(lang, PARK, T_('Aparcamientos, áreas y puntos de recarga', 'Aparcaments, àrees i punts de recàrrega', 'Car parks, areas and charging points'), SRC_P) + more

def _guides(lang, plan_keys, pa_keys):
    import guides as GD
    out = []
    for g in GD.GUIDES:
        if (g['hub'] == 'plan' and g['key'] in plan_keys) or (g['hub'] == 'pa' and g['key'] in pa_keys):
            out.append((GD.L3(g['nav'], lang) if g['hub'] == 'plan' else 'PortAventura: ' + GD.L3(g['nav'], lang), GD.GU(g, lang)))
    return out
