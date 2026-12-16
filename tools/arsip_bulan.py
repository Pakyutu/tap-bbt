#!/usr/bin/env python3
"""Arsip data bulanan -> arsip/YYYY-MM/{digipos,penjualan,cekst}.json + arsip/index.json.
Aplikasi (arsip.js) memuat arsip itu menggantikan data terkini lewat pilihan Bulan di header, jadi bulan lama
bisa dibuka lagi dengan semua tab (MoM bulan itu vs bulan sebelumnya ikut data arsip).
Pakai:
  python3 tools/arsip_bulan.py 2026-11 "Nov 2026" "30 Nov" --ref 11b531e [--ref-pj 0da9613]   # dari riwayat git
  python3 tools/arsip_bulan.py 2026-12 "Des 2026" "31 Des"                                     # dari file sekarang
  python3 tools/arsip_bulan.py --auto                                                          # arsipkan bulan data yang sudah lewat (dipanggil bot sebelum update)"""
import os,sys,re,json,subprocess,datetime
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
SPEC={
 'digipos':[('digipos.html',['D']),('data-tap.js',['TAPD']),('digipos-x.js',['RV','RX','RVT','RXT']),('digipos-cvm.js',['CV']),
            ('digipos-site.js',['SITE']),('digipos-xd.js',['XD']),('digipos-sso.js',['CSO']),('digipos-cuan.js',['CU']),
            ('digipos-hq.js',['HQ']),('digipos-tj.js',['TJ'])],
 'penjualan':[('penjualan.html',['D']),('data-tap-pj.js',['TAPJ']),('data-tap-mx.js',['TAPMX']),('penjualan-x.js',['X']),('penjualan-fund.js',['FUND']),('data-tap-tg.js',['TGD'])],
 'cekst':[('cekst-data.js',['CK']),('wl-tap.js',['WLT'])],
}
BL=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
def baca(f,ref):
    if ref:
        r=subprocess.run(['git','show',f'{ref}:{f}'],cwd=R,capture_output=True,text=True)
        return r.stdout if r.returncode==0 else None
    p=os.path.join(R,f);return open(p).read() if os.path.exists(p) else None
def ambil(t,n):
    m=re.search(r'(?:^|[\n;])\s*(?:const |let |var |window\.)'+n+r'\s*=\s*',t)
    if not m:return None
    return json.JSONDecoder().raw_decode(t[m.end():])[0]
def bangun(grup,ref):
    out={}
    for f,ns in SPEC[grup]:
        t=baca(f,ref)
        if t is None:continue
        for n in ns:
            try:o=ambil(t,n)
            except ValueError:o=None
            if o is not None:out[n]=o
    return out
def simpan(bln,label,dcut,ref=None,ref_pj=None):
    d=os.path.join(R,'arsip',bln);os.makedirs(d,exist_ok=True);tot=0
    for g in SPEC:
        o=bangun(g,ref_pj if (g=='penjualan' and ref_pj) else ref)
        if not o:continue
        s=json.dumps(o,ensure_ascii=False,separators=(',',':'))
        open(os.path.join(d,g+'.json'),'w').write(s);tot+=len(s)
    ip=os.path.join(R,'arsip','index.json')
    idx=json.load(open(ip)) if os.path.exists(ip) else []
    idx=[x for x in idx if x['b']!=bln]+[{'b':bln,'l':label,'d':dcut}]
    idx.sort(key=lambda x:x['b'],reverse=True)
    json.dump(idx,open(ip,'w'),ensure_ascii=False,separators=(',',':'))
    return tot
def bulan_data():
    """Bulan data yang sedang ada di aplikasi (dari D.VER digipos.html: YYYY-MM-DD-hhmm)."""
    t=open(os.path.join(R,'digipos.html')).read()
    m=re.search(r'"VER":"(\d{4}-\d{2})-\d{2}',t);return m.group(1) if m else None
def auto(hari_ini=None):
    """Kalau bulan data sudah lewat dan belum diarsipkan -> arsipkan dari file sekarang. Mengembalikan bln atau None."""
    b=bulan_data();h=hari_ini or datetime.date.today()
    if not b or b>=f'{h.year}-{h.month:02d}':return None
    if os.path.exists(os.path.join(R,'arsip',b,'digipos.json')):return None
    y,m=int(b[:4]),int(b[5:]);akhir=(datetime.date(y+(m==12),m%12+1,1)-datetime.timedelta(days=1)).day
    simpan(b,f'{BL[m-1]} {y}',f'{akhir} {BL[m-1]}');return b
def main(argv):
    a=[x for x in argv[1:]]
    if a[:1]==['--auto']:
        b=auto();print(f'✅ arsip {b}' if b else '➖ tidak ada bulan yang perlu diarsipkan');return
    ref=ref_pj=None
    for k in('--ref','--ref-pj'):
        if k in a:
            i=a.index(k);v=a[i+1];del a[i:i+2]
            if k=='--ref':ref=v
            else:ref_pj=v
    if len(a)<3:sys.exit(__doc__)
    n=simpan(a[0],a[1],a[2],ref,ref_pj);print(f'✅ arsip {a[0]}: {n/1e6:.2f} MB')
if __name__=='__main__':main(sys.argv)
