# Aviso de cookies y Google Analytics 4 con consentimiento previo.
# Analytics solo se carga si el visitante pulsa «Aceptar». La elección se guarda
# en localStorage y en la cookie técnica ssi_consent (180 días).
GA_ID = ''  # se pondrá el de Cambrils cuando se dé de alta en Analytics

_TXT = {
    'es': ('Usamos cookies de Google Analytics para saber cuántas personas visitan la guía y qué páginas leen. Solo se activan si las aceptas.',
           'Aceptar', 'Rechazar', 'Más información', 'Aviso de cookies'),
    'ca': ('Fem servir galetes de Google Analytics per saber quantes persones visiten la guia i quines pàgines llegeixen. Només s\'activen si les acceptes.',
           'Acceptar', 'Rebutjar', 'Més informació', 'Avís de galetes'),
    'en': ('We use Google Analytics cookies to see how many people visit the guide and which pages they read. They are only switched on if you accept them.',
           'Accept', 'Reject', 'More information', 'Cookie notice'),
}


def head():
    g = GA_ID
    if not g: return ''
    return ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
            'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied"});'
            'window.ssiGA=function(){if(window.ssiGAon)return;window.ssiGAon=1;gtag("consent","update",{analytics_storage:"granted"});'
            'var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id=' + g + '";document.head.appendChild(s);'
            'gtag("js",new Date());gtag("config","' + g + '");};'
            'window.ssiConsent=function(){var c=null;try{c=localStorage.getItem("ssi_consent")}catch(e){}'
            'if(!c){var m=document.cookie.match(/(?:^|; )ssi_consent=([^;]+)/);c=m?m[1]:null}return c};'
            'if(window.ssiConsent()==="granted")window.ssiGA();</script>')


def banner(lang, cookies_url):
    if not GA_ID: return ''
    msg, ok, no, more, label = _TXT[lang]
    css = ('<style>#ssi-cc{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:720px;margin:0 auto;background:#fff;color:#1d2a33;'
           'border:1px solid #d9e1e7;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.18);padding:16px 18px;font-size:15px;line-height:1.45;display:none}'
           '#ssi-cc p{margin:0 0 12px}#ssi-cc a{color:inherit;text-decoration:underline}'
           '#ssi-cc .ssi-cc__b{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end}'
           '#ssi-cc button{font:inherit;font-weight:600;border-radius:999px;padding:.55em 1.3em;cursor:pointer;border:1px solid var(--ssi-sea,#0A5C8A)}'
           '#ssi-cc .ssi-cc__ok{background:var(--ssi-sea,#0A5C8A);color:#fff}#ssi-cc .ssi-cc__no{background:#fff;color:var(--ssi-sea,#0A5C8A)}</style>')
    html = (f'<div id="ssi-cc" role="dialog" aria-live="polite" aria-label="{label}"><p>{msg} <a href="{cookies_url}">{more}</a></p>'
            f'<div class="ssi-cc__b"><button type="button" class="ssi-cc__no">{no}</button><button type="button" class="ssi-cc__ok">{ok}</button></div></div>')
    js = ('<script>(function(){var b=document.getElementById("ssi-cc");if(!b)return;'
          'function save(v){try{localStorage.setItem("ssi_consent",v)}catch(e){}document.cookie="ssi_consent="+v+"; Max-Age=15552000; Path=/; SameSite=Lax; Secure";}'
          'function clearGA(){document.cookie.split("; ").forEach(function(c){var n=c.split("=")[0];if(/^_ga/.test(n)){var h=location.hostname.replace(/^www\\./,"");'
          '["",";domain=."+h,";domain="+h].forEach(function(d){document.cookie=n+"=; Max-Age=0; Path=/"+d})}})}'
          'b.querySelector(".ssi-cc__ok").onclick=function(){save("granted");b.style.display="none";window.ssiGA&&window.ssiGA()};'
          'b.querySelector(".ssi-cc__no").onclick=function(){var was=window.ssiGAon;save("denied");clearGA();b.style.display="none";if(was)location.reload()};'
          'window.ssiConsentOpen=function(){b.style.display="block"};'
          'var c=window.ssiConsent&&window.ssiConsent();if(c!=="granted"&&c!=="denied")b.style.display="block";})();</script>')
    return css + html + js
