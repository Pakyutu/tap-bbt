#!/usr/bin/env python3
"""Performansi SO (file `Performansi SO.xlsx`) -> PFS di digipos-pfso.js (tab DIGIPOS 📈 Performa SO, khusus Rohil).
Sheet1: baris transaksi (region_vol, cluster_vol, kabupaten_vol, kecamatan_vol, brand, first_payload_date, paket, cat_denom, unique_msisdn_count, rev, Month, Branch)
Sheet2: SO per teritori (Target, MtD, MoM, Ach, GAP MoM, M-3, MoM to Sept, MtD/MoM Simpati, byU, Sellthru, Konsiniasi); Sheet3: pivot kabupaten per bulan.
  PFS={d:'DD Bln', t:'YYYY-MM-DD', ter:[[nama,target,mtd,mom,ach,gap,m3,momSept,mtdS,momS,mtdB,momB,sthMtd,sthMom]...(semua teritori)],
       bln:{'11':qty,'12':qty}, kec:{'YYYYMM':{KEC:{brand:[qty,rev]}}}, hari:{'YYYY-MM-DD':{KEC:{brand:qty}}}, den:{'YYYYMM':{KEC:{cat_denom:qty}}}, tp:{KEC:'BBT|BAA|UJT'} (TAP terbanyak outlet PJP di kecamatan itu), tot:{'YYYYMM':{brand:[qty,rev]}}}
Pakai: python3 tools/performa_so.py <file.xlsx> ["DD Bln"]   (tanggal = tanggal payload terakhir di Sheet1)"""
import sys,os,json,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num
BL=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def tgl(x):
    if isinstance(x,datetime.datetime):return x.date()
    if isinstance(x,datetime.date):return x
    try:return datetime.date.fromisoformat(str(x)[:10])
    except Exception:return None
def baca(S):
    nm={low(n):n for n in S};need=['sheet1','sheet2','sheet3']
    for k in need:
        if k not in nm:raise ValueError(f'sheet {k} tidak ada (ada: {list(S)})')
    # Sheet2
    r2=list(S[nm['sheet2']]());hi=next((i for i,r in enumerate(r2[:8]) if any(low(x)=='teritory' for x in r)),None)
    if hi is None:raise ValueError('Sheet2: judul Teritory tidak ketemu')
    h=[low(x) for x in r2[hi]];c0=h.index('teritory')
    ter=[]
    for r in r2[hi+1:]:
        n=r[c0] if c0<len(r) else None
        if not n or not str(n).strip():continue
        if low(n)=='grand total':continue
        v=[num(r[c0+j]) if c0+j<len(r) else 0 for j in range(1,14)]
        ter.append([str(n).strip().upper()]+[round(x,4) for x in v])
    if not any(t[0]=='ROKAN HILIR' for t in ter):raise ValueError('Sheet2: baris ROKAN HILIR tidak ada')
    # Sheet3 (pivot kabupaten per bulan)
    bln={}
    r3=list(S[nm['sheet3']]())
    bh=[x for x in (r3[0] if r3 else [])][1:]
    for r in r3[1:]:
        if r and low(r[0])=='rokan hilir':
            for j,b in enumerate(bh):
                if b not in(None,''):bln[str(int(num(b)) if num(b)==num(b) else b)]=round(num(r[j+1]) if j+1<len(r) else 0)
    # Sheet1: hanya Rohil
    it=S[nm['sheet1']]();hd=[low(x) for x in next(it)]
    def c(k):
        if k not in hd:raise ValueError(f'Sheet1: kolom {k} tidak ada')
        return hd.index(k)
    ik,ib,ib2,ip,ic,iq,ir,ig,im=c('kabupaten_vol'),c('kecamatan_vol'),c('brand'),c('first_payload_date'),c('cat_denom'),c('unique_msisdn_count'),c('rev'),c('cluster_vol'),c('month')
    kec={};hari={};den={};tot={};mx=None;n=0;ket=set()
    for r in it:
        if len(r)<=ir:continue
        if low(r[ik])!='rokan hilir' and low(r[ig])!='rokan hilir':continue
        n+=1;k=str(r[ib] or '?').strip().upper();b=str(r[ib2] or '?').strip().lower();d=tgl(r[ip]);q=num(r[iq]);rv=num(r[ir])
        mo=str(r[im] or '')[:6]
        a=kec.setdefault(mo,{}).setdefault(k,{}).setdefault(b,[0,0]);a[0]+=q;a[1]+=rv
        a=tot.setdefault(mo,{}).setdefault(b,[0,0]);a[0]+=q;a[1]+=rv
        dd=den.setdefault(mo,{}).setdefault(k,{});dd[str(r[ic] or '?')]=dd.get(str(r[ic] or '?'),0)+q
        if d:
            h=hari.setdefault(d.isoformat(),{}).setdefault(k,{});h[b]=h.get(b,0)+q
            mx=d if not mx or d>mx else mx
    if not n:raise ValueError('Sheet1: tidak ada baris Rohil')
    rd=lambda x:round(x)
    kec={m:{k:{b:[rd(q),rd(v)] for b,(q,v) in d.items()} for k,d in x.items()} for m,x in kec.items()}
    tot={m:{b:[rd(q),rd(v)] for b,(q,v) in x.items()} for m,x in tot.items()}
    hari={d:{k:{b:rd(q) for b,q in y.items()} for k,y in x.items()} for d,x in sorted(hari.items())}
    den={m:{k:{c:rd(v) for c,v in y.items()} for k,y in x.items()} for m,x in den.items()}
    return dict(t=mx.isoformat() if mx else '',ter=ter,bln=bln,kec=kec,hari=hari,den=den,tot=tot),n
def peta_tap(kecs):
    """kecamatan -> TAP dengan outlet PJP terbanyak (BBT dari digipos.html, BAA/UJT dari data-tap.js)."""
    from tapids import D,TD
    c={}
    for tap,L in (('BBT',D['O']),)+tuple((k,x['O']) for k,x in TD.items()):
        for o in L:
            k=str(o[5]).strip().upper();c.setdefault(k,{});c[k][tap]=c[k].get(tap,0)+1
    return {k:max(c[k],key=c[k].get) for k in kecs if k in c},[k for k in kecs if k not in c]
def main(argv):
    if len(argv)<2:sys.exit('Pakai: performa_so.py <file.xlsx> ["DD Bln"]')
    try:P,n=baca(buka(argv[1]))
    except ValueError as e:sys.exit(f'❌ Performansi SO: {e}')
    if P['t']:d=datetime.date.fromisoformat(P['t']);lab=f'{d.day} {BL[d.month-1]}'
    elif len(argv)>2:lab=argv[2];d=None
    else:sys.exit('❌ Performansi SO: tanggal data tidak ada di file')
    P['d']=lab
    ks=set(P['kec'].get(P['t'][:4]+P['t'][5:7],{}));P['tp'],tanpa=peta_tap(ks)
    if tanpa:print('⚠️ Performa SO: kecamatan tanpa outlet PJP (hanya tampil di Cluster):',', '.join(sorted(tanpa)))
    p=os.path.join(R,'digipos-pfso.js');old=None
    if os.path.exists(p):
        try:old=json.loads(open(p).read().split('=',1)[1].strip().rstrip(';'))
        except Exception:old=None
    if old and {k:v for k,v in old.items()}=={k:v for k,v in P.items()}:print(f'➖ Performansi SO: tidak ada perubahan data (s/d {lab}).');sys.exit(3)
    open(p,'w').write('const PFS='+json.dumps(P,ensure_ascii=False,separators=(',',':'))+';\n')
    sp=os.path.join(R,'status.json');iso=P['t'] or (datetime.date.today().isoformat())
    j=json.load(open(sp));it=next((x for x in j['items'] if x['n']=='Performa SO'),None)
    if it:it['d']=iso;it.pop('c',None)
    else:
        k=max((q for q,x in enumerate(j['items']) if x['g']=='DIGIPOS'),default=len(j['items'])-1);j['items'].insert(k+1,{'g':'DIGIPOS','n':'Performa SO','d':iso})
    json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
    r=next(t for t in P['ter'] if t[0]=='ROKAN HILIR')
    print(f'✅ Performa SO Rohil: MtD {round(r[2])} / target {round(r[1])} ({round(r[4]*100)}%) · {n} baris Rohil, {len(P["kec"].get(P["t"][:4]+P["t"][5:7],{}))} kecamatan · data s/d {lab}')
if __name__=='__main__':main(sys.argv)
