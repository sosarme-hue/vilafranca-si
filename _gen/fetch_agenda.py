# Lee la agenda oficial del Ayuntamiento de Vila-seca (Vila-seca, La Pineda y La Plana) y guarda data/agenda_raw.json (en catalán)
# Uso: python3 _gen/fetch_agenda.py _gen/data/agenda_raw.json   (si falla o no hay eventos, no toca el archivo y sale con código 1)
import re, html, json, subprocess, sys, datetime
BASE = 'https://vila-seca.cat'
LIST = BASE + '/ca/actualitat-ajuntament/agenda-desdeveniments/vista-llistat-desdeveniments'
MES = {'gen': 1, 'feb': 2, 'mar': 3, 'abr': 4, 'mai': 5, 'mag': 5, 'jun': 6, 'jul': 7, 'ago': 8, 'set': 9, 'oct': 10, 'nov': 11, 'des': 12}
def get(u):
    r = subprocess.run(['curl', '-s', '-f', '-L', '-m', '40', '-A', 'Mozilla/5.0 (compatible; SalouSi agenda; +https://salou.si)', u], capture_output=True)
    return r.stdout.decode('utf-8', 'ignore') if r.returncode == 0 else ''
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
today = datetime.date.today()
out = {}
for start in (0, 60, 120):
    s = get(LIST + (f'?limitstart={start}' if start else ''))
    blocks = s.split('<div class="event-container">')[1:]
    if not blocks: break
    new = 0
    for b in blocks:
        b = b.split('<a id="itemJc')[0]
        d = re.search(r'class="jv-date">\s*(\d{1,2})', b); m = re.search(r'class="jv-date-month[^"]*">\s*([A-Za-zÀ-ÿ]+)', b)
        a = re.search(r'<h2 class="title[^"]*"><a href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S)
        if not (d and m and a): continue
        mo = MES.get(m.group(1).strip().lower()[:3])
        if not mo: continue
        y = today.year + (1 if (mo, int(d.group(1))) < ((today - datetime.timedelta(days=30)).month, 1) and mo < today.month else 0)
        url = BASE + a.group(1)
        if url in out: continue
        t = re.search(r'class="start-time">(.*?)</span>', b, flags=re.S)
        tm = re.search(r'(\d{1,2}:\d{2})', t.group(1)) if t else None
        pl = re.search(r'class="jv-object">(.*?)</span>', b, flags=re.S)
        loc = re.search(r'mdi-map-marker-outline"></i>\s*(.*?)\s+-\s+<span', b, flags=re.S)
        ab = re.search(r'class="my-3 description">(.*?)<div class="custom-fields', b, flags=re.S)
        place = ' · '.join(x for x in [txt(pl.group(1)) if pl else '', txt(loc.group(1)) if loc else ''] if x)
        iso = f'{y:04d}-{mo:02d}-{int(d.group(1)):02d}'
        out[url] = dict(title_ca=txt(a.group(2)), start=iso, end=iso, time=tm.group(1).zfill(5) if tm else '', place=place,
                        abstract_ca=txt(ab.group(1))[:300] if ab else '', url=url, img='')
        new += 1
    if not new: break
ev = sorted((e for e in out.values() if e['start'] >= today.isoformat()), key=lambda e: (e['start'], e['time']))
if not ev: sys.exit('0 eventos: no se actualiza')
json.dump(dict(fetched=today.isoformat(), source=LIST, events=ev), open(sys.argv[1] if len(sys.argv) > 1 else 'data/agenda_raw.json', 'w'), ensure_ascii=False, indent=1)
print(len(ev), 'eventos', ev[0]['start'], '→', ev[-1]['start'])
