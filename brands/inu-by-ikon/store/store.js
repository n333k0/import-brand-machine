/* INU by ikon · store prototype · small vanilla JS. Every page works without it. */
(function(){
  var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var ars=function(n){return '$'+Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')};
  var COLORS={costanera:'cobalto',retiro:'lila',santelmo:'rojo tomate',almagro:'ciruela',laboca:'manteca',belgrano:'celeste',palermo:'salvia',villacrespo:'mandarina',chacarita:'rosa chicle',saavedra:'esmeralda'};

  /* header: floating centred pill after scroll */
  var hdr=$('[data-hdr]');
  if(hdr){var onS=function(){hdr.classList.toggle('is-pill',window.scrollY>60)};onS();window.addEventListener('scroll',onS,{passive:true});}

  /* cart counter (prototype) */
  var cart=0;
  function addToCart(n,btn){cart+=n;$$('[data-cart]').forEach(function(b){b.textContent=cart});
    if(btn){var t=btn.textContent;btn.textContent='Sumado ✓';setTimeout(function(){btn.textContent=t},1100);}}

  /* product page */
  var buy=$('[data-buy]');
  if(buy){
    var q=1,out=$('[data-qty]',buy);
    $$('[data-q]',buy).forEach(function(b){b.addEventListener('click',function(){q=Math.max(1,Math.min(9,q+ +b.dataset.q));out.textContent=q})});
    buy.addEventListener('change',function(e){if(e.target.name==='color')$('[data-color-name]',buy).textContent=e.target.dataset.n+' · '+COLORS[e.target.value]});
    buy.addEventListener('submit',function(e){e.preventDefault();addToCart(q,$('[data-add]',buy))});
  }

  /* kit builder */
  var kit=$('[data-kit]');
  if(kit){
    var box=$('[data-box]'),ITEMS=['collar','bolsitas','rastreador','arnes','chapita'];
    var setTile=function(key,on,slug,label){var t=$('[data-t="'+key+'"]',box);if(!t)return;
      t.className=t.className.replace(/\s?(b-\w+|off)/g,'')+(on?' b-'+slug:' off');$('b',t).textContent=label;};
    var calc=function(){
      var c=$('input[name=correa]:checked',kit),cc=$('input[name="collar-color"]:checked',kit),talle=$('input[name=talle]:checked',kit).value;
      var on={},total=45000;
      ITEMS.forEach(function(k){var i=$('input[name='+k+']',kit);on[k]=i.checked;if(i.checked)total+= +i.dataset.price;
        $('[data-l="'+k+'"]').classList.toggle('off',!i.checked)});
      var isKit=on.bolsitas&&on.rastreador;if(isKit)total-=11000;
      $('[data-l=save]').classList.toggle('off',!isKit);
      $('[data-n=correa]').textContent=c.dataset.n+' · '+COLORS[c.value];
      $('[data-n=collar]').textContent=cc.dataset.n+' · '+COLORS[cc.value];
      setTile('correa',true,c.value,c.dataset.n);
      setTile('bolsitas',on.bolsitas,c.value,on.bolsitas?'Sumado':'Sin sumar');
      setTile('rastreador',on.rastreador,c.value,on.rastreador?'Sumado':'Sin sumar');
      setTile('arnes',on.arnes,c.value,on.arnes?c.dataset.n:'Sin sumar');
      setTile('collar',on.collar,cc.value,on.collar?cc.dataset.n+' · '+talle:'Sin sumar');
      setTile('chapita',on.chapita,'almagro',on.chapita?'Grabada':'Sin sumar');
      $$('[data-total]').forEach(function(e){e.textContent=ars(total)});
      $('[data-cuotas]').textContent='6 cuotas sin interés de '+ars(total/6);
      var cs=$('[data-cuotas-s]');if(cs)cs.textContent='6 × '+ars(total/6)+' sin interés';
      $('[data-envio]').textContent=total>=60000?'Envío gratis en CABA':'Te faltan '+ars(60000-total)+' para el envío gratis';
    };
    kit.addEventListener('change',function(e){
      if(e.target.name==='collar-color'||e.target.name==='talle')$('input[name=collar]',kit).checked=true;
      calc();});
    kit.addEventListener('submit',function(e){e.preventDefault();addToCart(1,$('[data-add]',kit))});
    $$('.kitbar [data-add]').forEach(function(b){b.addEventListener('click',function(){addToCart(1,b)})});
    calc();
  }

  /* waitlist (prototype: nothing is stored or sent) */
  var w=$('[data-wait]');
  if(w)w.addEventListener('submit',function(e){e.preventDefault();$('[data-wait-msg]').textContent='Anotado (de mentira: es un prototipo y no se guardó nada).'});
})();
