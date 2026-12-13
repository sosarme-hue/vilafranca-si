/* Buscador instantáneo de vilafranca.si: se activa a partir de 3 letras */
(function(){
  var lang=(document.documentElement.lang||'es').slice(0,2); if(['es','ca','en'].indexOf(lang)<0) lang='es';
  var TX={es:{none:'Sin resultados. Pulsa Intro para buscar en el directorio.',all:'Ver todos los resultados en el directorio',more:'Escribe al menos 3 letras'},
          ca:{none:'Cap resultat. Prem Intro per cercar al directori.',all:'Veure tots els resultats al directori',more:'Escriu almenys 3 lletres'},
          en:{none:'No results. Press Enter to search the directory.',all:'See all results in the directory',more:'Type at least 3 letters'}}[lang];
  var data=null, loading=null;
  function load(){ if(data) return Promise.resolve(data); if(!loading) loading=fetch('/assets/search-'+lang+'.json').then(function(r){return r.json()}).then(function(d){data=d;return d}); return loading; }
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/\s+/g,' ').trim();}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]});}
  function score(it,words,q){
    var n=norm(it[0]), k=it[4], s=0;
    for(var i=0;i<words.length;i++){ var w=words[i];
      if(k.indexOf(w)<0 && n.indexOf(w)<0) return -1;
      if(n.indexOf(w)===0) s+=30; else if(n.indexOf(' '+w)>=0) s+=20; else if(n.indexOf(w)>=0) s+=12; else if(k.indexOf(' '+w)>=0||k.indexOf(w)===0) s+=6; else s+=2; }
    if(n===q) s+=60; else if(n.indexOf(q)===0) s+=25;
    return s+it[5]*4;
  }
  function attach(inp){
    var form=inp.form, box=document.createElement('div'); box.className='vf-ac'; box.setAttribute('role','listbox'); box.id=(inp.id||'q')+'-ac'; box.hidden=true;
    (form||inp.parentNode).style.position='relative'; (form||inp.parentNode).appendChild(box);
    inp.setAttribute('aria-autocomplete','list'); inp.setAttribute('aria-controls',box.id); inp.setAttribute('aria-expanded','false');
    var sel=-1, res=[];
    function close(){box.hidden=true; inp.setAttribute('aria-expanded','false'); sel=-1;}
    function render(){
      var q=norm(inp.value); if(q.length<3){close();return;}
      load().then(function(d){
        var words=q.split(' ').filter(function(w){return w.length>1}); if(!words.length) words=[q];
        res=[]; for(var i=0;i<d.length;i++){var sc=score(d[i],words,q); if(sc>=0) res.push([sc,d[i]]);}
        res.sort(function(a,b){return b[0]-a[0]}); res=res.slice(0,10).map(function(r){return r[1]});
        var dir=(form&&form.getAttribute('action'))||'/directorio/';
        var h=res.length?res.map(function(it,i){return '<a role="option" id="'+box.id+'-'+i+'" href="'+esc(it[1])+'"><b>'+esc(it[0])+'</b><span>'+esc(it[2])+(it[3]?' · '+esc(it[3]):'')+'</span></a>'}).join(''):'<p class="vf-ac__none">'+TX.none+'</p>';
        h+='<a class="vf-ac__all" href="'+esc(dir)+'?q='+encodeURIComponent(inp.value)+'">'+TX.all+' →</a>';
        box.innerHTML=h; box.hidden=false; inp.setAttribute('aria-expanded','true'); sel=-1;
      });
    }
    var t; inp.addEventListener('input',function(){clearTimeout(t); t=setTimeout(render,80);});
    inp.addEventListener('focus',function(){ load(); if(norm(inp.value).length>=3) render(); });
    inp.addEventListener('keydown',function(e){
      var opts=box.querySelectorAll('a'); if(box.hidden||!opts.length) return;
      if(e.key==='ArrowDown'||e.key==='ArrowUp'){ e.preventDefault(); sel=(sel+(e.key==='ArrowDown'?1:-1)+opts.length)%opts.length;
        opts.forEach(function(o,i){o.classList.toggle('is-sel',i===sel)}); inp.setAttribute('aria-activedescendant',opts[sel].id||''); opts[sel].scrollIntoView({block:'nearest'}); }
      else if(e.key==='Enter'){ var o=sel>=0?opts[sel]:(res.length?opts[0]:null); if(o){e.preventDefault(); location.href=o.href;} }
      else if(e.key==='Escape'){ close(); }
    });
    document.addEventListener('click',function(e){ if(!box.contains(e.target)&&e.target!==inp) close(); });
  }
  function init(){ document.querySelectorAll('#ssi-q, input[data-vf-search]').forEach(attach); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
