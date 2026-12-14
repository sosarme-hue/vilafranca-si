# -*- coding: utf-8 -*-
"""Elementos de la red Guias.ai (mismos textos y estilos que el complemento guias-ai-red.php de las guías WordPress)."""
import html as _h
from urllib.parse import quote as _q

DOMAIN = 'cambrils.si'
T = {
 "es": {
  "menu": "Para empresas",
  "own_k": "¿Es tu negocio?",
  "own_t": "Corrige esta ficha gratis o dale más visibilidad.",
  "own_fix": "Corregir la ficha (gratis)",
  "own_more": "Destacarla o crear tu web",
  "plans_k": "Guias.ai",
  "plans_h": "¿Quieres algo más que la ficha?",
  "plans_p": "La ficha básica es gratuita. Si quieres una web propia o más presencia en esta guía, te preparamos una propuesta.",
  "p1": "Ficha básica",
  "p1v": "Gratis",
  "p2": "Web en tres idiomas y promoción",
  "p2v": "aprox. 1.500 € + IVA",
  "p3": "Mantenimiento web (opcional)",
  "p3v": "aprox. 500 € + IVA al año",
  "plans_cta": "Ver tarifas y servicios",
  "biz_h": "Guias.ai, la red de esta guía",
  "biz_p": "Diseño web, publicidad local, SEO y mantenimiento para negocios de las localidades de la red.",
  "biz_cta": "Ver todos los servicios",
  "ad_k": "Publicidad",
  "ad_h": "Tu negocio aquí",
  "ad_p": "Espacios destacados, siempre identificados como publicidad.",
  "ad_cta": "Pedir información",
  "net_h": "Esta guía forma parte de Guias.ai",
  "net_p": "Guías locales independientes y servicios digitales para negocios.",
  "net_o": "Otras guías de la red",
  "net_cta": "Servicios para empresas"
 },
 "ca": {
  "menu": "Per a empreses",
  "own_k": "És el teu negoci?",
  "own_t": "Corregeix aquesta fitxa gratis o dona-li més visibilitat.",
  "own_fix": "Corregir la fitxa (gratis)",
  "own_more": "Destacar-la o crear el teu web",
  "plans_k": "Guias.ai",
  "plans_h": "Vols alguna cosa més que la fitxa?",
  "plans_p": "La fitxa bàsica és gratuïta. Si vols un web propi o més presència en aquesta guia, et preparem una proposta.",
  "p1": "Fitxa bàsica",
  "p1v": "Gratis",
  "p2": "Web en tres idiomes i promoció",
  "p2v": "aprox. 1.500 € + IVA",
  "p3": "Manteniment web (opcional)",
  "p3v": "aprox. 500 € + IVA l’any",
  "plans_cta": "Veure tarifes i serveis",
  "biz_h": "Guias.ai, la xarxa d’aquesta guia",
  "biz_p": "Disseny web, publicitat local, SEO i manteniment per a negocis de les localitats de la xarxa.",
  "biz_cta": "Veure tots els serveis",
  "ad_k": "Publicitat",
  "ad_h": "El teu negoci aquí",
  "ad_p": "Espais destacats, sempre identificats com a publicitat.",
  "ad_cta": "Demanar informació",
  "net_h": "Aquesta guia forma part de Guias.ai",
  "net_p": "Guies locals independents i serveis digitals per a negocis.",
  "net_o": "Altres guies de la xarxa",
  "net_cta": "Serveis per a empreses"
 },
 "en": {
  "menu": "For businesses",
  "own_k": "Is this your business?",
  "own_t": "Correct this listing for free or give it more visibility.",
  "own_fix": "Correct the listing (free)",
  "own_more": "Feature it or get a website",
  "plans_k": "Guias.ai",
  "plans_h": "Want more than a listing?",
  "plans_p": "The basic listing is free. If you want your own website or more presence in this guide, we will prepare a proposal.",
  "p1": "Basic listing",
  "p1v": "Free",
  "p2": "Website in three languages and promotion",
  "p2v": "approx. €1,500 + VAT",
  "p3": "Website maintenance (optional)",
  "p3v": "approx. €500 + VAT per year",
  "plans_cta": "See pricing and services",
  "biz_h": "Guias.ai, the network behind this guide",
  "biz_p": "Web design, local advertising, SEO and maintenance for businesses in the network’s towns.",
  "biz_cta": "See all services",
  "ad_k": "Advertising",
  "ad_h": "Your business here",
  "ad_p": "Featured spaces, always labelled as advertising.",
  "ad_cta": "Ask for details",
  "net_h": "This guide is part of Guias.ai",
  "net_p": "Independent local guides and digital services for businesses.",
  "net_o": "Other guides in the network",
  "net_cta": "Services for businesses"
 }
}
CSS = '<style id="gai-red-css">.gai-biz-btn{display:inline-flex;align-items:center;white-space:nowrap;background:#ff8045;color:#0b1020!important;border-radius:999px;padding:.55em 1em;font-weight:700;font-size:14px;line-height:1.2;text-decoration:none!important;margin-right:8px}.gai-biz-btn:hover,.gai-biz-btn:focus-visible{background:#ff9a69}.gai-box{background:#0b1020;color:#fff;border-radius:16px;padding:20px 22px;margin:0 0 20px;font-size:15px;line-height:1.5}.gai-box p{margin:0 0 10px;color:#e6e8ef}.gai-k{display:block;color:#ff8045;font-weight:700;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px}.gai-box strong{display:block;color:#fff;font-size:17px;margin-bottom:8px}.gai-btn{display:inline-block;background:#ff8045;color:#0b1020!important;font-weight:700;border-radius:999px;padding:.6em 1.15em;text-decoration:none!important;margin:4px 8px 4px 0}.gai-btn:hover,.gai-btn:focus-visible{background:#ff9a69}.gai-link{color:#fff!important;text-decoration:underline!important}.gai-band{background:#f4f5f8;padding:48px 20px}.gai-band__in{max-width:1100px;margin:0 auto}.gai-band h2{font-size:clamp(24px,3vw,32px);margin:0 0 10px;color:#0b1020}.gai-band .gai-lead{max-width:720px;color:#333;margin:0 0 22px}.gai-plans{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 22px;padding:0;list-style:none}.gai-plans li{background:#fff;border:1px solid #dfe2ea;border-radius:14px;padding:16px 18px;margin:0}.gai-plans span{display:block;color:#555;font-size:14px}.gai-plans b{display:block;color:#0b1020;font-size:18px;margin-top:4px}@media(max-width:760px){.gai-plans{grid-template-columns:1fr}}.gai-ad{height:100%;min-height:260px;border:2px dashed #ff8045;border-radius:12px;padding:22px;display:flex;flex-direction:column;justify-content:center;background:#fff8f4}.gai-ad h3{margin:0 0 8px;color:#0b1020}.gai-ad p{margin:0 0 14px;color:#444}.gai-ad .gai-k{color:#c4511d}.gai-ad .gai-btn{align-self:flex-start}.gai-net{background:#0b1020;color:#e6e8ef;padding:36px 20px;font-size:15px}.gai-net__in{max-width:1100px;margin:0 auto;display:flex;flex-wrap:wrap;gap:24px 48px;justify-content:space-between;align-items:flex-start}.gai-net h2{color:#fff;font-size:20px;margin:0 0 6px}.gai-net p{margin:0 0 14px;color:#c9ccd6}.gai-net ul{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.gai-net li{margin:0}.gai-net ul a{display:inline-block;border:1px solid #3a4160;border-radius:999px;padding:.3em .8em;color:#fff;text-decoration:none;font-size:14px}.gai-net ul a:hover,.gai-net ul a:focus-visible{border-color:#ff8045}.gai-net .gai-k{margin-bottom:2px}.gai-net__brand b{color:#ff8045}@media(min-width:1025px){#masthead .ssi-nav__list{column-gap:7px}#masthead .ssi-nav__list>li>a{font-size:13px}#masthead .gai-biz-btn{font-size:13px;padding:.5em .8em;margin-right:6px}}</style>'
GUIDES = [('sitges.si', 'Sitges'), ('vilanova.si', 'Vilanova i la Geltrú'), ('santcugat.si', 'Sant Cugat del Vallès'), ('castelldefels.si', 'Castelldefels'),
          ('santperederibes.si', 'Sant Pere de Ribes'), ('garraf.si', 'Garraf'), ('eivissa.si', 'Eivissa'), ('cadaques.si', 'Cadaqués'), ('vilafranca.si', 'Vilafranca del Penedès'), ('salou.si', 'Salou'), ('calafell.si', 'Calafell'), ('cambrils.si', 'Cambrils')]
R = {'home': ('', '', ''), 'services': ('servicios/', 'serveis/', 'services/'), 'ads': ('publicidad/', 'publicitat/', 'advertising/'), 'pricing': ('tarifas/', 'tarifes/', 'pricing/')}
LI = {'es': 0, 'ca': 1, 'en': 2}
E = lambda s: _h.escape(s, quote=True)

def url(key, lang):
    return 'https://guias.ai/%s/%s?origen=%s' % (lang, R[key][LI[lang]], _q(DOMAIN))

def menu_btn(lang):
    return '<a class="gai-biz-btn" href="%s">%s</a>' % (E(url('services', lang)), E(T[lang]['menu']))

def box(lang, fix_url):
    t = T[lang]
    return ('<div class="gai-box" role="complementary" aria-label="%s"><span class="gai-k">%s</span><strong>%s</strong>'
            '<a class="gai-btn" href="%s">%s</a><a class="gai-link" href="%s">%s</a></div>') % (
        E(t['own_k']), E(t['own_k']), E(t['own_t']), E(fix_url), E(t['own_fix']), E(url('ads', lang)), E(t['own_more']))

def plans(lang):
    t = T[lang]
    lis = ''.join('<li><span>%s</span><b>%s</b></li>' % (E(t[k]), E(t[k + 'v'])) for k in ('p1', 'p2', 'p3'))
    return ('<section class="gai-band" aria-labelledby="gai-plans-h"><div class="gai-band__in"><span class="gai-k">%s</span><h2 id="gai-plans-h">%s</h2>'
            '<p class="gai-lead">%s</p><ul class="gai-plans">%s</ul><a class="gai-btn" href="%s">%s</a></div></section>') % (
        E(t['plans_k']), E(t['plans_h']), E(t['plans_p']), lis, E(url('pricing', lang)), E(t['plans_cta']))

def biz(lang):
    t = T[lang]
    return ('<section class="gai-band" aria-labelledby="gai-biz-h"><div class="gai-band__in"><span class="gai-k">Guias.ai</span><h2 id="gai-biz-h">%s</h2>'
            '<p class="gai-lead">%s</p><a class="gai-btn" href="%s">%s</a></div></section>') % (E(t['biz_h']), E(t['biz_p']), E(url('services', lang)), E(t['biz_cta']))

def ad(lang):
    t = T[lang]
    return ('<div class="gai-ad"><span class="gai-k">%s</span><h3>%s</h3><p>%s</p><a class="gai-btn" href="%s">%s</a></div>') % (
        E(t['ad_k']), E(t['ad_h']), E(t['ad_p']), E(url('ads', lang)), E(t['ad_cta']))

def net(lang):
    t = T[lang]
    links = ''.join('<li><a href="https://%s/">%s</a></li>' % (d, E(n)) for d, n in GUIDES if d != DOMAIN)
    return ('<section class="gai-net" aria-labelledby="gai-net-h"><div class="gai-net__in"><div class="gai-net__brand"><h2 id="gai-net-h">%s</h2><p>%s</p>'
            '<a class="gai-btn" href="%s">%s</a></div><div><span class="gai-k">%s</span><ul>%s</ul></div></div></section>') % (
        E(t['net_h']), E(t['net_p']), E(url('home', lang)), E(t['net_cta']), E(t['net_o']), links)
