"""Textos de ficha variados y con datos propios de cada negocio (barrio, entorno, ranking, otras actividades)."""
import math, zlib
from kit import E, LI, U  # noqa
from vtypes import T

URBAN = ('vinseum', 'basilica', 'palau-balta', 'placa-vila', 'placa-jaume', 'sant-joan', 'sant-francesc',
         'trinitat', 'casa-festa-major', 'cal-figarot', 'ramblas')
PLACA = (41.3457, 1.6981); ESTACIO = (41.3448, 1.7032)

def _d(a, b):
    dy = (a[0] - b[0]) * 111320; dx = (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0]))
    return math.hypot(dx, dy)

def mins(a, b): return max(1, round(_d(a, b) * 1.3 / 80))

def pick(x, opts, salt=''):
    return opts[zlib.crc32((x['cid'] + salt).encode()) % len(opts)]

def fem(tp, lang):
    return tp.startswith('una ') if lang in ('es', 'ca') else False

def tp_of(t, lang):
    return T.get(t, ('un negocio', 'un negoci', 'a business'))[LI[lang]]

def bare(tp):
    for a in ('un ', 'una ', 'an ', 'a '):
        if tp.startswith(a): return tp[len(a):]
    return tp

def ordinal(n, lang):
    if lang == 'es': return {1: '', 2: 'segundo', 3: 'tercer'}.get(n, f'{n}.º')
    if lang == 'ca': return {1: '', 2: 'segon', 3: 'tercer'}.get(n, f'{n}è')
    return {1: '', 2: 'second', 3: 'third'}.get(n, f'{n}th')

def rank_info(x, F):
    same = sorted((y for y in F if y['sub'] == x['sub'] and y.get('votes')), key=lambda y: -y['votes'])
    for i, y in enumerate(same):
        if y['slug'] == x['slug']: return i + 1, len(same)
    return None, len(same)

def near_count(x, F, r=300):
    p = (x['lat'], x['lon'])
    return sum(1 for y in F if y['sub'] == x['sub'] and y['slug'] != x['slug'] and _d(p, (y['lat'], y['lon'])) <= r)

def _list(items, lang):
    if not items: return ''
    if len(items) == 1: return items[0]
    j = {'es': ' y ', 'ca': ' i ', 'en': ' and '}[lang]
    return ', '.join(items[:-1]) + j + items[-1]

def intro(x, lang, tp, n, st, bname, bkey=''):
    g = fem(tp, lang)
    if bkey == 'centre':
        c = {'es': 'el centro histórico', 'ca': 'el centre històric', 'en': 'the old town'}[lang]
        if lang == 'es':
            sit = 'situada' if g else 'situado'
            return pick(x, [f'{n} es {tp} {sit} en {st}, en pleno centro histórico de Vilafranca del Penedès.',
                            f'En {st}, en el centro histórico de Vilafranca, se encuentra {n}, {tp}.',
                            f'{n} es {tp} del centro de Vilafranca del Penedès, en {st}.'], 'i')
        if lang == 'ca':
            sit = 'situada' if g else 'situat'
            return pick(x, [f'{n} és {tp} {sit} a {st}, en ple centre històric de Vilafranca del Penedès.',
                            f'A {st}, al centre històric de Vilafranca, hi trobareu {n}, {tp}.',
                            f'{n} és {tp} del centre de Vilafranca del Penedès, a {st}.'], 'i')
        return pick(x, [f'{n} is {tp} at {st}, right in the old town of Vilafranca del Penedès.',
                        f'At {st}, in the old town of Vilafranca, you will find {n}, {tp}.',
                        f'{n} is {tp} in central Vilafranca del Penedès, at {st}.'], 'i')
    if lang == 'es':
        sit = 'situada' if g else 'situado'
        opts = [f'{n} es {tp} de Vilafranca del Penedès, {sit} en {st}' + (f', en el barrio de {bname}.' if bname else '.'),
                f'En {st} se encuentra {n}, {tp}' + (f' del barrio de {bname}.' if bname else ' de Vilafranca del Penedès.'),
                f'{n} es {tp} que está en {st}' + (f' ({bname}), en Vilafranca del Penedès.' if bname else ', en Vilafranca del Penedès.')]
    elif lang == 'ca':
        sit = 'situada' if g else 'situat'
        opts = [f'{n} és {tp} de Vilafranca del Penedès, {sit} a {st}' + (f', al barri de {bname}.' if bname else '.'),
                f'A {st} hi trobareu {n}, {tp}' + (f' del barri de {bname}.' if bname else ' de Vilafranca del Penedès.'),
                f'{n} és {tp} que és a {st}' + (f' ({bname}), a Vilafranca del Penedès.' if bname else ', a Vilafranca del Penedès.')]
    else:
        opts = [f'{n} is {tp} in Vilafranca del Penedès, located at {st}' + (f' in the {bname} neighbourhood.' if bname else '.'),
                f'At {st} you will find {n}, {tp}' + (f' in the {bname} area.' if bname else ' in Vilafranca del Penedès.'),
                f'{n} is {tp} on {st}' + (f' ({bname}), Vilafranca del Penedès.' if bname else ', Vilafranca del Penedès.')]
    return pick(x, opts, 'i')

def extra_cats(x, lang, tp):
    main = bare(tp)
    ex = []
    for c in x['cats'][1:]:
        t = T.get(c)
        if not t: continue
        b = bare(t[LI[lang]])
        if b != main and b not in ex: ex.append(b)
    ex = ex[:3]
    if not ex: return ''
    L = _list(ex, lang)
    if lang == 'es': return pick(x, [f'Además de {main}, funciona como {L}.', f'También ofrece servicio de {L}.', f'Su actividad incluye {L}.'], 'c')
    if lang == 'ca': return pick(x, [f'A més de {main}, funciona com a {L}.', f'També ofereix servei de {L}.', f'La seva activitat inclou {L}.'], 'c')
    return pick(x, [f'Its services also include {L}.', f'Other services: {L}.', f'Its activity also covers {L}.'], 'c')

def rating_txt(x, lang, r, n_all, sl, R, N, month):
    if not (x['rating'] and x['votes'] >= 5): return ''
    if lang == 'es':
        base = pick(x, [f'En Google Maps acumula {N} opiniones, con una nota media de {R} sobre 5',
                        f'Sus clientes le dan un {R} sobre 5 en Google Maps, a partir de {N} opiniones',
                        f'Tiene una valoración de {R} sobre 5 en Google Maps con {N} reseñas'], 'r')
        if r == 1 and n_all >= 3: base += f', la cifra de reseñas más alta de la categoría «{sl}» en esta guía'
        elif r and r <= 5 and n_all >= 8: base += f', el {ordinal(r, lang)} número de reseñas más alto de «{sl}» en esta guía'
        return base + f' (datos de {month}).'
    if lang == 'ca':
        base = pick(x, [f'A Google Maps acumula {N} opinions, amb una nota mitjana de {R} sobre 5',
                        f'Els clients li donen un {R} sobre 5 a Google Maps, a partir de {N} opinions',
                        f'Té una valoració de {R} sobre 5 a Google Maps amb {N} ressenyes'], 'r')
        if r == 1 and n_all >= 3: base += f', la xifra de ressenyes més alta de la categoria «{sl}» en aquesta guia'
        elif r and r <= 5 and n_all >= 8: base += f', el {ordinal(r, lang)} nombre de ressenyes més alt de «{sl}» en aquesta guia'
        return base + f' (dades de {month}).'
    base = pick(x, [f'On Google Maps it has {N} reviews with an average score of {R} out of 5',
                    f'Customers rate it {R} out of 5 on Google Maps, from {N} reviews',
                    f'It holds a {R} out of 5 rating on Google Maps from {N} reviews'], 'r')
    if r == 1 and n_all >= 3: base += f', the most reviewed in the “{sl}” category of this guide'
    elif r and r <= 5 and n_all >= 8: base += f', the {ordinal(r, lang)} most reviewed in “{sl}” in this guide'
    return base + f' (data from {month}).'

def contact_txt(x, lang, phone):
    if not x['tel']:
        if x['web']: return {'es': 'Encontrarás más información en su web.', 'ca': 'Trobareu més informació al seu web.', 'en': 'More information is available on their website.'}[lang]
        return ''
    w = bool(x['web'])
    if lang == 'es': return pick(x, [f'Teléfono de contacto: {phone}' + ('; también tiene web propia.' if w else '.'),
                                     f'Puedes llamar al {phone}' + (' o consultar su web.' if w else '.'),
                                     f'Para reservas o consultas, su teléfono es el {phone}' + (' y tiene web propia.' if w else '.')], 't')
    if lang == 'ca': return pick(x, [f'Telèfon de contacte: {phone}' + ('; també té web propi.' if w else '.'),
                                     f'Podeu trucar al {phone}' + (' o consultar el seu web.' if w else '.'),
                                     f'Per a reserves o consultes, el telèfon és el {phone}' + (' i té web propi.' if w else '.')], 't')
    return pick(x, [f'Phone: +34 {phone}' + ('; they also have their own website.' if w else '.'),
                    f'You can call them on +34 {phone}' + (' or check their website.' if w else '.'),
                    f'For bookings or questions, call +34 {phone}' + (' or visit their website.' if w else '.')], 't')

def context_html(x, lang, F, sl, SIGHTS, sight_url, barri, barri_url):
    """Párrafo con enlaces internos: monumento cercano, minutos a pie y competencia cercana."""
    p = (x['lat'], x['lon'])
    if _d(p, PLACA) > 3000: return ''
    out = []
    near_s = sorted((s for s in SIGHTS if s['key'] in URBAN), key=lambda s: _d(p, s['ll']))[0]
    ms = mins(p, near_s['ll']); sn = near_s['name'][LI[lang]]
    a = f'<a href="{sight_url(near_s, lang)}">{E(sn)}</a>'
    mp, me = mins(p, PLACA), mins(p, ESTACIO)
    if ms > 12: pass
    elif lang == 'es':
        out.append(f'El monumento más cercano es {a}, a unos {ms} minutos a pie.' if ms > 2 else f'Está a un paso de {a}.')
    elif lang == 'ca':
        out.append(f'El monument més proper és {a}, a uns {ms} minuts a peu.' if ms > 2 else f'És a tocar de {a}.')
    else:
        out.append(f'The nearest landmark is {a}, about a {ms}-minute walk away.' if ms > 2 else f'It is right next to {a}.')
    out.append({'es': f'Hasta la Plaça de la Vila hay unos {mp} minutos andando y hasta la estación de tren, {me}.',
                'ca': f'Fins a la plaça de la Vila hi ha uns {mp} minuts a peu i fins a l\'estació de tren, {me}.',
                'en': f'Plaça de la Vila is about {mp} minutes on foot and the train station {me}.'}[lang])
    k = near_count(x, F)
    if lang == 'es': out.append(f'En 300 metros a la redonda hay {k} establecimiento{"s" if k != 1 else ""} más de «{E(sl)}» en la guía.' if k else f'Es el único establecimiento de «{E(sl)}» de la guía en 300 metros a la redonda.')
    elif lang == 'ca': out.append(f'En 300 metres a la rodona hi ha {k} establiment{"s" if k != 1 else ""} més de «{E(sl)}» a la guia.' if k else f'És l\'únic establiment de «{E(sl)}» de la guia en 300 metres a la rodona.')
    else: out.append(f'There {"are" if k != 1 else "is"} {k} other “{E(sl)}” listing{"s" if k != 1 else ""} within 300 metres.' if k else f'It is the only “{E(sl)}” listing in this guide within 300 metres.')
    if barri:
        bn = E(barri['name'][LI[lang]]); bl = f'<a href="{barri_url(barri, lang)}">{bn}</a>'
        out.append({'es': f'Más sobre el barrio: {bl}.', 'ca': f'Més sobre el barri: {bl}.', 'en': f'More about the neighbourhood: {bl}.'}[lang])
    return ' '.join(out)
