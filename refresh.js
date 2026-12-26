// Tombol Refresh: unduh semua file versi terbaru dulu, baru muat ulang. Dipakai Beranda & menu kiri (nav.js).
(function(){if(window.perbarui)return;
var st=document.createElement("style");st.textContent="#rfsmsg{white-space:nowrap;position:fixed;left:50%;transform:translateX(-50%);top:calc(14px + env(safe-area-inset-top));z-index:99999;padding:9px 16px;border-radius:999px;background:#0f8a52;color:#fff;font:600 13px system-ui;box-shadow:0 4px 14px rgba(0,0,0,.3)}\n#upd{position:fixed;inset:0;z-index:100000;display:grid;place-items:center;padding:20px;background:rgba(0,0,0,.6)}\n#upd .jd{width:min(320px,100%);background:#fff;color:#111;border-radius:18px;overflow:hidden;font:600 14px system-ui,sans-serif;text-align:center}\n#upd .tb{display:none;text-align:left}#upd .isi{padding:22px 20px}\n#upd .ik img{width:64px;height:64px;border-radius:14px;animation:updd 1.1s ease-in-out infinite}\n@keyframes updd{50%{transform:scale(1.12)}}\n#upd b{display:block;margin:12px 0;min-height:36px}\n#upd .bar{height:16px;background:#e5e5e5;border-radius:99px;overflow:hidden;text-align:left}\n#upd .bar i{display:block;height:100%;width:0;background:#e4002b;transition:width .25s}\n#upd small{display:block;margin-top:8px}#upd button{margin-top:12px;padding:8px 22px;cursor:pointer}\nhtml[data-skin=\"w95\"] #upd .jd{background:#c0c0c0;border-radius:0;box-shadow:inset -1px -1px #000,inset 1px 1px #fff,inset -2px -2px #808080,inset 2px 2px #dfdfdf;padding:3px;font-family:Tahoma,Arial,sans-serif;font-size:13px}\nhtml[data-skin=\"w95\"] #upd .tb{display:block;background:linear-gradient(90deg,#000080,#1084d0);color:#fff;padding:4px 8px}\nhtml[data-skin=\"w95\"] #upd .bar{background:#fff;border-radius:0;padding:3px;height:22px;box-shadow:inset 1px 1px #808080,inset -1px -1px #fff}\nhtml[data-skin=\"w95\"] #upd .bar i{background:repeating-linear-gradient(90deg,#000080 0 10px,#fff 10px 12px)}\nhtml[data-skin=\"neo\"] #upd .jd{border:3px solid #111;box-shadow:7px 7px 0 #111;background:#fff4dc}\nhtml[data-skin=\"neo\"] #upd .bar{border:2.5px solid #111;background:#fff;height:20px}";document.head.appendChild(st);
function msg(t){var m=document.createElement("div");m.id="rfsmsg";m.textContent=t;document.body.appendChild(m);setTimeout(function(){m.remove()},3500)}
try{var f=sessionStorage.getItem("rfs");if(f){sessionStorage.removeItem("rfs");msg(localStorage.getItem("segar")?"✓ Sudah diperbarui ("+f+")":"Dimuat ulang ("+f+"), belum bisa dipastikan paling baru")}}catch(e){}
function layar(){var o=document.createElement("div");o.id="upd";
 o.innerHTML='<div class="jd"><div class="tb">RADAR Update</div><div class="isi"><div class="ik"><img src="icon-192.png?v=3" alt=""></div><b id="updt">Menghubungi server…</b><div class="bar"><i id="updb"></i></div><small id="updp">0%</small><button id="updx" type="button" hidden>Tutup</button></div></div>';
 document.body.appendChild(o);return o}
function set(t,p){document.getElementById("updt").textContent=t;document.getElementById("updb").style.width=p+"%";document.getElementById("updp").textContent=p+"%"}
async function ambil(u){for(var k=1;;k++){try{return await sekali(u)}catch(e){if(k>=3)throw e;await new Promise(function(r){setTimeout(r,800*k)})}}}
function sekali(u){var c=new AbortController(),t=setTimeout(function(){c.abort()},45000);
 return fetch(u,{cache:"reload",signal:c.signal}).then(async function(r){var isi=await r.blob();clearTimeout(t);return r.ok?new Response(isi,{status:r.status,headers:r.headers}):null})}
window.perbarui=async function(){if(document.getElementById("upd"))return;var o=layar(),kunci=null;
 try{
  var nomor=function(t){var m=/const V = "tap-bbt-v(\d+)"/.exec(t);return m?+m[1]:0};
  // versi terbaru menurut GitHub (sumber asli); server aplikasi bisa telat 1-2 menit
  var target=0;try{var g=await fetch("https://api.github.com/repos/Pakyutu/tap-bbt/contents/sw.js?ref=main",{cache:"reload",headers:{Accept:"application/vnd.github.raw+json"}});if(g.ok)target=nomor(await g.text())}catch(e){}
  var sw="",mulai=Date.now();
  for(;;){sw=await (await ambil("sw.js?t="+Date.now())).text();if(nomor(sw)>=target)break;
   if(Date.now()-mulai>240000){set("Server belum selesai menyiapkan versi baru. Coba lagi beberapa menit lagi.",0);var y=document.getElementById("updx");y.hidden=false;y.onclick=function(){o.remove()};return}
   set("Menunggu server menyiapkan versi baru…",5);await new Promise(function(r){setTimeout(r,5000)})}
  var V=/const V = "([^"]+)"/.exec(sw)[1],daftar=/const SHELL = \[([\s\S]*?)\];/.exec(sw)[1].match(/"[^"]*"/g).map(function(x){return x.slice(1,-1)});
  var lokal=daftar.filter(function(u){return !/^https?:/.test(u)}).concat("status.json"),luar=daftar.filter(function(u){return /^https?:/.test(u)});
  // semua file diunduh dulu; tampilan lama tidak disentuh sampai semuanya lengkap
  var hasil=[],n=0,i=0,gagal=false;
  await Promise.all([0,1,2,3,4,5].map(async function(){while(i<lokal.length&&!gagal){var u=lokal[i++];try{var r=await ambil(u+"?v="+V);if(r)hasil.push([u,r])}catch(e){gagal=true;return}
    n++;set("Mengunduh data terbaru… "+n+"/"+lokal.length,Math.round(n/lokal.length*92))}}));
  if(gagal)throw 0;
  set("Memasang pembaruan…",95);
  if(window.caches){var c=await caches.open(V);for(var h of hasil)await c.put(h[0],h[1]);
   for(var u of luar){var lama=await caches.match(u);if(lama)await c.put(u,lama)}
   for(var k of await caches.keys())if(k!==V)await caches.delete(k)}
  if(navigator.serviceWorker){var reg=await navigator.serviceWorker.getRegistration();if(reg){await reg.update().catch(function(){});
    for(var j=0;j<40&&(reg.installing||reg.waiting);j++)await new Promise(function(r){setTimeout(r,250)})}}
  set("Selesai! Membuka tampilan baru…",100);
  try{if(target)localStorage.setItem("segar",String(Date.now()));else localStorage.removeItem("segar")}catch(e){}
  try{sessionStorage.setItem("rfs",V.replace("tap-bbt-",""))}catch(e){}
  setTimeout(function(){location.reload()},900)
 }catch(e){set("Gagal: internet putus atau lambat. Tampilan lama tetap dipakai.",0);var x=document.getElementById("updx");x.hidden=false;x.onclick=function(){o.remove()}}}})();
