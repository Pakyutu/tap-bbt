#!/usr/bin/env python3
"""Program Rollover Outlet (Roulet) Sumbagteng Q4 2026 -> HQ.rol di digipos-hq.js (tab 🔄 Rollover Outlet).
Sheet "Raw Summary", header baris "id_outlet". Kolom (0-based): Baseline Qty 12, Ach Qty 13, Ach Rev 14,
Get Cashback 15, OA All 16, Cashback 18.
  v[id] = [baseline qty, ach qty, ach rev, get cashback trx, oa all, cashback Rp]
Hanya outlet PJP Rohil semua TAP (tapids.ALL).
Pakai: python3 tools/roulet.py <file.xlsx> "DD Nov"   (tanggal = tanggal data, dari bot)"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan

def main(argv):
    from tapids import ALL as ids
    if len(argv)<3:sys.exit('Pakai: roulet.py <file.xlsx> "DD Nov"')
    S=buka(argv[1]);nm={low(n):n for n in S}
    sh=nm.get('raw summary')
    if not sh:sys.exit('❌ sheet "Raw Summary" tidak ada')
    rows=list(S[sh]())
    hi=next((i for i,r in enumerate(rows[:10]) if r and low(r[0])=='id_outlet'),None)
    if hi is None:sys.exit('❌ judul kolom id_outlet tidak ketemu')
    h=[low(x) for x in rows[hi]]
    need={12:'qty',13:'qty',14:'rev',15:'get cashback',16:'oa all',18:'cashback'}
    if any(j>=len(h) or h[j]!=k for j,k in need.items()):
        sys.exit('❌ kolom Raw Summary tidak sesuai (Qty/Rev/Get Cashback/OA All/Cashback)')
    g=lambda r,j:r[j] if j<len(r) else None
    v={};n=0
    for r in rows[hi+1:]:
        i=oid(g(r,0))
        if not i or not i.isdigit():continue
        n+=1
        if i in ids:v[i]=[num(g(r,12)),num(g(r,13)),num(g(r,14)),num(g(r,15)),num(g(r,16)),num(g(r,18))]
    if not v:print(f'➖ Rollover (Roulet): {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('rol','Program Rollover Outlet (Roulet) Sumbagteng Q4 2026',argv[2],v,'Rollover Outlet (Roulet)')
    print(f'✅ Rollover (Roulet): {len(v)} outlet Rohil dari {n} outlet di file · data {argv[2]}')
if __name__=='__main__':main(sys.argv)
