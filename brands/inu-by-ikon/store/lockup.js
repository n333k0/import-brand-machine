/* INU by ikon · lockup partial (HTML half). One template for every page.
   Any element with [data-lockup] gets this markup; the same markup is also written
   statically in each page so the logo shows without JS. To swap the logo, edit
   TEMPLATE here and the rules in lockup.css. */
(function(){
  var me=document.currentScript, base=me?me.src.replace(/store\/lockup\.js.*$/,''):'../';
  var TEMPLATE='<span class="inu">INU</span><span class="lk-by"><span class="by">BY</span>'+
    '<img class="ik" src="'+base+'logo/logo-ikon.svg" alt="ikon"></span>';
  function run(){document.querySelectorAll('[data-lockup]').forEach(function(el){
    el.classList.add('lk');el.innerHTML=TEMPLATE;
    if(!el.getAttribute('aria-label'))el.setAttribute('aria-label','INU by ikon');});}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();
