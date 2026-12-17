# Blog de la guía (ES / CA / EN)
# - Posts: _gen/blog/posts/AAAA-MM-DD-slug.json (formato en _gen/blog/README.md)
# - Genera /blog/ (archivo completo por meses: ningún post desaparece), una página por post
#   y el bloque «Blog» de la portada con los 3 últimos.
# build.py lo llama: home() añade home_block(lang) y main() añade build(write).
import os, re, json, glob
from kit import *  # noqa  (U, R, LANGS, PFX, DOMAIN, IMG, has, img, credit, band, h2, crumbs, pagehead, ui, page, E)

R.setdefault('blog', ('blog', 'blog', 'blog'))
POSTS_DIR = os.path.join(GEN, 'blog', 'posts')
SITE_NAME = re.search(r'og:site_name" content="([^"]+)"', open(os.path.join(GEN, 'vsite.py'), encoding='utf-8').read()).group(1)
TOWN = SITE_NAME.replace(' Sí', '')

MES = {'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(),
       'ca': 'gener febrer març abril maig juny juliol agost setembre octubre novembre desembre'.split(),
       'en': 'January February March April May June July August September October November December'.split()}
T = {
 'blog': ('Blog', 'Blog', 'Blog'),
 'h1': (f'Blog de {TOWN}', f'Blog de {TOWN}', f'{TOWN} blog'),
 'lead': (f'Historias, planes y lugares de {TOWN}. Publicamos dos artículos nuevos cada tres días y todos quedan aquí, ordenados por meses.',
          f'Històries, plans i llocs de {TOWN}. Publiquem dos articles nous cada tres dies i tots queden aquí, ordenats per mesos.',
          f'Stories, plans and places in {TOWN}. We publish two new articles every three days, and every one stays here, sorted by month.'),
 'latest': (f'Lo último en {TOWN}', f'El més nou a {TOWN}', f'Latest from {TOWN}'),
 'all': ('Ver todo el blog', 'Veure tot el blog', 'See the whole blog'),
 'more': ('Más del blog', 'Més del blog', 'More from the blog'),
 'read': ('Leer', 'Llegir', 'Read'),
 'archive': ('Archivo', 'Arxiu', 'Archive'),
 'n': ('artículos', 'articles', 'articles'),
}
def t(k, lang): return T[k][LI[lang]]

def fdate(d, lang):
    y, m, dd = map(int, d.split('-'))
    mc = MES['ca'][m-1]
    return {'es': f'{dd} de {MES["es"][m-1]} de {y}', 'ca': f'{dd} ' + ('d’' if mc[0] in 'aeiou' else 'de ') + f'{mc} de {y}', 'en': f'{dd} {MES["en"][m-1]} {y}'}[lang]
def fmonth(ym, lang):
    y, m = map(int, ym.split('-'))
    return {'es': f'{MES["es"][m-1].capitalize()} de {y}', 'ca': f'{MES["ca"][m-1].capitalize()} de {y}', 'en': f'{MES["en"][m-1]} {y}'}[lang]

def load():
    P = []
    for f in sorted(glob.glob(os.path.join(POSTS_DIR, '*.json')), reverse=True):
        p = json.load(open(f, encoding='utf-8'))
        assert p['slug'] == os.path.basename(f)[:-5], f
        P.append(p)
    P.sort(key=lambda p: (p['date'], p['slug']), reverse=True)
    return P

def purl(p, lang): return U('blog', lang) + p['slug'] + '/'

LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
def inline(s):
    s = E(s, quote=False)
    s = LINK.sub(lambda m: f'<a href="{E(m.group(2))}"{" rel=\"noopener\"" if m.group(2).startswith("http") else ""}>{m.group(1)}</a>', s)
    return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)

def body_html(lines):
    out, ul = [], []
    def flush():
        if ul: out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in ul) + '</ul>'); ul.clear()
    for x in lines:
        if x.startswith('- '): ul.append(x[2:]); continue
        flush()
        out.append(h2(E(x[3:])) if x.startswith('## ') else f'<p>{inline(x)}</p>')
    flush()
    return ''.join(out)

CSS = '''<style>
.vb-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:18px 0 8px}
.vb-card{display:flex;flex-direction:column;background:#fff;border:1px solid rgba(0,0,0,.09);border-radius:16px;overflow:hidden;color:inherit;text-decoration:none;transition:box-shadow .2s,transform .2s}
.vb-card:hover{box-shadow:0 8px 24px rgba(0,0,0,.10);transform:translateY(-2px)}
.vb-card img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;margin:0}
.vb-card__b{padding:14px 16px 18px;display:flex;flex-direction:column;gap:6px}
.vb-card small{color:var(--ssi-sea);font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:12px}
.vb-card h3{margin:0;font-size:20px;line-height:1.25;color:#14202b}
.vb-card p{margin:0;font-size:15px;line-height:1.5;color:#3d4a55}
.vb-card .vb-go{margin-top:4px;font-weight:700;color:var(--ssi-sea)}
.vb-month{margin:34px 0 4px}
.vb-post{max-width:760px;margin:0 auto}
.vb-post p,.vb-post li{font-size:18px;line-height:1.7}
.vb-post .ssi-h2{margin-top:30px}
.vb-meta{font-weight:700;color:var(--ssi-sea);letter-spacing:.04em;text-transform:uppercase;font-size:13px}
.vb-home .ssi-h2{margin-bottom:4px}
@media(max-width:900px){.vb-grid{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.vb-grid{grid-template-columns:1fr}}
</style>'''

def card(p, lang, eager=False):
    k = p['img']
    im = img(k, p['alt'][lang], eager=eager) if has(k) else ''
    return (f'<a class="vb-card" href="{purl(p, lang)}">{im}<div class="vb-card__b"><small>{fdate(p["date"], lang)}</small>'
            f'<h3>{E(p["title"][lang])}</h3><p>{E(p["lead"][lang])}</p><span class="vb-go">{t("read", lang)} →</span></div></a>')

def home_block(lang):
    P = load()
    if not P: return ''
    return CSS + band(f'<div class="vb-home"><p class="ssi-eyebrow">{t("blog", lang)}</p>{h2(t("latest", lang), id="blog", sm=False)}'
                      f'<div class="vb-grid">{"".join(card(p, lang) for p in P[:3])}</div>'
                      f'<p class="ssi-more"><a href="{U("blog", lang)}">{t("all", lang)} →</a></p></div>')

def archive_page(P, lang):
    arch, cur = [], None
    for p in P:
        ym = p['date'][:7]
        if ym != cur:
            if cur: arch.append('</div>')
            n = sum(1 for q in P if q['date'][:7] == ym)
            arch.append(f'<h2 class="wp-block-heading ssi-h2 ssi-h2--sm vb-month" id="m-{ym}">{fmonth(ym, lang)} <small style="font-weight:400;opacity:.6">· {n} {t("n", lang)}</small></h2><div class="vb-grid">')
            cur = ym
        arch.append(card(p, lang))
    if cur: arch.append('</div>')
    m = pagehead(lang, [(t('blog', lang), None)], SITE_NAME, t('h1', lang), t('lead', lang)) + band(''.join(arch))
    return f'{t("h1", lang)} · {SITE_NAME}', t('lead', lang), CSS + m

def post_page(p, P, lang):
    k = p['img']
    ph = ''
    if has(k):
        ph = f'<figure class="ssi-pagephoto">{img(k, p["alt"][lang], eager=True)}</figure><p class="vf-src" style="margin:-6px 0 10px">{credit(k, lang)}</p>'
    head = (f'<section class="wp-block-group alignfull ssi-band ssi-soft ssi-pagehead"><div class="wp-block-group ssi-in vb-post">'
            f'{crumbs(lang, [(t("blog", lang), U("blog", lang)), (p["title"][lang], None)])}'
            f'<p class="vb-meta">{fdate(p["date"], lang)}</p><h1 class="wp-block-heading ssi-h1 ssi-h1--page">{E(p["title"][lang])}</h1>'
            f'<p class="ssi-lead">{E(p["lead"][lang])}</p>{ph}</div></section>')
    others = [o for o in P if o is not p][:3]
    more = band(f'{h2(t("more", lang))}<div class="vb-grid">{"".join(card(o, lang) for o in others)}</div><p class="ssi-more"><a href="{U("blog", lang)}">{t("all", lang)} →</a></p>', soft=True) if others else ''
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'][lang], 'description': p['lead'][lang],
          'datePublished': p['date'], 'dateModified': p.get('updated', p['date']), 'inLanguage': HTML_LANG[lang], 'mainEntityOfPage': DOMAIN + purl(p, lang),
          'author': {'@type': 'Organization', 'name': SITE_NAME, 'url': DOMAIN + '/'}, 'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': DOMAIN + '/'}}
    if has(k): ld['image'] = DOMAIN + IMG[k]['src']
    m = (CSS + head + band(f'<div class="vb-post">{body_html(p["body"][lang])}</div>') + more +
         '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    return f'{p["title"][lang]} · {SITE_NAME}', p['lead'][lang], m

def build(write):
    P = load()
    urls = []
    alts = {l: U('blog', l) for l in LANGS}
    for lang in LANGS:
        title, desc, m = archive_page(P, lang)
        write(alts[lang], page(lang, alts, title, desc, m))
        urls.append(alts[lang])
    for p in P:
        palts = {l: purl(p, l) for l in LANGS}
        og = IMG[p['img']]['src'] if has(p['img']) else '/img/icon.svg'
        for lang in LANGS:
            title, desc, m = post_page(p, P, lang)
            write(palts[lang], page(lang, palts, title, desc, m, og_img=og))
            urls.append(palts[lang])
    print('blog', len(P), 'posts')
    return urls
