# Añade negocios nuevos (formato: fichero|cid|nombre|cats|dir|tel|web|nota|votos|lat|lon|1[|grupo]) a g/<fichero>.txt sin duplicar
import sys, os, re, unicodedata
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g')
CLOSED = re.compile(r'\b(cerrado|closed|tancat|permanently)\b', re.I)
def nk(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
have = set(); names = {}
for fn in os.listdir(G):
    if fn.endswith('.txt'):
        for l in open(os.path.join(G, fn), encoding='utf-8'):
            p = l.rstrip('\n').split('|')
            if len(p) > 10:
                have.add(p[0]); names[(nk(p[1]), round(float(p[8]), 3), round(float(p[9]), 3))] = p[0]
add = {}; skip = 0
for l in open(sys.argv[1], encoding='utf-8'):
    p = l.rstrip('\n').split('|')
    if len(p) < 12: continue
    fn, rest = p[0], p[1:]
    k = (nk(rest[1]), round(float(rest[8]), 3), round(float(rest[9]), 3))
    if rest[0] in have or k in names or CLOSED.search(rest[1]): skip += 1; continue
    have.add(rest[0]); names[k] = rest[0]
    add.setdefault(fn, []).append('|'.join(rest))
for fn, ls in add.items():
    with open(os.path.join(G, fn + '.txt'), 'a', encoding='utf-8') as f: f.write('\n'.join(ls) + '\n')
print('añadidos', sum(len(v) for v in add.values()), 'omitidos', skip, {k: len(v) for k, v in add.items()})
