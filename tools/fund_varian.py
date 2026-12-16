# Pecahan varian penjualan per outlet dari SURYA "RS FUNDAMENTAL" (/surya/detail-outlet, tombol Rincian ST PV & ST SA).
# "ST" di menu itu = penjualan ke outlet (bukan ST Digipos). Rincian: PV Reguler / PV By.U, SA Simpati / SA By.U,
# tiap-tiap FM1 (bulan lalu penuh), M1 (bulan lalu periode sama), MTD (bulan ini). Semua TAP, kunci per ID outlet.
#   python3 tools/fund_varian.py <fund.json> [--out penjualan-fund.js] [--dry]
# fund.json (dibuat robot): {"tgl":"YYYY-MM-DD","h0":[judul baris-1 tabel],"rows":[[sel teks per baris data]]}
# Keluar: 0 = ditulis, 3 = tidak diubah (cutoff lebih lama dari data yang ada), selain itu = gagal (pesan di stderr).
import sys,json,re,os
WANT=[('PV Reguler','ST PV Reguler'),('PV By.U','ST PV by.U'),('SA Simpati','ST SA Simpati'),('SA By.U','ST SA by.U')]
TOTAL={'PV':'ST PV Tutup','SA':'ST SA Tutup'}
def num(x):
    x=str(x).strip().replace(',','')  # halaman SURYA memakai pemisah ribuan koma (1,374)
    if x in('','–','-'):return 0
    try:return int(float(x))
    except ValueError:return 0
def kolom(h0):
    """posisi awal tiap kelompok (5 sel: FM1,M1,MTD,Gap,%MoM) dari baris judul-1"""
    if 'REG' not in h0:raise SystemExit('⛔ judul tabel Fundamental berubah (kolom REG tidak ada)')
    pos=h0.index('REG')+1;P={}
    for nm in h0[pos:]:
        if nm in('CVM',):break
        P[nm]=pos;pos+=5
    need=[w for _,w in WANT]+list(TOTAL.values())
    for w in need:
        if w not in P:raise SystemExit(f'⛔ kelompok kolom "{w}" tidak ada di Fundamental (rincian tidak terbuka?)')
    return P
def olah(js):
    P=kolom(js['h0']);o={};salah=0;n=0
    for r in js['rows']:
        i=str(r[1]).strip() if len(r)>1 else ''
        if not re.fullmatch(r'\d{8,}',i):continue
        n+=1
        if len(r)<max(P.values())+5:raise SystemExit(f'⛔ baris outlet {i} terlalu pendek ({len(r)} sel)')
        v=[];
        for _,w in WANT:v+=[num(r[P[w]+k]) for k in range(3)]
        # pecahan harus sama dengan total ("Tutup"): PV Reguler+By.U, SA Simpati+By.U
        for fam,a,b in(('PV',0,3),('SA',6,9)):
            t=[num(r[P[TOTAL[fam]]+k]) for k in range(3)]
            if [v[a+k]+v[b+k] for k in range(3)]!=t:salah+=1;break
        if any(v):o[i]=v
    if n<800:raise SystemExit(f'⛔ hanya {n} outlet terbaca dari Fundamental (kurang dari 800)')
    if salah>0.05*n:raise SystemExit(f'⛔ pecahan tidak cocok dengan total di {salah} dari {n} outlet (struktur kolom berubah?)')
    return o,n,salah
def lama(path):
    try:
        s=open(path,encoding='utf-8').read();return json.loads(s[s.index('window.FUND=')+12:s.rindex(';')])
    except Exception:return None
def main(argv):
    a=argv[1:];dry='--dry' in a;out='penjualan-fund.js'
    if '--out' in a:out=a[a.index('--out')+1]
    js=json.load(open(a[0],encoding='utf-8'));tgl=js['tgl']
    o,n,salah=olah(js)
    L=lama(out)
    if L and L.get('tgl','')>tgl and L['tgl'][:7]==tgl[:7]:print(f'cutoff {tgl} lebih lama dari data ({L["tgl"]}), tidak diubah');return 3
    d={'tgl':tgl,'c':int(tgl[8:10]),'bln':tgl[:7],'k':[k for k,_ in WANT],'o':o}
    tot=[sum(v[i] for v in o.values()) for i in range(12)]
    print(f'{n} outlet terbaca, {len(o)} punya penjualan, cutoff {tgl}, pecahan≠total di {salah} outlet')
    print('Total [Reguler PV, By.U PV, Simpati SA, By.U SA] FM1/M1/MTD:',[tot[i:i+3] for i in range(0,12,3)])
    if dry:return 0
    open(out,'w',encoding='utf-8').write('// Pecahan varian penjualan per outlet (SURYA RS Fundamental, rincian ST). Dibuat tools/fund_varian.py\nwindow.FUND='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n')
    return 0
if __name__=='__main__':sys.exit(main(sys.argv))
