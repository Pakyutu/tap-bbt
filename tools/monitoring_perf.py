#!/usr/bin/env python3
"""File Monitoring Performance Region SUMBAGTENG (sheet SITE LEVEL) lewat bot / Sinkron Drive.
Tanggal data diambil dari baris "Data Update" di file (bukan tanggal kirim).
- data lebih baru dari yang tayang  -> site_rev.py (Revenue per site, tab Site) + site_perf.py (halaman Performa Site); cetak TGL_DATA untuk status
- tanggal sama                       -> tetap diproses (bot menyimpulkan "tidak ada perubahan" bila hasil sama)
- bulan yang sudah lewat             -> arsip siteperf-YYYY-MM.js (pilihan Bulan di Performa Site); data terbaru & status tidak disentuh
- lebih lama di bulan yang sama      -> ditolak (kode 3)
Pakai: python3 tools/monitoring_perf.py <file.xlsx>"""
import sys,os,re,json,datetime,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
BL=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
EN={'jan':1,'feb':2,'mar':3,'apr':4,'may':5,'mei':5,'jun':6,'jul':7,'aug':8,'agu':8,'sep':9,'oct':10,'okt':10,'nov':11,'dec':12,'des':12}
def tgl_file(p):
    import openpyxl
    ws=openpyxl.load_workbook(p,read_only=True,data_only=True)['SITE LEVEL']
    for r in ws.iter_rows(min_row=1,max_row=8,values_only=True):
        if r and str(r[0] or '').strip()=='Data Update':
            v=[x for x in r[1:] if x not in(None,'')]
            m=re.match(r"([A-Za-z]{3})\w*'?(\d{2})?",str(v[1]).strip()) if len(v)>1 else None
            if m and isinstance(v[0],(int,float)):
                return datetime.date(2000+int(m.group(2) or 26),EN[m.group(1).lower()],int(v[0]))
    raise SystemExit('❌ Monitoring Performance: baris "Data Update" tidak terbaca di sheet SITE LEVEL')
def status_d(nama):
    j=json.load(open(os.path.join(R,'status.json')))
    it=next((x for x in j['items'] if x['n']==nama),None);return it['d'] if it else ''
def arsip(p,d):
    ym=f'{d.year}-{d.month:02d}';f=f'siteperf-{ym}.js'
    subprocess.run([sys.executable,os.path.join(R,'tools','site_perf.py'),p,'--out',os.path.join(R,f)],check=True,cwd=R)
    h=os.path.join(R,'siteperf.html');s=open(h).read();m=re.search(r'window\.SPB=(\[.*?\]);',s)
    L=json.loads(m.group(1))
    if not any(x[0]==ym for x in L):
        L.append([ym,f'{BL[d.month-1]} {d.year}']);L=[L[0]]+sorted(L[1:],key=lambda x:x[0],reverse=True)
        s=s.replace(m.group(0),'window.SPB='+json.dumps(L,ensure_ascii=False,separators=(',',':'))+';');open(h,'w').write(s)
    w=os.path.join(R,'sw.js');t=open(w).read()
    if f'"{f}"' not in t:open(w,'w').write(t.replace('"siteperf-data.js"',f'"siteperf-data.js","{f}"',1))
    print(f'📦 Performa Site {BL[d.month-1]} {d.year} disimpan sebagai arsip (pilihan Bulan di halaman Performa Site). Data terbaru tidak diubah.')
    print('STATUS_TAHAN')
def main(argv):
    if len(argv)<2:sys.exit('Pakai: monitoring_perf.py <file.xlsx>')
    p=argv[1];d=tgl_file(p);iso=d.isoformat();lab=f'{d.day} {BL[d.month-1]}'
    ref=status_d('Performa Site (semua metrik)') or status_d('Site ID & performa site')
    if ref and iso<ref:
        if iso[:7]<ref[:7]:arsip(p,d);return
        print(f'➖ Monitoring Performance data s/d {lab} lebih lama dari yang tayang ({ref}); tidak dimasukkan.');sys.exit(3)
    subprocess.run([sys.executable,os.path.join(R,'tools','site_rev.py'),p,lab],check=True,cwd=R)
    subprocess.run([sys.executable,os.path.join(R,'tools','site_perf.py'),p,lab],check=True,cwd=R)
    print(f'TGL_DATA {iso} {lab}')
if __name__=='__main__':main(sys.argv)
