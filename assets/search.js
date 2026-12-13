/* Buscador instantáneo de vilafranca.si: resultados agrupados a partir de 3 letras */
(function(){
  var lang=(document.documentElement.lang||'es').slice(0,2); if(['es','ca','en'].indexOf(lang)<0) lang='es';
  var TX={
    es:{cat:'Categorías',place:'Qué ver',page:'Páginas de la guía',person:'Personajes',biz:'Negocios y servicios',none:'No hay resultados para',all:'Ver todos los resultados',hint:'Escribe al menos 3 letras'},
    ca:{cat:'Categories',place:'Què veure',page:'Pàgines de la guia',person:'Personatges',biz:'Negocis i serveis',none:'No hi ha resultats per a',all:'Veure tots els resultats',hint:'Escriu almenys 3 lletres'},
    en:{cat:'Categories',place:'What to see',page:'Guide pages',person:'Notable people',biz:'Businesses and services',none:'No results for',all:'See all results',hint:'Type at least 3 letters'}}[lang];
  var ORDER=['cat','place','biz','page','person'], MAX={cat:3,place:3,biz:6,page:3,person:2};
  var data=null, loading=null;
  function load(){ if(data) return Promise.resolve(data);
    if(!loading) loading=fetch('/assets/search-'+lang+'.json?v=2').then(function(r){return r.json()}).then(function(d){data=d;return d}).catch(function(){loading=null;return []});
    return loading; }
  function norm(s){return ' '+String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,' ').trim()+' ';}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]});}
  function stems(w){ var a=[w]; if(w.length>4&&/es$/.test(w)) a.push(w.slice(0,-2)); if(w.length>3&&/s$/.test(w)) a.push(w.slice(0,-1)); return a; }
  function score(it,words){
    var n=norm(it[0]), k=it[4], s=0;
    for(var i=0;i<words.length;i++){ var best=0, ws=stems(words[i]);
      for(var j=0;j<ws.length;j++){ var w=ws[j];
        if(n.indexOf(' '+w)===0) best=Math.max(best,40);
        else if(n.indexOf(' '+w)>0) best=Math.max(best,28);
        else if(k.indexOf(' '+w)>=0) best=Math.max(best,14);
        else if(w.length>=4&&n.indexOf(w)>0) best=Math.max(best,8); }
      if(!best) return -1; s+=best; }
    return s+it[5]*3;
  }
  function hl(t,words){ var h=esc(t); words.forEach(function(w){ if(w.length<3) return;
      var re=new RegExp('('+w.replace(/[aeiounc]/g,function(c){return {a:'[aàáâ]',e:'[eèéê]',i:'[iìíïî]',o:'[oòóô]',u:'[uùúüû]',n:'[nñ]',c:'[cç]'}[c]})+')','ig');
      h=h.replace(re,'<mark>$1</mark>'); }); return h; }
  function attach(inp){
    var form=inp.closest('form'), wrap=document.createElement('div');
    wrap.className='vf-acwrap'; inp.parentNode.insertBefore(wrap,inp); wrap.appendChild(inp);
    var box=document.createElement('div'); box.className='vf-ac'; box.id=(inp.id||'q')+'-ac'; box.setAttribute('role','listbox'); box.hidden=true; wrap.appendChild(box);
    inp.setAttribute('role','combobox'); inp.setAttribute('aria-autocomplete','list'); inp.setAttribute('aria-controls',box.id); inp.setAttribute('aria-expanded','false');
    var sel=-1, links=[];
    var dir=(form&&form.getAttribute('action'))||'/directorio/';
    function close(){ box.hidden=true; inp.setAttribute('aria-expanded','false'); sel=-1; }
    function render(){
      var raw=inp.value.trim(), q=norm(raw).trim();
      if(q.length<3){ close(); return; }
      load().then(function(d){
        if(norm(inp.value).trim()!==q) return;
        var words=q.split(' ').filter(function(w){return w.length>1}); if(!words.length) words=[q];
        var groups={}; ORDER.forEach(function(g){groups[g]=[]});
        for(var i=0;i<d.length;i++){ var sc=score(d[i],words); if(sc>=0&&groups[d[i][2]]) groups[d[i][2]].push([sc,d[i]]); }
        var h='', total=0, idx=0;
        ORDER.forEach(function(g){ groups[g].sort(function(a,b){return b[0]-a[0]}); });
        var ord=ORDER.slice(1).sort(function(a,b){ var x=groups[a][0], y=groups[b][0]; return (y?y[0]:-1)-(x?x[0]:-1); }); ord.unshift('cat');
        ord.forEach(function(g){ var arr=groups[g]; if(!arr.length) return; total+=arr.length;
          h+='<div class="vf-ac__g"><p class="vf-ac__h">'+TX[g]+'</p>';
          arr.slice(0,MAX[g]).forEach(function(r){ var it=r[1];
            h+='<a class="vf-ac__i vf-ac__i--'+g+'" role="option" id="'+box.id+'-'+(idx++)+'" href="'+esc(it[1])+'"><b>'+hl(it[0],words)+'</b>'+(it[3]?'<span>'+esc(it[3])+'</span>':'')+'</a>'; });
          h+='</div>'; });
        if(!total) h='<p class="vf-ac__none">'+TX.none+' «'+esc(raw)+'»</p>';
        h+='<a class="vf-ac__all" href="'+esc(dir)+'?q='+encodeURIComponent(raw)+'">'+TX.all+(total?' ('+total+')':'')+' →</a>';
        box.innerHTML=h; box.hidden=false; inp.setAttribute('aria-expanded','true');
        links=[].slice.call(box.querySelectorAll('a')); sel=-1;
      });
    }
    var t; inp.addEventListener('input',function(){ clearTimeout(t); t=setTimeout(render,60); });
    inp.addEventListener('focus',function(){ load(); if(norm(inp.value).trim().length>=3) render(); });
    inp.addEventListener('keydown',function(e){
      if(box.hidden||!links.length) return;
      if(e.key==='ArrowDown'||e.key==='ArrowUp'){ e.preventDefault();
        sel=(sel+(e.key==='ArrowDown'?1:-1)+links.length)%links.length;
        links.forEach(function(o,i){o.classList.toggle('is-sel',i===sel)});
        inp.setAttribute('aria-activedescendant',links[sel].id||''); links[sel].scrollIntoView({block:'nearest'}); }
      else if(e.key==='Enter'&&sel>=0){ e.preventDefault(); location.href=links[sel].href; }
      else if(e.key==='Escape'){ close(); }
    });
    if(form) form.addEventListener('submit',function(e){ var v=inp.value.trim(); if(!v){ e.preventDefault(); inp.focus(); } });
    document.addEventListener('click',function(e){ if(!wrap.contains(e.target)) close(); });
  }
  function init(){ document.querySelectorAll('#ssi-q, input[data-vf-search]').forEach(attach); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
