# Lee la agenda oficial del Ayuntamiento de Calafell (calafell.cat) y la de turismo (visit.calafell.cat)
# y guarda data/agenda_raw.json (en catalán).
# Uso: python3 _gen/fetch_agenda.py _gen/data/agenda_raw.json   (si falla o no hay eventos, no toca el archivo y sale con código 1)
import re, html, json, subprocess, sys, datetime
BASE = 'https://www.calafell.cat'
LIST = BASE + '/activitats/agenda'
VISIT = 'https://visit.calafell.cat/wp-json/tribe/events/v1/events'
def get(u):
    r = subprocess.run(['curl', '-s', '-f', '-L', '-m', '40', '-A', 'Mozilla/5.0 (compatible; CalafellSi agenda; +https://calafell.si)', u], capture_output=True)
    return r.stdout.decode('utf-8', 'ignore') if r.returncode == 0 else ''
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def iso(d): dd, mm, yy = d.split('/'); return f'{yy}-{mm}-{dd}'
PROPER = ('Calafell', 'Segur', 'Noel', 'Nadal', 'Reis', 'TV3', 'Strauss', 'Grinch', 'Sant', 'Santa', 'Creu', 'Cap d', 'Platja', 'Poble',
          'Xarxa', 'Bolavà', 'Iris', 'Joan', 'Colet', 'Catalunya', 'Candelera', 'Carnaval', 'Pere', 'Miquel', 'Mas Mel', 'Barral', 'Gener')
def title(t):
    t = t.strip()
    if not t.isupper(): return t
    t = t.lower()
    t = re.sub(r'(^|[:.!?]\s*["«“]?|["«“])([a-zà-ÿ])', lambda m: m.group(1) + m.group(2).upper(), t)
    for w in PROPER: t = re.sub(r'\b' + re.escape(w.lower()) + r'\b', w, t)
    if t.count('"') == 1: t += '"'
    return t
today = datetime.date.today()
lim = (today + datetime.timedelta(days=75)).isoformat()
out = {}
for page in range(8):
    s = get(LIST + (f'?page={page}' if page else ''))
    blocks = re.findall(r'<a href="(/activitats/agenda/[^"]+)">\s*<div class="expand-box">(.*?)</a>', s, flags=re.S)
    if not blocks: break
    new = 0
    for href, b in blocks:
        url = BASE + href
        if url in out: continue
        h = re.search(r'expand-box__heading">(.*?)</h2>', b, flags=re.S)
        dt = re.search(r'with-icon calendar">\s*<p>(.*?)</p>', b, flags=re.S)
        if not (h and dt): continue
        ds = re.findall(r'\d{2}/\d{2}/\d{4}', dt.group(1))
        if not ds: continue
        st, en = iso(ds[0]), iso(ds[-1])
        tg = re.search(r'expand-box__tag">(.*?)</p>', b, flags=re.S)
        hr = re.search(r'with-icon hour">\s*<p>(.*?)</p>', b, flags=re.S)
        mp = re.search(r'with-icon map">\s*<p>(.*?)</p>', b, flags=re.S)
        tm = re.search(r'(\d{1,2}[:.]\d{2})', hr.group(1)) if hr else None
        out[url] = dict(title_ca=title(txt(h.group(1))), start=st, end=en, time=tm.group(1).replace('.', ':').zfill(5) if tm else '',
                        place=txt(mp.group(1)) if mp else '', cat=txt(tg.group(1)) if tg else '', abstract_ca='', url=url, img='')
        new += 1
    if not new or all(e['start'] > lim for e in list(out.values())[-new:]): break
# Detalle (resumen e imagen) de los próximos eventos
ev = sorted((e for e in out.values() if e['end'] >= today.isoformat() and e['start'] <= lim), key=lambda e: (e['start'], e['time']))
for e in ev[:60]:
    d = get(e['url'])
    m = re.search(r'agenda-detail__bottom-info-left wysiwyg">(.*?)</div>', d, flags=re.S)
    if m:
        ps = [txt(p) for p in re.findall(r'<p>(.*?)</p>', m.group(1), flags=re.S)]
        ps = [p for p in ps if len(p) > 40 and not re.match(r'^(Del?|Dilluns|Dimarts|Dimecres|Dijous|Divendres|Dissabte|Diumenge|\d)', p)] or [p for p in ps if len(p) > 40]
        if ps: e['abstract_ca'] = ps[0][:300]
    im = re.search(r'agenda-detail__bottom-info-right">\s*<img[^>]+src="([^"]+)"', d)
    if im: e['img'] = BASE + html.unescape(im.group(1))
# Turismo (visit.calafell.cat): añade los que no estén
try:
    j = json.loads(get(f'{VISIT}?per_page=50&start_date={today.isoformat()}&end_date={lim}') or '{}')
    seen = {e['title_ca'].lower()[:15] + e['start'] for e in ev}
    for x in j.get('events', []):
        t = txt(x.get('title', '')); st = x['start_date'][:10]
        if t.lower()[:15] + st in seen: continue
        v = x.get('venue') if isinstance(x.get('venue'), dict) else {}
        ev.append(dict(title_ca=t, start=st, end=x['end_date'][:10], time=x['start_date'][11:16] if not x.get('all_day') else '',
                       place=txt(v.get('venue', '')), cat='', abstract_ca=re.sub(r'^Com arribar.*', '', txt(x.get('excerpt') or ''))[:300],
                       url=x['url'], img=(x.get('image') or {}).get('url', '') if isinstance(x.get('image'), dict) else ''))
except Exception as ex:
    print('visit.calafell.cat:', ex)
ev.sort(key=lambda e: (e['start'], e['time']))
if not ev: sys.exit('0 eventos: no se actualiza')
json.dump(dict(fetched=today.isoformat(), source=LIST, events=ev), open(sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'data', 'agenda_raw.json'), 'w'), ensure_ascii=False, indent=1)
print(len(ev), 'eventos', ev[0]['start'], '→', ev[-1]['start'])
