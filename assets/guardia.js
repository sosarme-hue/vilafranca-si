// Farmacia de guardia de Vilafranca del Penedès: elige la de ahora (turno de 9 h a 9 h) entre las de la semana.
(function(){
  var box=document.getElementById('vf-gu'), el=document.getElementById('vf-gu-data'); if(!box||!el) return;
  var L=box.getAttribute('data-lang')||'es', D=[]; try{D=JSON.parse(el.textContent)}catch(e){}
  var now=new Date(); if(now.getHours()<9) now=new Date(now.getTime()-864e5);
  var p=function(n){return (n<10?'0':'')+n}, k=now.getFullYear()+'-'+p(now.getMonth()+1)+'-'+p(now.getDate());
  var g=null; D.forEach(function(x){if(x.f===k) g=x});
  var c=box.querySelector('.vf-gu-c');
  if(!g){c.innerHTML='<p>'+({es:'No tenemos el turno de hoy. Llama al 061 o a la Policia Local (93 892 38 38).',ca:'No tenim el torn d’avui. Truca al 061 o a la Policia Local (93 892 38 38).',en:'We do not have today’s rota. Call 061 or the Local Police (93 892 38 38).'}[L])+'</p>';return}
  box.querySelector('.vf-gu-n').textContent=g.n; box.querySelector('.vf-gu-a').textContent=g.a+', Vilafranca del Penedès';
  var t=box.querySelector('.vf-gu-tel'); t.href='tel:+34'+g.t; t.textContent+=' '+g.t.replace(/(\d{3})(\d{2})(\d{2})(\d{2})/,'$1 $2 $3 $4');
  box.querySelector('.vf-gu-map').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(g.n+', '+g.a+', Vilafranca del Penedès');
  var r=document.querySelector('.vf-gu-t tr[data-f="'+k+'"]'); if(r) r.className='is-now';
})();
