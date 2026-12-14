# Agenda semanal: eventos leídos de Ajuntament de Vila-seca (data/agenda_raw.json)
import json, datetime, os, html
E = html.escape
TP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'agenda_tr.json')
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
NOTE = {'es': 'Ver ficha', 'ca': 'Veure fitxa', 'en': 'Details'}
_TR = None
def trd():
    global _TR
    if _TR is None:
        _TR = json.load(open(TP, encoding='utf-8')) if os.path.exists(TP) else {}
    return _TR
def slug(e): return e['url'].rstrip('/').split('/')[-1]
def cut(t):
    # el texto oficial llega recortado a 300 caracteres: cortamos en una palabra y añadimos …
    if len(t) >= 300 and not t.endswith(('.', '…')): t = t[:t.rfind(' ')].rstrip(',;:') + '…'
    return t
def title(e, lang):
    if lang == 'ca': return e['title_ca']
    t = trd().get(slug(e), {}).get(lang)
    return t[0] if t else e['title_ca']
def abstract(e, lang):
    if lang == 'ca': return cut(e.get('abstract_ca') or '')
    t = trd().get(slug(e), {}).get(lang)
    return t[1] if t else ''
def ev_url(e, lang):
    from vsite import U
    return U('agenda', lang) + slug(e) + '/'
def cards(lang, ev, limit=None, img=False):
    h = ''
    for e in ev[:limit]:
        im = f'<img src="{E(e["img"])}" alt="" loading="lazy" referrerpolicy="no-referrer">' if img and e.get('img') else ''
        a = abstract(e, lang)
        if len(a) > 160: a = a[:a.rfind(' ', 0, 160)].rstrip(',;:.') + '…'
        ab = f'<p>{E(a)}</p>' if a else ''
        u = ev_url(e, lang)
        pl = f'<p class="vf-src">📍 {E(e["place"])}</p>' if e.get('place') else ''
        h += f'<article class="vf-evc">{im}<div class="vf-evc__b"><p class="vf-evc__d">{when(e, lang)}</p><h3><a href="{u}">{E(title(e, lang))}</a></h3>{ab}{pl}<p class="vf-src"><a href="{u}">{NOTE[lang]} →</a></p></div></article>'
    return h
def by_month(lang, ev):
    out = ''; cur = None; buf = []
    for e in ev:
        y, m, _ = e['start'].split('-'); k = (y, m)
        if k != cur and buf:
            out += f'<h3 class="vf-month">{MONTHS[lang][int(cur[1])-1]} {cur[0]}</h3><div class="vf-ev">{cards(lang, buf)}</div>'; buf = []
        cur = k; buf.append(e)
    if buf: out += f'<h3 class="vf-month">{MONTHS[lang][int(cur[1])-1]} {cur[0]}</h3><div class="vf-ev">{cards(lang, buf)}</div>'
    return out
