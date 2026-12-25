# ST per outlet (VF Reg/By.U, SA Simpati/By.U) dari SURYA "ST Digipos per RS" (klik + di kolom ST PV/ST SA; semua TAP).
# Input teks: "id,pv_reg,pv_byu,sa_simpati,sa_byu;..." (PV by.U sudah termasuk Unlimited). Outlet yang tidak ada = 0.
# Argumen ke-2 (opsional) = teks Unlimited "id,pcs;..." (bagian dari PV By.U) -> kolom ke-11 baris outlet (o[10]).
# Outlet baru di tools/pjp_tambahan.txt ditambahkan ke master kalau belum ada.
# Pakai: python3 tools/st_surya.py <data.txt> [unlimited.txt] -> kolom vr/vb/ss/sb D.O (BBT, digipos.html) + BAA/UJT (data-tap.js)
import sys,json,os,re
def label_tgl(s,iso):
    """Ganti tanggal di judul 'ST ... update DD Mmm YYYY' supaya sama dengan data."""
    y,m,d=iso.split('-');t=f"{int(d)} {'Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov Des'.split()[int(m)-1]} {y}"
    return re.sub(r'(sub:"ST [^"]*?update )\d{1,2} [A-Za-z]{3} \d{4}',lambda g:g[1]+t,s)
def main(argv):
    M={}
    for r in open(argv[1]).read().strip().split(';'):
        x=r.split(',');M[x[0]]=[int(v) for v in x[1:5]]
    U={}
    if len(argv)>2:U={x.split(',')[0]:int(x.split(',')[1]) for x in open(argv[2]).read().strip().split(';')}
    P=[l.strip().split('|') for l in open(__file__.rsplit('/',1)[0]+'/pjp_tambahan.txt') if l.strip() and l[0]!='#']
    f='digipos.html';s=open(f).read();a=s.find('const D=')+8;D,e=json.JSONDecoder().raw_decode(s[a:])
    tp=open('data-tap.js').read();TD=json.loads(tp[len('window.TAPD='):tp.rindex(';')])
    ada={o[0] for o in D['O']}|{o[0] for x in TD.values() for o in x['O']}
    for i,nm,t,sf,hr,kc,*ex in P:
        ph=ex[0] if ex else '';lg=ex[1] if len(ex)>1 else ''
        if i in ada:
            for o in D['O']+[o for x in TD.values() for o in x['O']]:
                if o[0]==i and not o[2]:o[2]=ph
            if lg:(D if t=='BBT' else TD[t]).setdefault('U',{}).setdefault(i,lg)
            continue
        (D['O'] if t=='BBT' else TD[t]['O']).append([i,nm,ph,hr,sf,kc,0,0,0,0]);print('tambah',t,nm)
        if lg:(D if t=='BBT' else TD[t]).setdefault('U',{})[i]=lg
    old=[sum(o[k] for o in D['O']) for k in (6,7,8,9)]
    for o in D['O']:o[6:10]=M.get(o[0],[0,0,0,0]);o[10:]=[U[o[0]]] if U.get(o[0]) else []
    s=s[:a]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[a+e:]
    if os.environ.get('ST_TGL'):s=label_tgl(s,os.environ['ST_TGL'])
    open(f,'w').write(s)
    print('BBT lama',old,'baru',[sum(o[k] for o in D['O']) for k in (6,7,8,9)])
    hit=set(o[0] for o in D['O'])
    for k,x in TD.items():
        for o in x['O']:o[6:10]=M.get(o[0],[0,0,0,0]);o[10:]=[U[o[0]]] if U.get(o[0]) else [];hit.add(o[0])
        print(k,[sum(o[j] for o in x['O']) for j in (6,7,8,9)])
    open('data-tap.js','w').write('window.TAPD='+json.dumps(TD,ensure_ascii=False,separators=(',',':'))+';\n')
    print('ID SURYA tidak ada di master PJP:',len([i for i in M if i not in hit]),'| total file',[sum(v[j] for v in M.values()) for j in range(4)])
if __name__=='__main__':main(sys.argv)
