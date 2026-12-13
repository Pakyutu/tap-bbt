# Penjualan VF (pcs) outlet PJP per site -> SITE.P di digipos-site.js (menggantikan Revenue VF site dari file PJP+Site yang basi)
# P[site] = [bulan lalu periode sama, bulan berjalan MTD]; sumber: D.O di penjualan.html (BBT) + data-tap-pj.js (BAA/UJT), array pv = 10 bulan + periode sama + MTD.
# Pakai: python3 tools/site_jual.py
import json
def blok(s,tanda):
    i=s.index(tanda)+len(tanda);o,e=json.JSONDecoder().raw_decode(s[i:]);return o
def main(argv):
    p=open('digipos-site.js').read();i=p.index('const SITE=')+11
    SITE,end=json.JSONDecoder().raw_decode(p[i:]);SI=SITE['SI']
    ph=open('penjualan.html').read();D=blok(ph,'const D=')
    OO=list(D['O'])
    tj=open('data-tap-pj.js').read();T=blok(tj,'window.TAPJ=')
    for k in ('BAA','UJT'):OO+=T.get(k,{}).get('O',[])
    P={};seen=set()
    for o in OO:
        if o['id'] in seen or o['id'] not in SI:continue
        seen.add(o['id']);a=o['pv']
        n=(len(a)-10)//2
        if n<1:continue
        x=P.setdefault(SI[o['id']][0],[0,0]);x[0]+=a[10+n-1];x[1]+=a[10+2*n-1]  # cutoff terbaru
    SITE['P']=P
    open('digipos-site.js','w').write(p[:i]+json.dumps(SITE,ensure_ascii=False,separators=(',',':'))+p[i+end:])
    print('OK',len(P),'site;',len(seen),'outlet; total',sum(v[0] for v in P.values()),'->',sum(v[1] for v in P.values()))
if __name__=='__main__':
    import sys;main(sys.argv)
