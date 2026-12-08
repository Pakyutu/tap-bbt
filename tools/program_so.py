#!/usr/bin/env python3
"""Program SO (file `Program SO <Bulan> 2026.xlsx`, ±20-50 MB) -> HQ.pso di digipos-hq.js (tab DIGIPOS 🎯 Program SO).
Sheet "Summary", kolom A–N per outlet: id_outlet, nama, ..., Cluster, Cek (SSGJ / Non SSGJ), Site ID, Stock, Stock >5, Scan, OA Scan, Bintang.
Tanggal data = sel bertanggal di baris 1 Summary. Hanya outlet PJP Rohil semua TAP (tapids.ALL).
  v[id] = [stock, stock>5, scan, OA scan, bintang, SSGJ(1/0), site ID]
Pakai: python3 tools/program_so.py <file.xlsx> ["DD Bln"]   (tanggal dari isi file; argumen kedua cadangan)"""
import sys,os,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan,lab_dari

def baca(rows,ids):
    rows=iter(rows);r1=next(rows);h=next(rows)
    lab=next((lab_dari(c) for c in r1 if isinstance(c,datetime.date)),None)
    hh=[low(x) for x in h[:14]]
    try:ix={k:hh.index(k) for k in('id_outlet','cek','site id','stock','stock >5','scan','oa scan','bintang')}
    except ValueError as e:raise ValueError(f'judul kolom Summary berubah: {e}')
    v={};n=0
    for r in rows:
        if len(r)<14 or not r[0]:continue
        n+=1;i=oid(r[ix['id_outlet']])
        if i not in ids:continue
        site=str(r[ix['site id']] or '').strip();site='' if site.startswith('#') else site
        v[i]=[num(r[ix['stock']]),num(r[ix['stock >5']]),num(r[ix['scan']]),num(r[ix['oa scan']]),num(r[ix['bintang']]),1 if low(r[ix['cek']])=='ssgj' else 0,site]
    return lab,v,n

def main(argv):
    from tapids import ALL as ids
    if len(argv)<2:sys.exit('Pakai: program_so.py <file.xlsx> ["DD Bln"]')
    S=buka(argv[1]);nm={low(n):n for n in S}
    if 'summary' not in nm:sys.exit('❌ Program SO: sheet "Summary" tidak ada')
    try:lab,v,n=baca(S[nm['summary']](),ids)
    except ValueError as e:sys.exit(f'❌ Program SO: {e}')
    lab=lab or (argv[2] if len(argv)>2 else None)
    if not lab:sys.exit('❌ Program SO: tanggal data tidak ada di baris 1 Summary')
    if not v:print(f'➖ Program SO: {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('pso','Program SO',lab,v,'Program SO')
    print(f'✅ Program SO: {len(v)} outlet Rohil ({sum(x[5] for x in v.values())} SSGJ) dari {n} outlet di file · data {lab}')
if __name__=='__main__':main(sys.argv)
