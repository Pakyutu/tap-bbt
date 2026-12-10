/* Arsip bulanan: ?bln=YYYY-MM (atau pilihan Bulan di header) memuat arsip/<bln>/<grup>.json menggantikan data terkini.
   Dibuat oleh tools/arsip_bulan.py. Dimuat paling awal; ARS.p("NAMA") dipanggil tepat setelah data NAMA dimuat. */
(function(){
  var G={digipos:'digipos',penjualan:'penjualan',cekst:'cekst','wl-tap':'cekst'};
  function get(u){try{var r=new XMLHttpRequest();r.open('GET',u,false);r.send();return r.status===200?r.responseText:null}catch(e){return null}}
  var Q=new URLSearchParams(location.search),b=Q.get('bln');
  try{if(b===null)b=localStorage.getItem('bln');else localStorage.setItem('bln',b)}catch(e){}
  var idx=[];try{idx=JSON.parse(get('arsip/index.json')||'[]')}catch(e){}
  var pg=(location.pathname.split('/').pop()||'index.html').replace('.html',''),grp=G[pg],A=null,info=null;
  if(b&&b!=='now'&&grp){info=idx.filter(function(x){return x.b===b})[0];
    if(info){try{A=JSON.parse(get('arsip/'+b+'/'+grp+'.json')||'null')}catch(e){A=null}}}
  var ARS=window.ARS={bln:A?b:null,idx:idx,info:A?info:null,
    p:function(){if(!A)return;[].slice.call(arguments).forEach(function(n){var o;try{o=(0,eval)(n)}catch(e){return}
      if(!o||typeof o!=='object')return;var s=A[n];Object.keys(o).forEach(function(k){delete o[k]});if(s)Object.assign(o,s)})},
    fix:function(PR){if(!A)return;var l=ARS.info.d+' '+(ARS.info.b||b).slice(0,4);['VF','SA'].forEach(function(k){if(PR[k]&&PR[k].sub)PR[k].sub=PR[k].sub.replace(/update \d+ \w+ \d{4}/,'update '+l)})},
    set:function(v){try{localStorage.setItem('bln',v)}catch(e){}var u=new URL(location.href);u.searchParams.delete('bln');location.href=u.toString()}};
  function ui(){
    if(!idx.length)return;
    var f=document.getElementById('ftap');
    if(f&&f.parentNode&&!document.getElementById('fbln')){
      var s=document.createElement('select');s.id='fbln';s.setAttribute('aria-label','Bulan');s.style.cssText=f.style.cssText+';margin-left:6px';
      s.innerHTML='<option value="now">Bulan ini</option>'+idx.map(function(x){return '<option value="'+x.b+'">'+x.l+'</option>'}).join('');
      s.value=ARS.bln||'now';s.onchange=function(){ARS.set(s.value)};f.parentNode.insertBefore(s,f.nextSibling)}
    if(ARS.bln&&!document.getElementById('arsbar')){
      var d=document.createElement('div');d.id='arsbar';
      d.style.cssText='position:sticky;top:0;z-index:50;background:#b45309;color:#fff;font:600 12.5px system-ui;padding:6px 12px;display:flex;justify-content:space-between;align-items:center;gap:8px';
      d.innerHTML='<span>📅 Arsip '+ARS.info.l+' · data s/d '+ARS.info.d+'</span><button style="border:0;border-radius:99px;padding:3px 10px;font:inherit;background:#fff;color:#b45309">Kembali ke terkini</button>';
      d.querySelector('button').onclick=function(){ARS.set('now')};document.body.insertBefore(d,document.body.firstChild)}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',ui);else ui();
})();
