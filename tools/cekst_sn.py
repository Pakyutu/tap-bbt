#!/usr/bin/env python3
"""Data per SN untuk fitur Cek SN (cekst.html): dari WL mana (kelompok, tanggal drop, paket, SF) dan di-ST di mana/kapan (outlet, TAP).
-> cekst-sn.js (window.CKS), satu entri per TAP, dibaca-ubah-tulis supaya tiap skrip build cukup memanggil emit().
W: [awal,akhir,kelompok,tglDrop,sf,paket] (indeks kamus)  S: [awal,akhir,tglST,tapST,outlet] (indeks kamus)."""
import json,os
PATH='cekst-sn.js'
def _dict():
    v=[];ix={}
    def f(x):
        x=str(x or '')
        if x not in ix:ix[x]=len(v);v.append(x)
        return ix[x]
    return v,f
def emit(tap,L,ST,path=PATH,key=None):
    """L: {kelompok:[(tgl,sn,paket,sf),...]}; ST: {kunciSN:[tgl,tap,outlet]} (hanya SN yang ada di WL)."""
    key=key or (lambda v:(str(v).strip()[:-2] if str(v).strip().endswith('.0') else str(v).strip()).lstrip('0') or '0')
    G,g=_dict();D,d=_dict();F,f=_dict();K,k=_dict();P,p=_dict();O,o=_dict()
    rows=[]
    for gr,rs in L.items():
        for t,sn,pk,sf in rs:rows.append((int(key(sn)),g(gr),d(t),f(sf),k(pk)))
    rows.sort();W=[]
    for n,*v in rows:
        if W and W[-1][1]+1==n and W[-1][2:]==v:W[-1][1]=n
        else:W.append([n,n]+v)
    S=[];
    for n,v in sorted((int(a),b) for a,b in ST.items()):
        x=[d(v[0]),p(v[1]),o(v[2])]
        if S and S[-1][1]+1==n and S[-1][2:]==x:S[-1][1]=n
        else:S.append([n,n]+x)
    try:
        t0=open(path).read();C=json.JSONDecoder().raw_decode(t0[t0.index('=')+1:].lstrip())[0]
    except Exception:C={'T':{}}
    C['T'][tap]={'G':G,'D':D,'F':F,'K':K,'P':P,'O':O,'W':W,'S':S}
    open(path,'w').write('// Data per SN untuk Cek SN (tools/cekst_sn.py)\nwindow.CKS='+json.dumps(C,separators=(',',':'),ensure_ascii=False)+';\n')
    print('cekst-sn',tap,'WL',len(W),'rentang · ST',len(S),'rentang',os.path.getsize(path)//1024,'KB',file=__import__('sys').stderr)
