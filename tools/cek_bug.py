#!/usr/bin/env python3
"""Pencari bug tampilan: buka semua halaman & tab di ukuran laptop dan HP.
Hanya melapor, tidak mengubah apa pun. Keluar 1 kalau ada temuan."""
import functools, http.server, os, sys, threading

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HAL = ['index', 'digipos', 'penjualan', 'report-action', 'validasi-st', 'cekst', 'wl-tap', 'wl', 'laporan',
       'siteperf', 'stokoutlet', 'kalkulator', 'support', 'backup']
UKURAN = (('laptop', 1280, 700), ('HP', 390, 800))

CEK = r"""()=>{const o=[];const W=innerWidth;
if(document.documentElement.scrollWidth>W+4)o.push('halaman melebar ke samping');
const t=document.body.innerText,m=t.match(/(^|[\s:(])(undefined|NaN|\[object Object\])($|[\s%),.])/);
if(m)o.push('tulisan "'+m[2]+'" tampil');
if(t.trim().length<30)o.push('halaman kosong');
if([...document.querySelectorAll('details:not([open])>:not(summary)')].some(e=>e.checkVisibility&&e.checkVisibility()&&e.getBoundingClientRect().height>0&&[...e.querySelectorAll('th')].some(h=>getComputedStyle(h).position==='sticky')))o.push('judul tabel muncul dari daftar tertutup');
return o}"""

TIMPA = r"""()=>{const top=document.querySelector('.top');if(!top)return false;const b=top.getBoundingClientRect().bottom;
return [...document.querySelectorAll('th')].some(h=>{const r=h.getBoundingClientRect();
if(!r.height||r.top>=b||r.bottom<=0||r.left<0||r.left+5>innerWidth||top.contains(h))return false;
const y=Math.max(r.top+r.height/2,1);return y<b&&document.elementFromPoint(r.left+5,y)===h})}"""


def periksa(pg, temuan, tempat):
    for x in pg.evaluate(CEK):
        temuan.add(f'{tempat}: {x}')
    for y in (300, 600, 900, 1500):
        pg.evaluate(f'scrollTo(0,{y})')
        pg.wait_for_timeout(60)
        if pg.evaluate(TIMPA):
            temuan.add(f'{tempat}: judul tabel menimpa header/menu')
            break
    pg.evaluate('scrollTo(0,0)')


def main(argv):
    from playwright.sync_api import sync_playwright

    class Diam(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Diam, directory=AKAR))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_port}/'
    temuan = set()
    with sync_playwright() as p:
        br = p.chromium.launch()
        for nama, w, h in UKURAN:
            for hal in HAL:
                if not os.path.exists(os.path.join(AKAR, hal + '.html')):
                    continue
                ctx = br.new_context(viewport={'width': w, 'height': h}, service_workers='block')
                pg = ctx.new_page()
                tempat = [f'{hal} ({nama})']
                pg.on('pageerror', lambda e: temuan.add(f'{tempat[0]}: error skrip: {str(e)[:120]}'))
                try:
                    pg.goto(url + hal + '.html', timeout=30000)
                    pg.wait_for_timeout(1500)
                    periksa(pg, temuan, tempat[0])
                    tabs = pg.eval_on_selector_all('#tabs button[data-t]', 'a=>a.map(b=>b.dataset.t)')
                    for tab in tabs:
                        tempat[0] = f'{hal} > {tab} ({nama})'
                        pg.evaluate('t=>document.querySelector(`#tabs [data-t="${t}"]`)?.click()', tab)
                        pg.wait_for_timeout(350)
                        periksa(pg, temuan, tempat[0])
                except Exception as e:
                    temuan.add(f'{tempat[0]}: gagal dibuka: {str(e).splitlines()[0][:120]}')
                ctx.close()
        br.close()
    srv.shutdown()
    if not temuan:
        print('Tidak ada bug ditemukan.')
        return 0
    print(f'{len(temuan)} temuan:')
    for t in sorted(temuan):
        print('-', t)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
