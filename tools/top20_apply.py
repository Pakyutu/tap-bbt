#!/usr/bin/env python3
"""Top 20 Outlet TAP resmi (tools/top20.txt) -> FR Biometric Top 20 semua TAP:
  BBT: D.FR di digipos.html, BAA/UJT: TAPD[k].FR di data-tap.js. Filter Top 20 di app membaca daftar ini (top20()).
  rows = [id, nama, SF, kecamatan, jumlah registrasi biometrik Nov MTD (CV.v[id][Biometrik][2]), ikut (1 bila >0)]
Dipanggil otomatis oleh biometrik.py dan st_nota.py. Manual: python3 tools/top20_apply.py [hari_data]
  hari_data diisi -> FR.d diganti & status "FR Biometric" diperbarui; kosong -> tanggal FR lama dipertahankan."""
import sys,os,json,datetime
R0=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
TAPK={'BAGAN BATU':'BBT','BAGAN SIAPI-API':'BAA','UJUNG TANJUNG':'UJT'}

def daftar():
    L={'BBT':[],'BAA':[],'UJT':[]}
    for ln in open(os.path.join(R0,'tools','top20.txt'),encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'):continue
        c=[x.strip() for x in ln.rstrip('\n').split('\t')]
        if len(c)<5 or c[4] not in TAPK:sys.exit(f'❌ baris top20.txt salah: {ln.strip()}')
        L[TAPK[c[4]]].append(c)
    return L

def main(argv):
    hari=int(argv[1]) if len(argv)>1 and argv[1].isdigit() else None
    L=daftar()
    t=open(os.path.join(R0,'digipos-cvm.js')).read();a=t.index('const CV=')+9;CV=json.JSONDecoder().raw_decode(t[a:])[0]
    bi=CV['g'].index('Biometrik')
    n=lambda i:int(((CV['v'].get(i) or [[0,0,0]]*(bi+1))[bi] or [0,0,0])[2])
    def rows(lst,O):
        r=[]
        for c in lst:
            o=O.get(c[0]);k=n(c[0])
            r.append([c[0],o[1] if o else c[1],o[4] if o else c[2].title(),o[5] if o else '?',k,1 if k>0 else 0])
            if not o:print('⚠️ tidak di PJP:',c[0],c[1])
        r.sort(key=lambda x:(x[2],x[3],x[0]));return r
    p=os.path.join(R0,'digipos.html');s=open(p).read();i=s.index('const D=')+8;D,e=json.JSONDecoder().raw_decode(s[i:]);e+=i
    d=hari or (D.get('FR') or {}).get('d')
    D['FR']={'d':d,'rows':rows(L['BBT'],{str(o[0]):o for o in D['O']})}
    open(p,'w').write(s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[e:])
    q=os.path.join(R0,'data-tap.js');u=open(q).read();TD=json.loads(u[u.index('=')+1:u.rstrip().rindex(';')])
    for k in('BAA','UJT'):
        dk=hari or (TD[k].get('FR') or {}).get('d') or d
        TD[k]['FR']={'d':dk,'rows':rows(L[k],{str(o[0]):o for o in TD[k]['O']})}
    open(q,'w').write('window.TAPD='+json.dumps(TD,ensure_ascii=False,separators=(',',':'))+';\n')
    if hari:
        sp=os.path.join(R0,'status.json');j=json.load(open(sp))
        td=datetime.date.today();y,m=td.year,td.month
        if hari>td.day:y,m=(y,m-1) if m>1 else (y-1,12)
        iso=f'{y}-{m:02d}-{hari:02d}'
        for it in j['items']:
            if it['n']=='FR Biometric':it['d']=iso
        json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
    print('✅ Top 20 resmi:',', '.join(f'{k} {len(v)} outlet' for k,v in L.items()),'· FR data',d)
if __name__=='__main__':
    main(sys.argv)
    import kategori_outlet;kategori_outlet.main([])  # label kategori di detail outlet
