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
    bk:'<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 17v3h16v-3"/>',
    sup:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>'
  };
  var svg=function(k){return '<svg viewBox="0 0 24 24" aria-hidden="true">'+ic[k]+'</svg>'};
 var tools=[["wl.html","Penyusun WL","Bagi SN ke outlet, barcode, salin WA","wl"],["kalkulator.html","Kalkulator Jualan","Nota, total, struk","kalk"],["cekst.html","Cek WL vs ST","WL dropingan vs ST Digipos","cst"],["laporan.html","Report Harian","Topline, VF, SO, CVM Branch Dumai","pj"],["stokoutlet.html","Stok Outlet","Sisa stok per outlet, macet","pj"],["siteperf.html","Performa Site","Revenue, user, SO, CVM per site","pj"],["backup.html","Backup Data","Simpan & pulihkan di HP baru","bk"],["support.html","Support","Dukung pengembangan aplikasi","sup"]];
 var main=[["index.html?home=1","Beranda","home"],["digipos.html","DIGIPOS","dg"],["penjualan.html","Penjualan","pj"]];
 var css=''
 +'#bbtnav{position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom,0px));z-index:40;max-width:560px;margin:0 auto;border-radius:20px;border:1px solid var(--bd,#ECEDF1);background:color-mix(in srgb,var(--card,#fff) 88%,transparent);backdrop-filter:blur(16px);box-shadow:0 16px 34px -18px rgb(0 0 0 / .5);padding:6px}'
 +'#bbtnav .bn{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px}'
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
 +'@media print{#bbtnav,#bbtsh,#bbtoff{display:none}}';
 var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
 var w=document.createElement("nav");w.id="bbtnav";w.setAttribute("aria-label","Navigasi utama");w.setAttribute("data-html2canvas-ignore","true");
 w.innerHTML='<div class="bn">'+main.map(function(m){return '<a class="it'+(here===m[0].split("?")[0]?" cur":"")+'" href="'+m[0]+'">'+svg(m[2])+'<span>'+m[1]+'</span></a>'}).join("")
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

  // geser tab dengan jari
  var sx=0,sy=0,tg=null;
  document.addEventListener("touchstart",function(e){ var t=e.target.closest(".seg,.tabbar,.tabs"); if(!t)return; tg=t; sx=e.touches[0].clientX; sy=e.touches[0].clientY; },{passive:true});
  document.addEventListener("touchend",function(e){ if(!tg)return; var dx=e.changedTouches[0].clientX-sx, dy=e.changedTouches[0].clientY-sy;
   if(Math.abs(dx)>44&&Math.abs(dx)>Math.abs(dy)*1.6){ var b=[].slice.call(tg.querySelectorAll("button")); var i=b.findIndex(function(x){return x.classList.contains("on")});
    var j=dx<0?i+1:i-1; if(b[j]){ b[j].click(); try{navigator.vibrate&&navigator.vibrate(8)}catch(_){} } }
   tg=null; },{passive:true});

 }catch(_){}
})();
(function(){try{var here=location.pathname.split("/").pop();if(!here||here==="index.html")return;
function s(){try{localStorage.setItem("lastpg",JSON.stringify({u:here+location.search,t:Date.now()}))}catch(e){}}
s();document.addEventListener("visibilitychange",function(){if(document.hidden)s()});addEventListener("pagehide",s)}catch(e){}})();
(function(){try{if(!navigator.serviceWorker)return;var had=!!navigator.serviceWorker.controller,shown=false;
navigator.serviceWorker.addEventListener("controllerchange",function(){if(!had||shown)return;shown=true;
var b=document.createElement("button");b.textContent="Versi baru tersedia · ketuk untuk muat ulang";
b.setAttribute("style","position:fixed;left:50%;transform:translateX(-50%);bottom:calc(84px + env(safe-area-inset-bottom));z-index:99999;padding:10px 16px;border:0;border-radius:999px;background:#c8102e;color:#fff;font:600 13px system-ui;box-shadow:0 4px 14px rgba(0,0,0,.3);cursor:pointer");
b.onclick=function(){location.reload()};document.body.appendChild(b)})}catch(e){}})();

/* Judul tabel beku (tidak transparan), tanpa skrol bersarang */
(function(){
 var ov=document.createElement("div");ov.id="fzov";
 ov.style.cssText="position:fixed;z-index:4;display:none;overflow:hidden;background:var(--card,#fff);box-shadow:0 1px 0 var(--bd,#ddd),0 3px 6px rgba(0,0,0,.08)";
 var cur=null,raf=0;
 function off(){var o=0;document.querySelectorAll(".top").forEach(function(e){if(getComputedStyle(e).position==="sticky"){var r=e.getBoundingClientRect();if(r.bottom>o&&r.top<4)o=r.bottom}});return o}
 function hide(){ov.style.display="none";cur=null}
 function build(t,th){
  ov.innerHTML="";var c=document.createElement("table");c.className=t.className;
  c.style.cssText="width:"+t.offsetWidth+"px;table-layout:fixed;margin:0;border-collapse:"+getComputedStyle(t).borderCollapse;
  var tr=document.createElement("tr");
  th.forEach(function(h,i){var n=h.cloneNode(true);n.removeAttribute("id");n.style.width=h.getBoundingClientRect().width+"px";n.style.position="static";n.style.background="var(--card,#fff)";n.style.cursor="pointer";n.onclick=function(){h.click()};tr.appendChild(n)});
  var hd=document.createElement("thead");hd.appendChild(tr);c.appendChild(hd);ov.appendChild(c);ov._t=c;cur=t
 }
 function upd(){
  raf=0;var o=off(),found=null,ts=document.querySelectorAll("table");
  for(var i=0;i<ts.length;i++){var t=ts[i];if(!t.offsetParent||t.closest("#fzov")||t.closest(".tsh"))continue;
   var h=t.tHead?t.tHead.rows[0]:t.rows[0];if(!h||h.cells.length<3||!h.cells[0]||h.cells[0].tagName!=="TH")continue;
   var r=t.getBoundingClientRect(),hr=h.getBoundingClientRect();
   if(r.top<o-1&&r.bottom>o+hr.height+20){found=[t,h,r];break}}
  if(!found){hide();return}
  var t=found[0],h=found[1];
  var w=t.parentElement,wr=w.getBoundingClientRect();
  var th=[].slice.call(h.cells);
  if(cur!==t||!ov._t||ov._t.rows[0].cells.length!==th.length||Math.abs(parseFloat(ov._t.style.width)-t.offsetWidth)>1)build(t,th);
  var sl=(w.scrollLeft||0);
  ov.style.display="block";ov.style.top=o+"px";ov.style.left=Math.max(0,wr.left)+"px";ov.style.width=Math.min(wr.width,innerWidth-Math.max(0,wr.left))+"px";
  ov._t.style.transform="translateX("+(-sl)+"px)";
  var f=th[0],c0=ov._t.rows[0].cells[0];
  if(f&&getComputedStyle(f).position==="sticky"){c0.style.position="relative";c0.style.left=sl+"px";c0.style.zIndex=2}
 }
 function sched(){if(!raf)raf=requestAnimationFrame(upd)}
 function init(){document.body.appendChild(ov);addEventListener("scroll",sched,{passive:true,capture:true});addEventListener("resize",sched);setInterval(sched,700)}
 if(document.body)init();else addEventListener("DOMContentLoaded",init)
})();
