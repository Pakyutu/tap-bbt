#!/usr/bin/env python3
"""Target SF bulanan (PV & SA, Reguler + Top 20) -> data-tap-tg.js (window.TGD), tab "Target Des" di Penjualan.
BBT = sheet "Target SF BBT DES" dari file MOM_TAP_BAGAN_BATU.xlsx (angka resmi). BAA & UJT = usulan: meniru rasio BBT terhadap penjualan Nov full
(PV x TARGET_PV/Nov PV BBT, SA x TARGET_SA/Nov SA BBT, porsi Top 20 ke Asman sama dengan BBT; Reguler dibagi ke SF menurut porsi PV Nov).
Pakai: python3 tools/target_des.py <MOM_TAP_BAGAN_BATU.xlsx> <penjualan-monthly-2026-sa_all.xlsx> ["Des 2026"]"""
import sys,json,re
TAPN={'BBT':'BAGAN BATU','BAA':'BAGAN SIAPI-API','UJT':'UJUNG TANJUNG'}
EX=re.compile(r'^(ASMAN|CS |CS$|DS|HELPER|BO |N/A)')
def bbt(path):
    import openpyxl
    wb=openpyxl.load_workbook(path,data_only=True,read_only=True);R=[r for r in wb['Target SF BBT DES'].iter_rows(values_only=True)]
    tot=next(r for r in R if r[1]=='Target TAP BBT');T=[int(x) for x in (tot[4],tot[5],tot[7],tot[8])]  # SA reg, SA top20, PV reg, PV top20
    M2=[r for r in wb['MOM Des BBT'].iter_rows(values_only=True)]  # blok kanan: target per produk (Reguler/By.U, Simpati/By.U)
    h=next(i for i,r in enumerate(M2) if len(r)>35 and r[23]=='Nama');mp={str(r[23]).upper():r for r in M2[h+1:] if r[23]}
    rows=[]
    for r in R:
        if not isinstance(r[0],int):continue
        m=mp[r[1].upper()];vr,ss,vb,sb=int(m[32]),int(m[33]),int(m[34]),int(m[35])
        assert vr+vb==int(r[7])+int(r[8]) and ss+sb==int(r[4])+int(r[5]),'By.U/Reguler tidak sama dengan total: '+r[1]
        rows.append([r[1],int(r[2] or 0),int(r[4]),int(r[5]),int(r[7]),int(r[8]),vr,vb,ss,sb])  # nama, PV Nov, SA reg, SA top20, PV reg, PV top20, VF Reg, VF By.U, SA Simpati, SA By.U
    assert sum(x[2] for x in rows)==T[0] and sum(x[3] for x in rows)==T[1] and sum(x[4] for x in rows)==T[2] and sum(x[5] for x in rows)==T[3],'jumlah SF tidak sama dengan total TAP'
    return {'T':T,'rows':rows}
def sa_nov(path):
    import openpyxl
    wb=openpyxl.load_workbook(path,data_only=True,read_only=True)
    return {r[0]:int(r[21]) for r in wb['Rekap TAP'].iter_rows(values_only=True) if r[0] in TAPN.values()}
def nov_var(path_html='penjualan.html',path_pj='data-tap-pj.js'):
    s=open(path_html).read();i=s.index('const D=')+8;D,_=json.JSONDecoder().raw_decode(s[i:]);J=json.loads(open(path_pj).read()[12:].rstrip().rstrip(';'))
    def f(P):
        o={}
        for k in ('SA','PVB','SAB'):
            d=str(max(map(int,P[k])));o[k]={r['nm'].upper():r['mtd'] for r in P[k][d]['rows']}
        return o
    return {'BBT':f(D['P']),'BAA':f(J['BAA']['P']),'UJT':f(J['UJT']['P'])}
def usulan(M,B,sa,t,NV):
    kpv=sum(B['T'][2:])/M['BBT']['TM'][10];ksa=sum(B['T'][:2])/sa[TAPN['BBT']]
    tpv=round(M[t]['TM'][10]*kpv);tsa=round(sa[TAPN[t]]*ksa)
    t20=round(tpv*B['T'][3]/sum(B['T'][2:]));t20s=round(tsa*B['T'][1]/sum(B['T'][:2]));reg=tpv-t20;regs=tsa-t20s
    sf={k:v[10] for k,v in M[t]['PM'].items() if not EX.match(k) and v[10]>0};tot=sum(sf.values())
    rows=[[k,v,round(regs*v/tot),0,round(reg*v/tot),0] for k,v in sorted(sf.items())]
    j=max(range(len(rows)),key=lambda i:rows[i][1]);rows[j][4]+=reg-sum(r[4] for r in rows);rows[j][2]+=regs-sum(r[2] for r in rows)
    asm=next(k for k in M[t]['PM'] if k.startswith('ASMAN'));rows.append([asm,M[t]['PM'][asm][10],0,t20s,0,t20])
    N=NV[t]
    for r in rows:  # pecah By.U: Nov By.U x (target / Nov total) per orang; Reguler/Simpati = sisanya
        tp,ts=r[4]+r[5],r[2]+r[3];nb=N['PVB'].get(r[0].upper(),0);nsb=N['SAB'].get(r[0].upper(),0);ns=N['SA'].get(r[0].upper(),0)
        vb=min(tp,round(nb*tp/r[1])) if r[1] else 0;sb=min(ts,round(nsb*ts/ns)) if ns else 0
        r+= [tp-vb,vb,ts-sb,sb]
    return {'T':[regs,t20s,reg,t20],'rows':rows,'usulan':1}
def main(argv):
    B=bbt(argv[1]);sa=sa_nov(argv[2]);NV=nov_var();bln=argv[3] if len(argv)>3 else 'Des 2026'
    M=json.loads(open('data-tap-mx.js').read().split('window.TAPMX=',1)[1].rstrip().rstrip(';'))
    out={'bln':bln,'BBT':B,'BAA':usulan(M,B,sa,'BAA',NV),'UJT':usulan(M,B,sa,'UJT',NV)}
    open('data-tap-tg.js','w').write('// Target SF bulanan per TAP [nama, PV Nov, SA reg, SA top20, PV reg, PV top20, VF Reg, VF By.U, SA Simpati, SA By.U] (tools/target_des.py). BBT resmi, BAA/UJT usulan.\nwindow.TGD='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
    for t in ('BBT','BAA','UJT'):print(t,'target SA reg/top20, PV reg/top20',out[t]['T'],'SF',len(out[t]['rows']))
if __name__=='__main__':main(sys.argv)
