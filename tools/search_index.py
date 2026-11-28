#!/usr/bin/env python3
"""Indeks pencarian global (nav.js) -> search-index.js. BBT dari D.O di digipos.html, BAA/UJT dari data-tap.js.
Jalankan ulang setelah daftar outlet berubah: python3 tools/search_index.py"""
import re,json
h=open('digipos.html',encoding='utf-8').read()
m=re.search(r'const D=(\{.*?\});\n',h,re.S)
dec=json.JSONDecoder();i=h.index('const D=')+8
D,_=dec.raw_decode(h[i:])
rows=[[r[0],r[1],r[2],r[4],r[5],r[3],'BBT'] for r in D['O']]
t=open('data-tap.js',encoding='utf-8').read()
T,_=dec.raw_decode(t[t.index('=')+1:])
for k in('BAA','UJT'):
    rows+=[[r[0],r[1],r[2],r[4],r[5],r[3],k] for r in T.get(k,{}).get('O',[])]
open('search-index.js','w',encoding='utf-8').write('// Indeks pencarian global (tools/search_index.py): [id,nama,hp,sf,kec,pjp,tap]\nwindow.SIDX='+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+';\n')
from collections import Counter;print(len(rows),Counter(r[6] for r in rows))
