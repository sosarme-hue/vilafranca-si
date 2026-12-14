# Lee la agenda oficial del Ayuntamiento de Cambrils (cambrils.cat, «Què fer · Agenda»)
# y añade los actos de Cambrils Turisme (cambrils-turisme.com) que no estén. Guarda data/agenda_raw.json (en catalán).
# Uso: python3 _gen/fetch_agenda.py _gen/data/agenda_raw.json   (si falla o no hay eventos, no toca el archivo y sale con código 1)
import re, html, json, subprocess, sys, datetime
LIST = 'https://www.cambrils.cat/ca/actualitat/que-fer-agenda'
TUR = 'https://cambrils-turisme.com/wp-json/wp/v2/mec-events'
def get(u):
    r = subprocess.run(['curl', '-s', '-f', '-L', '-m', '40', '-A', 'Mozilla/5.0 (compatible; CambrilsSi agenda; +https://cambrils.si)', u], capture_output=True)
    return r.stdout.decode('utf-8', 'ignore') if r.returncode == 0 else ''
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
PROPER = ('Cambrils', 'Nadal', 'Reis', 'Sant', 'Santa', 'Cap d', 'Pinaret', 'Vila', 'Port', 'Ermita', 'Verge', 'Camí', 'Catalunya', 'Carnaval', 'Pere',
          'Rambla', 'Berlín', 'Versalles', 'Jazz', 'Samà', 'Vilafortuny', 'Gener', 'Coral', 'Big', 'Mama')
def title(t):
    t = t.strip()
    letters = [c for c in t if c.isalpha()]
    if not letters or sum(c.isupper() for c in letters) / len(letters) < .8: return t
    t = t.lower()
    t = re.sub(r'(^|[:.!?]\s*["«“]?|["«“])([a-zà-ÿ])', lambda m: m.group(1) + m.group(2).upper(), t)
    for w in PROPER: t = re.sub(r'\b' + re.escape(w.lower()) + r'\b', w, t)
    return t
MES = {'gener': 1, 'febrer': 2, 'març': 3, 'abril': 4, 'maig': 5, 'juny': 6, 'juliol': 7, 'agost': 8, 'setembre': 9, 'octubre': 10, 'novembre': 11, 'desembre': 12}
def dates_ca(s):
    """Primera y última fecha de un texto como «Del 18 al 20 de desembre de 2026» o «Dissabte 12 i diumenge 13 de desembre de 2026»."""
    m = re.search(r'(\d{1,2})(?:\s*(?:de|d\')\s*(\w+))?(?:\s*de\s*(\d{4}))?\s*(?:al?|i|-|fins al?)\s*(?:\w+\s+)?(\d{1,2})\s*(?:de|d\')\s*(\w+)\s*(?:de\s*)?(\d{4})', s)
    if m and m.group(5).lower() in MES:
        d1, m1, y1, d2, m2, y2 = m.groups()
        m2n = MES[m2.lower()]; y2 = int(y2)
        m1n = MES.get((m1 or '').lower(), m2n); y1 = int(y1) if y1 else (y2 if m1n <= m2n else y2 - 1)
        try: return datetime.date(y1, m1n, int(d1)).isoformat(), datetime.date(y2, m2n, int(d2)).isoformat()
        except ValueError: return None
    m = re.search(r'(\d{1,2})\s*(?:de|d\')\s*(\w+)\s*(?:de\s*)?(\d{4})', s)
    if m and m.group(2).lower() in MES:
        try:
            d = datetime.date(int(m.group(3)), MES[m.group(2).lower()], int(m.group(1))).isoformat(); return d, d
        except ValueError: return None
    return None
today = datetime.date.today()
lim = (today + datetime.timedelta(days=75)).isoformat()
out = {}
s = get(LIST)
for b in re.findall(r'<article class="eventItem.*?</article>', s, flags=re.S):
    a = re.search(r'href="([^"]+)">(.*?)</a>', b, flags=re.S)
    st = re.search(r'eventItem__date--start[^>]*datetime="([\d-]+)"', b)
    if not (a and st): continue
    en = re.search(r'eventItem__date--end[^>]*datetime="([\d-]+)"', b)
    hr = re.search(r'eventItem__hour[^>]*>\s*(\d{1,2}[:.]\d{2})', b)
    sj = re.search(r'eventItem__subject">(.*?)</strong>', b, flags=re.S)
    pl = re.search(r'<p class="opacity-50">(.*?)</p>', b, flags=re.S)
    url = a.group(1)
    if url in out: continue
    out[url] = dict(title_ca=title(txt(a.group(2))), start=st.group(1), end=en.group(1) if en else st.group(1), time=hr.group(1).replace('.', ':').zfill(5) if hr else '',
                    place=txt(pl.group(1)) if pl else '', cat=txt(sj.group(1)).capitalize() if sj else '', abstract_ca='', url=url, img='')
ev = sorted((e for e in out.values() if e['end'] >= today.isoformat() and e['start'] <= lim), key=lambda e: (e['start'], e['time']))
# Detalle: resumen e imagen
for e in ev[:60]:
    d = get(e['url'])
    if not d: continue
    body = d[d.find('itemtype="https://schema.org/Event"'):] if 'schema.org/Event' in d else d
    ps = [txt(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', body, flags=re.S)]
    ps = [p for p in ps if len(p) > 60 and 'http' not in p and not p.startswith('Ajuntament de Cambrils') and p.lower()[:40] != e['title_ca'].lower()[:40] and '⏰' not in p and not re.match(r'^(Dilluns|Dimarts|Dimecres|Dijous|Divendres|Dissabte|Diumenge)\b', p)]
    if ps: e['abstract_ca'] = ps[0][:300]
    im = re.search(r'og:image" content="([^"]+)"', d)
    if im and '@@images' in im.group(1): e['img'] = html.unescape(im.group(1))
# Cambrils Turisme: añade los que no estén
try:
    j = json.loads(get(f'{TUR}?per_page=40&_fields=title,link,excerpt,featured_media') or '[]')
    seen = {re.sub(r'\W', '', e['title_ca'].lower())[:14] for e in ev}
    for x in j:
        t = title(txt(x['title']['rendered'])); ex = txt(x['excerpt']['rendered'])
        if re.sub(r'\W', '', t.lower())[:14] in seen: continue
        dd = dates_ca(ex)
        if not dd or dd[1] < today.isoformat() or dd[0] > lim: continue
        tm = re.search(r'(\d{1,2})[:.](\d{2})\s*h', ex)
        ab = re.sub(r'^.*?\d{4}\s*', '', ex, count=1)
        ab = re.sub(r'^(D[e\'’]\s*\d.*?h\s*)+', '', ab).replace('[…]', '…').replace('[&hellip;]', '…').strip()
        ab = re.sub(r'^.*?\(Cambrils[^)]*\)\s*', '', ab) if '(Cambrils' in ab[:120] else ab
        ev.append(dict(title_ca=t, start=dd[0], end=dd[1], time=f'{int(tm.group(1)):02d}:{tm.group(2)}' if tm else '', place='', cat='', abstract_ca=ab[:300], url=x['link'], img=''))
except Exception as exc:
    print('cambrils-turisme.com:', exc)
ev.sort(key=lambda e: (e['start'], e['time']))
if not ev: sys.exit('0 eventos: no se actualiza')
json.dump(dict(fetched=today.isoformat(), source=LIST, events=ev), open(sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'data', 'agenda_raw.json'), 'w'), ensure_ascii=False, indent=1)
print(len(ev), 'eventos', ev[0]['start'], '→', ev[-1]['start'])
