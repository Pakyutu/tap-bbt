#!/usr/bin/env python3
"""Monitoring Program Redeem PV 7,5 Days (file Monitoring_Program_Redeem_PV*7_5Days*.xlsx, sheet "Summary") -> HQ.r75 (tab ⏱️ Redeem PV 7,5D).
Kolom kiri per outlet: OUTLET ID | regional | branch | cluster | kabupaten | OA Stock | Stock | Scan | Insentif | OA Scan | no stock.
  v[id] = [stock, scan, insentif, OA stock, OA scan, no stock]
Pakai: python3 tools/redeem75.py <file.xlsx> "DD Nov\""""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan
def main(argv):
    from tapids import ALL as ids
    if len(argv)<3:sys.exit('Pakai: redeem75.py <file.xlsx> "DD Nov"')
    S=buka(argv[1]);nm={low(n):n for n in S}
    sh=nm.get('summary')
    if not sh:sys.exit('❌ sheet "Summary" tidak ada')
    rows=list(S[sh]())
    hi=next((i for i,r in enumerate(rows[:10]) if r and low(r[0])=='outlet id'),None)
    if hi is None:sys.exit('❌ judul kolom OUTLET ID tidak ketemu')
    h=[low(x) for x in rows[hi]];end=h.index('',1) if '' in h[1:] else len(h)
    c=lambda k:h.index(k,0,end) if k in h[:end] else None
    cols=[c(k) for k in('stock','scan','insentif','oa stock','oa scan','no stock')]
    if None in cols[:2]:sys.exit('❌ kolom Stock/Scan tidak ketemu')
    g=lambda r,j:r[j] if j is not None and j<len(r) else None
    v={};n=0
    for r in rows[hi+1:]:
        i=oid(g(r,0))
        if not i or not i.isdigit():continue
        n+=1
        if i in ids:v[i]=[num(g(r,j)) for j in cols]
    if not v:print(f'➖ Redeem PV 7,5D: {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('r75','Monitoring Program Redeem PV 7,5 Days',argv[2],v,'Redeem PV 7,5D')
    print(f'✅ Redeem PV 7,5D: {len(v)} outlet Rohil dari {n} outlet di file · data {argv[2]}')
if __name__=='__main__':main(sys.argv)
