#!/usr/bin/env python3
"""Program per outlet dari SURYA Detail Outlet (semua TAP) -> CV di digipos-cvm.js:
CVM, Super Seru, Comsak, Hot Promo, Biometrik, Renewal By.U masing-masing [FM1, M1, MTD].
Pakai: python3 tools/detail_outlet.py <baris.json> <hari_cutoff> ; baris.json = hasil ekstrak tabel Detail Outlet
(tiap baris: id,nama,kec,sf,tap,pjp,kategori, lalu blok 5 kolom: ST SA, ST PV, CVM, Super Seru, Comsak, Hot Promo, Renewal BYU, Biometrik, 6 kolom Titip Jual)."""
import json,sys,datetime
COL=[('CVM',17),('Super Seru',22),('Comsak',27),('Hot Promo',32),('Biometrik',42),('Renewal By.U',37)]  # posisi default (ekstrak browser)
TJC=47  # kolom awal Titip Jual (6 kolom) default
# header xlsx SURYA -> nama program (posisi dicari dari header, karena urutan kolom export bisa bergeser)
HDR=[('CVM','CVM FM1'),('Super Seru','Super Seru FM1'),('Comsak','Comsak FM1'),('Hot Promo','Hot Promo FM1'),('Biometrik','Biometrik FM1'),('Renewal By.U','Renewal BYU FM1')]
def n(x):return int(str(x).replace(',','')) if str(x) not in('–','') else 0
def program(R,CV):
    G=[g for g,_ in COL];old=CV['g']
    V={}
    for r in R:V[r[0]]=[[n(r[c]),n(r[c+1]),n(r[c+2])] for _,c in COL]
    for k,v in CV['v'].items():  # outlet lama yang tidak ada di SURYA: pertahankan, lengkapi kolom baru
        if k not in V:V[k]=[v[old.index(g)] if g in old and old.index(g)<len(v) else [0,0,0] for g in G]
    return G,V
def titip(R):  # SA Simpati, SA By.U, SA All, PV Reg, PV By.U, PV All
    return {r[0]:[n(x) for x in r[TJC:TJC+6]] for r in R if any(n(x) for x in r[TJC:TJC+6])}
def sel(v):
    """Sel xlsx -> teks seperti hasil ekstrak browser (kosong = '–', angka bulat tanpa .0)."""
    if v is None:return '–'
    if isinstance(v,float) and v.is_integer():v=int(v)
    return str(v)
def baca(path):
    """baris.json (ekstrak browser) atau export xlsx SURYA (sheet "Detail Outlet", header di baris 1)."""
    if path.lower().endswith('.xlsx'):
        import openpyxl
        wb=openpyxl.load_workbook(path,read_only=True,data_only=True)
        it=wb['Detail Outlet'].iter_rows(values_only=True);h=next(it)
        global COL,TJC
        if h[0]!='ID Outlet' or 'Titip Jual SA SIMPATI' not in h or any(x not in h for _,x in HDR):
            sys.exit('format Detail Outlet tidak dikenal (kolom berubah?)')
        COL=[(g,h.index(x)) for g,x in HDR];TJC=h.index('Titip Jual SA SIMPATI')
        return [[sel(v) for v in r] for r in it if r and r[0] is not None]
    return json.load(open(path))
def kosong(R,c):
    """Kolom program kosong total (FM1+M1+MTD = 0 di semua outlet) = export rusak/belum terisi, bukan data 0."""
    return sum(n(r[c])+n(r[c+1])+n(r[c+2]) for r in R)==0
def tahan_kosong(R,CV,V):
    """Program yang kolomnya kosong total tidak menimpa data lama. Kembalikan daftar program yang ditahan."""
    og,oV=CV['g'],CV['v'];tahan=[]
    for gi,(g,c) in enumerate(COL):
        if not kosong(R,c) or g not in og:continue
        j=og.index(g)
        if not any(len(v)>j and v[j]!=[0,0,0] for v in oV.values()):continue
        tahan.append(g)
        for k,v in V.items():
            o=oV.get(k);v[gi]=o[j] if o and len(o)>j else [0,0,0]
    return tahan
def sama_dengan_lama(CV,V,tahan):
    """True bila total MTD semua program yang terisi sama persis dengan data lama (data SURYA belum bertambah)."""
    og,oV=CV['g'],CV['v'];cek=[(gi,og.index(g)) for gi,(g,_) in enumerate(COL) if g not in tahan and g in og]
    if not cek:return False
    return all(sum(v[gi][2] for v in V.values())==sum(v[j][2] for v in oV.values() if len(v)>j) for gi,j in cek)
def nov_tutup(R,d,p,t,i,e,CV):
    """Export bulan baru (kolom FM1 = Nov full, MTD = Des): Okt full TIDAK disentuh (tetap dari aplikasi); Okt periode sama := Okt full;
    Nov := FM1 file (cutoff d). Program yang tidak ada di file (Internet Sakti, Digital) tetap, labelnya mengikuti tanggal lama."""
    G=CV['g'];V=CV['v'];old_d=CV['d'];dd=CV.get('dd') or {};upd=set()
    for g,_ in COL:
        if g not in G:sys.exit('program tidak ada di data: '+g)
    for r in R:
        o=V.setdefault(r[0],[[0,0,0] for _ in G])
        for g,c in COL:
            gi=G.index(g);f=o[gi][0];o[gi]=[f,f,n(r[c])];upd.add(gi)
    for gi in range(len(G)):
        if gi in upd:dd.pop(str(gi),None)
        else:dd.setdefault(str(gi),f'1–{old_d} Nov')
    CV['d']=d;CV['dd']=dd;CV['bln']=bln_data(d)
    open(p,'w').write(t[:i]+json.dumps(CV,separators=(',',':'),ensure_ascii=False)+t[i+e:])
    TJ=titip(R)
    open('digipos-tj.js','w').write('// Titip Jual per outlet (SURYA Detail Outlet, posisi terkini): [SA Simpati, SA By.U, SA All, VF Reg, VF By.U, VF All]. Dibuat tools/detail_outlet.py\nconst TJ='+json.dumps({'d':d,'v':TJ},separators=(',',':'))+';\n')
    tot=[sum(v[k][2] for v in V.values() if len(v)>k) for k in range(len(G))]
    print(f'Detail Outlet {d} Nov (Nov tutup, Okt full dari aplikasi): '+' · '.join(f'{g} {x}' for g,x in zip(G,tot)),f'({len(V)} outlet)',f'· Titip Jual {len(TJ)} outlet')
def bln_data(d):
    # bulan data berjalan: cutoff = kemarin; kalau hari ini <= cutoff berarti cutoff ada di bulan lalu
    import datetime as _dt
    n=_dt.datetime.utcnow()+_dt.timedelta(hours=7);m=n.month if n.day>d else (n.month-2)%12+1
    return ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'][m-1]
def main(argv):
    paksa='--paksa' in argv;tutup='--nov-tutup' in argv;argv=[a for a in argv if a not in('--paksa','--nov-tutup')]
    if tutup:argv.append('--nov-tutup')
    R=baca(argv[1]);d=int(argv[2])
    p='digipos-cvm.js';t=open(p).read();i=t.index('const CV=')+9;CV,e=json.JSONDecoder().raw_decode(t[i:])
    if '--nov-tutup' in argv:return nov_tutup(R,d,p,t,i,e,CV)
    if all(sum(n(r[c+2]) for r in R)==0 for _,c in COL):  # kolom MTD semua program nol = export belum terisi MTD, jangan ditimpa
        print('⛔ kolom MTD semua program di file nol (export belum terisi MTD). Tidak dimasukkan.');sys.exit(4)
    G,V=program(R,CV)
    tahan=tahan_kosong(R,CV,V)
    if tahan:print('⚠️ kolom kosong di file, data lama dipertahankan:',', '.join(tahan))
    if d>CV['d'] and not paksa and sama_dengan_lama(CV,V,tahan):
        print(f'Data SURYA belum bertambah sejak cutoff {CV["d"]} Nov (total MTD semua program sama). Tidak dimasukkan.');sys.exit(3)
    CV['g']=G;CV['v']=V;CV['d']=d;CV['dd']={};CV['bln']=bln_data(d)
    open(p,'w').write(t[:i]+json.dumps(CV,separators=(',',':'),ensure_ascii=False)+t[i+e:])
    # Titip Jual (posisi terkini) -> digipos-tj.js
    TJ=titip(R)
    open('digipos-tj.js','w').write('// Titip Jual per outlet (SURYA Detail Outlet, posisi terkini): [SA Simpati, SA By.U, SA All, VF Reg, VF By.U, VF All]. Dibuat tools/detail_outlet.py\nconst TJ='+json.dumps({'d':d,'v':TJ},separators=(',',':'))+';\n')
    tot=[sum(v[k][2] for v in V.values()) for k in range(len(G))]
    print(f'Detail Outlet {d} Nov: '+' · '.join(f'{g} {x}' for g,x in zip(G,tot)),f'({len(V)} outlet)',f'· Titip Jual {len(TJ)} outlet')
if __name__=='__main__':main(sys.argv)
