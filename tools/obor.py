#!/usr/bin/env python3
"""OBOR – Outlet Broadband fOcus Hot pRomo (file OBOR_*Hot_pRomo*.xlsx, sheet "Ach_") -> HQ.obr di digipos-hq.js (tab 📶 OBOR Hot Promo).
Tabel pivot kiri per outlet (judul baris "Row Labels | 7 | 8 | 9 | 10 | Grand Total | Average | Baseline | PJP | Ach | ...").
  v[id] = [baseline trx, ach trx Nov, revenue, OA (0/1), trx >20K, est cashback, rata-rata Jul–Okt]
Tanggal data = tanggal di baris 1 sheet (kalau ada), selain itu argumen "DD Nov". Hanya outlet PJP Rohil.
Pakai: python3 tools/obor.py <file.xlsx> "DD Nov\""""
import sys,os,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan,lab_dari
def main(argv):
    from tapids import ALL as ids
    if len(argv)<3:sys.exit('Pakai: obor.py <file.xlsx> "DD Nov"')
    S=buka(argv[1]);nm={low(n):n for n in S}
    sh=nm.get('ach_') or next((n for k,n in nm.items() if k.startswith('ach')),None)
    if not sh:sys.exit('❌ sheet "Ach_" tidak ada')
    rows=list(S[sh]())
    hi=next((i for i,r in enumerate(rows[:10]) if r and low(r[0])=='row labels' and 'baseline' in [low(x) for x in r]),None)
    if hi is None:sys.exit('❌ judul kolom (Row Labels … Baseline) tidak ketemu')
    h=[low(x) for x in rows[hi]];end=h.index('',1) if '' in h[1:] else len(h)
    c=lambda k:h.index(k,0,end) if k in h[:end] else None
    cb,ca,cr,co,c20,ce,cv=c('baseline'),c('ach'),c('revenue'),c('oa'),c('>20k'),c('cachback est'),c('average')
    if None in(cb,ca,cr):sys.exit('❌ kolom Baseline/Ach/Revenue tidak ketemu')
    g=lambda r,j:r[j] if j is not None and j<len(r) else None
    lab=argv[2]
    for r in rows[:3]:
        for x in reversed(r or []):
            if isinstance(x,(datetime.date,datetime.datetime)):lab=lab_dari(x);break
            if isinstance(x,str) and len(x)==10 and x[:4]=='2026' and x[4]=='-':lab=lab_dari(datetime.date.fromisoformat(x));break
        else:continue
        break
    v={};n=0
    for r in rows[hi+1:]:
        i=oid(g(r,0))
        if not i or not i.isdigit():continue
        n+=1
        if i not in ids:continue
        v[i]=[num(g(r,cb)),num(g(r,ca)),num(g(r,cr)),num(g(r,co)),num(g(r,c20)),num(g(r,ce)),num(g(r,cv))]
    if not v:print(f'➖ OBOR: {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('obr','OBOR – Outlet Broadband fOcus Hot pRomo Q4 2026',lab,v,'OBOR Hot Promo')
    print(f'✅ OBOR Hot Promo: {len(v)} outlet Rohil dari {n} outlet di file · data {lab}')
if __name__=='__main__':main(sys.argv)
