(function(){
 var here=location.pathname.split("/").pop()||"index.html";
  var ic = {
    home:'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h5v-6h4v6h5V10"/>',
    dg:'<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10 7h4M9.5 11h5M9.5 15h3"/>',
    pj:'<path d="M3 20h18"/><path d="M6 16v-5M11 16V6M16 16v-3M20 16V8"/>',
    tools:'<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
    wl:'<path d="M4 6h16M4 12h16M4 18h10"/>',
    kalk:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M8 15h2M12 15h2M16 11v4"/>',
    cst:'<path d="M4 12l5 5L20 6"/><path d="M4 6h7M4 18h4"/>',
    bk:'<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 17v3h16v-3"/>'
  };
  var svg=function(k){return '<svg viewBox="0 0 24 24" aria-hidden="true">'+ic[k]+'</svg>'};
 var tools=[["wl.html","Penyusun WL","Bagi SN ke outlet, barcode, salin WA","wl"],["kalkulator.html","Kalkulator Jualan","Nota, total, struk","kalk"],["cekst.html","Cek WL vs ST","WL dropingan vs ST Digipos","cst"],["backup.html","Backup Data","Simpan & pulihkan di HP baru","bk"]];
 var main=[["index.html","Beranda","home"],["digipos.html","DIGIPOS","dg"],["penjualan.html","Penjualan","pj"]];
 var css=''
 +'#bbtnav{position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom,0px));z-index:40;max-width:560px;margin:0 auto;border-radius:20px;border:1px solid var(--bd,#ECEDF1);background:color-mix(in srgb,var(--card,#fff) 88%,transparent);backdrop-filter:blur(16px);box-shadow:0 16px 34px -18px rgb(0 0 0 / .5);padding:6px}'
 +'#bbtnav .bn{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px}'
 +'#bbtnav .it{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:52px;border-radius:13px;text-decoration:none;color:var(--mu,#5F6675);font-size:11px;font-weight:700;background:none;border:0;cursor:pointer;transition:background .16s,color .16s,transform .1s}'
 +'#bbtnav .it svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}'
 +'#bbtnav .it.cur{background:linear-gradient(150deg,var(--ac,#ED1C24),#C10F16);color:#fff;box-shadow:0 8px 18px -10px rgb(237 28 36 / .8)}'
 +'#bbtnav .it:active{transform:scale(.94)}'
 +'#bbtsh{position:fixed;inset:0;z-index:45;display:none}#bbtsh.open{display:block}'
 +'#bbtsh .ov{position:absolute;inset:0;background:rgb(6 8 14 / .55);animation:bbtf .2s ease}'
 +'#bbtsh .pn{position:absolute;left:0;right:0;bottom:0;background:var(--card,#fff);color:var(--tx,#14161C);border-radius:22px 22px 0 0;padding:10px 16px calc(18px + env(safe-area-inset-bottom,0px));box-shadow:0 -14px 40px rgb(4 8 16 / .3);animation:bbtu .25s cubic-bezier(.2,.7,.2,1);max-width:560px;margin:0 auto}'
 +'#bbtsh .gr{width:40px;height:4px;border-radius:4px;background:var(--bd,#ECEDF1);margin:0 auto 12px}'
 +'#bbtsh h2{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mu,#5F6675);margin:0 4px 8px;font-weight:800}'
 +'#bbtsh a{display:flex;align-items:center;gap:12px;padding:12px;border-radius:13px;text-decoration:none;color:inherit;min-height:56px}'
 +'#bbtsh a:active,#bbtsh a.cur{background:var(--soft,#F5F6F8)}'
 +'#bbtsh a i{flex:none;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:color-mix(in srgb,var(--ac,#ED1C24) 14%,transparent);color:var(--ac,#ED1C24)}'
 +'#bbtsh a i svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}'
 +'#bbtsh a b{display:block;font-size:15px}#bbtsh a small{display:block;color:var(--mu,#5F6675);font-size:12.5px;margin-top:1px}'
 +'@keyframes bbtu{from{transform:translateY(100%)}}@keyframes bbtf{from{opacity:0}}'
 +'#bbtoff{position:fixed;left:50%;top:calc(8px + env(safe-area-inset-top,0px));transform:translateX(-50%);z-index:35;background:var(--midbg,#FFF2D9);color:var(--wr,#8A5A00);font:700 12px var(--font,system-ui),sans-serif;padding:6px 12px;border-radius:999px;box-shadow:0 4px 14px rgb(0 0 0 / .18);display:none}'
 +'#bbtq{position:fixed;left:0;right:0;top:0;z-index:47;display:none;pointer-events:none}'
 +'#bbtq.open{display:block}'
 +'#bbtq .bd{pointer-events:auto;position:absolute;left:10px;right:10px;top:calc(10px + env(safe-area-inset-top,0px));max-width:540px;margin:0 auto;background:var(--card,#fff);border:1px solid var(--bd,#ECEDF1);border-radius:16px;padding:10px;box-shadow:0 20px 50px rgb(0 0 0 / .4)}'
 +'#bbtq input{width:100%;box-sizing:border-box;padding:12px;border-radius:11px;border:1px solid var(--bd,#ECEDF1);background:var(--soft,#F5F6F8);color:var(--tx,#14161C);font:600 14px var(--font,system-ui)}'
 +'#bbtq .rw{display:flex;gap:6px;margin-top:8px}'
 +'#bbtq .rw button{flex:1;min-height:40px;border-radius:10px;border:1px solid var(--bd,#ECEDF1);background:var(--soft,#F5F6F8);color:var(--tx,#14161C);font:700 12px var(--font,system-ui);cursor:pointer}'
 +'#bbtq .rw .p{background:linear-gradient(150deg,var(--ac,#ED1C24),#C10F16);color:#fff;border-color:transparent}'
 +'#bbtq .ls{max-height:46vh;overflow:auto;margin-top:8px;display:flex;flex-direction:column;gap:6px}'
 +'#bbtq .ls button{text-align:left;padding:9px 11px;border-radius:11px;border:1px solid var(--bd,#ECEDF1);background:var(--soft,#F5F6F8);color:var(--tx,#14161C);font:600 13px var(--font,system-ui);cursor:pointer}'
 +'#bbtq .ls small{display:block;color:var(--mu,#5F6675);font-weight:500;font-size:11.5px;margin-top:2px}'
 +'#bbtq .rr{display:flex;gap:6px}#bbtq .rr button{flex:1;min-width:0}#bbtq .rr a,#bbtq .pg{align-self:stretch;display:flex;align-items:center;padding:0 12px;border-radius:11px;border:1px solid var(--bd,#ECEDF1);background:var(--soft,#F5F6F8);color:var(--ac,#ED1C24);font:700 12px var(--font,system-ui);text-decoration:none}#bbtq .pg{flex-direction:column;align-items:flex-start;justify-content:center;padding:9px 11px;color:var(--tx,#14161C);font-size:13px}#bbtq .pg small{color:var(--mu,#5F6675);font-weight:500;font-size:11.5px}'
 +'#bbtq .in{font-size:11.5px;color:var(--mu,#5F6675);margin-top:8px;text-align:center}'
 +'@media print{#bbtnav,#bbtsh,#bbtoff,#bbtq{display:none}}';
 var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
 var w=document.createElement("nav");w.id="bbtnav";w.setAttribute("aria-label","Navigasi utama");w.setAttribute("data-html2canvas-ignore","true");
 w.innerHTML='<div class="bn">'+main.map(function(m){return '<a class="it'+(here===m[0]?" cur":"")+'" href="'+m[0]+'">'+svg(m[2])+'<span>'+m[1]+'</span></a>'}).join("")
 +'<button class="it" id="bbtfq" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg><span>Cari</span></button>'
 +'<button class="it" id="bbttl" type="button">'+svg("tools")+'<span>Alat</span></button></div>';
 document.body.appendChild(w);
 var sh=document.createElement("div");sh.id="bbtsh";sh.setAttribute("data-html2canvas-ignore","true");sh.setAttribute("role","dialog");sh.setAttribute("aria-label","Alat");
 sh.innerHTML='<div class="ov"></div><div class="pn"><div class="gr"></div><h2>Alat kerja</h2>'
 +tools.map(function(t){return '<a class="'+(here===t[0]?"cur":"")+'" href="'+t[0]+'"><i>'+svg(t[3])+'</i><div><b>'+t[1]+'</b><small>'+t[2]+'</small></div></a>'}).join("")+'</div>';
 document.body.appendChild(sh);
 var tb=document.createElement("button");tb.type="button";tb.style.cssText="display:flex;align-items:center;gap:12px;width:100%;padding:12px;margin-top:6px;border:0;border-top:1px solid var(--bd);background:transparent;color:inherit;font:700 15px var(--font,system-ui);min-height:52px;cursor:pointer;text-align:left";
 var tl=function(){var d=document.documentElement.dataset.theme!=="light";tb.textContent=d?"☀️ Ganti ke tema terang":"🌙 Ganti ke tema gelap"};tl();
 tb.addEventListener("click",function(){var n=document.documentElement.dataset.theme==="light"?"dark":"light";document.documentElement.dataset.theme=n;try{localStorage.setItem("theme2",n)}catch(_){}tl()});
 sh.querySelector(".pn").appendChild(tb);
 document.getElementById("bbttl").addEventListener("click",function(){try{navigator.vibrate&&navigator.vibrate(10)}catch(_){}sh.classList.add("open")});
 sh.querySelector(".ov").addEventListener("click",function(){sh.classList.remove("open")});
 addEventListener("keydown",function(e){if(e.key==="Escape")sh.classList.remove("open")});
 var off=document.createElement("div");off.id="bbtoff";off.setAttribute("data-html2canvas-ignore","true");off.textContent="Mode offline · data tersimpan";document.body.appendChild(off);
 function net(){off.style.display=navigator.onLine?"none":"block"}
 addEventListener("online",net);addEventListener("offline",net);net();

 /* ---------- FITUR ---------- */
 try{
  // tema otomatis 18.00-06.00 kalau belum pernah pilih manual
  function auto(){ if(localStorage.getItem("theme2"))return; var h=new Date().getHours(); document.documentElement.dataset.theme=(h>=18||h<6)?"dark":"light"; }
  auto(); setInterval(auto,600000);

  // cari cepat
  var q=document.createElement("div");q.id="bbtq";q.setAttribute("data-html2canvas-ignore","true");
  q.innerHTML='<div class="bd"><input id="qi" type="search" placeholder="Cari nama outlet, ID, SF, kecamatan…" autocomplete="off"><div class="rw"><button type="button" id="qu">▲</button><button type="button" id="qd">▼</button><button type="button" id="qc" class="p">Salin nomor</button><button type="button" id="qx">Tutup</button></div><div class="ls" id="ql"></div><div class="in" id="qn"></div></div>';
  document.body.appendChild(q);
  var qi=document.getElementById("qi"),qn=document.getElementById("qn"),hits=[],cur=0;
  var SEL="tr,.card,.k,li,a.mc";
  function bersih(){ hits.forEach(function(e){e.classList.remove("bbthit")}); hits=[]; document.body.classList.remove("bbtq"); qn.textContent=""; }
  function ke(i){ if(!hits.length)return; cur=(i+hits.length)%hits.length; hits[cur].scrollIntoView({block:"center",behavior:"smooth"}); qn.textContent=(cur+1)+" / "+hits.length+" hasil"; }
  var PG=[["Beranda","index.html","beranda home menu utama"],["DIGIPOS","digipos.html","digipos vf sa st klik misi cvm"],["Penjualan","penjualan.html","penjualan petugas stok target mom"],["Penyusun WL","wl.html","penyusun wl dropingan barcode sn"],["Kalkulator Jualan","kalkulator.html","kalkulator nota struk jualan"],["Cek WL vs ST","cekst.html","cek wl st dropingan"],["Backup Data","backup.html","backup simpan pulihkan"]];
  var sidx=null,sload=false;
  function muat(cb){ if(window.SIDX){sidx=window.SIDX;return cb&&cb()} if(sload)return; sload=true; var sc=document.createElement("script");sc.src="search-index.js";sc.onload=function(){sidx=window.SIDX||[];cb&&cb()};sc.onerror=function(){sidx=[];cb&&cb()};document.head.appendChild(sc); }
  function dataOutlet(){ return sidx?sidx.map(function(r){return {id:r[0],nm:r[1],rs:r[2],sf:r[3],kec:r[4],pjp:r[5],tap:r[6]}}):null; }
  var res=[];
  function cariData(O,s){ ["qu","qd","qc"].forEach(function(i){document.getElementById(i).style.display="none"}); var ql=document.getElementById("ql"); ql.innerHTML=""; res=[];
    var w=s.split(/\s+/);
    var pg=PG.filter(function(p){var t=(p[0]+" "+p[2]).toLowerCase();return w.every(function(x){return t.indexOf(x)>-1})});
    pg.forEach(function(p){ var a=document.createElement("a");a.href=p[1];a.className="pg";a.innerHTML="<b></b><small>Halaman</small>";a.firstChild.textContent=p[0];ql.appendChild(a); });
    res=O.filter(function(o){var t=((o.nm||"")+" "+(o.id||"")+" "+(o.sf||"")+" "+(o.kec||"")+" "+(o.rs||"")+" "+(o.tap||"")).toLowerCase();return w.every(function(x){return t.indexOf(x)>-1})});
    if(!res.length&&!pg.length){ ["qu","qd","qc"].forEach(function(i){document.getElementById(i).style.display=""}); return false; }
    qn.textContent=(res.length?res.length+" outlet"+(res.length>40?" · tampil 40 teratas, persempit pencarian":"")+" · ketuk untuk salin ID":"");
    res.slice(0,40).forEach(function(o){ var r=document.createElement("div");r.className="rr";var b=document.createElement("button");b.type="button";
      b.innerHTML="<b></b><small></small>";b.firstChild.textContent=o.nm;b.lastChild.textContent=[o.tap,o.id,o.sf,o.kec,o.pjp].filter(Boolean).join(" · ");
      b.onclick=function(){ navigator.clipboard.writeText(String(o.id)).then(function(){qn.textContent="ID "+o.id+" tersalin."},function(){qn.textContent="Clipboard diblokir."}) };
      var a=document.createElement("a");a.href="digipos.html?tap="+o.tap;a.textContent="Buka";r.appendChild(b);r.appendChild(a);ql.appendChild(r); });
    return true; }
  function cari(){ bersih(); document.getElementById("ql").innerHTML=""; var s=qi.value.trim().toLowerCase(); if(s.length<2){qn.textContent="Ketik minimal 2 huruf.";return;}
   var O=dataOutlet(); if(!O){qn.textContent="Memuat data…";muat(cari);return;} if(cariData(O,s))return;
   ["qu","qd","qc"].forEach(function(i){document.getElementById(i).style.display=""});
   document.body.classList.add("bbtq");
   var all=[].slice.call(document.querySelectorAll(SEL)).filter(function(e){ return !e.closest("#bbtq,#bbtnav,#bbtsh") && e.getClientRects().length && e.textContent.toLowerCase().indexOf(s)>-1; });
   hits=all.filter(function(e){ return !all.some(function(o){return o!==e&&e.contains(o)}); }).slice(0,300);
   hits.forEach(function(e){e.classList.add("bbthit")});
   if(!hits.length){qn.textContent="Tidak ada yang cocok.";return;} ke(0);
  }
  var tm; qi.addEventListener("input",function(){clearTimeout(tm);tm=setTimeout(cari,220)});
  qi.addEventListener("keydown",function(e){ if(e.key==="Enter"){ e.preventDefault(); hits.length?ke(cur+1):cari(); } });
  document.getElementById("bbtfq").onclick=function(){ muat(); q.classList.add("open"); setTimeout(function(){qi.focus()},80); };
  document.getElementById("qu").onclick=function(){ ke(cur-1) };
  document.getElementById("qd").onclick=function(){ ke(cur+1) };
  document.getElementById("qx").onclick=function(){ q.classList.remove("open"); bersih(); qi.value=""; document.getElementById("ql").innerHTML=""; };
  document.getElementById("qc").onclick=function(){
   var t=hits.map(function(e){return e.textContent}).join(" ");
   var sn=(t.match(/\b\d{10,}\b/g)||[]).filter(function(v,i,a){return a.indexOf(v)===i});
   var out=sn.length?sn.join("\n"):t.slice(0,3000);
   navigator.clipboard.writeText(out).then(function(){qn.textContent=sn.length?sn.length+" nomor tersalin.":"Teks hasil disalin."},function(){qn.textContent="Clipboard diblokir."});
  };

  // geser tab dengan jari
  var sx=0,sy=0,tg=null;
  document.addEventListener("touchstart",function(e){ var t=e.target.closest(".seg,.tabbar,.tabs"); if(!t)return; tg=t; sx=e.touches[0].clientX; sy=e.touches[0].clientY; },{passive:true});
  document.addEventListener("touchend",function(e){ if(!tg)return; var dx=e.changedTouches[0].clientX-sx, dy=e.changedTouches[0].clientY-sy;
   if(Math.abs(dx)>44&&Math.abs(dx)>Math.abs(dy)*1.6){ var b=[].slice.call(tg.querySelectorAll("button")); var i=b.findIndex(function(x){return x.classList.contains("on")});
    var j=dx<0?i+1:i-1; if(b[j]){ b[j].click(); try{navigator.vibrate&&navigator.vibrate(8)}catch(_){} } }
   tg=null; },{passive:true});

 }catch(_){}
})();
(function(){try{if(!navigator.serviceWorker)return;var had=!!navigator.serviceWorker.controller,done=false;
navigator.serviceWorker.addEventListener("controllerchange",function(){if(!had||done)return;done=true;location.reload()})}catch(_){}})();
