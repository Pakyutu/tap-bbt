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
    rows=[[r[1],int(r[2] or 0),int(r[4]),int(r[5]),int(r[7]),int(r[8])] for r in R if isinstance(r[0],int)]
    assert sum(x[2] for x in rows)==T[0] and sum(x[3] for x in rows)==T[1] and sum(x[4] for x in rows)==T[2] and sum(x[5] for x in rows)==T[3],'jumlah SF tidak sama dengan total TAP'
    return {'T':T,'rows':rows}
def sa_nov(path):
    import openpyxl
    wb=openpyxl.load_workbook(path,data_only=True,read_only=True)
    return {r[0]:int(r[21]) for r in wb['Rekap TAP'].iter_rows(values_only=True) if r[0] in TAPN.values()}
def usulan(M,B,sa,t):
    kpv=sum(B['T'][2:])/M['BBT']['TM'][10];ksa=sum(B['T'][:2])/sa[TAPN['BBT']]
    tpv=round(M[t]['TM'][10]*kpv);tsa=round(sa[TAPN[t]]*ksa)
    t20=round(tpv*B['T'][3]/sum(B['T'][2:]));t20s=round(tsa*B['T'][1]/sum(B['T'][:2]));reg=tpv-t20;regs=tsa-t20s
    sf={k:v[10] for k,v in M[t]['PM'].items() if not EX.match(k) and v[10]>0};tot=sum(sf.values())
    rows=[[k,v,round(regs*v/tot),0,round(reg*v/tot),0] for k,v in sorted(sf.items())]
    j=max(range(len(rows)),key=lambda i:rows[i][1]);rows[j][4]+=reg-sum(r[4] for r in rows);rows[j][2]+=regs-sum(r[2] for r in rows)
    rows.append([next(k for k in M[t]['PM'] if k.startswith('ASMAN')),0,0,t20s,0,t20])
    return {'T':[regs,t20s,reg,t20],'rows':rows,'usulan':1}
def main(argv):
    B=bbt(argv[1]);sa=sa_nov(argv[2]);bln=argv[3] if len(argv)>3 else 'Des 2026'
    M=json.loads(open('data-tap-mx.js').read().split('window.TAPMX=',1)[1].rstrip().rstrip(';'))
    out={'bln':bln,'BBT':B,'BAA':usulan(M,B,sa,'BAA'),'UJT':usulan(M,B,sa,'UJT')}
    open('data-tap-tg.js','w').write('// Target SF bulanan per TAP [nama, PV Nov, SA reg, SA top20, PV reg, PV top20] (tools/target_des.py). BBT resmi, BAA/UJT usulan.\nwindow.TGD='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
    for t in ('BBT','BAA','UJT'):print(t,'target SA reg/top20, PV reg/top20',out[t]['T'],'SF',len(out[t]['rows']))
if __name__=='__main__':main(sys.argv)
