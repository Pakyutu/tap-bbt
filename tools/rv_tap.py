#!/usr/bin/env python3
"""Redeem vs ST + rasio varian untuk semua TAP dari laporan Branch "VF <tgl>" (paste tab).
Pemakaian: python3 tools/rv_tap.py <paste.txt> <hari>
BBT -> RV[hari] & RX[hari]; BAA/UJT -> RVT[tap][hari] & RXT[tap][hari] (digipos-x.js). Reguler tidak tampil di RX (lewat RV)."""
import sys,re,json,pathlib
P=pathlib.Path(__file__).resolve().parent.parent/'digipos-x.js'
TAPS={'BBT':['TAP BAGAN BATU','KUBU','BANGKO PUSAKO','KUBU BABUSSALAM','BAGANSINEMBAH','SIMPANG KANAN','BALAI JAYA','BAGAN SINEMBAH RAYA'],
 'BAA':['TAP BAGAN SIAPI-API','PEKAITAN','BANGKO','BATU HAMPAR','SINABOI','PASIR LIMAU KAPAS'],
 'UJT':['TAP UJUNG TANJUNG','RANTAU KOPAR','TANJUNG MEDAN','PUJUD','TANAH PUTIH','RIMBA MELINTANG','TANAH PUTIH TANJUNG MELAWAN']}
CL='CLUSTER ROKAN HILIR'
def n(x):
    x=x.strip().replace('%','')
    if x in('','-'):return 0.0
    return float(x.replace(',',''))
def baca_paste(f):
    src={};on=False
    for ln in open(f,encoding='utf8',errors='ignore'):
        c=ln.rstrip('\n').split('\t');k=c[0].strip().upper().strip('"')
        if k==CL:on=True
        if on and len(c)>=28 and k not in src:src[k]=c
    return src
def rv(src,k):return [k]+[n(src[k][i]) for i in range(1,14)]
def rx(src,k):
    c=src[k];U=[n(c[28]),n(c[29]),n(c[31]),n(c[32])] if len(c)>32 else [0,0,0,0]
    return ([k,n(c[14]),n(c[15]),n(c[17]),n(c[18]),n(c[19]),n(c[21]),n(c[22])],[k,n(c[23]),n(c[24]),n(c[26]),n(c[27])],[k]+U)
def pack(src,names):
    B,S,U=[],[],[]
    for k in names:b,s,u=rx(src,k);B.append(b);S.append(s);U.append(u)
    return {'B':B,'S':S,'U':U}
def getj(s,name):
    m=re.search(r'^const '+name+r'=(\{.*\});$',s,re.M);return m,(json.loads(m.group(1)) if m else None)
def main(argv):
    f,day=argv[1],argv[2];bln=argv[3] if len(argv)>3 else None
    src=baca_paste(f)
    need=[x for v in TAPS.values() for x in v]+[CL]
    miss=[x for x in need if x not in src]
    if miss:sys.exit(f'baris tidak ada: {miss}')
    s=P.read_text()
    mV,V=getj(s,'RV')
    if mV is None:  # RV ditulis dengan spasi setelah ':' -> parse manual
        i=s.index('const RV=')+9;V,e=json.JSONDecoder().raw_decode(s[i:])
    mm=re.search(r'^const RVM="([\d-]+)";$',s,re.M);lama=mm.group(1) if mm else '2026-11'
    _,X=getj(s,'RX');X=X or {};_,VT=getj(s,'RVT');VT=VT or {};_,XT=getj(s,'RXT');XT=XT or {}
    if bln and bln!=lama:V,X,VT,XT={},{},{},{}  # ganti bulan: MTD baru, hari-hari bulan lalu dibuang (arsip menyimpan)
    bln=bln or lama
    V[day]=[rv(src,k) for k in TAPS['BBT']];X[day]=pack(src,TAPS['BBT'])
    for t in('BAA','UJT'):
        VT.setdefault(t,{})[day]=[rv(src,k) for k in TAPS[t]];XT.setdefault(t,{})[day]=pack(src,TAPS[t])
    # gabungan Cluster Rohil: baris total cluster (diberi awalan TAP supaya dianggap total) + semua kecamatan
    tot='TAP CLUSTER ROHIL';kec=[k for t in TAPS for k in TAPS[t][1:]]
    VT.setdefault('ALL',{})[day]=[[tot]+rv(src,CL)[1:]]+[rv(src,k) for k in kec]
    a=pack(src,[CL]+kec)
    for q in a:a[q][0][0]=tot
    XT.setdefault('ALL',{})[day]=a
    js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
    lines=s.split('\n');out=[]
    for ln in lines:
        if ln.startswith('const RV='):ln='const RV='+js(V)+';'
        elif ln.startswith('const RX='):ln='const RX='+js(X)+';'
        elif ln.startswith('const RVT=') or ln.startswith('const RXT=') or ln.startswith('const RVM='):continue
        out.append(ln)
        if ln.startswith('const RX='):out+=['const RVT='+js(VT)+';','const RXT='+js(XT)+';','const RVM="'+bln+'";']
    txt='\n'.join(out)
    if 'const RX=' not in txt:sys.exit('RX tidak ada')
    P.write_text(txt);print('OK',day,{t:len(v) for t,v in VT.items()},'RV BBT hari',sorted(V,key=int))
if __name__=='__main__':main(sys.argv)
