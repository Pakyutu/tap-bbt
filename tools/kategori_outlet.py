#!/usr/bin/env python3
"""Kategori outlet (Top 100, Top 20, OSAKA, OSB) per ID -> kategori-outlet.js: window.KAT={id:[t100,t20,osaka,osb]}
Sumber: top100.js, tools/top20.txt, HQ.osk di digipos-hq.js (sama dengan menu Fokus Digipos).
Ditampilkan sebagai label di detail outlet (Penjualan & Digipos). Dipanggil otomatis oleh top100_apply.py, top20_apply.py, outlet_osaka.py.
Pakai: python3 tools/kategori_outlet.py"""
import sys,os,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def main(argv):
    t1=set(json.loads(open(os.path.join(R,'top100.js')).read().split('=',1)[1].strip().rstrip(';')))
    t2={l.split('\t')[0].strip() for l in open(os.path.join(R,'tools','top20.txt')) if l.strip() and not l.startswith('#')}
    s=open(os.path.join(R,'digipos-hq.js')).read();H=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
    os_=(H.get('osk') or {}).get('v',{})
    K={}
    for i in t1|t2|set(os_):
        o=os_.get(i,[]);v=[1 if i in t1 else 0,1 if i in t2 else 0,1 if (o[:1] and o[0]) or (o[1:2] and o[1]) else 0,1 if o[2:3] and o[2] else 0]
        if any(v):K[i]=v
    js=('window.KAT='+json.dumps(K,separators=(',',':'))+';\n'
        "// label kategori untuk detail outlet: katTag(id) -> HTML\n"
        "window.katTag=function(id){var v=(window.KAT||{})[String(id)];if(!v)return '';var n=[['💯','Top 100'],['🏆','Top 20'],['🏫','OSAKA'],['🏦','OSB']];"
        "return v.map(function(x,i){return x?'<span class=\"ktg ktg'+i+'\">'+n[i][0]+' '+n[i][1]+'</span>':''}).join('')};\n"
        "(function(){if(document.getElementById('ktgcss'))return;var s=document.createElement('style');s.id='ktgcss';"
        "s.textContent='.ktg{display:inline-flex;align-items:center;gap:3px;margin:2px 4px 2px 0;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:600;white-space:nowrap;border:1px solid var(--bd,#e3e8f0);background:var(--soft,rgba(127,127,127,.08))}"
        ".ktg0{color:#b7791f}.ktg1{color:#c8102e}.ktg2{color:#1a73e8}.ktg3{color:#0f8a52}.ktgw{display:inline;margin-left:4px}.ktgi{margin-left:5px;font-size:12px;letter-spacing:1px}';document.head.appendChild(s)})();\n")
    open(os.path.join(R,'kategori-outlet.js'),'w').write(js)
    print(f'kategori-outlet.js: {len(K)} outlet (Top100 {sum(v[0] for v in K.values())}, Top20 {sum(v[1] for v in K.values())}, OSAKA {sum(v[2] for v in K.values())}, OSB {sum(v[3] for v in K.values())})')
if __name__=='__main__':main(sys.argv)
