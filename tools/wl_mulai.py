#!/usr/bin/env python3
"""Batas awal dropingan WL bulan berjalan (tools/wl_mulai.txt). Dipakai cekst_build, cekst_tap, wl_tap, rekap_sn.
Manual (wl-tap.js saja): python3 tools/wl_mulai.py"""
import os,sys,json
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'wl_mulai.txt')
def mulai():
    try:return next((l.strip() for l in open(F) if l.strip() and not l.startswith('#')),'')
    except OSError:return ''
def ok(tgl):m=mulai();return not m or not tgl or str(tgl)[:10]>=m
BLN=['JAN','FEB','MAR','APR','MEI','JUN','JUL','AGU','SEP','OKT','NOV','DES']
def per_bulan(L):  # {'VF NOV':[(tgl,sn,..)],...} -> kelompok dipecah per bulan tanggal drop (mis. drop 1 Des -> 'VF DES')
    O={}
    for k,rows in L.items():
        if k.split(' ')[0] not in('VF','SA') or len(k.split(' '))!=2:O.setdefault(k,[]).extend(rows);continue
        for x in rows:
            d=str(x[0] or '');g=f"{k.split(' ')[0]} {BLN[int(d[5:7])-1]}" if len(d)>=7 and d[5:7].isdigit() else k
            O.setdefault(g,[]).append(x)
    return O
def saring_wlt(W):  # wl-tap.js: baris [tgl,...] (X: [grup,tgl,...])
    for v in W.values():
        for k in('VF','SA'):v[k]=[r for r in v.get(k,[]) if ok(r[0])]
        v['X']=[r for r in v.get('X',[]) if ok(r[1])]
    return W
def main(argv):
    p=os.path.join(os.path.dirname(F),'..','wl-tap.js');t=open(p).read();a=t.index('const WLT=')+10
    W=saring_wlt(json.loads(t[a:].rstrip().rstrip(';')))
    open(p,'w').write(t[:a]+json.dumps(W,ensure_ascii=False,separators=(',',':'))+';\n')
    print('wl-tap.js mulai',mulai(),{k:(len(v['VF']),len(v['SA'])) for k,v in W.items()})
if __name__=='__main__':main(sys.argv)
