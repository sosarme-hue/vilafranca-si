# Lee la agenda oficial de Turismo de Vilafranca y guarda data/agenda_raw.json (en catalán)
import re, html, json, subprocess, sys, datetime
BASE = 'https://www.turismevilafranca.com'
MES = {'gener':1,'febrer':2,'març':3,'abril':4,'maig':5,'juny':6,'juliol':7,'agost':8,'setembre':9,'octubre':10,'novembre':11,'desembre':12}
def get(u):
    r = subprocess.run(['curl','-s','-L','-m','40','-A','Mozilla/5.0 (VilafrancaSi agenda)',u], capture_output=True)
    return r.stdout.decode('utf-8','ignore')
def txt(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
def date(block):
    sp = re.findall(r'<span>([^<]*)</span>', block)
    # [dia_setmana, dd, "mes ’aa", "hh:mm h"]
    try:
        d = int(sp[1]); m, y = sp[2].replace('’',"'").split(" '"); y = 2000+int(y)
        t = sp[3].replace(' h','') if len(sp) > 3 else ''
        return f'{y:04d}-{MES[m.strip()]:02d}-{d:02d}', t
    except Exception: return None, ''
out = {}
for page in range(0, 4):
    s = get(f'{BASE}/agenda' + (f'?page={page}' if page else ''))
    items = re.findall(r'<a class="event event--teaser" href="([^"]+)".*?</a>', s, flags=re.S)
    blocks = re.findall(r'(<a\s+class="event event--teaser"\s+href="[^"]+".*?</a>)', s, flags=re.S)
    if not blocks: break
    for b in blocks:
        url = BASE + re.search(r'href="([^"]+)"', b).group(1)
        if url in out: continue
        db = b.split('event--teaser-image')[0]
        sp = [x for x in re.findall(r'<span>([^<]*)</span>', db) if x not in ('Inici', 'Final')]
        start, t0 = date('<span>' + '</span><span>'.join(['x'] + sp[1:4]) + '</span>') if len(sp) >= 3 else (None, '')
        end, t1 = (date('<span>' + '</span><span>'.join(['x'] + sp[5:8]) + '</span>') if len(sp) >= 7 else (start, t0))
        title = txt(re.search(r'<div class="event--teaser-text">\s*<h2>(.*?)</h2>', b, flags=re.S).group(1))
        loc = re.search(r'<div class="location">(.*?)</div>', b, flags=re.S)
        ab = re.search(r'<div class="field_abstract">(.*?)</div>', b, flags=re.S)
        img = re.search(r'<img[^>]*src="([^"]+)"', b)
        out[url] = dict(title_ca=title, start=start, end=end, time=t0, place=txt(loc.group(1)) if loc else '', abstract_ca=txt(ab.group(1)) if ab else '',
                        url=url, img=(BASE + html.unescape(img.group(1))) if img else '')
today = datetime.date.today().isoformat()
ev = sorted((e for e in out.values() if e['start'] and (e['end'] or e['start']) >= today), key=lambda e: (e['start'], e['time']))
json.dump(dict(fetched=today, source=BASE + '/agenda', events=ev), open(sys.argv[1] if len(sys.argv) > 1 else 'data/agenda_raw.json', 'w'), ensure_ascii=False, indent=1)
print(len(ev), 'eventos')
