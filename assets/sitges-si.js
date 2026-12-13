(function(){
  var b=document.querySelector('.ssi-burger'), p=document.getElementById('ssi-nav');
  if(!b||!p) return;
  b.addEventListener('click',function(){
    var o=b.getAttribute('aria-expanded')==='true';
    b.setAttribute('aria-expanded',String(!o)); document.documentElement.classList.toggle('ssi-menu-open',!o);
  });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){ b.click(); b.focus(); } });
})();

/* Tablas en móvil (0.4.11): cada fila como tarjeta con la etiqueta de su columna */
(function(){
  function ssiStack(){
    document.querySelectorAll('.entry-content table:not(.ssi-table)').forEach(function(t){
      if(!t.tHead || t.classList.contains('ssi-stack')) return;
      var h=[].map.call(t.tHead.rows[0].cells,function(c){return c.textContent.trim();});
      [].forEach.call(t.tBodies,function(b){[].forEach.call(b.rows,function(r){[].forEach.call(r.cells,function(c,i){if(h[i]) c.setAttribute('data-label',h[i]);});});});
      t.classList.add('ssi-stack');
    });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',ssiStack); else ssiStack();
})();

/* Mapa del directorio (0.4.12): Lista | Mapa, Leaflet cargado solo al pulsar «Mapa» */
(function(){
  function loadLeaflet(cb){
    if (window.SSI_L) return cb();
    var c=document.createElement('link');c.rel='stylesheet';c.href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';c.integrity='sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=';c.crossOrigin='';document.head.appendChild(c);
    var s=document.createElement('script');s.src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';s.integrity='sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=';s.crossOrigin='';s.onload=function(){window.SSI_L=window.L.noConflict?window.L.noConflict():window.L;cb();};document.head.appendChild(s);
  }
  function esc(t){var d=document.createElement('div');d.textContent=t;return d.innerHTML;}
  function init(box){
    if (box._ssiMap) { box._ssiMap.invalidateSize(); return; }
    var pts=[];try{pts=JSON.parse(box.getAttribute('data-points')||'[]');}catch(e){}
    var cv=box.querySelector('.ssi-dirmap__canvas');
    var L=window.SSI_L;var map=L.map(cv,{scrollWheelZoom:false}).setView([41.2372,1.8059],14);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);
    var lbl=box.getAttribute('data-view-label')||'';var b=[];
    pts.forEach(function(p){var m=L.circleMarker([p[0],p[1]],{radius:7,weight:2,color:'#fff',fillColor:'#0b5d7a',fillOpacity:.95}).addTo(map);
      m.bindPopup('<strong>'+esc(p[2])+'</strong>'+(p[4]?'<br><span>'+esc(p[4])+'</span>':'')+'<br><a href="'+encodeURI(p[3])+'">'+esc(lbl)+' →</a>');b.push([p[0],p[1]]);});
    var fit=parseInt(box.getAttribute('data-fit')||'0',10); if(fit>0&&b.length>fit) b=b.slice(0,fit);
    if (b.length) map.fitBounds(b,{padding:[30,30],maxZoom:17});
    box._ssiMap=map;
  }
  document.addEventListener('click',function(e){
    var btn=e.target.closest && e.target.closest('.ssi-viewtoggle button'); if(!btn) return;
    var wrap=btn.closest('.ssi-listado'); if(!wrap) return;
    var v=btn.getAttribute('data-view'); var box=wrap.querySelector('.ssi-dirmap'); var grid=wrap.querySelector('.ssi-listado__grid');
    wrap.querySelectorAll('.ssi-viewtoggle button').forEach(function(x){x.setAttribute('aria-pressed', x===btn?'true':'false');});
    if (v==='map'){ grid.hidden=true; box.hidden=false; loadLeaflet(function(){init(box);}); }
    else { box.hidden=true; grid.hidden=false; }
  });
})();

/* Farmacia de guardia de hoy (0.4.24) */
(function(){
  var box=document.querySelector('.ssi-guardia[data-guardia]'); if(!box) return;
  var D; try{D=JSON.parse(box.getAttribute('data-guardia'));}catch(e){return;}
  function parts(date){var f=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Madrid',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',hourCycle:'h23'}).formatToParts(date);var o={};f.forEach(function(p){o[p.type]=p.value;});return o;}
  function esc(t){var d=document.createElement('div');d.textContent=t;return d.innerHTML;}
  var now=new Date(), p=parts(now), ymd=p.year+'-'+p.month+'-'+p.day, h=parseInt(p.hour,10);
  var tom=parts(new Date(now.getTime()+86400000)), ymdT=tom.year+'-'+tom.month+'-'+tom.day;
  function dayLabel(d){return new Intl.DateTimeFormat(D.lang,{timeZone:'Europe/Madrid',weekday:'long',day:'numeric',month:'long'}).format(d);}
  function card(key,lead){var f=D.ph[key]; if(!f) return null;
    return '<p class="ssi-guardia__lead">'+esc(lead)+'</p><p class="ssi-guardia__name"><a href="'+encodeURI(f.u)+'">'+esc(f.n)+'</a></p><p class="ssi-guardia__addr">'+esc(f.a)+'</p>'
      +'<div class="ssi-actions"><a class="ssi-btn ssi-btn--ink" href="'+esc(f.th)+'">'+esc(D.t.call)+' · '+esc(f.t.replace(/^\+34\s*/,''))+'</a><a class="ssi-btn ssi-btn--line" href="'+encodeURI(f.r)+'" rel="noopener">'+esc(D.t.route)+'</a><a class="ssi-btn ssi-btn--line" href="'+encodeURI(f.u)+'">'+esc(D.t.view)+' →</a></div>';}
  var html=null, body=box.querySelector('.ssi-guardia__body');
  var dl=dayLabel(now).replace(',','');
  if (h>=9 && h<23 && D.cal[ymd]) html=card(D.cal[ymd], D.t.today+', '+dl+' · '+D.t.hours);
  else if (h<9 && D.cal[ymd]) html='<p class="ssi-guardia__msg">'+esc(D.t.night)+'</p>'+card(D.cal[ymd], D.t.before+' ('+dl+')');
  else if (h>=23 && D.cal[ymdT]) html='<p class="ssi-guardia__msg">'+esc(D.t.night)+'</p>'+card(D.cal[ymdT], D.t.tomorrow);
  if (html) body.innerHTML=html;
})();

/* Botones Llamar / Cómo llegar y tarjeta pulsable en los listados (0.4.27) */
(function(){
  document.querySelectorAll('.ssi-listado[data-acts]').forEach(function(box){
    var D; try{D=JSON.parse(box.getAttribute('data-acts'));}catch(e){return;}
    box.classList.add('ssi-listado--acts');
    box.querySelectorAll('.directorist-listing-single').forEach(function(card){
      var a=card.querySelector('.directorist-listing-title a'); if(!a||card.querySelector('.ssi-cardacts')) return;
      var slug=(a.pathname||'').replace(/\/+$/,'').split('/').pop(), d=D.d[decodeURIComponent(slug)];
      card.classList.add('ssi-dcard');
      var row=document.createElement('div'); row.className='ssi-cardacts';
      function btn(cls,href,txt,ext){var b=document.createElement('a');b.className='ssi-btn '+cls;b.href=href;b.textContent=txt;if(ext)b.rel='noopener';row.appendChild(b);}
      if(d&&d[0]) btn('ssi-btn--ink','tel:'+d[0],D.t[0]);
      if(d&&d[1]) btn('ssi-btn--line','https://www.openstreetmap.org/directions?to='+d[1]+','+d[2],D.t[1],1);
      var info=card.querySelector('.directorist-listing-single__info');
      if(row.children.length&&info) info.appendChild(row);
      var right=card.querySelector('.directorist-listing-single__meta__right');
      if(right){var m=document.createElement('a');m.className='ssi-dcard__more';m.href=a.href;m.tabIndex=-1;m.setAttribute('aria-hidden','true');m.textContent=D.t[2]+' →';right.appendChild(m);}
    });
  });
})();

/* ¿Dónde voy ahora? (0.4.30): CAP de 8 a 20 h, hospital el resto */
(function(){
  document.querySelectorAll('.ssi-urg[data-urg]').forEach(function(box){
    var h=parseInt(new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Madrid',hour:'2-digit',hourCycle:'h23'}).format(new Date()),10);
    var day=h>=8&&h<20; box.querySelector('.ssi-urg__day').hidden=!day; box.querySelector('.ssi-urg__night').hidden=day;
  });
})();

/* Portada · Útil ahora (0.4.31) */
(function(){
  function P(d){var o={};new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Madrid',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',hourCycle:'h23'}).formatToParts(d).forEach(function(p){o[p.type]=p.value;});return o;}
  function esc(t){var e=document.createElement('div');e.textContent=t==null?'':t;return e.innerHTML;}
  var now=new Date(), p=P(now), h=parseInt(p.hour,10), ymd=p.year+'-'+p.month+'-'+p.day, q=P(new Date(now.getTime()+864e5)), ymdT=q.year+'-'+q.month+'-'+q.day;
  document.querySelectorAll('.ssi-utilu[data-utilu]').forEach(function(b){var day=h>=8&&h<20;b.querySelector('.ssi-utilu__day').hidden=!day;b.querySelector('.ssi-utilu__night').hidden=day;});
  document.querySelectorAll('.ssi-utilf[data-utilf]').forEach(function(b){
    var D;try{D=JSON.parse(b.getAttribute('data-utilf'));}catch(e){return;}
    var key=null, lead='', k=D.t.kn;
    if(h>=9&&h<23&&D.cal[ymd]){key=D.cal[ymd];k=D.t.k;lead=D.t.h;}
    else if(h<9&&D.cal[ymd]){key=D.cal[ymd];lead=D.t.night+' '+D.t.from;}
    else if(h>=23&&D.cal[ymdT]){key=D.cal[ymdT];lead=D.t.night+' '+D.t.tom;}
    var f=key&&D.ph[key]; if(!f) return;
    b.innerHTML='<p class="ssi-kicker">'+esc(k)+'</p>'+(h>=9&&h<23?'':'<p class="ssi-utilf__lead">'+esc(lead)+'</p>')+'<h3 class="wp-block-heading"><a href="'+encodeURI(f.u)+'">'+esc(f.n)+'</a></h3><p>'+esc(f.a)+(h>=9&&h<23?' · '+esc(lead):'')+'</p>'
      +'<div class="ssi-actions ssi-ftile__actions"><a class="ssi-btn ssi-btn--ink" href="'+esc(f.th)+'">'+esc(D.t.call)+'</a><a class="ssi-btn ssi-btn--line" href="'+encodeURI(f.r)+'" rel="noopener">'+esc(D.t.route)+'</a></div>'
      +'<p class="ssi-utilu__vital"><a href="'+encodeURI(D.t.page)+'">'+esc(D.t.all)+'</a></p>';
  });
})();

/* Menú de escritorio (0.4.49): si no cabe en una línea, se compacta y, en último caso, pasa al botón Menú */
(function(){
  var h=document.querySelector('.ssi-header'), n=document.querySelector('.ssi-nav'), l=document.querySelector('.ssi-nav__list');
  if(!h||!n||!l) return;
  var over=function(){ return l.scrollWidth>n.clientWidth+1; };
  var fit=function(){
    h.classList.remove('ssi-tight','ssi-wide','ssi-collapse');
    if(window.innerWidth<1280||!over()) return;
    h.classList.add('ssi-tight'); if(!over()) return;
    h.classList.add('ssi-wide'); if(!over()) return;
    h.classList.remove('ssi-wide'); h.classList.add('ssi-collapse');
  };
  fit();
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fit);
  var t; window.addEventListener('resize',function(){ clearTimeout(t); t=setTimeout(fit,120); });
})();
