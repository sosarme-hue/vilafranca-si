// Farmacia de guardia de Cambrils: elige la de hoy según el turno oficial del Col·legi de Farmacèutics de Tarragona (coft.cat).
(function(){
  var box=document.getElementById('vf-gu'), el=document.getElementById('vf-gu-data'); if(!box||!el) return;
  var L=box.getAttribute('data-lang')||'es', D=[]; try{D=JSON.parse(el.textContent)}catch(e){}
  var n=new Date(), p=function(x){return (x<10?'0':'')+x}, k=n.getFullYear()+'-'+p(n.getMonth()+1)+'-'+p(n.getDate());
  var g=null; D.forEach(function(x){if(x.a<=k&&k<=x.b) g=x});
  var c=box.querySelector('.vf-gu-c');
  if(!g){c.innerHTML='<p>'+({es:'No tenemos el turno de hoy. Consulta coft.cat o llama al 061.',ca:'No tenim el torn d’avui. Consulta coft.cat o truca al 061.',en:'We do not have today’s rota. Check coft.cat or call 061.'}[L])+'</p>';return}
  var M={es:['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],ca:['gen','febr','març','abr','maig','juny','jul','ag','set','oct','nov','des'],en:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']}[L];
  var f=function(s){return (+s.slice(8))+' '+M[+s.slice(5,7)-1]};
  box.querySelector('.vf-gu-n').textContent=g.n; box.querySelector('.vf-gu-a').textContent=g.d;
  box.querySelector('.vf-gu-w').textContent=g.a===g.b?({es:'Hoy, ',ca:'Avui, ',en:'Today, '}[L])+f(g.a):({es:'Del ',ca:'Del ',en:'From '}[L])+f(g.a)+({es:' al ',ca:' al ',en:' to '}[L])+f(g.b);
  var t=box.querySelector('.vf-gu-tel'); t.href='tel:+34'+g.t; t.textContent+=' '+g.t.replace(/(\d{3})(\d{2})(\d{2})(\d{2})/,'$1 $2 $3 $4');
  box.querySelector('.vf-gu-map').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(g.n+', '+g.d);
  var r=document.querySelector('.vf-gu-t tr[data-a="'+g.a+'"]'); if(r) r.className='is-now';
})();
