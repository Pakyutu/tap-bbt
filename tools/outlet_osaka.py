#!/usr/bin/env python3
"""Outlet OSAKA/OSB (file `OUTLET_SEKOLAH_SITE_DAN_BANK_HASIL.xlsx`, sheet "Rokan Hilir") -> HQ.osk di digipos-hq.js (tab DIGIPOS 🏫 OSAKA · OSB).
OSS = outlet dekat sekolah (<=0,5 km), OSK = dekat kampus, OSAKA FINAL = OSS atau OSK (Outlet Sekolah & Kampus), OSB = dekat bank.
  v[id] = [OSS(1/0), OSK(1/0), OSB(1/0), jarak sekolah km, jarak kampus km, jarak bank km]   (hanya outlet PJP Rohil, tapids.ALL)
Pakai: python3 tools/outlet_osaka.py <file.xlsx> ["DD Bln"]   (tanggal default hari ini)"""
import sys,os,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan,lab_dari

def baca(rows,ids):
    rows=list(rows);hi=next((i for i,r in enumerate(rows[:10]) if any(low(x)=='osb' for x in r)),None)
    if hi is None:raise ValueError('judul kolom (OSS, OSAKA, OSB) tidak ketemu')
    h=[low(x) for x in rows[hi]]
    try:ix={k:h.index(k) for k in('id outlet','jarak sekolah terdekat (km)','oss','jarak kampus terdekat (km)','osaka','jarak bank terdekat (km)','osb')}
    except ValueError as e:raise ValueError(f'kolom berubah: {e}')
    v={};n=0
    for r in rows[hi+1:]:
        if not r or not r[ix['id outlet']]:continue
        n+=1;i=oid(r[ix['id outlet']])
        if i not in ids:continue
        v[i]=[1 if low(r[ix['oss']])=='oss' else 0,1 if low(r[ix['osaka']])=='osk' else 0,1 if low(r[ix['osb']])=='osb' else 0,
              round(num(r[ix['jarak sekolah terdekat (km)']]),2),round(num(r[ix['jarak kampus terdekat (km)']]),2),round(num(r[ix['jarak bank terdekat (km)']]),2)]
    return v,n

def main(argv):
    from tapids import ALL as ids
    if len(argv)<2:sys.exit('Pakai: outlet_osaka.py <file.xlsx> ["DD Bln"]')
    S=buka(argv[1]);nm={low(n):n for n in S}
    sh=nm.get('rokan hilir')
    if not sh:sys.exit('❌ OSAKA/OSB: sheet "Rokan Hilir" tidak ada')
    try:v,n=baca(S[sh](),ids)
    except ValueError as e:sys.exit(f'❌ OSAKA/OSB: {e}')
    lab=argv[2] if len(argv)>2 else lab_dari(datetime.date.today())
    if not v:print(f'➖ OSAKA/OSB: {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('osk','Outlet OSAKA / OSB',lab,v,'OSAKA / OSB')
    print(f'✅ OSAKA/OSB: {len(v)} outlet PJP Rohil dari {n} di file · OSAKA {sum(1 for x in v.values() if x[0] or x[1])} · OSB {sum(x[2] for x in v.values())}')
if __name__=='__main__':
    main(sys.argv)
    import kategori_outlet;kategori_outlet.main([])  # label kategori di detail outlet
