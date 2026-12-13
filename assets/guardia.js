// Farmacia de guardia de Vilafranca del Penedès (datos de /guardia.php, Farmaguia · COFB)
(function(){
  var box=document.getElementById('vf-gu'); if(!box) return;
  var L=box.getAttribute('data-lang')||'es';
  var T={none:{es:'Ahora no hemos podido consultar la guardia. Llama al 061 o mira el buscador oficial más abajo.',ca:'Ara no hem pogut consultar la guàrdia. Truca al 061 o mira el cercador oficial més avall.',en:'We could not check the duty pharmacy right now. Call 061 or use the official finder below.'},
    call:{es:'Llamar',ca:'Truca',en:'Call'},map:{es:'Cómo llegar',ca:'Com arribar-hi',en:'Directions'},hor:{es:'Horario de guardia',ca:'Horari de guàrdia',en:'Duty hours'},
    open:{es:'Otras farmacias abiertas en este momento',ca:'Altres farmàcies obertes en aquest moment',en:'Other pharmacies open right now'},
    upd:{es:'Antes de ir, confirma por teléfono. Urgencias médicas: 112. Datos de Farmaguia (Col·legi de Farmacèutics de Barcelona), actualizados',ca:'Abans d’anar-hi, confirma-ho per telèfon. Urgències mèdiques: 112. Dades de Farmaguia (Col·legi de Farmacèutics de Barcelona), actualitzades',en:'Phone before you go. Medical emergencies: 112. Data from Farmaguia (Barcelona College of Pharmacists), updated'},
    stale:{es:' (último dato disponible)',ca:' (última dada disponible)',en:' (latest available)'}};
  function t(k){return (T[k]||{})[L]||T[k].es}
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function tc(s){return String(s||'').toLowerCase().replace(/(^|[\s'(.-])(\S)/g,function(m,a,b){return a+b.toUpperCase()})}
  function card(f,main){
    var tel=String(f.tel||'').replace(/\D/g,'');
    var h='<article class="vf-gu-c'+(main?' vf-gu-c--main':'')+'"><h3>Farmàcia '+esc(tc(f.nom))+'</h3><p>'+esc(tc(f.adreca))+'</p>';
    if(main&&f.horari) h+='<p><strong>'+t('hor')+':</strong> '+esc(String(f.horari).replace(/, /g,' · '))+'</p>'; else if(f.ara) h+='<p>'+esc(f.ara)+'</p>';
    h+='<div class="vf-gu-b">'+(tel?'<a href="tel:'+tel+'">'+t('call')+' '+esc(f.tel)+'</a>':'')+(f.lat?'<a class="is-line" target="_blank" rel="noopener" href="https://www.openstreetmap.org/?mlat='+f.lat+'&mlon='+f.lng+'#map=18/'+f.lat+'/'+f.lng+'">'+t('map')+'</a>':'')+'</div></article>';
    return h;
  }
  fetch('/guardia.php',{headers:{'Accept':'application/json'}}).then(function(r){return r.json()}).then(function(d){
    var h=box.querySelector('.vf-gu-badge').outerHTML;
    if(d.guardia&&d.guardia.length) d.guardia.forEach(function(f){h+=card(f,true)}); else h+='<p>'+t('none')+'</p>';
    if(d.abiertas&&d.abiertas.length){h+='<h3 class="vf-gu-h">'+t('open')+'</h3><div class="vf-gu-open">'+d.abiertas.slice(0,24).map(function(f){return card(f,false)}).join('')+'</div>'}
    if(d.ts) h+='<p class="vf-gu-note">'+t('upd')+' '+esc(d.ts)+(d.stale?t('stale'):'')+'.</p>';
    box.innerHTML=h;
  }).catch(function(){box.querySelector('.vf-gu-load').textContent=t('none')});
})();
