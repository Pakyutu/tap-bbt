# Biometrik outlet (file "Outlet_Biometrik_Sumbagteng_2026_*.xlsx", sheet trx + Sheet1):
#  1) digipos-cvm.js: CV.v[id][4] = [Okt full, Okt periode sama (1-d), Nov MTD (1-d)] = trx Biometrik SUKSES channel Outlet (tervalidasi cocok 607/608 dgn export sebelumnya)
#  2) digipos.html: D.FR = Top 20 outlet TAP BBT (Sheet1 kolom "TOP 20" = TOP 20 OUTLET TAP, tap BAGAN BATU), nama/SF/kecamatan dari PJP (D.O), jumlah = Nov MTD, flag = jumlah>0
# Pakai: python3 tools/biometrik.py <file.xlsx> "DD Nov"   (lalu update status.json: Biometrik + FR Biometric)
import sys,json,re,collections,openpyxl
def kolom(h):
    """indeks kolom dari header (format file bisa bergeser: ada/tidak kolom Order ID)."""
    h=[str(x or '').strip().lower() for x in h]
    g=lambda *n:next(h.index(x) for x in n if x in h)
    return g('status registrasi'),g('channel'),g('outlet / ds id'),g('mode'),g('date1')
def hitung_trx(rows,d,bln=(10,11),idx=(6,8,9,11,12)):
    """rows sheet trx (tanpa header) -> {id outlet: [bulan lalu full, bulan lalu 1-d, bulan ini 1-d]} untuk trx Biometrik SUKSES channel Outlet."""
    c=collections.defaultdict(lambda:[0,0,0]);a,b,o,m,t=idx
    for r in rows:
        if r[0] is None or r[a]!='SUKSES' or r[b]!='Outlet' or r[m]!='Biometrik' or not r[t]:continue
        dt=r[t];oid=str(r[o])
        if dt.year!=2026 and not(dt.year==2025 and bln[0]==12):continue
        if dt.month==bln[0]:
            c[oid][0]+=1
            if dt.day<=d:c[oid][1]+=1
        elif dt.month==bln[1] and dt.day<=d:c[oid][2]+=1
    return c
def main(argv):
    from tapids import ALL,TD
    f,lab=argv[1],argv[2];d=int(lab.split()[0])
    w=openpyxl.load_workbook(f,read_only=True,data_only=True)
    it=w['trx'].iter_rows(values_only=True);idx=kolom(next(it))
    MON={'Jan':1,'Feb':2,'Mar':3,'Apr':4,'Mei':5,'Jun':6,'Jul':7,'Agu':8,'Sep':9,'Okt':10,'Nov':11,'Des':12}
    cur=MON[lab.split()[1][:3].title()] if len(lab.split())>1 else 11
    c=hitung_trx(it,d,((cur-2)%12+1,cur),idx)
    top={};topx={'BAGAN SIAPI-API':{},'UJUNG TANJUNG':{}}
    for r in (w['Sheet1'].iter_rows(min_row=5,values_only=True) if 'Sheet1' in w.sheetnames else ()):
        if r[2]=='TOP 20 OUTLET TAP' and r[5]=='BAGAN BATU':top.setdefault(str(r[0]),(r[3],r[4]))
        elif r[2]=='TOP 20 OUTLET TAP' and r[5] in topx:topx[r[5]].setdefault(str(r[0]),(r[3],r[4]))
    p='digipos-cvm.js';t=open(p).read();m=re.search(r'const CV=',t);CV,e=json.JSONDecoder().raw_decode(t[m.end():])
    for oid in ALL:
        if oid not in CV['v']:CV['v'][oid]=[[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
    ch=0
    for oid,v in CV['v'].items():
        n=c.get(oid,[0,0,0])
        if v[4]!=n:ch+=1
        v[4]=n
    CV.setdefault('dd',{})['4']='export '+lab
    t=t[:m.end()]+json.dumps(CV,ensure_ascii=False,separators=(',',':'))+t[m.end()+e:];open(p,'w').write(t)
    print('CV.v[4] berubah',ch,'dari',len(CV['v']),'| total Nov MTD',sum(v[4][2] for v in CV['v'].values()))
    p='digipos.html';s=open(p).read();i=s.index('const D=')+8;D,e=json.JSONDecoder().raw_decode(s[i:])
    O={str(o[0]):o for o in D['O']}
    rows=[]
    for oid,(kec,sf) in top.items():
        o=O.get(oid);n=c.get(oid,[0,0,0])[2]
        rows.append([oid,o[1] if o else '?',(o[4] if o else sf),(o[5] if o else kec),n,1 if n>0 else 0])
        if not o:print('tidak di PJP:',oid,kec,sf)
    rows.sort(key=lambda r:(r[2],r[3],r[0]))
    old={r[0] for r in D['FR']['rows']};D['FR']={'d':d,'rows':rows}
    s=s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[i+e:];open(p,'w').write(s)
    print('FR Top 20:',len(rows),'ikut',sum(r[5] for r in rows),'masuk',sorted({r[0] for r in rows}-old),'keluar',sorted(old-{r[0] for r in rows}))
    # FR Top 20 BAA & UJT -> data-tap.js
    for k,nmk in (('BAA','BAGAN SIAPI-API'),('UJT','UJUNG TANJUNG')):
        OO={o[0]:o for o in TD[k]['O']};rr=[]
        for oid,(kec,sf) in topx[nmk].items():
            o=OO.get(oid);n=c.get(oid,[0,0,0])[2]
            rr.append([oid,o[1] if o else '?',(o[4] if o else str(sf).title()),(o[5] if o else str(kec).title()),n,1 if n>0 else 0])
        rr.sort(key=lambda r:(r[2],r[3],r[0]));TD[k]['FR']={'d':d,'rows':rr}
        print('FR',k,len(rr),'ikut',sum(r[5] for r in rr))
    open('data-tap.js','w').write('window.TAPD='+json.dumps(TD,ensure_ascii=False,separators=(',',':'))+';\n')
    import top20_apply;top20_apply.main(['',str(d)])  # Top 20 resmi (tools/top20.txt) menimpa daftar Top 20 dari file
if __name__=='__main__':main(sys.argv)
