"""Optimiza las imágenes de cada página al escribirla:
- <img src="/img/x.jpg"> pasa a WebP con srcset 640/960/1280 y carga diferida (salvo la foto principal).
- Los fondos CSS url(/img/x.jpg) pasan a image-set() WebP, dejando el JPG como respaldo.
Los JPG originales se conservan."""
import os, re
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
_w = {}
def width(rel):
    if rel not in _w:
        p = os.path.join(ROOT, rel)
        try: _w[rel] = Image.open(p).width if os.path.exists(p) else 0
        except Exception: _w[rel] = 0
    return _w[rel]

_h = {}
def height(rel):
    if rel not in _h:
        p = os.path.join(ROOT, rel)
        try: _h[rel] = Image.open(p).height if os.path.exists(p) else 0
        except Exception: _h[rel] = 0
    return _h[rel]

def _srcset(base):
    out, seen = [], set()
    for suf in ('-640', '-960', ''):
        w = width(f'{base}{suf}.webp')
        if w and w not in seen: seen.add(w); out.append(f'/{base}{suf}.webp {w}w')
    return ', '.join(out)

IMG = re.compile(r'<img\b([^>]*?)\bsrc="/?(img/[^"]+?)\.jpe?g"([^>]*)>')
def _img(m):
    a, base, b = m.group(1), m.group(2), m.group(3)
    attrs = a + b
    if not width(f'{base}.webp') or 'srcset=' in attrs: return m.group(0)
    hero = 'fetchpriority="high"' in attrs or 'loading="eager"' in attrs
    # En móvil se pide como si la pantalla fuese 2x (no 3x): ahorra mucho y se ve igual de nítido
    sizes = '(max-width: 760px) 66vw, 100vw' if hero else '(max-width: 760px) 66vw, 760px'
    extra = ''
    if 'loading=' not in attrs and not hero: extra += ' loading="lazy"'
    if 'decoding=' not in attrs: extra += ' decoding="async"'
    return (f'<img{a}src="/{base}.webp" srcset="{_srcset(base)}" sizes="{sizes}" '
            f'data-full="/{base}.webp"{b}{extra}>')

BG = re.compile(r'background-image:\s*url\((["\']?)/?(img/[^)"\']+?)\.jpe?g\1\)(\s*!important)?')
def _bg(m):
    base, imp = m.group(2), m.group(3) or ''
    if not width(f'{base}.webp'): return m.group(0)
    one = f'/{base}-640.webp' if width(f'{base}-640.webp') else f'/{base}.webp'
    w = width(f'{base}.webp'); h = height(f'{base}.webp')
    ar = f';aspect-ratio:{w}/{h}' if w and h else ''
    return (f'background-image:url(/{base}.jpg){imp};'
            f'background-image:image-set(url({one}) type("image/webp")){imp}{ar}')

def optimize(html):
    if '/img/' not in html and 'img/' not in html: return html
    html = IMG.sub(_img, html)
    html = BG.sub(_bg, html)
    return html
