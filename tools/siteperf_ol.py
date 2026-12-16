#!/usr/bin/env python3
"""Peta & outlet per site untuk halaman Performa Site -> siteperf-ol.js
window.SPO={L:{site:[lat,lng]}, O:{site:[[nama,id,sf,hari_pjp,tap],...]}}
Sumber: digipos-site.js (SITE.S lat/lng, SITE.SI outlet->site) + outlet PJP BBT (digipos.html) & BAA/UJT (data-tap.js).
Dipanggil otomatis oleh site_pjp.py. Pakai: python3 tools/siteperf_ol.py"""
import sys,os,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def main(argv):
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    from tapids import D,TD
    s=open(os.path.join(R,'digipos-site.js')).read();i=s.index('const SITE=')+11;S,_=json.JSONDecoder().raw_decode(s[i:])
    L={k:[v[4],v[5]] for k,v in S.get('S',{}).items() if isinstance(v[4],(int,float)) and isinstance(v[5],(int,float))}
    O={}
    for tap,rows in [('BBT',D['O'])]+[(k,x['O']) for k,x in TD.items()]:
        for o in rows:
            si=(S['SI'].get(o[0]) or [None])[0]
            if si:O.setdefault(si,[]).append([o[1],o[0],o[4],o[3],tap])
    for v in O.values():v.sort(key=lambda x:(x[2],x[0].lower()))
    open(os.path.join(R,'siteperf-ol.js'),'w').write('window.SPO='+json.dumps({'L':L,'O':O},ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'siteperf-ol.js: {len(L)} site berkoordinat, {sum(len(v) for v in O.values())} outlet di {len(O)} site')
if __name__=='__main__':main(sys.argv)
