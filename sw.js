const V = "tap-bbt-v1265";
const SAME = self.location.origin;
const SHELL = [
 "./", "index.html", "digipos.html", "penjualan.html", "wl.html","kalkulator.html","backup.html","support.html","cekst.html","cekst-data.js","laporan.html","laporan-data.js","stokoutlet.html","report-action.html","validasi-st.html","refresh.js","kirim-sf.js","stokoutlet-data.js","siteperf.html","siteperf-data.js","siteperf-ol.js","nama-site.js","siteperf-2026-09.js","siteperf-2026-10.js","wl-tap.html","wl-tap.js","c128.js", "manifest.json",
 "icon-192.png", "icon-512.png", "logo-rohil.svg", "nav.js","tap-aktif.js","excel-gaya.js", "sortth.js", "fold.js", "arsip.js", "arsip/index.json", "penjualan-x.js","penjualan-fund.js","penjualan-tgt.js","penjualan-tg.js","data-tap-tg.js", "digipos-cvm.js", "digipos-kunj.js","digipos-site.js","digipos-xd.js","digipos-sso.js","digipos-nav.js","digipos-oa.js","digipos-cuan.js","digipos-bio.js","digipos-rby.js","digipos-ngrs.js","ngrs-data.js","digipos-hq.js","top100.js","kategori-outlet.js","digipos-hqtab.js","digipos-pfso.js","digipos-pfstab.js","digipos-pastel.js","digipos-tj.js","report-action-data.js", "digipos-simple.js","digipos-bc.js","qr.js","digipos-so.js","status.json","ui.css","tabgroup.js","favicon.svg","favicon.ico","icon-maskable-192.png","logo-symbol.svg","logo-h.svg","logo-h-dark.svg", "digipos-x.js","data-tap.js","data-tap-pj.js","data-tap-mx.js", "icon-maskable.png",
 "html2canvas-pro.min.js",
 "https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js",
 "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap",
 "https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap"
];
self.addEventListener("install", e => {
 e.waitUntil((async () => {
 const c = await caches.open(V);
 await Promise.all(SHELL.map(async u => {
 if (await c.match(u)) return; // sudah diunduh tombol 🔄
      const sameOrigin = u.startsWith(SAME) || !u.startsWith("http");
 return fetch(u, { mode: sameOrigin ? "same-origin" : "no-cors", cache: "reload" })
 .then(r => { if (r.ok || r.type === "opaque") return c.put(u, r); })
 .catch(() => {});
 }));
 self.skipWaiting();
 })());
});
self.addEventListener("activate", e => {
 e.waitUntil((async () => {
 for (const k of await caches.keys()) if (k !== V) await caches.delete(k);
 await self.clients.claim();
 })());
});
self.addEventListener("fetch", e => {
 const req = e.request;
 if (req.method !== "GET") return;
  if (req.cache === "reload" && req.mode !== "navigate") return; // tombol 🔄: langsung ke server
 const isPage = req.mode === "navigate" || req.url.startsWith(SAME);
 if (isPage) {
 e.respondWith((async () => {
 const cached = await caches.match(req, { ignoreSearch: true });
 const net = fetch(req, { cache: "no-store" }).then(async r => {
 if (r.ok) (await caches.open(V)).put(req, r.clone());
 return r;
 });
 if (!cached) {
 try { return await net; } catch { return (await caches.match("index.html")) || Response.error(); }
 }
 net.catch(() => {});
 try {
 return await Promise.race([net, new Promise((_, no) => setTimeout(no, 4000))]);
 } catch { return cached; }
 })());
 return;
 }
 e.respondWith((async () => {
 const hit = await caches.match(req);
 if (hit) return hit;
 try {
 const r = await fetch(req);
 if (r.ok || r.type === "opaque") (await caches.open(V)).put(req, r.clone());
 return r;
 } catch {
 return Response.error();
 }
 })());
});
// Isi notifikasi: data apa yang baru masuk. Dibandingkan langsung dari GitHub (2 versi terakhir status.json),
// karena server aplikasi bisa telat 1-2 menit setelah notifikasi dikirim.
const GH = "https://api.github.com/repos/Pakyutu/tap-bbt/";
async function statusVer(sha) {
 const r = await fetch(GH + "contents/status.json?ref=" + sha, { cache: "no-store", headers: { Accept: "application/vnd.github.raw+json" } });
 if (!r.ok) throw 0;
 return (await r.json()).items || [];
}
async function dataBaru() {
 const r = await fetch(GH + "commits?path=status.json&per_page=2", { cache: "no-store" });
 if (!r.ok) throw 0;
 const c = await r.json();
 if (c.length < 2) throw 0;
 const [baru, lama] = await Promise.all([statusVer(c[0].sha), statusVer(c[1].sha)]);
 const sama = x => lama.some(y => y.n === x.n && y.d === x.d && y.c === x.c && y.j === x.j);
 return baru.filter(x => !sama(x));
}
function isi(it) {
 if (!it.length) throw 0;
 const mx = it.reduce((m, x) => x.d > m ? x.d : m, ""), tg = new Date(mx + "T00:00:00"), nm = it.map(x => x.n);
 return nm.slice(0, 4).join(", ") + (nm.length > 4 ? " +" + (nm.length - 4) : "") + " · data s/d " + tg.getDate() + "/" + (tg.getMonth() + 1);
}
self.addEventListener("push", e => {
 e.waitUntil((async () => {
 let body = "Buka aplikasi untuk melihat.";
 try { body = isi(await dataBaru()); }
 catch {
 try { // cadangan: cara lama, data dengan tanggal terbaru
 const j = await (await fetch("status.json", { cache: "no-store" })).json();
 const mx = j.items.reduce((m, x) => x.d > m ? x.d : m, "");
 body = isi(j.items.filter(x => x.d === mx));
 } catch {}
 }
 await self.registration.showNotification("RADAR · Data baru masuk", { body, icon: "icon-192.png", badge: "icon-192.png", tag: "data-baru", renotify: true });
 })());
});
self.addEventListener("notificationclick", e => {
 e.notification.close();
 e.waitUntil((async () => {
 const L = await clients.matchAll({ type: "window", includeUncontrolled: true });
 if (L.length) return L[0].focus();
 return clients.openWindow("./");
 })());
});
