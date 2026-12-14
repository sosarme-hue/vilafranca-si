#!/usr/bin/env python3
"""Farmacias de guardia de Vila-seca (turno semanal oficial del Ayuntamiento de Vila-seca).

Fuente: https://vila-seca.cat/ca/farmacies-de-guardia-vila-seca (calendario del año, por semanas).
Uso: python3 _gen/fetch_guardias.py _gen/data/guardias.json
Si algo falla, no toca el archivo anterior y sale con código 1.
"""
import datetime, html, json, re, subprocess, sys

SRC = 'https://vila-seca.cat/ca/farmacies-de-guardia-vila-seca'
UA = 'Mozilla/5.0 (compatible; SalouSi/1.0; +https://salou.si)'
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
    return re.sub(r'(\s*\|\s*)+', '|', t).replace('’', "'")

MES = r"(?:de |d')?(" + '|'.join(MESOS) + r")"
RX = re.compile(r"\|(?:Del?|De l') ?'?(\d{1,2})(?: " + MES + r"(?: del? (\d{4}))?)? (?:al|a l') ?'?(\d{1,2}) " + MES + r"\.?(?: de (\d{4}))? - ([^|]+)")

def main(out):
    t = text(get(SRC))
    i = t.find('Farmàcies de guàrdia a Vila-seca')
    if i < 0: raise SystemExit('Formato inesperado en la fuente')
    seg = t[i:t.find('Altres telèfons', i)]
    # Fichas de las farmacias
    fx = {}
    for nom, adr, cp, tel in re.findall(r"\|Farmàcia ([^|]+)\|Adreça\|([^|]+)\|(\d{5} [^|]+)\|Telèfon\|([\d ]{9,})", seg):
        fx[nom.strip()] = {'nom': 'Farmàcia ' + nom.strip(), 'adreca': adr.strip() + ', ' + cp.strip(), 'tel': tel.replace(' ', '')}
    m = re.search(r'(\d{4})', t[t.find('Del 29 de desembre'):][:60]) if 'Del 29 de desembre' in t else None
    hoy = datetime.date.today()
    year = hoy.year
    setm = {}
    for d1, m1, y1, d2, m2, y2, nom in RX.findall(seg):
        mo2 = MESOS[m2]; mo1 = MESOS[m1] if m1 else mo2
        yy2 = int(y2) if y2 else (int(y1) + 1 if y1 and mo1 > mo2 else year)
        yy1 = int(y1) if y1 else (yy2 - 1 if mo1 > mo2 else yy2)
        a = datetime.date(yy1, mo1, int(d1)); b = datetime.date(yy2, mo2, int(d2))
        if (b - a).days != 6: continue
        nom = nom.strip().rstrip('.')
        f = fx.get(nom)
        if not f: raise SystemExit(f'Farmacia sin ficha: {nom}')
        setm[a.isoformat()] = dict(desde=a.isoformat(), hasta=b.isoformat(), **f)
    sem = sorted(setm.values(), key=lambda x: x['desde'])
    if len(sem) < 20: raise SystemExit(f'Solo {len(sem)} semanas encontradas')
    if not any(s['desde'] <= hoy.isoformat() <= s['hasta'] for s in sem):
        raise SystemExit('El calendario no incluye la semana actual')
    # Horario de la farmacia de La Pineda
    p = seg.find('Farmàcia de guàrdia a la Pineda'); q = seg.find('Horari de farmàcia a la Plana')
    pineda = [x for x in seg[p:q].split('|')[1:] if x.strip()] if p > 0 and q > p else []
    data = {'fetched': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'source': SRC, 'setmanes': sem,
            'pineda': {'farmacia': fx.get('Masot'), 'horari_ca': pineda}}
    json.dump(data, open(out, 'w'), ensure_ascii=False, indent=1)
    print(f'{len(sem)} semanas ({sem[0]["desde"]} a {sem[-1]["hasta"]}); farmacias: {", ".join(sorted(fx))}')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'guardias.json')
