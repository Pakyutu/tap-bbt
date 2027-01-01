# Update data outlet Penjualan (penjualan.html D.O pv/sa, D.N NGRS) dari export SURYA:
#   python3 tools/surya_outlet.py --pv Detail_Outlet_PV_*.csv --sa Detail_Outlet_SA_*.csv --ngrs NGRS_2026_TRX.csv
# Layout array: 10 bulan (Jan–Okt) + Okt periode sama per cutoff (CP / CN) + Nov MTD per cutoff.
# Cutoff dibaca dari header "2026-10 MoM 1-DD". SF/PJP/nama outlet di D.O tidak diubah (master PJP).
import sys,os,json,argparse
from outlet_bulan import num,load,ym_add
def put(arr,cps,c,m10,okt,nov,n):
    # arr = 10 + n okt + n nov ; sisip/ganti kolom untuk cutoff c
    ok=arr[10:10+n];nv=arr[10+n:10+2*n]
    if c in cps:j=cps.index(c);ok[j]=okt;nv[j]=nov
    else:
        j=sum(1 for x in cps if x<c);ok.insert(j,okt);nv.insert(j,nov)
    return m10+ok+nv
def tot(items,f):return sum(f(x) for x in items)
def main(argv):
    ap=argparse.ArgumentParser();ap.add_argument('--pv');ap.add_argument('--sa');ap.add_argument('--ngrs');ap.add_argument('--dry',action='store_true');ap.add_argument('--paksa',action='store_true');a=ap.parse_args(argv[1:])
    p='penjualan.html';s=open(p).read();i=s.index('const D=')+8;D,e=json.JSONDecoder().raw_decode(s[i:])
    M0=D.get('M0','2026-01');rep=[];roll=None
    def guard(kind,get,M,m0,cur,rows,cps):
        """Bulan penuh di file harus sama persis dengan di aplikasi (bulan tutup tidak boleh berubah)."""
        nonlocal roll
        r=(m0!=M0)
        if roll is None:roll=r
        elif roll!=r:sys.exit('⛔ file tidak searah bulan (sebagian sudah bulan baru).')
        ids=[o for o in rows if get(o,'id') in M]
        if r:
            # ganti bulan: kolom 1..9 file = kolom 2..10 lama, bulan terakhir = bulan berjalan lama pada cutoff terakhir
            if not cps or cps[-1]<28:sys.exit(f'⛔ {kind}: bulan lama belum tutup (cutoff terakhir {cps[-1] if cps else None}), tidak bisa ganti bulan.')
            n=len(cps);old=tot(ids,lambda o:sum(get(o,'a')[1:10])+get(o,'a')[10+n+n-1]);new=tot(ids,lambda o:sum(M[get(o,'id')][0]))
        else:
            old=tot(ids,lambda o:get(o,'a')[9]);new=tot(ids,lambda o:M[get(o,'id')][0][9])
        if old and old!=new and not a.paksa:sys.exit(f'⛔ {kind.upper()}: bulan penuh di file {new} vs di aplikasi {old} (harus sama persis). Tidak dimasukkan; cek format file (--paksa untuk melewati).')
        return r
    for kind,f in (('pv',a.pv),('sa',a.sa)):
        if not f:continue
        c,cur,m0,h,M=load(f);cps=D['CP'];n=len(cps)
        r=guard(kind,lambda o,k:o['id'] if k=='id' else o[kind],M,m0,cur,D['O'],cps)
        if r and not (a.pv and a.sa):sys.exit('⛔ ganti bulan: kirim PV dan SA bersama.')
        miss=[]
        for o in D['O']:
            x=M.get(o['id'])
            if r:
                old=o[kind];base=old[1:10]+[old[10+n+n-1] if n else 0]
                if x is None:miss.append(o['nm']);m10,pr,cu=base,0,0
                else:m10,pr,cu=x[0],x[1],x[2]
                o[kind]=m10+[pr]+[cu]
            else:
                if x is None:miss.append(o['nm']);m10,pr,cu=o[kind][:10],0,0
                else:m10,pr,cu=x[0],x[1],x[2]
                o[kind]=put(o[kind],cps,c,m10,pr,cu,n)
        rep.append((kind,c,cur,tot(M.values(),lambda x:x[2]),'periode sama',tot(M.values(),lambda x:x[1]),'tidak ada',miss))
        cpv=c;D['M0']=m0;D['CM']=cur
    if a.pv or a.sa:
        if roll:D['CP']=[cpv];D['C']=cpv
        else:
            if cpv not in D['CP']:
                # jenis yang tidak dikirim di run ini diisi carry-forward cutoff sebelumnya (panjang array = CP); nilai asli menggantikan saat file jenis itu masuk
                n=len(D['CP']);j=sum(1 for x in D['CP'] if x<cpv)
                for kind,f in (('pv',a.pv),('sa',a.sa)):
                    if f:continue
                    for o in D['O']:
                        arr=o[kind];ok=arr[10:10+n];nv=arr[10+n:10+2*n]
                        ok.insert(j,ok[j-1] if j>0 else 0);nv.insert(j,nv[j-1] if j>0 else 0);o[kind]=arr[:10]+ok+nv
                D['CP']=sorted(D['CP']+[cpv])
            D['C']=max(D['C'],cpv)
    if a.ngrs:
        c,cur,m0,h,M=load(a.ngrs);cps=D['CN'];n=len(cps)
        r=(m0!=D.get('NM0','2026-01'));miss=[]
        if r and (not cps or cps[-1]<28):sys.exit('⛔ NGRS: bulan lama belum tutup, tidak bisa ganti bulan.')
        ids=[x for x in D['N'] if x['id'] in M and not M[x['id']][4]]  # id yang punya baris INFILTRASI tidak dibandingkan: data lama bisa terambil dari baris infiltrasi
        old=tot(ids,lambda x:sum(x['v'][1:10])+x['v'][10+n+n-1]) if r else tot(ids,lambda x:x['v'][9]);new=tot(ids,lambda x:sum(M[x['id']][0]) if r else M[x['id']][0][9])
        setuju={}  # revisi NGRS bulan penuh yang sudah disetujui pengguna: tools/ngrs_setuju.txt "YYYY-MM angka"
        try:
            for ln in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ngrs_setuju.txt')):
                ln=ln.split('#')[0].split()
                if len(ln)==2:setuju[ln[0]]=int(ln[1])
        except FileNotFoundError:pass
        bl=ym_add(m0,9)
        # revisi naik langsung dipakai (keputusan pengguna 1 Jan 2027), turun tetap ditahan
        if old and new<old and not a.paksa and setuju.get(bl)!=new:sys.exit(f'⛔ NGRS: bulan penuh ({bl}) di file {new} vs di aplikasi {old}. Tidak dimasukkan (--paksa untuk melewati).')
        if old and old!=new:print(f'✅ NGRS {bl}: revisi {old} -> {new} dipakai')
        for r_ in D['N']:
            x=M.get(r_['id'])
            if r:
                v=r_['v'];base=v[1:10]+[v[10+n+n-1] if n else 0]
                if x is None:miss.append(r_['nm']);r_['v']=base+[0,0]
                else:r_['v']=x[0]+[x[1],x[2]]
            else:
                if x is None:miss.append(r_['nm']);m10,pr,cu=r_['v'][:10],0,0
                else:m10,pr,cu=x[0],x[1],x[2]
                r_['v']=put(r_['v'],cps,c,m10,pr,cu,n)
        idn={r_['id'] for r_ in D['N']};T=h.index('TAP')
        new_=[k for k,x in M.items() if x[3][T].strip()=='BAGAN BATU' and k not in idn]
        D['CN']=[c] if r else (cps if c in cps else sorted(cps+[c]))
        rep.append(('ngrs',c,cur,tot([M[r_['id']] for r_ in D['N'] if r_['id'] in M],lambda x:x[2]),'periode sama',tot([M[r_['id']] for r_ in D['N'] if r_['id'] in M],lambda x:x[1]),'tidak ada',len(miss),'baru di file (TAP BBT, belum di D.N)',len(new_)))
        D['NM0']=m0;D['NCM']=cur
    for r_ in rep:print(*r_)
    print('M0',D.get('M0'),'CM',D.get('CM'),'CP',D['CP'],'CN',D['CN'],'C',D['C'])
    if not a.dry:
        s=s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[i+e:];open(p,'w').write(s)
    if not a.dry:
      try:  # tab NGRS di Digipos: sinkronkan ngrs-data.js dari penjualan.html + data-tap-pj.js
          sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import ngrs_data;ngrs_data.main(['ngrs_data'])
      except Exception as e:print('ngrs_data dilewati:',e)
if __name__=='__main__':main(sys.argv)
