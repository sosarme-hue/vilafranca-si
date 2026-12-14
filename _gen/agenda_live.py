# Agenda semanal: eventos leídos de Turismo de Vilafranca (data/agenda_raw.json)
import json, datetime, os, html
E = html.escape
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'agenda_raw.json')
MON = {'es': ['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'], 'ca': ['gen','febr','març','abr','maig','juny','jul','ag','set','oct','nov','des'], 'en': ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']}
WD = {'es': ['lun','mar','mié','jue','vie','sáb','dom'], 'ca': ['dl','dt','dc','dj','dv','ds','dg'], 'en': ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']}
MONTHS = {'es': ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'], 'ca': ['Gener','Febrer','Març','Abril','Maig','Juny','Juliol','Agost','Setembre','Octubre','Novembre','Desembre'], 'en': ['January','February','March','April','May','June','July','August','September','October','November','December']}
def load(today=None):
    if not os.path.exists(P): return None, []
    d = json.load(open(P, encoding='utf-8'))
    today = today or datetime.date.today().isoformat()
    ev = [e for e in d['events'] if (e.get('end') or e['start']) >= today]
    return d.get('fetched'), ev
def dfmt(iso, lang):
    y, m, dd = map(int, iso.split('-')); w = datetime.date(y, m, dd).weekday()
    return f'{WD[lang][w]} {dd} {MON[lang][m-1]}' if lang != 'en' else f'{WD[lang][w]} {dd} {MON[lang][m-1]}'
def when(e, lang):
    s = dfmt(e['start'], lang)
    if e.get('end') and e['end'] != e['start']:
        s += {'es': ' – ', 'ca': ' – ', 'en': ' – '}[lang] + dfmt(e['end'], lang)
    if e.get('time') and e['time'] not in ('00:00',): s += f' · {e["time"]} h'
    return s
# Traducciones (las escribe Claude en la actualización semanal): data/agenda_i18n.json {slug: {es: {t, a, h}, en: {...}}}
PI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'agenda_i18n.json')
I18N = json.load(open(PI, encoding='utf-8')) if os.path.exists(PI) else {}
def slug(e): return e['url'].rstrip('/').rsplit('/', 1)[1]
def tr_of(e, lang):
    return I18N.get(slug(e), {}).get(lang) if lang != 'ca' else None
def title(e, lang):
    t = tr_of(e, lang); return (t or {}).get('t') or e['title_ca']
def abstract(e, lang):
    t = tr_of(e, lang)
    if t: return t.get('a', '')
    return e.get('abstract_ca', '') if lang == 'ca' else ''
JUNK = ("Acte d'Agenda", 'Organització i contacte:', 'Imatge')
def body_ca(e):
    skip = {e.get('dates_ca', ''), e.get('schedule_ca', ''), e.get('place', ''), e.get('abstract_ca', '')}
    out = []
    for p in e.get('body_ca') or []:
        p = p.replace('Organització i contacte:', '').strip()
        for k in skip:
            if k and p.startswith(k): p = p[len(k):].strip()
        if p and p not in JUNK and p not in out and len(p) > 3: out.append(p)
    return out
def schedule(e, lang):
    t = tr_of(e, lang)
    return (t or {}).get('h') or (e.get('schedule_ca', '') if lang == 'ca' or not t else '')
def ev_url(e, lang):
    from vsite import U
    return U('agenda', lang) + slug(e) + '/'
NOTE = {'es': 'Ver ficha', 'ca': 'Veure la fitxa', 'en': 'See details'}
def cards(lang, ev, limit=None, img=False):
    h = ''
    for e in ev[:limit]:
        u = ev_url(e, lang)
        im = f'<img src="{E(e["img"])}" alt="" loading="lazy" referrerpolicy="no-referrer">' if img and e.get('img') else ''
        a = abstract(e, lang)
        ab = f'<p>{E(a[:220] + ("…" if len(a) > 220 else ""))}</p>' if a else ''
        pl = f'<p class="vf-src">📍 {E(e["place"])}</p>' if e.get('place') else ''
        h += f'<article class="vf-evc">{im}<div class="vf-evc__b"><p class="vf-evc__d">{when(e, lang)}</p><h3><a href="{u}">{E(title(e, lang))}</a></h3>{ab}{pl}<p class="vf-src"><a href="{u}">{NOTE[lang]} →</a></p></div></article>'
    return h

L_ = {'when': ('Cuándo', 'Quan', 'When'), 'sch': ('Horario', 'Horari', 'Times'), 'where': ('Dónde', 'On', 'Where'), 'org': ('Organiza', 'Organitza', 'Organiser'),
      'src': ('Fuente: agenda oficial de Turismo de Vilafranca. Confirma horarios y entradas antes de ir.', 'Font: agenda oficial de Turisme de Vilafranca. Confirma horaris i entrades abans d\'anar-hi.', 'Source: official Vilafranca Tourism listings. Check times and tickets before you go.'),
      'orig': ('Ficha original (en catalán)', 'Fitxa original a Turisme de Vilafranca', 'Original listing (in Catalan)'),
      'back': ('Volver a la agenda', 'Torna a l\'agenda', 'Back to What\'s on'), 'more': ('Más eventos', 'Més esdeveniments', 'More events'),
      'map': ('Cómo llegar', 'Com arribar-hi', 'Directions'), 'crumb': ('Agenda', 'Agenda', 'What\'s on')}
def l_(k, lang): return L_[k][{'es': 0, 'ca': 1, 'en': 2}[lang]]
def event_page(e, lang, others):
    from kit import band, crumbs
    from vsite import U
    t = title(e, lang)
    paras = body_ca(e) if lang == 'ca' else [abstract(e, lang)]
    if lang == 'ca' and e.get('abstract_ca') and e['abstract_ca'] not in paras: paras = [e['abstract_ca']] + paras
    paras = [p for p in paras if p]
    im = f'<figure class="ssi-pagephoto"><img src="{E(e["img"].replace("/styles/event_teaser/public/", "/"))}" alt="{E(t)}" loading="eager" referrerpolicy="no-referrer" onerror="this.onerror=null;this.src=\'{E(e["img"])}\'"></figure>' if e.get('img') else ''
    facts = f'<div><dt>{l_("when", lang)}</dt><dd>{when(e, lang)}</dd></div>'
    sc = schedule(e, lang)
    if sc: facts += f'<div><dt>{l_("sch", lang)}</dt><dd>{E(sc)}</dd></div>'
    if e.get('place'): facts += f'<div><dt>{l_("where", lang)}</dt><dd>{E(e["place"])}</dd></div>'
    if e.get('organizer'): facts += f'<div><dt>{l_("org", lang)}</dt><dd>{E(e["organizer"])}</dd></div>'
    links = f'<a href="{E(e["url"])}" rel="noopener">{l_("orig", lang)} ↗</a>'
    if e.get('ll'):
        la, lo = e['ll']; links += f' · <a href="https://www.google.com/maps/search/?api=1&amp;query={la},{lo}" rel="noopener">{l_("map", lang)} ↗</a>'
    side = f'<aside class="vf-facts"><dl>{facts}</dl><p class="vf-facts__links">{links}</p></aside>'
    head = f'<section class="wp-block-group alignfull ssi-band ssi-soft ssi-pagehead"><div class="wp-block-group ssi-in">{crumbs(lang, [(l_("crumb", lang), U("agenda", lang)), (t, None)])}<p class="ssi-eyebrow">{when(e, lang)}</p><h1 class="wp-block-heading ssi-h1 ssi-h1--page">{E(t)}</h1>{im}</div></section>'
    body = ''.join(f'<p>{E(p)}</p>' for p in paras)
    art = band(f'<div class="vf-sightpage">{side}<div class="vf-sightpage__txt">{body}<p class="vf-src">{l_("src", lang)}</p></div></div>')
    more = [o for o in others if o is not e][:6]
    rel = band(f'<h2 class="wp-block-heading ssi-h2 ssi-h2--sm">{l_("more", lang)}</h2><div class="vf-ev">{cards(lang, more)}</div><p class="ssi-more"><a href="{U("agenda", lang)}">{l_("back", lang)} →</a></p>', soft=True)
    desc = (paras[0] if paras else t)[:155]
    return f'{t} · Vilafranca del Penedès', desc, head + art + rel, 'agenda'
def by_month(lang, ev):
    out = ''; cur = None; buf = []
    for e in ev:
        y, m, _ = e['start'].split('-'); k = (y, m)
        if k != cur and buf:
            out += f'<h3 class="vf-month">{MONTHS[lang][int(cur[1])-1]} {cur[0]}</h3><div class="vf-ev">{cards(lang, buf)}</div>'; buf = []
        cur = k; buf.append(e)
    if buf: out += f'<h3 class="vf-month">{MONTHS[lang][int(cur[1])-1]} {cur[0]}</h3><div class="vf-ev">{cards(lang, buf)}</div>'
    return out
