"""Genera versiones WebP (1280 y 640 px de ancho) de cada JPG de img/. Solo rehace las que faltan o están desfasadas."""
import os, sys
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img')
n = 0
for d, _, fs in os.walk(ROOT):
    for f in fs:
        if not f.lower().endswith(('.jpg', '.jpeg')): continue
        src = os.path.join(d, f); base = src.rsplit('.', 1)[0]
        for suf, w, q in (('', 1280, 55), ('-960', 960, 62), ('-640', 640, 66)):
            out = f'{base}{suf}.webp'
            if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src): continue
            im = Image.open(src).convert('RGB')
            if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            im.save(out, 'WEBP', quality=q, method=6); n += 1
print('webp nuevos', n)
