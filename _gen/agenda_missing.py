# Lista los eventos de data/agenda_raw.json sin traducción en data/agenda_tr.json.
# Uso: python3 agenda_missing.py  -> imprime JSON {slug: {title_ca, abstract_ca}} de los que faltan.
# Formato de agenda_tr.json: {slug: {"es": [titulo, resumen], "en": [title, summary]}}
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
raw = json.load(open(os.path.join(D, 'agenda_raw.json'), encoding='utf-8'))
tr = json.load(open(os.path.join(D, 'agenda_tr.json'), encoding='utf-8')) if os.path.exists(os.path.join(D, 'agenda_tr.json')) else {}
miss = {}
for e in raw['events']:
    s = e['url'].rstrip('/').split('/')[-1]
    if s not in tr or not tr[s].get('es') or not tr[s].get('en'):
        miss[s] = {'title_ca': e['title_ca'], 'abstract_ca': e.get('abstract_ca', '')}
print(json.dumps(miss, ensure_ascii=False, indent=1))
print(f'# faltan {len(miss)} de {len(raw["events"])}')
