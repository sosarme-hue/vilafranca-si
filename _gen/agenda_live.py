# Agenda semanal: eventos leídos de cambrils.cat y cambrils-turisme.com (data/agenda_raw.json)
import json, datetime, os, html
E = html.escape
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'agenda_raw.json')
MON = {'es': ['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'], 'ca': ['gen','febr','març','abr','maig','juny','jul','ag','set','oct','nov','des'], 'en': ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']}
WD = {'es': ['lun','mar','mié','jue','vie','sáb','dom'], 'ca': ['dl','dt','dc','dj','dv','ds','dg'], 'en': ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']}
MONTHS = {'es': ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'], 'ca': ['Gener','Febrer','Març','Abril','Maig','Juny','Juliol','Agost','Setembre','Octubre','Novembre','Desembre'], 'en': ['January','February','March','April','May','June','July','August','September','October','November','December']}
PT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'agenda_tr.json')
BASE = {}  # url de la agenda por idioma; si está, cada acto tiene su ficha propia
def _tr():
    try: return json.load(open(PT, encoding='utf-8'))
    except Exception: return {}
TR = _tr()
def title(e, lang):
    t = TR.get(e['url'], {})
    return (t.get('title_' + lang) if lang != 'ca' else None) or e['title_ca']
def abstract(e, lang):
    t = TR.get(e['url'], {})
    return (t.get('abstract_' + lang) if lang != 'ca' else None) or (e.get('abstract_ca') if lang == 'ca' or not t else '') or ''
def slug(e):
    import unicodedata, re
    s = unicodedata.normalize('NFD', e['title_ca'].lower()).encode('ascii', 'ignore').decode()
    return (re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60] or 'acte') + '-' + e['start']
def link(e, lang):
    return BASE[lang] + slug(e) + '/' if BASE else e['url']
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
NOTE = {'es': 'Ver ficha', 'ca': 'Veure la fitxa', 'en': 'See details'}
SRC = {'es': 'Fuente oficial (en catalán)', 'ca': 'Font oficial', 'en': 'Official source (in Catalan)'}
def cards(lang, ev, limit=None, img=False):
    h = ''
    for e in ev[:limit]:
        u = link(e, lang); ext = '' if BASE else ' rel="noopener"'
        im = f'<img src="{E(e["img"])}" alt="" loading="lazy" referrerpolicy="no-referrer">' if img and e.get('img') else ''
        a = abstract(e, lang)
        ab = f'<p>{E(a)}</p>' if a else ''
        pl = f'<p class="vf-src">📍 {E(e["place"])}</p>' if e.get('place') else ''
        h += f'<article class="vf-evc">{im}<div class="vf-evc__b"><p class="vf-evc__d">{when(e, lang)}</p><h3><a href="{E(u)}"{ext}>{E(title(e, lang))}</a></h3>{ab}{pl}<p class="vf-src"><a href="{E(u)}"{ext}>{NOTE[lang]} →</a></p></div></article>'
    return h
def missing():
    """Actos sin traducir (para la tarea semanal)."""
    f, ev = load()
    return [e for e in ev if not TR.get(e['url'], {}).get('title_es')]
def by_month(lang, ev):
    out = ''; cur = None; buf = []
    for e in ev:
        y, m, _ = e['start'].split('-'); k = (y, m)
        if k != cur and buf:
            out += f'<h3 class="vf-month">{MONTHS[lang][int(cur[1])-1]} {cur[0]}</h3><div class="vf-ev">{cards(lang, buf)}</div>'; buf = []
        cur = k; buf.append(e)
    if buf: out += f'<h3 class="vf-month">{MONTHS[lang][int(cur[1])-1]} {cur[0]}</h3><div class="vf-ev">{cards(lang, buf)}</div>'
    return out
