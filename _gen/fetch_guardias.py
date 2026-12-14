#!/usr/bin/env python3
"""Farmacias de guardia de Calafell (Calafell, Calafell Platja y Segur de Calafell).

Fuente oficial: buscador de guardias del Col·legi Oficial de Farmacèutics de Tarragona (COFT),
https://www.coft.cat/font/gpobles.php?CODI=50&MES=<mes>&DIA=<día>  (CODI 50 = Calafell)
Consulta día a día desde ayer hasta dentro de 6 semanas y agrupa los días seguidos con la misma farmacia.
Uso: python3 _gen/fetch_guardias.py _gen/data/guardias.json
Si algo falla, no toca el archivo anterior y sale con código 1.
"""
import datetime, html, json, re, subprocess, sys, time

SRC = 'https://www.coft.cat/font/guardies.php'
DAY = 'https://www.coft.cat/font/gpobles.php?CODI=50&MES={m}&DIA={d}'
UA = 'Mozilla/5.0 (compatible; CalafellSi/1.0; +https://calafell.si)'

def get(url):
    for i in range(3):
        r = subprocess.run(['curl', '-s', '-f', '-L', '-m', '40', '-A', UA, url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8', 'ignore')
        time.sleep(2 + i * 3)
    raise SystemExit(f'No se pudo leer {url}')

def text(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '|', s))
    t = t.replace('\xa0', ' ')
    return re.sub(r'\s*\|\s*(\|\s*)*', '|', t)

def nice(n):
    n = n.strip().rstrip(',').strip()
    return re.sub(r'\s+', ' ', n)

RX = re.compile(r"Servei d'Urgències (Diürn|Nocturn)\|\([^)]*\)\|([^|]+)\|Adreça\|([^|]+?) \(\|veure mapa\|\)\|Població\|([^|]+)\|Telèfon Urgències\|(?:(\d{9})\|)?Telèfon\|(\d{9})")

def day(date):
    t = text(get(DAY.format(m=date.month, d=date.day)))
    want = f'({date.day} de '
    if want not in t: raise SystemExit(f'La fuente no devuelve el día {date}')
    out = {}
    for kind, nom, adr, pob, urg, tel in RX.findall(t):
        pob = pob.replace('(CP: ', '').replace(')', '').strip()
        m = re.match(r'(.+?) (\d{5})$', pob)
        loc = f'{m.group(2)} {m.group(1)}' if m else pob
        out['dia' if kind == 'Diürn' else 'nit'] = {'nom': 'Farmàcia ' + nice(nom), 'adreca': f'{adr.strip()}, {loc}', 'tel': tel, 'urg': urg}
    if 'dia' not in out: raise SystemExit(f'Sin farmacia de guardia el {date}')
    return out

def main(out):
    hoy = datetime.date.today()
    dies = []
    for i in range(-1, 42):
        d = hoy + datetime.timedelta(days=i)
        g = day(d)
        dies.append(dict(data=d.isoformat(), **g['dia'], nit=g.get('nit', g['dia'])))
        time.sleep(0.4)
    # agrupa días seguidos con la misma farmacia (día y noche)
    per = []
    for x in dies:
        k = (x['nom'], x['nit']['nom'])
        if per and per[-1]['_k'] == k:
            per[-1]['hasta'] = x['data']
        else:
            per.append({'_k': k, 'desde': x['data'], 'hasta': x['data'], 'nom': x['nom'], 'adreca': x['adreca'], 'tel': x['tel'], 'urg': x['urg'],
                        'nit': x['nit'] if x['nit']['nom'] != x['nom'] else None})
    for p in per: p.pop('_k')
    data = {'fetched': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'source': SRC, 'setmanes': per}
    json.dump(data, open(out, 'w'), ensure_ascii=False, indent=1)
    print(f'{len(dies)} días, {len(per)} turnos ({per[0]["desde"]} a {per[-1]["hasta"]}); hoy: {per[0]["nom"] if per[0]["hasta"] >= hoy.isoformat() else per[1]["nom"]}')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'data', 'guardias.json'))
