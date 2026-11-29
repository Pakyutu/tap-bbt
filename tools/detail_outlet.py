#!/usr/bin/env python3
"""Program per outlet dari SURYA Detail Outlet (semua TAP) -> CV di digipos-cvm.js:
CVM, Super Seru, Comsak, Hot Promo, Biometrik, Renewal By.U masing-masing [FM1, M1, MTD].
Pakai: python3 tools/detail_outlet.py <baris.json> <hari_cutoff> ; baris.json = hasil ekstrak tabel Detail Outlet
(tiap baris: id,nama,kec,sf,tap,pjp,kategori, lalu blok 5 kolom: ST SA, ST PV, CVM, Super Seru, Comsak, Hot Promo, Renewal BYU, Biometrik, 6 kolom Titip Jual)."""
import json,sys,datetime
COL=[('CVM',17),('Super Seru',22),('Comsak',27),('Hot Promo',32),('Biometrik',42),('Renewal By.U',37)]
def n(x):return int(str(x).replace(',','')) if str(x) not in('–','') else 0
def program(R,CV):
    G=[g for g,_ in COL];old=CV['g']
    V={}
    for r in R:V[r[0]]=[[n(r[c]),n(r[c+1]),n(r[c+2])] for _,c in COL]
    for k,v in CV['v'].items():  # outlet lama yang tidak ada di SURYA: pertahankan, lengkapi kolom baru
        if k not in V:V[k]=[v[old.index(g)] if g in old and old.index(g)<len(v) else [0,0,0] for g in G]
    return G,V
def titip(R):  # SA Simpati, SA By.U, SA All, PV Reg, PV By.U, PV All
    return {r[0]:[n(x) for x in r[47:53]] for r in R if any(n(x) for x in r[47:53])}
def main(argv):
    R=json.load(open(argv[1]));d=int(argv[2])
    p='digipos-cvm.js';t=open(p).read();i=t.index('const CV=')+9;CV,e=json.JSONDecoder().raw_decode(t[i:])
    G,V=program(R,CV)
    CV['g']=G;CV['v']=V;CV['d']=d;CV['dd']={}
    open(p,'w').write(t[:i]+json.dumps(CV,separators=(',',':'),ensure_ascii=False)+t[i+e:])
    # Titip Jual (posisi terkini) -> digipos-tj.js
    TJ=titip(R)
    open('digipos-tj.js','w').write('// Titip Jual per outlet (SURYA Detail Outlet, posisi terkini): [SA Simpati, SA By.U, SA All, VF Reg, VF By.U, VF All]. Dibuat tools/detail_outlet.py\nconst TJ='+json.dumps({'d':d,'v':TJ},separators=(',',':'))+';\n')
    tot=[sum(v[k][2] for v in V.values()) for k in range(len(G))]
    print(f'Detail Outlet {d} Nov: '+' · '.join(f'{g} {x}' for g,x in zip(G,tot)),f'({len(V)} outlet)',f'· Titip Jual {len(TJ)} outlet')
if __name__=='__main__':main(sys.argv)
