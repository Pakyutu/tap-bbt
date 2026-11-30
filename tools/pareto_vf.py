#!/usr/bin/env python3
"""Program Dealing Voucher Fisik Outlet Pareto Kompetitor -> HQ.pvk di digipos-hq.js (tab DIGIPOS 🥊 Pareto Kompetitor).
Sheet "TMCB Submit" (cadangan "TMCB Submit (2)"), judul 3 baris: History Qty/Revenue, Growth, Target Qty/Revenue, Reward,
Monitoring by ST (trx, Rev), Kompetitor XL & ISTRI (trx, Revenue). Hanya outlet PJP Rohil semua TAP (tapids.ALL).
  v[id] = [hist qty, hist rev, target qty, target rev, reward, trx, rev, xl trx, xl rev, istri trx, istri rev]
Pakai: python3 tools/pareto_vf.py <file.xlsx> "DD Nov"   (tanggal = tanggal data, dari bot)"""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan

def baca(rows,ids):
    rows=list(rows)
    hi=next((i for i,r in enumerate(rows[:10]) if any(low(x)=='growth' for x in r) and any(low(x) in('outlet id','id outlet') for x in r)),None)
    if hi is None:raise ValueError('judul kolom (Outlet ID, Growth) tidak ketemu')
    h=[low(x) for x in rows[hi]];top=[low(x) for x in rows[hi-1]] if hi else ['']*len(h)
    gr=h.index('growth')
    ido=next(j for j,x in enumerate(h) if x in('id outlet','outlet id'))
    tr=next(j for j,x in enumerate(h) if x=='trx' and j>gr)
    rv=next(j for j,x in enumerate(h) if x=='rev' and j>tr)
    blok=lambda kata:next((j for j,x in enumerate(top) if kata in x),None)
    xl,isr=blok('xl'),blok('istri')
    g=lambda r,j:r[j] if j is not None and j<len(r) else None
    v={}
    for r in rows[hi+1:]:
        i=oid(g(r,ido))
        if not i or i not in ids:continue
        v[i]=[num(g(r,gr-2)),num(g(r,gr-1)),round(num(g(r,gr+1))),round(num(g(r,gr+2))),num(g(r,gr+3)),num(g(r,tr)),num(g(r,rv)),
              num(g(r,xl)),num(g(r,xl+1) if xl is not None else 0),num(g(r,isr)),num(g(r,isr+1) if isr is not None else 0)]
    return v,len(rows)-hi-1

def main(argv):
    from tapids import ALL as ids
    if len(argv)<3:sys.exit('Pakai: pareto_vf.py <file.xlsx> "DD Nov"')
    S=buka(argv[1]);nm={low(n):n for n in S}
    sh=nm.get('tmcb submit') or nm.get('tmcb submit (2)')
    if not sh:sys.exit('❌ sheet "TMCB Submit" tidak ada')
    v,n=baca(S[sh](),ids)
    if not v:print(f'➖ Pareto Kompetitor: {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('pvk','Dealing Voucher Fisik Outlet Pareto Kompetitor',argv[2],v,'Pareto Kompetitor')
    print(f'✅ Pareto Kompetitor: {len(v)} outlet Rohil dari {n} outlet di file · data {argv[2]}')
if __name__=='__main__':main(sys.argv)
