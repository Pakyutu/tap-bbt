#!/usr/bin/env python3
"""Pastel (Pakai eSIM Telkomsel; file `Pastel DD Bulan 2026.xlsx`) -> HQ.pst di digipos-hq.js (tab DIGIPOS 🔰 Pastel).
Sheet "Summary": tabel CLUSTER | Jlh DS | Outlet Device | Target Qty | Ach | % | GAP | DS Aktif | Qty by DS | OA | Qty by OA | Ach Week Prev | Improve Qty | Activity DS | Activity Outlet
  (baris REGION, lalu 5 branch, lalu cluster). Tanggal data = teks "Update tanggal D Bulan YYYY" di sheet Summary.
Sheet "Form Responses 1": registrasi eSIM (Cluster, No ESIM, nama & ID outlet/DS, SF/DS) -> hanya cluster ROKAN HILIR.
Sheet "Activity": aktivitas lapangan, cluster ROKAN HILIR.
  v = {'r':[REGION], 'b':[branch...], 'c':[cluster...], 'reg':[[id,nama,tipe,qty,terakhir 'DD/MM']...], 'act':[[tgl,petugas,site]...]}
  baris tabel = [nama, jlh DS, outlet device, target, ach, %, gap, DS aktif, qty DS, OA, qty OA, ach minggu lalu, improve, act DS, act outlet]
Pakai: python3 tools/pastel.py <file.xlsx> ["DD Bln"]   (tanggal dari isi file; argumen kedua hanya cadangan)"""
import sys,os,re,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
from hq_simpan import simpan
BLN=['januari','februari','maret','april','mei','juni','juli','agustus','september','oktober','november','desember']
SGK=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
ROHIL='rokan hilir'
def tgl_file(rows):
    for r in rows[:30]:
        for c in r:
            m=re.search(r'update\s+tanggal\s+(\d{1,2})\s+([a-z]+)\s+(\d{4})',str(c or ''),re.I)
            if m and m.group(2).lower() in BLN:return f'{int(m.group(1))} {SGK[BLN.index(m.group(2).lower())]}'
    return None
def tabel(rows):
    hi=next((i for i,r in enumerate(rows[:30]) for j,c in enumerate(r) if low(c)=='cluster' and j+1<len(r) and low(r[j+1])=='jlh ds'),None)
    if hi is None:raise ValueError('tabel CLUSTER (Jlh DS, Target Qty, Ach) di sheet Summary tidak ketemu')
    j0=next(j for j,c in enumerate(rows[hi]) if low(c)=='cluster' and low(rows[hi][j+1])=='jlh ds')
    h=[low(x) for x in rows[hi]]
    idx=[j0]+[h.index(k,j0) for k in('jlh ds','outlet device','target qty','ach','%','gap','ds aktif','qty by ds','oa','qty by oa','ach week prev','improve qty','activity ds','activity outlet')]
    out=[];vak=0
    for r in rows[hi+1:]:
        g=lambda j:r[j] if j<len(r) else None
        if not g(j0):
            vak+=1
            if vak>=2:break
            out.append(None);continue
        vak=0;out.append([str(g(j0)).strip()]+[num(g(j)) for j in idx[1:]])
    while out and out[-1] is None:out.pop()
    return out
def baca(S):
    nm={low(n):n for n in S}
    for k in('summary','form responses 1','activity'):
        if k not in nm:raise ValueError(f'sheet "{k}" tidak ada')
    rs=list(S[nm['summary']]())
    lab=tgl_file(rs)
    T=tabel(rs);reg=[x for x in T if x and low(x[0])=='region']
    if not reg:raise ValueError('baris REGION tidak ketemu')
    # urutan sheet: REGION + branch, baris kosong, lalu cluster
    k=T.index(None) if None in T else None
    if k is None:raise ValueError('pemisah branch/cluster (baris kosong) tidak ketemu')
    b=[x for x in T[:k] if low(x[0])!='region'];c=[x for x in T[k+1:] if x]
    rohil=[x for x in c if low(x[0])==ROHIL]
    if not rohil:raise ValueError('cluster ROKAN HILIR tidak ada di Summary')
    ds={}
    for r in list(S[nm['form responses 1']]())[1:]:
        if len(r)<6 or low(r[1])!=ROHIL:continue
        i=oid(r[4]);d=r[0]
        if isinstance(d,str):
            try:d=datetime.datetime.strptime(d.strip(),'%d/%m/%Y %H:%M:%S')
            except ValueError:d=None
        e=ds.setdefault(i,{'n':{},'t':str(r[5] or '').strip(),'q':0,'d':None})
        n=' '.join(str(r[3] or '').split());e['n'][n]=e['n'].get(n,0)+1;e['q']+=1
        if isinstance(d,datetime.datetime) and (e['d'] is None or d>e['d']):e['d']=d
    regs=[[i,max(e['n'],key=lambda k:(len(k),e['n'][k])),e['t'],e['q'],e['d'].strftime('%d/%m') if e['d'] else ''] for i,e in ds.items()]
    regs.sort(key=lambda x:(-x[3],x[1]))
    act=[]
    for r in list(S[nm['activity']]())[1:]:
        if len(r)>=7 and low(r[6])==ROHIL and isinstance(r[0],datetime.datetime):act.append([r[0].strftime('%d/%m'),str(r[2] or ''),str(r[5] or r[1] or '')])
    return lab,{'r':reg[0],'b':b,'c':c,'reg':regs,'act':act},rohil[0]
def main(argv):
    if len(argv)<2:sys.exit('Pakai: pastel.py <file.xlsx> ["DD Bln"]')
    try:lab,v,rh=baca(buka(argv[1]))
    except ValueError as e:sys.exit(f'❌ Pastel: {e}')
    lab=lab or (argv[2] if len(argv)>2 else None)
    if not lab:sys.exit('❌ Pastel: tanggal data tidak ada di file (teks "Update tanggal ...")')
    qs=sum(x[3] for x in v['reg'])
    if qs!=rh[4]:print(f'⚠️ Pastel: registrasi Rohil di Form ({qs}) ≠ Ach Summary ({rh[4]}); angka Summary dipakai untuk kartu, daftar dari Form')
    simpan('pst','Pastel (Pakai eSIM Telkomsel)',lab,v,'Pastel')
    print(f'✅ Pastel: Rohil ach {rh[4]} / target {rh[3]} ({rh[5]*100:.1f}%) · {len(v["reg"])} DS · {len(v["act"])} aktivitas · data {lab}')
if __name__=='__main__':main(sys.argv)
