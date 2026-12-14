/* vilafranca.si: menú móvil, listados con filtros, buscador y mapa */
(function(){
  var b=document.querySelector('.ssi-burger'),p=document.getElementById('ssi-nav');
  if(b&&p){b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));document.documentElement.classList.toggle('ssi-menu-open',!o);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){b.click();b.focus();}});}
})();
(function(){
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');}
  function loadLeaflet(cb){
    if(window.L&&window.L.map)return cb();
    var c=document.createElement('link');c.rel='stylesheet';c.href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';document.head.appendChild(c);
    var s=document.createElement('script');s.src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';s.onload=cb;document.head.appendChild(s);
  }
  document.querySelectorAll('.vf-list').forEach(function(box){
    var cards=[].slice.call(box.querySelectorAll('.vf-card'));
    var chips=[].slice.call(box.querySelectorAll('.vf-chips button'));
    var q=box.querySelector('input[type=search]'),zone=box.querySelector('select.vf-zone');
    var count=box.querySelector('.vf-list__count'),more=box.querySelector('.vf-more button');
    var grid=box.querySelector('.vf-grid'),mapEl=box.querySelector('.vf-map');
    var lbl=count?count.getAttribute('data-l'):'%n';
    var PAGE=parseInt(box.getAttribute('data-page')||'60',10),shown=PAGE,cur='',map=null,layer=null;
    var url=new URLSearchParams(location.search);
    if(url.get('tipo'))cur=url.get('tipo');
    if(q&&url.get('q'))q.value=url.get('q');
    function vis(){
      var t=q?norm(q.value.trim()):'',z=zone?zone.value:'',n=0,list=[];var ws=t.split(/\s+/).filter(function(w){return w.length>1}).map(function(w){return w.length>4&&/es$/.test(w)?w.slice(0,-2):(w.length>3&&/s$/.test(w)?w.slice(0,-1):w)});
      cards.forEach(function(c){
        var ok=(!cur||(' '+c.getAttribute('data-t')+' ').indexOf(' '+cur+' ')>=0)&&(!z||c.getAttribute('data-z')===z)&&(!ws.length||ws.every(function(w){return (c._s||(c._s=norm(c.getAttribute('data-s')+' '+c.textContent))).indexOf(w)>=0}));
        if(ok){n++;list.push(c);}
        c.classList.toggle('vf-hide',!ok||n>shown);
      });
      if(count)count.textContent=lbl.replace('%n',n);
      if(more)more.parentNode.classList.toggle('vf-hide',n<=shown);
      chips.forEach(function(ch){ch.setAttribute('aria-pressed',String((ch.getAttribute('data-t')||'')===cur));});
      if(map)drawMap(list);
      return list;
    }
    function drawMap(list){
      if(layer)layer.remove();layer=L.featureGroup();
      list.forEach(function(c){var la=parseFloat(c.getAttribute('data-la')),lo=parseFloat(c.getAttribute('data-lo'));if(!la)return;
        var a=c.querySelector('h3 a');L.circleMarker([la,lo],{radius:7,color:'#561228',weight:2,fillColor:'#E0A93B',fillOpacity:.95}).bindPopup('<b><a href="'+a.getAttribute('href')+'">'+a.textContent.replace(/</g,'&lt;')+'</a></b><br>'+(c.getAttribute('data-k')||'')).addTo(layer);});
      layer.addTo(map);if(list.length)map.fitBounds(layer.getBounds(),{padding:[30,30],maxZoom:16});
    }
    chips.forEach(function(ch){ch.addEventListener('click',function(){cur=ch.getAttribute('data-t')||'';shown=PAGE;vis();});});
    if(q)q.addEventListener('input',function(){shown=PAGE;vis();});
    if(zone)zone.addEventListener('change',function(){shown=PAGE;vis();});
    var f=box.querySelector('form.vf-list__bar');if(f)f.addEventListener('submit',function(e){e.preventDefault();vis();});
    if(more)more.addEventListener('click',function(){shown+=PAGE;vis();});
    box.querySelectorAll('.vf-toggle button').forEach(function(tb){tb.addEventListener('click',function(){
      var m=tb.getAttribute('data-v')==='map';
      box.querySelectorAll('.vf-toggle button').forEach(function(x){x.setAttribute('aria-pressed',String(x===tb));});
      grid.classList.toggle('vf-hide',m);mapEl.classList.toggle('vf-hide',!m);
      if(m){var all=vis();loadLeaflet(function(){if(!map){map=L.map(mapEl,{scrollWheelZoom:false}).setView([41.3463,1.6997],14);
        L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);}
        setTimeout(function(){map.invalidateSize();drawMap(vis());},50);});}
    });});
    vis();
    if(box.getAttribute('data-view')==='map'){var mb=box.querySelector('.vf-toggle button[data-v=map]');if(mb)mb.click();}
  });
})();
/* Mapas de barrios: <div class="vf-bmap" data-c="lat,lon" data-z="14" data-pts='[[lat,lon,"nombre","url",esActual],...]'> */
(function(){
  var els=document.querySelectorAll('.vf-bmap');if(!els.length)return;
  function go(){els.forEach(function(el){
    var c=el.getAttribute('data-c').split(',').map(Number),z=+el.getAttribute('data-z')||14,pts=JSON.parse(el.getAttribute('data-pts')||'[]');
    var m=L.map(el,{scrollWheelZoom:false}).setView(c,z);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(m);
    pts.forEach(function(p){
      var cur=p[4]===1,kind=p[4]===2;
      var mk=kind?L.circleMarker([p[0],p[1]],{radius:6,color:'#fff',weight:2,fillColor:'#2e6b4f',fillOpacity:1}):
        L.circle([p[0],p[1]],{radius:cur?330:260,color:'#7a1f3d',weight:cur?3:1.5,fillColor:'#7a1f3d',fillOpacity:cur?.28:.12});
      mk.addTo(m);
      var html=p[3]?'<a href="'+p[3]+'">'+p[2]+'</a>':p[2];
      if(kind)mk.bindPopup(html);else mk.bindTooltip(html,{permanent:true,direction:'center',className:'vf-blabel'+(cur?' is-cur':''),interactive:!!p[3]});
      if(!kind&&p[3])mk.on('click',function(){location.href=p[3];});
    });
  });}
  function load(){
    if(window.L&&window.L.map)return go();
    var c=document.createElement('link');c.rel='stylesheet';c.href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';document.head.appendChild(c);
    var s=document.createElement('script');s.src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';s.onload=go;document.head.appendChild(s);
  }
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting;})){io.disconnect();load();}},{rootMargin:'300px'});els.forEach(function(e){io.observe(e);});}else load();
})();
/* Visor de fotos: cualquier foto de la página se amplía con un clic */
(function(){
  function ok(img){
    if(img.closest('.leaflet-container,header,footer,.ssi-header,.ssi-footer,.vf-lb'))return false;
    if(/logo|icon|favicon|\.svg/i.test(img.currentSrc||img.src))return false;
    return (img.naturalWidth||img.width)>=160;
  }
  var lb,im,cap,cnt,list=[],i=0;
  function caption(img){var f=img.closest('figure');var c=f&&f.querySelector('figcaption');if(c)return c.innerHTML;
    var n=img.closest('.ssi-pagephoto,article,.ssi-tile');var cr=n&&(n.nextElementSibling&&n.nextElementSibling.classList.contains('vf-src')?n.nextElementSibling:n.querySelector('.vf-cr'));
    return (img.alt?'<b>'+img.alt.replace(/</g,'&lt;')+'</b>':'')+(cr?' · '+cr.innerHTML:'');}
  function show(k){i=(k+list.length)%list.length;var g=list[i];im.src=g.dataset.full||g.currentSrc||g.src;im.alt=g.alt||'';cap.innerHTML=caption(g);cnt.textContent=list.length>1?(i+1)+' / '+list.length:'';lb.classList.toggle('one',list.length<2);}
  function open(img){list=[].filter.call(document.querySelectorAll('main img, .ssi-main img, body img'),ok);if(list.indexOf(img)<0)list=[img];
    if(!lb){lb=document.createElement('div');lb.className='vf-lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');
      lb.innerHTML='<button class="vf-lb__x" aria-label="Cerrar">×</button><button class="vf-lb__p" aria-label="Anterior">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="vf-lb__n" aria-label="Siguiente">›</button><span class="vf-lb__c"></span>';
      document.body.appendChild(lb);im=lb.querySelector('img');cap=lb.querySelector('figcaption');cnt=lb.querySelector('.vf-lb__c');
      lb.addEventListener('click',function(e){if(e.target.closest('.vf-lb__p'))show(i-1);else if(e.target.closest('.vf-lb__n'))show(i+1);else if(!e.target.closest('figcaption'))close();});
      var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
      lb.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)show(i+(dx<0?1:-1));x0=null;});
    }
    show(list.indexOf(img));lb.classList.add('on');document.documentElement.style.overflow='hidden';lb.querySelector('.vf-lb__x').focus();}
  function close(){lb.classList.remove('on');document.documentElement.style.overflow='';}
  document.addEventListener('keydown',function(e){if(!lb||!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1);});
  document.addEventListener('click',function(e){var img=e.target.closest('img');if(!img||!ok(img))return;e.preventDefault();e.stopPropagation();open(img);},true);
  function mark(){[].forEach.call(document.querySelectorAll('img'),function(g){if(ok(g))g.classList.add('vf-zoom');});}
  if(document.readyState==='complete')mark();else window.addEventListener('load',mark);
})();
