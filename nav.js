(function(){
 var here=location.pathname.split("/").pop()||"index.html";
  var ic = {
    rf:'<path d="M20 11a8 8 0 1 0-2.3 6.3"/><path d="M20 4v7h-7"/>',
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
  ic.tm='<path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 1.500-2.200-.6-1.500 .3-2.800 2-2.800H18a3 3 0 0 0 3-3c0-5.500-4-10-9-10z"/><path d="M7.5 11h.01M10 7.500h.01M15 7.500h.01"/>';
  // hitung berapa kali tiap menu dibuka di HP/laptop ini (hanya disimpan di perangkat)
  var BUKAN={};try{BUKAN=JSON.parse(localStorage.getItem("menukali")||"{}");if(here!=="index.html"){BUKAN[here]=(BUKAN[here]||0)+1;localStorage.setItem("menukali",JSON.stringify(BUKAN))}}catch(e){}
  var kali=function(u){return u==="index.html"?"":'<em class="kl">'+(BUKAN[u]||0)+'×</em>'};
  var svg=function(k){return '<svg viewBox="0 0 24 24" aria-hidden="true">'+ic[k]+'</svg>'};
 var tools=[["wl.html","Penyusun WL","Bagi SN ke outlet, barcode, salin WA","wl"],["kalkulator.html","Kalkulator Jualan","Nota, total, struk","kalk"],["cekst.html","Cek WL vs ST","WL dropingan vs ST Digipos","cst"],["laporan.html","Report Harian","Topline, VF, SO, CVM Branch Dumai","pj"],["report-action.html","Report Action","Belum belanja/titip, Sales Plan","pj"],["validasi-st.html","Validasi ST","SN ST & Non ST per SF (SURYA)","cst"],["stokoutlet.html","Stok Outlet","Sisa stok per outlet, macet","pj"],["siteperf.html","Performa Site","Revenue, user, SO, CVM per site","pj"],["backup.html","Backup Data","Simpan & pulihkan di HP baru","bk"],["support.html","Support","Dukung pengembangan aplikasi","sup"]];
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
 w.innerHTML='<div class="bn">'+main.map(function(m){return '<a class="it'+(here===m[0].split("?")[0]?" cur":"")+'" href="'+m[0]+'">'+svg(m[2])+'<span>'+m[1]+'</span>'+kali(m[0].split("?")[0])+'</a>'}).join("")
 +tools.map(function(t){return '<a class="it'+(here===t[0]?" cur":"")+'" href="'+t[0]+'">'+svg(t[3])+'<span>'+t[1]+'</span>'+kali(t[0])+'</a>'}).join("")
 +'<button class="it" id="bbttl" type="button">'+svg("tm")+'<span>Tema</span></button>'
 +'<button class="it" id="bbtrf" type="button">'+svg("rf")+'<span>Refresh</span></button></div>';
 document.body.appendChild(w);
 var rf=document.createElement("script");rf.src="refresh.js";document.body.appendChild(rf);
 document.getElementById("bbtrf").addEventListener("click",function(){buka(false);window.perbarui&&window.perbarui()});
 // menu bisa disembunyikan; pilihan diingat
 var hd=document.createElement("button");hd.type="button";hd.id="bbthide";hd.textContent="✕";hd.title="Sembunyikan menu";hd.setAttribute("aria-label","Sembunyikan menu");w.appendChild(hd);
 var bk=document.createElement("button");bk.type="button";bk.id="bbtshow";bk.textContent="☰";bk.title="Tampilkan menu";bk.setAttribute("aria-label","Tampilkan menu");bk.setAttribute("data-html2canvas-ignore","true");document.body.appendChild(bk);
 // menu laci dari kiri, dibuka lewat tombol ☰ di kiri atas (HP & laptop)
 var buka=function(v){document.documentElement.classList.toggle("navopen",v)};
 hd.title="Tutup menu";hd.setAttribute("aria-label","Tutup menu");
 hd.addEventListener("click",function(){buka(false)});bk.addEventListener("click",function(){buka(true)});
 document.addEventListener("click",function(e){if(!bk.contains(e.target)&&(!w.contains(e.target)||e.target.closest("#bbttl")))buka(false)},true);
 addEventListener("keydown",function(e){if(e.key==="Escape")buka(false)});
 // HP: ☰ sembunyi saat gulir ke bawah, muncul saat digeser ke atas
 var y0=scrollY;addEventListener("scroll",function(){var y=Math.max(0,scrollY);if(y<60)document.documentElement.classList.remove("ngumpet");else if(Math.abs(y-y0)<8)return;else document.documentElement.classList.toggle("ngumpet",y>y0);y0=y},{passive:true});
 var sh=document.createElement("div");sh.id="bbtsh";sh.setAttribute("data-html2canvas-ignore","true");sh.setAttribute("role","dialog");sh.setAttribute("aria-label","Tema");
 sh.innerHTML='<div class="ov"></div><div class="pn"><div class="gr"></div><h2>Tema</h2></div>';
 document.body.appendChild(sh);
 var tb=document.createElement("button");tb.type="button";tb.style.cssText="display:flex;align-items:center;gap:12px;width:100%;padding:12px;margin-top:6px;border:0;border-top:1px solid var(--bd);background:transparent;color:inherit;font:700 15px var(--font,system-ui);min-height:52px;cursor:pointer;text-align:left";
 var tl=function(){var d=document.documentElement.dataset.theme!=="light";tb.textContent=d?"☀️ Ganti ke tema terang":"🌙 Ganti ke tema gelap"};tl();
 tb.addEventListener("click",function(){var n=document.documentElement.dataset.theme==="light"?"dark":"light";document.documentElement.dataset.theme=n;try{localStorage.setItem("theme2",n)}catch(_){}tl()});
 sh.querySelector(".pn").appendChild(tb);
 if(document.documentElement.requestFullscreen){var fs=document.createElement("button");fs.type="button";fs.style.cssText=tb.style.cssText;
  var fl=function(){fs.textContent=document.fullscreenElement?"⤢ Keluar layar penuh":"⛶ Layar penuh"};fl();
  fs.addEventListener("click",function(){var p=document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();if(p&&p.catch)p.catch(function(){})});
  document.addEventListener("fullscreenchange",fl);sh.querySelector(".pn").appendChild(fs)}
 var sk=document.createElement("div");sk.className="skins";
 [["w95","🪟 Win 95"],["neo","🟨 Neo"],["modern","✨ Modern"],["genz","🔥 Gen Z"]].forEach(function(o){var x=document.createElement("button");x.type="button";x.dataset.s=o[0];x.textContent=o[1];
  x.addEventListener("click",function(){document.documentElement.dataset.skin=o[0];try{localStorage.setItem("skin",o[0])}catch(_){}gelap();sl()});sk.appendChild(x)});
 // tema gelap/terang hanya berlaku di tampilan Modern
 // Gen Z selalu gelap; tema lain kembali ke pilihan terang/gelap pengguna
 var gelap=function(){var d=document.documentElement;try{d.dataset.theme=d.dataset.skin==="genz"?"dark":(localStorage.getItem("theme2")||"light")}catch(_){}};
 if(document.documentElement.dataset.skin==="genz")gelap();
 var sl=function(){var c=document.documentElement.dataset.skin||"w95";[].forEach.call(sk.children,function(x){x.className=x.dataset.s===c?"on":""});tb.style.display=c==="modern"?"flex":"none"};sl();
 sh.querySelector(".pn").appendChild(sk);
 document.getElementById("bbttl").addEventListener("click",function(){try{navigator.vibrate&&navigator.vibrate(10)}catch(_){}sh.classList.add("open")});
  sh.querySelector(".ov").addEventListener("click",function(){sh.classList.remove("open")});
 addEventListener("keydown",function(e){if(e.key==="Escape")sh.classList.remove("open")});
 var off=document.createElement("div");off.id="bbtoff";off.setAttribute("data-html2canvas-ignore","true");off.textContent="Mode offline · data tersimpan";document.body.appendChild(off);
 function net(){off.style.display=navigator.onLine?"none":"block"}
 addEventListener("online",net);addEventListener("offline",net);net();

 /* ---------- ANIMASI ---------- */
 try{
  var diam=matchMedia("(prefers-reduced-motion:reduce)").matches,root=document.documentElement,tm;
  var masuk=function(){if(diam)return;root.classList.add("masuk");clearTimeout(tm);tm=setTimeout(function(){root.classList.remove("masuk")},700)};
  // angka kartu menghitung naik (sekali saat halaman dibuka); teks akhir selalu dikembalikan persis
  var hitung=function(){if(diam)return;[].forEach.call(document.querySelectorAll(".k b,.k5 b"),function(el){
    var asli=el.textContent;if(el.children.length||!/^\d{1,3}(\.\d{3})*$/.test(asli))return;var v=+asli.replace(/\./g,""),t0=0,akhir=false;if(v<2)return;
    var selesai=function(){if(!akhir){akhir=true;el.textContent=asli}};setTimeout(selesai,900);
    requestAnimationFrame(function f(t){if(akhir)return;t0=t0||t;var p=Math.min(1,(t-t0)/600);if(p>=1)return selesai();el.textContent=Math.round(v*(1-Math.pow(1-p,3))).toLocaleString("id-ID");requestAnimationFrame(f)})})};
  masuk();setTimeout(hitung,60);
  var PILIH="[data-t],[data-g],.bi-ch button,.fbar button,.cg button,.seg button";
  // lepas dulu kelasnya supaya animasi mulai ulang di klik berikutnya
  var ulang=function(){if(diam)return;root.classList.remove("masuk");masuk()};
  document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest(PILIH))ulang()},true);
  document.addEventListener("change",function(e){if(e.target.tagName==="SELECT")ulang()},true);
 }catch(_){}

 /* ---------- FITUR ---------- */
 try{
  // tema otomatis 18.00-06.00 kalau belum pernah pilih manual
  function auto(){ if(localStorage.getItem("theme2")||document.documentElement.dataset.skin==="genz")return; var h=new Date().getHours(); document.documentElement.dataset.theme=(h>=18||h<6)?"dark":"light"; }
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
 function off(){var o=0;document.querySelectorAll(".top,.tabbar,header").forEach(function(e){var p=getComputedStyle(e).position;if(p==="sticky"||p==="fixed"){var r=e.getBoundingClientRect();if(r.bottom>o&&r.top<4)o=r.bottom}});return o}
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
  for(var i=0;i<ts.length;i++){var t=ts[i];if(!t.offsetParent||t.closest("#fzov")||t.closest(".tsh")||(t.classList.contains("mcard")&&innerWidth<=700))continue;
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
  th.forEach(function(f,i){var c0=ov._t.rows[0].cells[i];var fs=getComputedStyle(f);if(c0&&fs.position==="sticky"&&fs.left!=="auto"){c0.style.position="relative";c0.style.left=sl+"px";c0.style.zIndex=2}});
 }
 function sched(){if(!raf)raf=requestAnimationFrame(upd)}
 function init(){document.body.appendChild(ov);addEventListener("scroll",sched,{passive:true,capture:true});addEventListener("resize",sched);setInterval(sched,700)}
 if(document.body)init();else addEventListener("DOMContentLoaded",init)
})();
// Ekspor Excel: tombol ⬇ di judul tiap kartu yang berisi tabel/KPI + tombol bulat "semua" (semua tabel di layar). Pustaka xlsx dimuat saat dipakai.
(function(){
  if(window.__xe)return;window.__xe=1;
  const css=document.createElement('style');
  css.textContent='.xb{float:right;white-space:nowrap;margin:-2px 0 0 8px;border:1px solid var(--bd,#E3E5EA);background:var(--card,#fff);color:var(--mu,#5B6170);border-radius:9px;font:600 11px/1 system-ui,sans-serif;padding:6px 8px;cursor:pointer}.xb:active{transform:scale(.94)}.xbar{display:flex;justify-content:flex-end;margin:4px 0}.xbar.xabs{position:absolute;top:8px;right:8px;margin:0;z-index:2}'
   +'#ts .tcur{flex:1 1 0!important;min-width:0;width:auto!important}#xall.xin{margin:0;align-self:stretch;flex:none;padding:0 14px;border-radius:14px}#xall{display:none;margin:0 0 10px auto;border:0;background:#1D6F42;color:#fff;border-radius:10px;font:600 13px/1 system-ui,sans-serif;padding:9px 14px;cursor:pointer}#xall:active{transform:scale(.95)}.xallw{display:flex;justify-content:flex-end}'
   +'.cap .xkt th,.cap .xkt td,#cap .xkt th,#cap .xkt td{position:static!important;box-shadow:none!important}'
   +'#xsheet{position:fixed;inset:0;z-index:200}#xsheet .xs-bg{position:absolute;inset:0;background:rgb(0 0 0/.45)}#xsheet .xs-p{position:absolute;left:50%;bottom:0;transform:translateX(-50%);width:min(520px,100%);max-height:80vh;display:flex;flex-direction:column;background:var(--card,#fff);color:var(--tx,#111);border-radius:18px 18px 0 0;padding:16px 16px calc(16px + env(safe-area-inset-bottom,0px));box-shadow:0 -10px 30px rgb(0 0 0/.3)}@media(min-width:700px){#xsheet .xs-p{bottom:auto;top:50%;transform:translate(-50%,-50%);border-radius:18px}}'
   +'#xsheet .xs-h{display:flex;justify-content:space-between;align-items:center;font-size:17px}#xsheet .xs-x{border:0;background:none;color:inherit;font-size:18px;cursor:pointer;padding:4px 8px}#xsheet .xs-s{color:var(--mu,#666);font-size:13px;margin-top:2px}#xsheet .xs-a{display:flex;gap:8px;margin:12px 0 6px}#xsheet .xs-a button{border:1px solid var(--bd,#ddd);background:none;color:inherit;border-radius:9px;padding:6px 10px;font-size:12px;cursor:pointer}'
   +'#xsheet .xs-l{overflow:auto;display:grid;gap:2px;margin-bottom:12px}#xsheet label{display:flex;gap:10px;align-items:center;padding:10px 4px;border-bottom:1px solid var(--bd,#eee);font-size:14px;cursor:pointer}#xsheet input{width:18px;height:18px;accent-color:#1D6F42;flex:none}#xsheet .xs-go{border:0;background:#1D6F42;color:#fff;border-radius:12px;padding:13px;font:600 15px/1 system-ui,sans-serif;cursor:pointer}#xsheet .xs-go:disabled{opacity:.5}@media print{.xb,.xbar,#xall{display:none}}';
  document.head.appendChild(css);
  let lib=null;
  const skrip=(u,cek)=>cek()?Promise.resolve():new Promise((ok,no)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=()=>no(new Error('Pustaka Excel gagal dimuat (cek internet)'));document.head.appendChild(s)});
  const muat=()=>lib||(lib=Promise.all([skrip('https://cdnjs.cloudflare.com/ajax/libs/exceljs/4.4.0/exceljs.min.js',()=>window.ExcelJS),skrip('excel-gaya.js',()=>window.XLGaya)]).then(()=>window.ExcelJS).catch(e=>{lib=null;throw e}));
  const teks=el=>{const t=el.innerText;if(t&&t.trim())return t;const a=[];const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);while(w.nextNode())a.push(w.currentNode.nodeValue);return a.join(' ')}; // isi <details> tertutup tidak punya innerText
  const bersih=t=>String(t||'').replace(/[⬇↓]\s*Excel/g,'').replace(/\s+/g,' ').trim().replace(/\s*[▲▼]$/,'');
  const tabel=t=>{ // baris tabel -> {rows, head: jumlah baris judul (<th>) di atas, tot: indeks baris total}
    const out=[],tahan={};let head=0,akhirHead=false;const tot=[];
    [...t.rows].forEach((tr,ri)=>{
      if(tr.closest('table')!==t||tr.offsetParent===null&&tr.style.display==='none')return;
      const row=[];let c=0;
      const isi=()=>{while(tahan[ri+':'+c]!==undefined){row[c]='';c++}};
      [...tr.cells].forEach(td=>{
        isi();{const tt=td.getAttribute('title')||'',m=tt.match(/:\s*([+\-−]?[\d.]+(?:,\d+)?%?)\s*$/);let el=td;if(td.querySelector('.tag,.bdg,.ktg')){el=td.cloneNode(true);el.querySelectorAll('.tag,.bdg,.ktg').forEach(x=>x.remove())} // label (Top 20 dll) tidak ikut nama
        row[c]=m?m[1]:bersih(td.tagName==='TH'?el.textContent:(el===td?teks(td):el.textContent))} // angka lengkap dari tooltip (sel tampil dibulatkan, mis. 10 rb)
        const cs=+td.colSpan||1,rs=+td.rowSpan||1;
        for(let r=1;r<rs;r++)for(let k=0;k<cs;k++)tahan[(ri+r)+':'+(c+k)]=1;
        for(let k=1;k<cs;k++)row[c+k]='';
        c+=cs;
      });
      isi();if(row.some(x=>x!=='')){
        const th=[...tr.cells].every(c=>c.tagName==='TH');
        if(th&&!akhirHead&&out.length===head)head++;else akhirHead=true;
        if(/\b(tot|t)\b/.test(tr.className)&&!th)tot.push(out.length);
        out.push(row);
      }
    });
    return {rows:out,head,tot};
  };
  const kpi=el=>[...el.querySelectorAll('.kpi .k')].map(k=>[...['.t','.v','.s'].map(q=>{const e=k.querySelector(q);return e?bersih(q==='.t'?e.textContent:teks(e)):''})]).filter(r=>r[0]||r[1]);
  const baris=el=>teks(el).split(/\n|\t/).map(bersih).filter(Boolean);
  const pola=box=>{ // kartu tanpa <table> (bar/grid/daftar): elemen berulang = baris, tiap baris teks = kolom
    const ab=e=>e.closest('.xb,.xbar,table,h1,h2,h3,h4,summary,button,select,input,svg');
    const H={};box.querySelectorAll('*').forEach(e=>{if(e===box||ab(e)||!e.parentElement)return;const k=e.parentElement===box?'':'';const key=e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')+'@'+(e.parentElement.tagName+'.'+e.parentElement.className);(H[key]=H[key]||[]).push(e)});
    let best=null,sk=0;for(const k in H){const L=H[k].filter(e=>baris(e).length);if(L.length<2)continue;const sc=L.length*Math.min(6,Math.max(...L.slice(0,5).map(e=>baris(e).length)));if(L.some(e=>baris(e).length>1)&&sc>sk){sk=sc;best=L}}
    if(best){const top=best.filter(e=>!best.some(o=>o!==e&&o.contains(e)));return top.map(baris)}
    const out=[];[...box.children].forEach(c=>{if(!ab(c)&&!c.matches('h1,h2,h3,h4,summary'))baris(c).forEach(l=>out.push([l]))});return out;
  };
  const judul=box=>{const d=box.parentElement&&box.parentElement.tagName==='DETAILS'&&box.parentElement.querySelector(':scope>summary');const h=box.querySelector('h1,h2,h3,h4,.ttl');return bersih(h&&h.textContent.trim()?h.textContent:d?d.textContent:'')};
  const tampak=el=>{const d=el.closest('details:not([open])'),b=d||el;return !!(b.offsetParent||b.getClientRects().length)&&!el.closest('#fzov,#bbtnav,#bbtsh,#xsheet')};
  const lembar=box=>{
    const jd=judul(box),k=kpi(box),blok=[];
    if(k.length)blok.push({jenis:'kpi',rows:k});
    let nt=0;box.querySelectorAll('table').forEach(t=>{if(!tampak(t)||t.closest('.card')!==box.closest('.card')&&box.classList.contains('card'))return;const r=tabel(t);if(r.rows.length){nt++;blok.push({jenis:'tabel',judul:nt>1?bersih((t.previousElementSibling&&/^H\d$/.test(t.previousElementSibling.tagName)?teks(t.previousElementSibling):'')):'',...r})}});
    const gr=[...box.querySelectorAll('svg title')].map(t=>bersih(t.textContent)).filter(Boolean); // grafik: data ada di tooltip <title>
    if(gr.length)blok.push({jenis:'tabel',head:1,rows:[['Keterangan','Nilai']].concat(gr.map(l=>{const m=l.match(/^(.*?):\s*(.+)$/);return m?[m[1],...m[2].split(/\s+·\s+/)]:[l]}))});
    if(!nt&&!k.length&&!gr.length){const r=pola(box);if(r.length)blok.push({jenis:'daftar',rows:r})}
    return {judul:jd,blok};
  };
  const TAPN={BBT:'TAP Bagan Batu',BAA:'TAP Bagan Siapi-api',UJT:'TAP Ujung Tanjung',ALL:'Cluster Rohil'};
  const tglData=boxes=>{const re=/(data s\/d|update|cutoff|s\/d)\s+\d{1,2}\s+[A-Za-z]{3}[a-z]*(\s+\d{4})?/i;for(const b of boxes){const m=teks(b).match(re);if(m)return m[0]}const m=(document.body.innerText||'').match(re);return m?m[0]:''};
  const nmFile=s=>(document.title.split(/[·|–-]/)[0].trim()+(s?' - '+s:'')).replace(/[^\w\s()&+,.\-À-ɏ]+/g,' ').replace(/\s+/g,' ').trim().slice(0,80)+' '+new Date().toISOString().slice(0,10)+'.xlsx';
  const simpan=async(boxes,nama,btn)=>{
    const lama=btn&&btn.textContent;if(btn){btn.disabled=true;btn.textContent='⏳ menyiapkan…'}
    try{
      const X=await muat(),pakai={},L=[];
      boxes.forEach((b,i)=>{const {judul:jd,blok}=lembar(b);if(!blok.length)return;const jj=namaKotak(b,i);let s=jj.replace(/[\[\]:*?\/\\]/g,' ').replace(/[^\w\s%&()+,.\-À-ɏ]/g,'').replace(/\s+/g,' ').trim().slice(0,28)||('Tabel '+(i+1));let u=s,k=2;while(pakai[u.toLowerCase()])u=s.slice(0,25)+' '+(k++);pakai[u.toLowerCase()]=1;L.push({nama:u,judul:jj.replace(/[^\w\s%&()+,.\/·:\-À-ɏ]/g,'').replace(/\s+/g,' ').trim(),blok})});
      if(!L.length){alert('Tidak ada tabel untuk diekspor di layar ini.');return}
      let tap='';try{tap=new URLSearchParams(location.search).get('tap')||localStorage.getItem('tap')||''}catch(e){}
      const hal=document.title.split(/[·|–-]/)[0].trim(),td=tglData(boxes),now=new Date();
      const doc={judul:(nama?nama.replace(/[^\w\s%&()+,.\/·:\-À-ɏ]/g,'').trim()+' · ':'')+hal,
        sub:[[TAPN[tap]||'Cluster Rohil',hal].join(' · '),[td?td.replace(/^./,c=>c.toUpperCase()):'','Diunduh '+now.toLocaleDateString('id-ID',{day:'numeric',month:'long',year:'numeric'})+' '+now.toTimeString().slice(0,5)].filter(Boolean).join(' · ')],lembar:L};
      const buf=await XLGaya.buat(X,doc);
      const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([buf],{type:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'}));a.download=nmFile(nama);document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000);
    }catch(e){alert(e.message||String(e))}
    finally{if(btn){btn.disabled=false;btn.textContent=lama}}
  };
  const kotak=t=>t.closest('.card')||t.parentElement;
  let KOTAK=new Set();const LEWAT=/(index|kalkulator|support|backup)\.html$|\/$/.test(location.pathname);
  const jdl=b=>[...b.querySelectorAll('h1,h2,h3,h4')].find(h=>!h.closest('table')&&h.closest('.card')===b.closest('.card')&&getComputedStyle(h).display!=='none');
  // kunci kolom kiri (ID & nama) di tabel lebar yang digeser ke samping; latar solid (tidak tembus). Judul atas sudah dibekukan oleh #fzov.
  const solid=(el,def)=>{const c=getComputedStyle(el).backgroundColor,m=c.match(/rgba?\(([^)]+)\)/),a=m?m[1].split(',')[3]:null;return m&&(a===undefined||+a>=.99)?c:def};
  const kunci=()=>{
    document.querySelectorAll('table').forEach(t=>{
      if(t.closest('#xsheet,#cap,.cap,#bbtsh,#fzov')||!tampak(t)||t.rows.length<4)return;
      const b1=[...t.rows].find(r=>[...r.cells].some(c=>c.tagName==='TD')&&[...r.cells].every(c=>c.colSpan===1)&&r.cells.length>2);if(!b1||getComputedStyle(b1.cells[0]).display!=='table-cell')return;
      const w=t.parentElement;if(!w||w===document.body||w.scrollWidth<=w.clientWidth+4)return;
      if([...b1.cells].slice(0,3).some(c=>getComputedStyle(c).position==='sticky'&&!c.style.position))return; // halaman sudah mengunci sendiri
      const hr=[];for(const r of t.rows){if([...r.cells].every(c=>c.tagName==='TH'))hr.push(r);else break}
      const hd=hr.length?[...hr[hr.length-1].cells].map(c=>c.textContent.trim()):[];
      const nm=hd.slice(0,3).findIndex(x=>/outlet|nama|site|petugas|sales|^sf\b|kecamatan|teritor|produk|paket|^kec/i.test(x)&&!/^id\b/i.test(x));
      let n=Math.max(nm,0)+1;if(n>1&&b1.cells[0].offsetWidth+b1.cells[1].offsetWidth+(n>2?b1.cells[2].offsetWidth:0)>w.clientWidth*.75)n=1;
      // lebar kolom diukur sekali dari satu baris; semua baca dulu baru tulis, supaya tabel ratusan baris tidak macet
      const L=[0];[...b1.cells].slice(0,n).forEach((c,i)=>L.push(L[i]+c.offsetWidth));
      const bg=solid(w.closest('.card')||w,'var(--card,#fff)');t.classList.add('xkt');
      const isi=[];for(const r of t.rows){let i=0;for(const c of r.cells){const j=i+c.colSpan;if(j>n)break;if(c.dataset.xk!==String(L[i]))isi.push([c,L[i],j===n,solid(c,bg)]);i=j}}
      isi.forEach(([c,x,akhir,latar])=>{c.dataset.xk=x;c.style.position='sticky';c.style.left=x+'px';c.style.zIndex=c.tagName==='TH'?3:2;c.style.background=latar;if(akhir)c.style.boxShadow='1px 0 0 var(--bd,#ddd)'});
    });
  };
  const pasang=()=>{
    const boxes=new Set();KOTAK=boxes;
    document.querySelectorAll('table').forEach(t=>{if(!tampak(t)||t.rows.length<2)return;boxes.add(kotak(t))});
    document.querySelectorAll('.kpi').forEach(k=>{if(tampak(k)&&k.querySelector('.k'))boxes.add(k.closest('.card')||k)});
    document.querySelectorAll('.ocl').forEach(c=>{if(tampak(c)&&c.children.length)boxes.add(c)}); // daftar outlet bentuk kartu (HP)
    document.querySelectorAll('.card').forEach(c=>{if(!tampak(c)||c.closest('#bbtsh,#fzov')||[...boxes].some(b=>b!==c&&(b.contains(c)||c.contains(b))))return;const tx=(c.textContent||'').replace(/\s+/g,'');if(!LEWAT&&tx.length>25&&/\d/.test(tx))boxes.add(c)});
    // satu tombol saja: "⬇ Excel" di atas isi halaman -> lembar pilihan tabel (rincian) lalu unduh
    let a=document.getElementById('xall');
    if(!a){a=document.createElement('button');a.id='xall';a.type='button';a.textContent='⬇ Excel';a.title='Unduh tabel di layar ini ke Excel';a.onclick=()=>pilih(a)}
    try{kunci()}catch(e){}
    a.style.display=boxes.size?'block':'none';
    const ts=document.getElementById('ts');
    if(boxes.size&&ts&&ts.querySelector('.tcur')){ // ada baris sub-menu (tabgroup): taruh tombol di sebelahnya, tanpa baris tambahan
      a.classList.add('xin');if(a.parentElement!==ts)ts.appendChild(a);const w=document.querySelector('.xallw');if(w&&!w.contains(a))w.remove();
    }else if(boxes.size){
      a.classList.remove('xin');
      let f=[...boxes].sort((x,y)=>x.compareDocumentPosition(y)&2?1:-1)[0];
      while(f.parentElement&&f.parentElement!==document.body&&/grid|flex/.test(getComputedStyle(f.parentElement).display))f=f.parentElement; // jangan sisipkan ke dalam grid/flex (merusak tata letak)
      let w=a.parentElement;if(!w||!w.classList.contains('xallw')){w=document.createElement('div');w.className='xallw';w.appendChild(a)}
      if(f.previousElementSibling!==w&&f.parentElement)f.parentElement.insertBefore(w,f);
    }
  };
  const namaKotak=(b,i)=>{ // nama kartu/tabel untuk daftar & sheet Excel
    const j=judul(b);if(j)return j;
    if(b.classList.contains('ocl'))return 'Daftar outlet';if(b.classList.contains('kpi'))return 'Ringkasan angka';
    const t=b.querySelector('table');
    if(t&&t.rows[0]){const h=[...t.rows[0].cells].map(c=>bersih(c.textContent)).filter(Boolean);if(h.some(x=>/outlet/i.test(x)))return 'Daftar outlet';if(h.length)return 'Tabel '+h.slice(0,3).join(', ')}
    return baris(b).find(l=>/[A-Za-z]{4}/.test(l))||'Tabel '+(i+1);
  };
  const pilih=async a=>{ // ekspor semua isi tab: filter/cari/batas baris dilepas sementara, dipulihkan saat lembar ditutup
    const P=[];[window.eksporSemua,...(window.eksporDaftar||[])].forEach(f=>{if(!f)return;try{const r=f();if(r)P.push(r)}catch(e){}});
    let pulih=P.length?()=>P.reverse().forEach(r=>{try{r()}catch(e){}}):null;
    if(pulih){await new Promise(r=>setTimeout(r,60));pasang()}
    const bs=[...KOTAK].filter(b=>b.isConnected&&tampak(b)).sort((x,y)=>x.compareDocumentPosition(y)&2?1:-1);
    const tb=document.querySelector('#tabs .on,#tabs .act,#tabs button.cur,.tabs .on'),nama=tb?bersih(tb.innerText):'';
    const nm=namaKotak;
    let sh=document.getElementById('xsheet');if(sh)sh.remove();
    sh=document.createElement('div');sh.id='xsheet';
    const es=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
    sh.innerHTML='<div class="xs-bg"></div><div class="xs-p" role="dialog" aria-label="Unduh Excel"><div class="xs-h"><b>Unduh Excel</b><button type="button" class="xs-x" aria-label="Tutup">✕</button></div>'
      +(nama?'<div class="xs-s">'+es(nama)+'</div>':'')
      +'<div class="xs-a"><button type="button" data-a="1">Pilih semua</button><button type="button" data-a="0">Kosongkan</button></div>'
      +'<div class="xs-l">'+bs.map((b,i)=>'<label><input type="checkbox" checked data-i="'+i+'"><span>'+es(nm(b,i).replace(/[⬇]\s*Excel/g,''))+'</span></label>').join('')+'</div>'
      +'<button type="button" class="xs-go">⬇ Unduh</button></div>';
    document.body.appendChild(sh);
    const tutup=()=>{sh.remove();if(pulih){const f=pulih;pulih=null;try{f()}catch(e){}}},cb=[...sh.querySelectorAll('input[type=checkbox]')],go=sh.querySelector('.xs-go');
    const hit=()=>{const n=cb.filter(c=>c.checked).length;go.textContent=n?'⬇ Unduh '+n+' tabel':'Pilih minimal 1 tabel';go.disabled=!n};hit();
    sh.querySelector('.xs-bg').onclick=tutup;sh.querySelector('.xs-x').onclick=tutup;
    sh.querySelectorAll('.xs-a button').forEach(x=>x.onclick=()=>{cb.forEach(c=>c.checked=x.dataset.a==='1');hit()});
    cb.forEach(c=>c.onchange=hit);
    go.onclick=async()=>{const sel=cb.filter(c=>c.checked).map(c=>bs[+c.dataset.i]);if(!sel.length)return;await simpan(sel,sel.length===1?nm(sel[0],0):nama,go);tutup()};
  };
  // lembar centang umum (gaya sama dengan pilihan Excel): pilihCentang({judul,opsi:[[nilai,label,jumlah?]],dipilih:[nilai],ok:fn(list)})
  window.pilihCentang=o=>{
    let sh=document.getElementById('xsheet');if(sh)sh.remove();sh=document.createElement('div');sh.id='xsheet';
    const es=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
    sh.innerHTML='<div class="xs-bg"></div><div class="xs-p" role="dialog" aria-label="'+es(o.judul)+'"><div class="xs-h"><b>'+es(o.judul)+'</b><button type="button" class="xs-x" aria-label="Tutup">✕</button></div>'
      +'<div class="xs-a"><button type="button" data-a="1">Pilih semua</button><button type="button" data-a="0">Kosongkan</button></div>'
      +'<div class="xs-l">'+o.opsi.map((x,i)=>'<label><input type="checkbox" data-i="'+i+'"'+((o.dipilih||[]).includes(x[0])?' checked':'')+'><span>'+es(x[1])+(x[2]!=null?' <small style="color:var(--mu)">'+es(x[2])+'</small>':'')+'</span></label>').join('')+'</div>'
      +'<button type="button" class="xs-go">Terapkan</button></div>';
    document.body.appendChild(sh);
    const tutup=()=>sh.remove(),cb=[...sh.querySelectorAll('input')];
    sh.querySelector('.xs-bg').onclick=tutup;sh.querySelector('.xs-x').onclick=tutup;
    sh.querySelectorAll('.xs-a button').forEach(x=>x.onclick=()=>cb.forEach(c=>c.checked=x.dataset.a==='1'));
    sh.querySelector('.xs-go').onclick=()=>{const L=cb.filter(c=>c.checked).map(c=>o.opsi[+c.dataset.i][0]);tutup();o.ok(L.length===o.opsi.length&&o.semuaKosong?[]:L)};
  };
  let tm=0;const jadwal=()=>{clearTimeout(tm);tm=setTimeout(pasang,250)};
  new MutationObserver(m=>{if(m.some(x=>![...x.addedNodes,...x.removedNodes].every(n=>n.nodeType===1&&(n.classList&&(n.classList.contains('xb')||n.classList.contains('xbar'))||n.id==='xall'||n.id==='xsheet'||n.id==='fzov'||(n.classList&&n.classList.contains('xallw'))))))jadwal()}).observe(document.documentElement,{childList:true,subtree:true});
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',jadwal);else jadwal();
  window.addEventListener('hashchange',jadwal);
})();
// Tombol ⬆ kembali ke atas: muncul setelah digulir jauh (semua halaman)
(function(){function init(){var b=document.createElement("button");b.id="totop";b.type="button";b.textContent="⬆";b.setAttribute("aria-label","Kembali ke atas");
 b.style.cssText="position:fixed;left:10px;top:calc(58px + env(safe-area-inset-top,0px));z-index:40;width:42px;height:42px;padding:0;border-radius:50%;border:2px solid var(--tx,#111);background:var(--card,#fff);color:var(--tx,#111);font:700 20px/1 system-ui,sans-serif;box-shadow:0 3px 10px rgba(0,0,0,.25);display:none;cursor:pointer";
 b.onclick=function(){scrollTo({top:0,behavior:scrollY<6000?"smooth":"auto"})};document.body.appendChild(b);
 var on=false;addEventListener("scroll",function(){var v=scrollY>innerHeight*1.5;if(v!==on){on=v;b.style.display=v?"block":"none"}},{passive:true})}
 if(document.body)init();else addEventListener("DOMContentLoaded",init)})();

/* kotak angka: "-0,7% vs 14.561 Nov · Nov full 19.953" dipecah jadi baris yang gampang dibaca */
(function(){
 var RE=/^\s*([+\-−]?[\d.,]+%|[–-])\s*vs\s+([\d.]+)\s+([A-Z][a-z]{2})(?:\s*·\s*[A-Z][a-z]{2} full\s+([\d.]+))?\s*$/;
 var baris=function(l,v){return '<span class="br"><i>'+l+'</i><b>'+v+'</b></span>'};
 function rapikan(){
  [].forEach.call(document.querySelectorAll(".k .s:not(.cmp)"),function(s){
   var m=RE.exec(s.textContent);if(!m)return;
   var t=s.parentNode.querySelector(".t"),r=t&&/(\d+–\d+)/.exec(t.textContent),p=m[1],turun=/^[\-−]\d/.test(p),naik=/\d/.test(p)&&!turun;
   s.className="s cmp";
   s.innerHTML=(/\d/.test(p)?'<em class="'+(turun?"dn":naik?"up":"")+'">'+(turun?"▼ ":"▲ ")+p.replace(/^[+\-−]/,"")+'</em>':"")
    +baris((r?r[1]+" ":"")+m[3],m[2])+(m[4]?baris(m[3]+" penuh",m[4]):"");
  });
 }
 // ikon sesuai judul + batang persen dari keterangan kotak
 var IKON=[[/belum|kurang|gap|potensi belum/i,"⚠️"],[/insentif|cashback|reward|potensi/i,"🎁"],[/revenue|rp\b/i,"💰"],[/bintang|star/i,"⭐"],[/scan/i,"📷"],[/stock|stok/i,"📦"],
  [/capai|target|ach/i,"🎯"],[/klik/i,"👆"],[/mom/i,"📈"],[/simpati|byu|by\.u|sellout/i,"📶"],[/top ?20|top ?100/i,"🏆"],[/osaka/i,"🏫"],[/osb/i,"🏦"],[/perangkat/i,"📱"],[/minggu/i,"📅"],[/^ds /i,"👤"],
  [/trx|redeem|st /i,"🔁"],[/outlet|peserta|oa /i,"🏪"]];
 // keterangan kotak memakai bahasa resmi
 var RESMI={"outlet perlu didorong":"Perlu tindak lanjut","outlet potensi didorong":"Prioritas tindak lanjut","perlu didorong SF":"Perlu tindak lanjut SF",
  "kalau semua yang belum klik ikut & tembus":"Estimasi jika semua ikut dan capai target","ikut Dealing Misi":"Peserta Dealing Misi","pcs ke target":"Sisa menuju target (pcs)"};
 function hias(){
  // satuan di belakang angka kartu: jumlah outlet -> "Outlet", total ST -> "pcs"
  [].forEach.call(document.querySelectorAll(".kpi>.k>.v"),function(v){var t=v.parentNode.querySelector(".t");if(!t||v.children.length||!/^\d[\d.]*$/.test(v.textContent.trim()))return;
   var n=t.textContent.trim(),u=/^(total )?st /i.test(n)?"pcs":/(^oa |outlet|klik misi$|^belum ada so|^potensi belum aktif|^sudah klik|^belum klik|^belum redeem|^peserta$|^sf )/i.test(n)&&!/^sf /i.test(n)&&!/pcs\)?$|target|rp/i.test(n.replace(/\(≥.*\)/,""))?"Outlet":"";
   if(u){var e=document.createElement("small");e.className="sat";e.textContent=" "+u;v.appendChild(e)}});
  [].forEach.call(document.querySelectorAll(".card h3"),function(h){if(h.textContent==="Siapa yang menggerakkan TAP tiap bulan")h.textContent="Kontribusi petugas per bulan"});
  [].forEach.call(document.querySelectorAll(".card .sub,.card p,.card li,.card div"),function(e){var n=e.lastChild;if(n&&n.nodeType===3&&n.data.indexOf("Yang kurang ada di tangan SF")>=0)n.data=n.data.replace("Yang kurang ada di tangan SF, lihat","Kekurangan ada pada stok SF, lihat")});
  [].forEach.call(document.querySelectorAll(".kpi>.k>.s"),function(s){var r=RESMI[s.textContent];if(r)s.textContent=r});
  [].forEach.call(document.querySelectorAll(".kpi>.k:not(.kx)"),function(k){
   var t=k.querySelector(".t"),v=k.querySelector(".v");if(!t||!v)return;
   k.classList.add("kx");
   k.setAttribute("data-i","📊");
   for(var i=0;i<IKON.length;i++)if(IKON[i][0].test(t.textContent)){k.setAttribute("data-i",IKON[i][1]);break}
   var s=k.querySelector(".s:not(.cmp)"),m=s&&/(^|[^\-−+\d,])(\d+(?:,\d+)?)%/.exec(s.textContent);
   if(m){var b=document.createElement("i");b.className="kb";b.innerHTML='<i style="width:'+Math.min(100,parseFloat(m[2].replace(",",".")))+'%"></i>';k.appendChild(b)}
  });
 }
 // Teks kartu/judul tetap satu baris: huruf dikecilkan seperlunya, kartu dilebarkan bila masih tidak muat
 function pas(){
  [].forEach.call(document.querySelectorAll(".kpi>*"),function(c){c.style.gridColumn=""});
  var E=[].slice.call(document.querySelectorAll(".kpi>.k>.t,.kpi>.k>.v,.kpi>.k>.s:not(.cmp),.seg button,.card h3"));
  E.forEach(function(e){e.style.fontSize="";e.style.whiteSpace="nowrap";if(e.parentNode.classList.contains("k"))e.parentNode.style.gridColumn=""});
  function lebih(e){return e.clientWidth&&e.scrollWidth>e.clientWidth+1}
  function kecil(e){e.style.fontSize="";var f=parseFloat(getComputedStyle(e).fontSize),m=Math.max(9.5,f*.74);while(lebih(e)&&f>m){f-=.5;e.style.fontSize=f+"px"}return!lebih(e)}
  E.forEach(function(e){if(!lebih(e)||kecil(e))return;var k=e.parentNode;
   if(k.classList.contains("k")){k.style.gridColumn="1/-1";[].forEach.call(k.children,function(c){if(E.indexOf(c)>=0)kecil(c)})}
   if(lebih(e))e.style.whiteSpace=""});
  // kartu yang sendirian di barisnya (HP) dilebarkan agar tidak ada ruang kosong
  if(innerWidth<900)[].forEach.call(document.querySelectorAll(".kpi"),function(g){var K=[].filter.call(g.children,function(c){return c.offsetWidth});
   K.forEach(function(c){if(c.offsetWidth<g.clientWidth*.7&&!K.some(function(d){return d!==c&&Math.abs(d.offsetTop-c.offsetTop)<8}))c.style.gridColumn="1/-1"})});
 }
 // huruf besar/kecil seragam di keterangan kartu
 function huruf(){
  [].forEach.call(document.querySelectorAll(".kpi>.k>.s"),function(s){
   var sat=s.parentNode.querySelector(".v>small.sat"),outlet=sat&&sat.textContent.trim()==="Outlet";
   var w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT),n,awal=true;
   while(n=w.nextNode()){var t=n.data.replace(/\boutlet\b/g,"Outlet").replace(/\bgap\b/g,"Gap");
    if(awal&&t.trim()){t=t.replace(/^(\s*)([a-z])/,function(m,a,c){return a+c.toUpperCase()});if(outlet)t=t.replace(/^(Target \d[\d.]*)(?= ·)/,"$1 Outlet");awal=false}
    if(outlet)t=t.replace(/(Gap [-−+]?\d[\d.]*)\s*$/,"$1 Outlet");
    if(t!==n.data)n.data=t}
  });
 }
 // daftar outlet di DIGIPOS: tandai agar di HP tampil sebagai kartu
 function kartu(){
  [].forEach.call(document.querySelectorAll("table.bi-t,table.cu-t,table.xd-t,table.so-t,.cvx table"),function(t){
   if(t.classList.contains("olk")||!t.rows[0])return;
   var lab=[].map.call(t.rows[0].cells,function(c){return c.textContent.replace(/[▲▼]/g,"").trim()});
   var no=lab[0]==="#",nm=lab.indexOf("Outlet");if(!(no&&nm===1)&&!(nm===0&&lab.length>2&&t.closest(".cvx")))return;
   var jml=lab.length-(no?2:1);t.classList.add("mcard","olk");t.style.setProperty("--n",jml>4?3:jml||1);
   [].forEach.call(t.rows,function(r,i){if(!i){r.classList.add("mh");return}
    [].forEach.call(r.cells,function(c,j){if(c.colSpan>1)return;c.setAttribute("data-l",lab[j]||"");if(no&&!j)c.classList.add("no");if(j===nm)c.classList.add("nm")})});
  });
 }
 // tabel ringkas yang sedikit lebih lebar dari layar: huruf & jarak dirapatkan sampai muat
 function pasTabel(){
  [].forEach.call(document.querySelectorAll("table"),function(t){
   /* tinggi dikunci selama diukur, supaya halaman tidak loncat ke atas */
   var bx=t.parentElement,mh=bx.style.minHeight;bx.style.minHeight=bx.offsetHeight+"px";
   try{
   t.classList.remove("rapat","lipat");
   if(innerWidth>=900||!t.offsetWidth||!t.rows[0]||t.rows[0].cells.length>9||t.classList.contains("mcard"))return;
   var w=t.parentElement,cs=getComputedStyle(w),muat=w.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)+1;
   if(t.scrollWidth<=muat)return;
   t.classList.add("rapat");
   for(var l=0;l<2;l++){for(var f=12.5;f>=10;f-=.5){t.style.setProperty("--fz",f+"px");if(t.scrollWidth<=muat)return}t.classList.add("lipat")}
   t.classList.remove("rapat","lipat"); // terlalu lebar: biarkan bisa digeser
   }finally{bx.style.minHeight=mh}
  });
 }
 var tunggu=0;function jalan(){if(!tunggu)tunggu=requestAnimationFrame(function(){tunggu=0;rapikan();hias();huruf();kartu();pas();pasTabel()})}
 new MutationObserver(jalan).observe(document.body,{childList:true,subtree:true});
 new MutationObserver(jalan).observe(document.documentElement,{attributes:true,attributeFilter:["data-skin","data-theme"]});
 window.addEventListener("resize",jalan);document.addEventListener("click",function(){setTimeout(jalan,0)});
 if(document.fonts)document.fonts.ready.then(jalan);
 rapikan();hias();huruf();kartu();pas();pasTabel();
})();
