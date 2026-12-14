# Lee la ficha de cada evento de Turismo de Vilafranca y añade a data/agenda_raw.json:
# dates_ca, schedule_ca, organizer, tags_ca, body_ca (párrafos) y ll (coordenadas)
import re, html, json, subprocess, sys, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'agenda_raw.json')
def get(u):
    r = subprocess.run(['curl', '-s', '-L', '-m', '40', '-A', 'Mozilla/5.0 (VilafrancaSi agenda)', u], capture_output=True)
    return r.stdout.decode('utf-8', 'ignore')
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def field(s, cls):
    m = re.search(r'class="' + cls + r'">\s*<div>[^<]*</div>\s*<div>(.*?)</div>', s, flags=re.S)
    return txt(m.group(1)) if m else ''
d = json.load(open(P, encoding='utf-8'))
for e in d['events']:
    if e.get('body_ca') is not None and '--force' not in sys.argv: continue
    s = get(e['url'])
    if not s: continue
    e['dates_ca'] = field(s, 'field_place_long')
    e['schedule_ca'] = field(s, 'field_schedule_long')
    m = re.search(r'class="field_organizer">(.*?)</div>', s, flags=re.S); e['organizer'] = txt(m.group(1)) if m else ''
    m = re.search(r'class="field_tags">(.*?)</div>\s*</div>', s, flags=re.S)
    e['tags_ca'] = [txt(x) for x in re.findall(r'<a [^>]*>(.*?)</a>', m.group(1))] if m else []
    m = re.search(r'<div class="body body-text">(.*?)<iframe|<div class="body body-text">(.*?)<div class="two-columns-two-one__sidebar">', s, flags=re.S)
    b = (m.group(1) or m.group(2)) if m else ''
    b = re.sub(r'<div class="field_media_image">.*?</div>\s*</div>', '', b, flags=re.S)
    ps = [txt(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', b, flags=re.S)]
    e['body_ca'] = [p for p in ps if len(p) > 2]
    m = re.search(r'geoportal[^"]*?[?&;]c=([0-9.]+),([0-9.]+)', s)
    e['ll'] = [float(m.group(1)), float(m.group(2))] if m else None
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print(sum(1 for e in d['events'] if e.get('body_ca')), 'eventos con descripción de', len(d['events']))
