# Rutas, textos de interfaz y plantilla común (cabecera / pie) de salou.si
import html, re, json
import os as _os
import guias_red as GR
GEN=_os.path.dirname(_os.path.abspath(__file__)); ROOT=_os.environ.get('VF_OUT', _os.path.dirname(GEN))
E = html.escape
import consent as CONSENT
LANGS = ['es', 'ca', 'en']
PFX = {'es': '', 'ca': '/ca', 'en': '/en'}
HTML_LANG = {'es': 'es-ES', 'ca': 'ca', 'en': 'en-GB'}
DOMAIN = 'https://salou.si'

R = {  # clave -> (es, ca, en)
 'home': ('', '', ''),
 'visitar': ('visitar', 'visitar', 'visit'),
 'dormir': ('dormir', 'dormir', 'where-to-stay'),
 'comer': ('comer-y-beber', 'menjar-i-beure', 'eat-and-drink'),
 'vino': ('playas-y-ocio', 'platges-i-lleure', 'beaches-and-leisure'),
 'vilaseca': ('vila-seca-y-la-pineda', 'vila-seca-i-la-pineda', 'vila-seca-and-la-pineda'),
 'vs_poble': ('vila-seca-y-la-pineda/vila-seca', 'vila-seca-i-la-pineda/vila-seca', 'vila-seca-and-la-pineda/vila-seca'),
 'vs_pineda': ('vila-seca-y-la-pineda/la-pineda', 'vila-seca-i-la-pineda/la-pineda', 'vila-seca-and-la-pineda/la-pineda'),
 'comprar': ('tiendas-y-negocios', 'botigues-i-negocis', 'shops-and-businesses'),
 'vivir': ('vivir-en-salou', 'viure-a-salou', 'living-in-salou'),
 'salud': ('vivir-en-salou/salud', 'viure-a-salou/salut', 'living-in-salou/health'),
 'vivienda': ('vivir-en-salou/vivienda', 'viure-a-salou/habitatge', 'living-in-salou/housing'),
 'barrios': ('vivir-en-salou/barrios', 'viure-a-salou/barris', 'living-in-salou/neighbourhoods'),
 'trabajo': ('vivir-en-salou/trabajo', 'viure-a-salou/treball', 'living-in-salou/work'),
 'transporte': ('vivir-en-salou/transporte', 'viure-a-salou/transport', 'living-in-salou/transport'),
 'ninos': ('vivir-en-salou/ninos-y-jovenes', 'viure-a-salou/infants-i-joves', 'living-in-salou/children-and-young-people'),
 'deporte': ('vivir-en-salou/deporte', 'viure-a-salou/esport', 'living-in-salou/sport'),
 'farmacia': ('farmacia-de-guardia-en-salou', 'farmacia-de-guardia-a-salou', 'duty-pharmacy-in-salou'),
 'mercado': ('mercados-de-salou', 'mercats-de-salou', 'salou-markets'),
 'aparcar': ('donde-aparcar-en-salou', 'on-aparcar-a-salou', 'parking-in-salou'),
 'mapa': ('mapa', 'mapa', 'map'),
 'agenda': ('agenda', 'agenda', 'whats-on'),
 'directorio': ('directorio', 'directori', 'directory-list'),
 'historia': ('historia-y-curiosidades', 'historia-i-curiositats', 'history-and-curiosities'),
 'personajes': ('historia-y-curiosidades/personajes', 'historia-i-curiositats/personatges', 'history-and-curiosities/notable-people'),
 'acerca': ('acerca-de', 'qui-som', 'about'),
 'anade': ('anade-tu-negocio', 'afegeix-el-teu-negoci', 'add-your-business'),
 'voz': ('la-teva-veu', 'la-teva-veu', 'your-voice'),
 'colabora': ('colabora', 'col-labora', 'get-involved'),
 'normas': ('normas-de-la-comunidad', 'normes-de-la-comunitat', 'community-guidelines'),
 'legal': ('aviso-legal', 'avis-legal', 'legal-notice'),
 'privacidad': ('privacidad', 'privacitat', 'privacy'),
 'cookies': ('cookies', 'cookies', 'cookies'),
 'servicios': ('servicios-digitales-para-empresas', 'serveis-digitals-per-a-empreses', 'digital-services-for-businesses'),
 'creditos': ('creditos-de-las-fotos', 'credits-de-les-fotos', 'photo-credits'),
}
LI = {'es': 0, 'ca': 1, 'en': 2}

def U(key, lang, frag=''):
    s = R[key][LI[lang]]
    return PFX[lang] + '/' + (s + '/' if s else '') + frag

def UF(slug, lang):
    return PFX[lang] + '/directory/' + slug + '/'

def tr(t, lang):
    """t es str (igual en los 3) o tupla (es, ca, en)"""
    return t if isinstance(t, str) else t[LI[lang]]

UI = {
 'tag': ('La guía ciudadana de Salou, Vila-seca y La Pineda', 'La guia ciutadana de Salou, Vila-seca i la Pineda', 'The citizens\' guide to Salou, Vila-seca and La Pineda'),
 'menu': ('Menú', 'Menú', 'Menu'),
 'add': ('Añade tu negocio', 'Afegeix el teu negoci', 'Add your business'),
 'skip': ('Saltar al contenido', 'Salta al contingut', 'Skip to content'),
 'home': ('Inicio', 'Inici', 'Home'),
 'who': ('Quiénes somos', 'Qui som', 'About us'),
 'nav_visitar': ('Visitar', 'Visitar', 'Visit'),
 'nav_dormir': ('Dormir', 'Dormir', 'Stay'),
 'nav_comer': ('Comer', 'Menjar', 'Eat & drink'),
 'nav_vino': ('Playas y ocio', 'Platges i lleure', 'Beaches & fun'),
 'nav_pa': ('PortAventura', 'PortAventura', 'PortAventura'), 'nav_plan': ('Planifica tu viaje', 'Planifica el viatge', 'Plan your trip'),
 'sub_pa': ('Todo sobre PortAventura', 'Tot sobre PortAventura', 'All about PortAventura'), 'sub_plan': ('Todas las guías', 'Totes les guies', 'All guides'),
 'nav_vs': ('Vila-seca y La Pineda', 'Vila-seca i la Pineda', 'Vila-seca & La Pineda'),
 'sub_vilaseca': ('Vila-seca y La Pineda', 'Vila-seca i la Pineda', 'Vila-seca & La Pineda'), 'sub_vs_poble': ('Vila-seca', 'Vila-seca', 'Vila-seca'), 'sub_vs_pineda': ('La Pineda', 'La Pineda', 'La Pineda'),
 'nav_comprar': ('Tiendas', 'Botigues', 'Shops'),
 'nav_comprar_full': ('Tiendas y negocios', 'Botigues i negocis', 'Shops & businesses'),
 'nav_vivir': ('Vivir aquí', 'Viure-hi', 'Living here'),
 'sub_vivir': ('Vivir en Salou', 'Viure a Salou', 'Living in Salou'), 'sub_salud': ('Salud', 'Salut', 'Health'),
 'sub_farmacia': ('Farmacia de guardia', 'Farmàcia de guàrdia', 'Duty pharmacy'), 'sub_transporte': ('Transporte', 'Transport', 'Transport'),
 'sub_aparcar': ('Aparcamientos', 'Aparcaments', 'Parking'), 'sub_deporte': ('Deporte', 'Esport', 'Sport'), 'sub_mercado': ('Mercados', 'Mercats', 'Markets'),
 'sub_vivienda': ('Vivienda', 'Habitatge', 'Housing'), 'sub_barrios': ('Barrios', 'Barris', 'Neighbourhoods'), 'sub_trabajo': ('Trabajo', 'Treball', 'Work'),
 'sub_ninos': ('Niños y jóvenes', 'Infants i joves', 'Children and young people'), 'sub_historia': ('Historia', 'Història', 'History'),
 'sub_personajes': ('Personajes ilustres', 'Personatges il·lustres', 'Notable people'),
 'nav_agenda': ('Agenda', 'Agenda', 'What\'s on'),
 'nav_historia': ('Historia', 'Història', 'History'),
 'nav_historia_more': (' y curiosidades', ' i curiositats', ' & curiosities'),
 'f_about': ('Web independiente y ciudadana. No es la web de ningún ayuntamiento: la información oficial está en salou.cat y vila-seca.cat.',
             'Web independent i ciutadana. No és el web de cap ajuntament: la informació oficial és a salou.cat i vila-seca.cat.',
             'An independent, citizen-run website. This is not a town council site: official information is at salou.cat and vila-seca.cat.'),
 'f_guide': ('La guía', 'La guia', 'The guide'),
 'f_part': ('Participa', 'Participa', 'Get involved'),
 'f_legal': ('Legal', 'Legal', 'Legal'),
 'salud': ('Salud', 'Salut', 'Health'),
 'vivir_full': ('Vivir en Salou', 'Viure a Salou', 'Living in Salou'),
 'hist_full': ('Historia y curiosidades', 'Història i curiositats', 'History & curiosities'),
 'dir': ('Directorio', 'Directori', 'Directory'),
 'opinion': ('Tu opinión', 'La teva opinió', 'Your opinion'),
 'servicios': ('Servicios para negocios', 'Serveis per a negocis', 'Services for businesses'),
 'idea': ('Propón una idea', 'Proposa una idea', 'Suggest an idea'),
 'normas': ('Normas de la comunidad', 'Normes de la comunitat', 'Community guidelines'),
 'colabora': ('Colabora con el proyecto', 'Col·labora amb el projecte', 'Collaborate with the project'),
 'legal': ('Aviso legal', 'Avís legal', 'Legal notice'),
 'priv': ('Privacidad', 'Privacitat', 'Privacy'),
 'cookies': ('Cookies', 'Galetes (cookies)', 'Cookies'),
 'creditos': ('Créditos de las fotos', 'Crèdits de les fotos', 'Photo credits'),
 'lic': ('Contenido bajo licencia', 'Contingut sota llicència', 'Content licensed under'),
 'lic2': ('salvo indicación en contrario · Datos del directorio: Google Maps, comprobados en diciembre de 2026',
          'llevat que s\'indiqui el contrari · Dades del directori: Google Maps, comprovades el desembre de 2026',
          'unless stated otherwise · Directory data: Google Maps, checked in December 2026'),
 'created': ('Creado y administrado por', 'Creat i administrat per', 'Created and run by'),
 'gx_k': ('Red de guías Sí', 'Xarxa de guies Sí', 'Sí guides network'),
 'gx_h': ('Salou forma parte de la red de guías locales Sí', 'Salou forma part de la xarxa de guies locals Sí', 'Salou is part of the Sí network of local guides'),
 'gx_p': ('Guías ciudadanas de Cataluña con la misma idea: lo útil de cada municipio, hecho con vecinos y negocios.',
          'Guies ciutadanes de Catalunya amb la mateixa idea: allò útil de cada municipi, fet amb veïns i negocis.',
          'Citizen guides across Catalonia with one idea: the useful side of each town, made with residents and businesses.'),
 'gx_o': ('Otras guías:', 'Altres guies:', 'Other guides:'),
 'gx_btn': ('Ver la red', 'Veure la xarxa', 'See the network'),
}

def ui(k, lang):
    return UI[k][LI[lang]]

ICON = '<svg aria-hidden="true" width="38" height="38" viewBox="0 0 36 36"><rect width="36" height="36" rx="9" fill="#0A5C8A"/><path d="M11.5 9h3v2.2h2V9h3v2.2h2V9h3v5.5l-1.5 1.5V27h-10V16l-1.5-1.5z" fill="#fff"/><path d="M16 27v-4.2a2 2 0 0 1 4 0V27z" fill="#F2A541"/><rect x="16.6" y="16.5" width="2.8" height="3.2" rx="1.4" fill="#0A5C8A"/><path d="M4 29.5c2.4-1.8 4.6-1.8 7 0s4.6 1.8 7 0 4.6-1.8 7 0 4.6 1.8 7 0" stroke="#F2A541" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg>'

# CSS en línea tomado de la cabecera de la portada aprobada (estilos de bloques, red de guías, tiempo…)
_P = open(GEN + '/portada-es.html', encoding='utf-8').read()
_head = _P[:_P.find('<main')]
HEAD_STYLES = ''.join(m.group(0) for m in re.finditer(r'<style[^>]*>.*?</style>', _head, flags=re.S))
HEAD_STYLES = HEAD_STYLES.replace('#ssicc,#ssi-consent{display:none!important}', '')
_tail = _P[_P.find('</main>'):]
TAIL_STYLES = ''.join(m.group(0) for m in re.finditer(r'<style[^>]*>.*?</style>', _tail, flags=re.S) if 'ssicc' not in m.group(0))

EXTRA_CSS = ''

def lang_links(lang, alts, cls):
    names = {'es': ('ES', 'Español', 'es-ES'), 'ca': ('CA', 'Català', 'ca'), 'en': ('EN', 'English', 'en-GB')}
    li = []
    for l in LANGS:
        cur = ' aria-current="true"' if l == lang else ''
        li.append(f'<li><a href="{alts[l]}" hreflang="{names[l][2]}" lang="{l}"{cur} title="{names[l][1]}">{names[l][0]}</a></li>')
    return f'<nav class="{cls}" aria-label="Idioma"><ul>{"".join(li)}</ul></nav>'

def _subu(x, lang):
    if x.startswith(('pa_', 'pl_')):
        import guides as GD
        return GD.GU(next(g for g in GD.GUIDES if g['key'] == x[3:] and g['hub'] == ('pa' if x.startswith('pa_') else 'plan')), lang)
    return U(x, lang)

def _subl(x, lang):
    if x.startswith(('pa_', 'pl_')):
        import guides as GD
        return GD.E(GD.L3(next(g for g in GD.GUIDES if g['key'] == x[3:] and g['hub'] == ('pa' if x.startswith('pa_') else 'plan'))['nav'], lang))
    return ui("sub_" + x, lang)

def header(lang, alts, active=None):
    SUB = {'vivir': ['vivir', 'salud', 'farmacia', 'transporte', 'aparcar', 'deporte', 'mercado', 'vivienda', 'barrios', 'trabajo', 'ninos'],
           'vilaseca': ['vilaseca', 'vs_poble', 'vs_pineda'],
           'historia': ['historia', 'personajes'],
           'pa': ['pa', 'pa_park', 'pa_ferrari', 'pa_caribe', 'pa_hotels', 'pa_train', 'pa_calendar', 'pa_kids', 'pa_faq'],
           'plan': ['plan', 'pl_day', 'pl_three', 'pl_pkids', 'pl_rain', 'pl_beaches', 'pl_stay', 'pl_bcn', 'pl_reus', 'pl_budget']}
    items = [('pa', 'nav_pa'), ('plan', 'nav_plan'), ('vilaseca', 'nav_vs'), ('visitar', 'nav_visitar'), ('vino', 'nav_vino'), ('dormir', 'nav_dormir'), ('comer', 'nav_comer'), ('comprar', 'nav_comprar'),
             ('vivir', 'nav_vivir'), ('agenda', 'nav_agenda'), ('historia', 'nav_historia')]
    lis = []
    for k, lab in items:
        hl = {'vilaseca': ' ssi-nav-vs', 'pa': ' ssi-nav-pa'}.get(k, '')
        cur = ' class="current-menu-item' + hl + '"' if k == active else (f' class="{hl.strip()}"' if hl else '')
        txt = ui(lab, lang) + (f'<span class="ssi-nav-more">{ui("nav_historia_more", lang)}</span>' if k == 'historia' else '')
        sub = ''
        if k in SUB:
            sub = '<ul class="sub-menu">' + ''.join(f'<li><a href="{_subu(x, lang)}">{_subl(x, lang)}</a></li>' for x in SUB[k]) + '</ul>'
        lis.append(f'<li{cur}><a href="{U(k, lang)}">{txt}</a>{sub}</li>')
    lis.append(f'<li class="ssi-menu-mobile"><a href="{U("acerca", lang)}">{ui("who", lang)}</a></li>')
    return f'''<a class="skip-link screen-reader-text scroll-ignore" href="#main">{ui('skip', lang)}</a>
<header id="masthead" class="ssi-header" role="banner"><div class="ssi-wrap ssi-header__in">
<a class="ssi-brand" href="{U('home', lang)}" rel="home">{ICON}<span class="ssi-brand__txt"><span class="ssi-brand__name">Salou Sí</span><span class="ssi-brand__tag">{ui('tag', lang)}</span></span></a>
{lang_links(lang, alts, 'ssi-lang ssi-lang--bar')}
<button class="ssi-burger" type="button" aria-expanded="false" aria-controls="ssi-nav"><span class="ssi-burger__bars" aria-hidden="true"></span><span class="ssi-burger__lbl">{ui('menu', lang)}</span></button>
<div class="ssi-header__panel" id="ssi-nav"><nav class="ssi-nav" aria-label="Principal"><ul class="ssi-nav__list">{"".join(lis)}</ul></nav>
<div class="ssi-header__tools">{GR.menu_btn(lang)}{lang_links(lang, alts, 'ssi-lang')}</div></div>
</div></header>'''

def footer(lang, alts):
    g = [(U('pa', lang), ui('nav_pa', lang)), (U('plan', lang), ui('nav_plan', lang)), (U('vilaseca', lang), ui('nav_vs', lang)), (U('visitar', lang), ui('nav_visitar', lang)), (U('comer', lang), ui('nav_comer', lang)), (U('vino', lang), ui('nav_vino', lang)),
         (U('comprar', lang), ui('nav_comprar_full', lang)), (U('salud', lang), ui('salud', lang)), (U('vivir', lang), ui('vivir_full', lang)),
         (U('agenda', lang), ui('nav_agenda', lang)), (U('historia', lang), ui('hist_full', lang)), (U('directorio', lang), ui('dir', lang))]
    p = [(U('voz', lang), ui('opinion', lang)), (U('anade', lang), ui('add', lang)), (U('servicios', lang), ui('servicios', lang)),
         (U('voz', lang, '#idea'), ui('idea', lang)), (U('normas', lang), ui('normas', lang)), (U('colabora', lang), ui('colabora', lang))]
    l = [(U('legal', lang), ui('legal', lang)), (U('privacidad', lang), ui('priv', lang)), (U('cookies', lang), ui('cookies', lang)), (U('creditos', lang), ui('creditos', lang))]
    col = lambda t, xs: f'<nav class="ssi-footer__col" aria-label="{t}"><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{u}">{x}</a></li>' for u, x in xs) + '</ul></nav>'
    cc = {'es': 'deed.es', 'ca': 'deed.ca', 'en': 'deed.en'}[lang]
    langs = ' · '.join(f'<a href="{alts[x]}" lang="{x}"{" aria-current=\"true\"" if x == lang else ""}>{n}</a>' for x, n in (('es', 'Español'), ('ca', 'Català'), ('en', 'English')))
    pills = ''.join(f'<a class="gsi-gx__pill" href="https://{d}/">{n}</a>' for d, n in (('sitges.si', 'Sitges'), ('vilanova.si', 'Vilanova i la Geltrú'), ('vilafranca.si', 'Vilafranca'), ('santcugat.si', 'Sant Cugat'), ('castelldefels.si', 'Castelldefels'), ('cadaques.si', 'Cadaqués'), ('eivissa.si', 'Eivissa')))
    return GR.net(lang) + f'''<section class="gsi-gx" aria-label="{ui('gx_k', lang)}"><div class="gsi-gx__in"><div class="gsi-gx__txt"><p class="gsi-gx__k">{ui('gx_k', lang)}</p><p class="gsi-gx__h">{ui('gx_h', lang)}</p><p class="gsi-gx__p">{ui('gx_p', lang)}</p><p class="gsi-gx__o"><span>{ui('gx_o', lang)}</span> {pills}</p></div><a class="gsi-gx__btn" href="https://garraf.si/">{ui('gx_btn', lang)} &rarr;</a></div></section>
<footer id="colophon" class="ssi-footer" role="contentinfo"><div class="ssi-wrap ssi-footer__in">
<div class="ssi-footer__about"><span class="ssi-footer__name">Salou Sí</span><p>{ui('f_about', lang)}</p><p class="ssi-footer__who" style="margin:-4px 0 6px"><a href="{U('acerca', lang)}" style="font-weight:600;text-decoration:underline;text-underline-offset:3px">{ui('who', lang)} →</a></p></div>
{col(ui('f_guide', lang), g)}{col(ui('sub_vivir', lang), [(U(x, lang), ui('sub_' + x, lang)) for x in ('salud', 'farmacia', 'transporte', 'aparcar', 'deporte', 'mercado', 'personajes')])}{col(ui('f_part', lang), p)}{col(ui('f_legal', lang), l)}
</div><div class="ssi-wrap ssi-footer__bar"><span>© 2026 Alejandro Rosàs · {ui('lic', lang)} <a href="https://creativecommons.org/licenses/by-nc/4.0/{cc}" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, {ui('lic2', lang)}</span><span class="ssi-footer__langs">{langs}</span><span class="ssi-footer__credit" style="flex-basis:100%;font-size:13px;opacity:.75">Salou.si © 2026 — {ui('created', lang)} <a href="{U('acerca', lang)}">Alejandro Rosás Navarro</a></span></div></footer>'''

def page(lang, alts, title, desc, main, active=None, body_cls='', canonical=None, extra_head='', og_img='/img/hero.jpg', scripts=''):
    hl = ''.join(f'<link rel="alternate" href="{DOMAIN}{alts[l]}" hreflang="{HTML_LANG[l]}">' for l in LANGS)
    hl += f'<link rel="alternate" href="{DOMAIN}{alts["es"]}" hreflang="x-default">'
    can = DOMAIN + (canonical or alts[lang])
    gai_band = GR.plans(lang) if alts[lang] == U('anade', lang) else (GR.biz(lang) if alts[lang] == U('servicios', lang) else '')
    return f'''<!doctype html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1, minimum-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{can}">{hl}
<meta property="og:site_name" content="Salou Sí"><meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{can}"><meta property="og:image" content="{DOMAIN}{og_img}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/bricolage-grotesque/3y9U6as8bTXq_nANBjzKo3IeZx8z6up5BeSl5jBNz_19PpbpMXuECpwUxJBOm_OJWiaaD30YfKfjZZoLvRvi-Molsg.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/sitges-si.css"><link rel="stylesheet" href="/assets/global.min.css"><link rel="stylesheet" href="/assets/header.min.css"><link rel="stylesheet" href="/assets/content.min.css"><link rel="stylesheet" href="/assets/footer.min.css"><link rel="stylesheet" href="/assets/gfonts.css">
<link rel="stylesheet" href="/assets/base-inline.css">
<style>:root{{--ssi-sea:#0A5C8A;--ssi-sea-d:#073F60;--ssi-sun:#F2A541}}.ssi-btn--sea{{background:#0A5C8A}}.ssi-nav__list>li.ssi-nav-vs>a{{background:#F2A541;color:#0b2233!important;border-radius:999px;padding:.35em .85em}}.ssi-nav__list>li.ssi-nav-pa>a{{background:#0A5C8A;color:#fff!important;border-radius:999px;padding:.35em .85em}}@media (min-width:1280px){{.ssi-header__in{{flex-wrap:wrap;row-gap:4px}}.ssi-header__panel{{display:contents}}.ssi-header__tools{{order:2;margin-left:auto}}.ssi-nav{{order:3;flex-basis:100%;border-top:1px solid #e3e9ee;padding-top:4px}}.ssi-nav__list{{flex-wrap:nowrap;justify-content:space-between;align-items:center;gap:4px 12px}}.ssi-nav__list>li>a{{white-space:nowrap}}}}</style>
<link rel="stylesheet" href="/assets/vf.css?v=9">
{GR.CSS}{extra_head}
{CONSENT.head()}
</head>
<body class="wp-embed-responsive wp-theme-kadence ssi-site ssi-af2 {body_cls} footer-on-bottom link-style-standard content-title-style-hide content-width-fullwidth content-style-unboxed content-vertical-padding-hide non-transparent-header mobile-non-transparent-header">
<div id="wrapper" class="site wp-site-blocks">
{header(lang, alts, active)}
<main id="inner-wrap" class="wrap kt-clear" role="main"><div id="primary" class="content-area"><div class="content-container site-container"><div id="main" class="site-main"><div class="content-wrap"><article class="entry content-bg single-entry page"><div class="entry-content-wrap"><div class="entry-content single-content">
{main}
</div></div></article></div></div></div></div>{gai_band}</main>
{footer(lang, alts)}
</div>
<script>window.kadenceConfig={{screenReader:{{expand:"Abrir",expandOf:"Abrir",collapse:"Cerrar",collapseOf:"Cerrar"}},breakPoints:{{desktop:"1024",tablet:768}},scrollOffset:0}};</script><script src="/assets/navigation.min.js" async></script>
<script src="/assets/vf.js?v=5" defer></script><script src="/assets/search.js?v=3" defer></script>
{scripts}
{CONSENT.banner(lang, U('cookies', lang))}
</body></html>'''


def dump_css(path):
    import re as _r
    css=_r.sub(r'</?style[^>]*>','\n',HEAD_STYLES+TAIL_STYLES)
    open(path,'w',encoding='utf-8').write(css)
