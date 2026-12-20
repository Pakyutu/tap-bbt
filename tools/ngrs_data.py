"""NGRS per TAP untuk tab Digipos (Trx): baca D.N (BBT, penjualan.html) + TAPJ[BAA|UJT].N (data-tap-pj.js) -> ngrs-data.js.
Baris: [id, nama, kat, M-1 periode sama, M berjalan, 10 bulan penuh..., no RS]. Jalankan setelah surya_outlet.py/pj_tap.py (otomatis dipanggil robot & bot)."""
import json,os,re,sys,datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def baris(N,cps):
    n=max(1,len(cps));out=[]
    for r in N:
        v=r['v']
        if len(v)<10+2*n:continue
        out.append([str(r['id']),r['nm'],r.get('kat') or 'Reguler',v[10+n-1],v[10+2*n-1]]+v[:10]+[str(r.get('rs') or '')])
    return out

def hitung(html,tapjs):
    k=html.index('const D=')+8;D=json.JSONDecoder().raw_decode(html[k:])[0]
    i=tapjs.index('{');J=json.JSONDecoder().raw_decode(tapjs[i:])[0]
    T={'BBT':baris(D['N'],D['CN'])}
    for t in ('BAA','UJT'):
        x=J[t];T[t]=baris(x['N'],[x.get('NC') or x.get('C')])
    return {'c':D['CN'][-1],'m0':D.get('NM0'),'cm':D.get('NCM'),'T':T}

def main(argv):
    html=open(os.path.join(R,'penjualan.html'),encoding='utf-8').read();tapjs=open(os.path.join(R,'data-tap-pj.js'),encoding='utf-8').read()
    d=hitung(html,tapjs)
    if not all(d['T'].values()):sys.exit('⛔ NGRS: salah satu TAP kosong, ngrs-data.js tidak diubah.')
    p=os.path.join(R,'ngrs-data.js');new='window.NGRS='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n'
    if os.path.exists(p) and open(p,encoding='utf-8').read()==new:print('NGRS data sama, tidak diubah');return 3
    open(p,'w',encoding='utf-8').write(new);print('NGRS',{k:len(v) for k,v in d['T'].items()},'cutoff',d['c'],d['cm']);return 0
if __name__=='__main__':sys.exit(main(sys.argv) or 0)
