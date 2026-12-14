#!/usr/bin/env python3
"""Farmacias de guardia de Vilafranca del Penedès para los próximos días.

Fuente principal: la página de guardias de Farmàcia La Girada (publica el turno oficial de 9 a 9 h).
Comprobación: la guardia de hoy debe coincidir con la que publica Eix Diari.
Uso: python3 _gen/fetch_guardias.py _gen/data/guardias.json
Si algo falla, no toca el archivo anterior y sale con código 1.
"""
import datetime, html, json, re, subprocess, sys, unicodedata

UA = 'Mozilla/5.0 (compatible; VilafrancaSi/1.0; +https://vilafranca.si)'
SRC = 'https://www.farmacialagirada.com/guardies'
CHECK = 'https://www.eixdiari.cat/serveis/farmacies-de-guardia.html'
MESOS = {'gener': 1, 'febrer': 2, 'març': 3, 'abril': 4, 'maig': 5, 'juny': 6, 'juliol': 7, 'agost': 8,
         'setembre': 9, 'octubre': 10, 'novembre': 11, 'desembre': 12}

def get(url):
    r = subprocess.run(['curl', '-s', '-f', '-L', '-m', '40', '-A', UA, url], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise SystemExit(f'No se pudo leer {url}')
    return r.stdout.decode('utf-8', 'ignore')

def text(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    t = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', '|', s)))
    return re.sub(r'(\s*\|\s*)+', '|', t)

def norm(s):
    s = unicodedata.normalize('NFKD', s.upper()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Z0-9 ]', ' ', s.replace('FARMACIA', '')).split()

def main(out):
    t = text(get(SRC))
    i = t.find('guàrdia avui a Vilafranca del Pened')
    if i < 0: raise SystemExit('Formato inesperado en la fuente')
    seg = t[i:t.find('Compartir', i)]
    rx = re.compile(r'\|(\d{1,2})\|([A-Za-zÀ-ÿ]+)\|(\d{4})\|ALL DAY\|([^|]+)\|([^|]+)\|([\d ]{9,})\|([^|]+)')
    dias = []
    for d, m, y, nom, adr, tel, hor in rx.findall(seg):
        mes = MESOS.get(m.lower())
        if not mes: continue
        nom = nom.strip()
        if not nom.upper().startswith('FARM'): nom = 'Farmàcia ' + nom
        adr = re.sub(r'\s*,\s*Vilafranca.*$', '', adr).strip().rstrip(',').strip()
        dias.append({'fecha': f'{int(y):04d}-{mes:02d}-{int(d):02d}', 'nom': nom.title().replace("D'", "d'").replace('De ', 'de ').replace('La ', 'la ') if nom.isupper() else nom,
                     'adreca': re.sub(r'\b(De|La|Del|Les|Els|I)\b', lambda m: m.group(1).lower(), adr.title()) if adr.isupper() else re.sub(r'\b(De|La|Del)\b', lambda m: m.group(1).lower(), adr), 'tel': tel.replace(' ', ''), 'horari': hor.strip()})
    if len(dias) < 5: raise SystemExit(f'Solo {len(dias)} días encontrados')
    # Comprobación con Eix Diari (guardia de hoy)
    # El turno va de 9:00 a 9:00: antes de las 9 (hora de Vilafranca) sigue de guardia la del día anterior
    try:
        from zoneinfo import ZoneInfo
        ahora = datetime.datetime.now(ZoneInfo('Europe/Madrid'))
    except Exception:
        ahora = datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    hoy = (ahora - datetime.timedelta(hours=9)).date().isoformat()
    ok = None
    try:
        ex = text(get(CHECK))
        m = re.search(r'\|(FARM[ÀA]CIA [^|]+)\|[^|]*\|?\s*08720 Vilafranca', ex)
        if m:
            a = set(norm(m.group(1))); b = next((set(norm(x['nom'])) for x in dias if x['fecha'] == hoy), set())
            ok = bool(a & b) if b else None
    except SystemExit:
        pass
    if ok is False: raise SystemExit('La guardia de hoy no coincide entre las dos fuentes; no se actualiza')
    data = {'fetched': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'source': SRC, 'checked_with': CHECK if ok else None, 'dias': dias}
    json.dump(data, open(out, 'w'), ensure_ascii=False, indent=1)
    print(f'{len(dias)} días ({dias[0]["fecha"]} a {dias[-1]["fecha"]}); comprobado con Eix Diari: {ok}')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'guardias.json')
