/* Ringkasan simpel: kartu sekunder dilipat jadi baris judul (ketuk untuk buka). Status buka diingat selama halaman terbuka. */
(function(){
  var OPEN={};
  var CFG=[
    {sel:'#p-ring',on:function(){return true},fold:/^(Asal penjualan|Top 20 vs Reguler|Turun terbesar|Naik terbesar|Per hari kunjungan)/},
    {sel:'#P',on:function(){try{return st.tab==='ring'}catch(e){return false}},fold:/^(Sebaran outlet|FR Biometric)/}
  ];
  function run(c){
    var root=document.querySelector(c.sel);if(!root||!c.on())return;
    [].slice.call(root.querySelectorAll(':scope > .card, :scope > .grid2 > .card')).forEach(function(el){
      if(el.parentNode.classList.contains('fd'))return;
      var h=el.querySelector('h3');if(!h||!c.fold.test(h.textContent.trim()))return;
      var t=h.textContent.trim(),d=document.createElement('details');d.className='fd';if(OPEN[t])d.open=true;
      var s=document.createElement('summary');s.textContent=t;d.appendChild(s);
      d.addEventListener('toggle',function(){OPEN[t]=d.open});
      el.parentNode.insertBefore(d,el);d.appendChild(el);
    });
  }
  var busy=false;function all(){if(busy)return;busy=true;try{CFG.forEach(run)}finally{busy=false}}
  new MutationObserver(function(){setTimeout(all,0)}).observe(document.documentElement,{childList:true,subtree:true});
  if(document.readyState!=='loading')all();else document.addEventListener('DOMContentLoaded',all);
})();
