#!/usr/bin/env python3
"""File ST_NOTA_<BULAN>_2026.xlsx (sheet "detail outlet", semua TAP Cluster Dumai Bengkalis + Rohil) -> transaksi program per outlet
di CV (digipos-cvm.js): CVM, Super Seru, Comsak (Combo Sakti), Hot Promo, Biometrik (Jumlah Registrasi Biometric),
Internet Sakti, Digital. Masing-masing [FM-1, M-1, MTD]. Renewal By.U tidak ada di file -> data lama tetap (label tanggal lama).
Tanggal data = sel A1 sheet "detail outlet". Hanya outlet PJP Rohil (tapids.ALL).
Pakai: python3 tools/st_nota.py <ST_NOTA.xlsx> [--paksa]"""
import sys,os,json,datetime,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import buka,low,num,oid
R0=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
P=os.path.join(R0,'digipos-cvm.js')
PROG=[('CVM','cvm'),('Super Seru','super seru'),('Comsak','combo sakti'),('Hot Promo','hot promo'),('Internet Sakti','internet sakti'),('Digital','digital')]

def main(argv):
    from tapids import ALL as ids
    if len(argv)<2:sys.exit('Pakai: st_nota.py <ST_NOTA.xlsx> [--paksa]')
    S=buka(argv[1]);nm={low(n):n for n in S}
    if 'detail outlet' not in nm:sys.exit('❌ sheet "detail outlet" tidak ada')
    rows=list(S[nm['detail outlet']]())
    tg=rows[0][0] if rows and rows[0] else None
    if isinstance(tg,datetime.datetime):tg=tg.date()
    if not isinstance(tg,datetime.date):sys.exit('❌ tanggal data (sel A1) tidak terbaca')
    hi=next((i for i,r in enumerate(rows[:10]) if r and low(r[0])=='id outlet'),None)
    if hi is None:sys.exit('❌ judul kolom ID OUTLET tidak ketemu')
    h=[low(x) for x in rows[hi]]
    col={}
    for g,k in PROG:
        c=[next((j for j,x in enumerate(h) if x==f'trx {k} {p}'),None) for p in ('fm-1','m-1','mtd')]
        if None in c:sys.exit(f'❌ kolom Trx {k} FM-1/M-1/MTD tidak lengkap')
        col[g]=c
    bio=[j for j,x in enumerate(h) if x=='jumlah registrasi biometric'][:3]
    if len(bio)<3:sys.exit('❌ kolom Jumlah Registrasi Biometric (FM-1, M-1, M) tidak lengkap')
    col['Biometrik']=bio
    g_=lambda r,j:r[j] if j<len(r) else None
    F={}
    for r in rows[hi+1:]:
        i=oid(g_(r,0)) if r else None
        if i and i in ids:F[i]={g:[round(num(g_(r,j))) for j in c] for g,c in col.items()}
    if not F:print('➖ ST Nota: tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    t=open(P).read();a=t.index('const CV=')+9;CV,e=json.JSONDecoder().raw_decode(t[a:]);e+=a
    G=CV['g'];dl=CV['d']
    for g,_ in PROG:
        if g not in G:
            G.append(g)
            for v in CV['v'].values():v.append([0,0,0])
    tot=lambda gi:sum(CV['v'][i][gi][2] for i in F if i in CV['v'])
    baru=lambda gi:sum(F[i][G[gi]][2] for i in F if G[gi] in F[i])
    gs=[G.index(g) for g in col]
    if '--paksa' not in argv and all(tot(gi)==baru(gi) for gi in gs):
        print('➖ ST Nota: total MTD sama dengan data yang ada. Data tidak diubah.');sys.exit(3)
    dd=CV.get('dd') or {}
    for gi,g in enumerate(G):
        if g not in col and str(gi) not in dd:dd[str(gi)]=f'1–{dl} Nov'   # program yang tidak diperbarui (mis. Renewal By.U) tetap label lamanya
    for i,x in F.items():
        if i not in CV['v']:CV['v'][i]=[[0,0,0] for _ in G]
        for g,v in x.items():CV['v'][i][G.index(g)]=v
    for g in col:dd.pop(str(G.index(g)),None)
    CV['d']=tg.day;CV['dd']=dd
    open(P,'w').write(t[:a]+json.dumps(CV,ensure_ascii=False,separators=(',',':'))+t[e:])
    sp=os.path.join(R0,'status.json');j=json.load(open(sp));iso=tg.isoformat()
    for it in j['items']:
        if it['n'] in('CVM','Biometrik'):it['d']=iso;it['c']=iso
    json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
    print(f'✅ ST Nota: {len(F)} outlet Rohil · data {tg.day} Nov · '+', '.join(f'{g} MTD {baru(G.index(g)):,}'.replace(',','.') for g in col))
    import top20_apply;top20_apply.main(['',str(tg.day)])  # FR Top 20 ikut angka biometrik terbaru
if __name__=='__main__':main(sys.argv)
