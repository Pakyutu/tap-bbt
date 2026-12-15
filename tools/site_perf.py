# Performa site Rohil dari Monitoring Performance Region (sheet SITE LEVEL) -> siteperf-data.js (halaman siteperf.html)
# Pakai: python3 tools/site_perf.py <file.xlsx> ["DD Des"]
import sys,os,json,re,collections,datetime
CL='ROKAN HILIR'
EN={'Oct':'Okt','Aug':'Agu','Dec':'Des','May':'Mei'}
# (id,grup,nama,format, kolom Mtd/Mtd-1/Y-1)   format: rp=rupiah n=angka gb=payload k=ribuan
M=[('rev','Revenue','Revenue ALL','rp',[16,17,20]),('bb','Revenue','Revenue Broadband','rp',[27,28,31]),('vo','Revenue','Revenue Voice','rp',[44,45,46]),
('ar','Revenue',"ARPU '000",'n',[95,96,97]),('pl','Trafik','Payload (GB)','n',[38,39,40]),('cb','Trafik','CB','n',[53,54,55]),
('pu','User','Paying User','n',[58,59,63]),('pd','User','Paying User Data','n',[66,67,70]),('pg','User','Paying User Digital','n',[73,74,75]),('pv','User','Paying User Voice','n',[78,79,80]),
('du','User','Data User','n',[83,84,85]),('plu','User','Payload User','n',[88,89,92]),('so','SO','SO','n',[100,101,102]),
('bar','Broadband Pack','ALL · Revenue','rp',[108,109,110]),('bat','Broadband Pack','ALL · Trx','n',[113,114,115]),('bas','Broadband Pack','ALL · Subs','n',[118,119,120]),
('bcr','Broadband Pack','CVM · Revenue','rp',[123,124,125]),('bct','Broadband Pack','CVM · Trx','n',[128,129,130]),('bcs','Broadband Pack','CVM · Subs','n',[133,134,135]),
('bpr','Broadband Pack','PV · Revenue','rp',[138,139,140]),('bpt','Broadband Pack','PV · Trx','n',[143,144,145]),('bps','Broadband Pack','PV · Subs','n',[149,150,151]),
('bkr','Broadband Pack','Core · Revenue','rp',[154,155,156]),('bkt','Broadband Pack','Core · Trx','n',[159,160,161]),('bks','Broadband Pack','Core · Subs','n',[164,165,166]),
('cor','CVM','Outlet · Revenue','rp',[169,170,171]),('cot','CVM','Outlet · Trx','n',[174,175,176]),('cos','CVM','Outlet · Subs','n',[179,180,181]),
('cmr','CVM','MyTsel · Revenue','rp',[184,185,186]),('cmt','CVM','MyTsel · Trx','n',[189,190,191]),('cms','CVM','MyTsel · Subs','n',[194,195,196]),
('cur','CVM','UMB · Revenue','rp',[199,200,201]),('cut','CVM','UMB · Trx','n',[204,205,206]),('cus','CVM','UMB · Subs','n',[209,210,211]),
('lt','CVM','Lapser · Trx','n',[215,216,None]),('lr','CVM','Lapser · Revenue','rp',[218,219,None]),
('mau','CVM','MAU MyTelkomsel','n',[221,222,None]),('pur','CVM','Purchaser MyTelkomsel','n',[224,225,None])]
# kelompok nilai apa adanya: (id,grup,nama,[(label,kolom,fmt)])
RW=[('fc','Site Focus','Alasan Focus',[('Rev MTD',16,'rp'),('Bulan lalu',17,'rp'),('Minus',18,'rp'),('Minus %',24,'p'),('Jaringan',14,'t'),('Broadband',29,'rp'),('Paying User',60,'n'),('PU Data',68,'n'),('Downtime',246,'n')]),
('rr','SO','Renewal Rate',[('SO FM Mtd-1',105,'n'),('Renewal Mtd',106,'n'),('Rate',107,'p')]),
('fn','Lainnya','Custom Funneling',[('Lapser ByU',227,'n'),('SO ByU',228,'n'),('% FB Share Kec',229,'p'),('% ByU',230,'p'),('Tactical',231,'t')]),
('na','Lainnya','Network Assessment',[('RHI',232,'n'),('THI',234,'n'),('RCI',236,'n'),('Resume',238,'t')]),
('cs','Lainnya','Case Site (down >6 jam)',[('Power',244,'n'),('Transport',245,'n'),('Total',246,'n')]),
('hq','Lainnya','SSGJ HQ',[('Target Rev',247,'rp'),('Target MTD',248,'rp'),('Ach Rev',249,'p'),('Target PU',250,'n'),('Ach PU',251,'p'),('Target SO',252,'n'),('Ach SO',253,'p'),('Gap',254,'rp'),('Status Rev',255,'t'),('Loss Rev',256,'rp'),('Status SO',257,'t')])]
def num(v):
    if isinstance(v,bool) or v is None:return None
    if isinstance(v,(int,float)):return round(v,4) if abs(v)<10 else round(v)
    return None
def txt(v):
    v=str(v).strip() if v is not None else '';return v if v and v!='#N/A' else ''
def tap_peta():
    n=lambda x:re.sub(r'[^A-Z]','',x.upper())
    def blok(s,t):
        i=s.index(t)+len(t);return json.JSONDecoder().raw_decode(s[i:])[0]
    D=blok(open('penjualan.html').read(),'const D=');T=blok(open('data-tap-pj.js').read(),'window.TAPJ=')
    sj=open('digipos-site.js').read();SI=blok(sj,'const SITE=')['SI']
    O=[(o['id'],o['kec'],'BBT') for o in D['O']]+[(o['id'],o['kec'],k) for k in('BAA','UJT') for o in T[k]['O']]
    ks=collections.defaultdict(collections.Counter);ss=collections.defaultdict(collections.Counter)
    for i,kc,k in O:
        ks[n(kc)][k]+=1
        if i in SI:ss[SI[i][0]][k]+=1
    return n,ks,ss
def main(argv):
    import openpyxl
    wb=openpyxl.load_workbook(argv[1],read_only=True,data_only=True);ws=wb['SITE LEVEL']
    hd=list(ws.iter_rows(min_row=1,max_row=8,values_only=True))
    h3=next(([str(x or '').strip() for x in r] for r in hd if r and any(str(x or '').strip()=='Revenue ALL' for x in r)),None)
    if not h3:raise SystemExit('⛔ judul "Revenue ALL" tidak ada di 8 baris atas SITE LEVEL; struktur file berubah?')
    # kolom dipetakan lewat nama (judul grup / sub-judul) karena susunan kolom antar bulan beda (mis. Okt'26 belum ada USO, Case Site beda)
    i0=next(j for j,r in enumerate(hd) if r and 'Revenue ALL' in [str(x or '').strip() for x in r])
    g1,g2=hd[i0],hd[i0+2] if i0+2<len(hd) else ()
    def grp(c):
        j=c
        while j>=0 and not (g1[j] if j<len(g1) else None):j-=1
        return f"{g1[j] if j>=0 else ''}/{g2[c] if c<len(g2) else ''}"
    nama={};[nama.setdefault(grp(j),j) for j in range(max(len(g1),len(g2)))]
    PK=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'site_perf_kolom.json')))
    PT={int(c):nama.get(k) for c,k in PK.items()}
    off=sum(1 for c,k in PT.items() if k is not None and k!=c)
    hilang=[PK[str(c)] for c,k in PT.items() if k is None]
    if hilang:print('⚠️ kolom tidak ada di file ini:',hilang[:8])
    K=lambda c:c if c is None or c<15 else PT.get(c,c)
    du=next((r for r in hd if r and str(r[0] or '').strip()=='Data Update'),None)
    dv=[x for x in (du or [])[1:] if x not in (None,'')]
    tgl=argv[2] if len(argv)>2 and not argv[2].startswith('--') else (f"{int(dv[0]) if isinstance(dv[0],float) else dv[0]} {EN.get(str(dv[1]).split(chr(39))[0],str(dv[1]).split(chr(39))[0])}" if len(dv)>1 else '')
    out_f=argv[argv.index('--out')+1] if '--out' in argv else 'siteperf-data.js'
    n,ks,ss=tap_peta()
    cols=sorted({c for m in M for c in m[4] if c is not None}|{c for r in RW for _,c,_ in r[3]})
    ix={c:j for j,c in enumerate(cols)};tx={c for r in RW for _,c,f in r[3] if f=='t'}
    out=[];miss=0
    for r in ws.iter_rows(min_row=9,values_only=True):
        if not r[2] or str(r[2]).strip().upper()!=CL or not r[6]:continue
        sid=str(r[6]).strip();kec=txt(r[5])
        c=ss.get(sid) or ks.get(n(kec))
        tap=c.most_common(1)[0][0] if c else ''
        if not tap:miss+=1
        v=[((txt(r[K(c)]) if c in tx else num(r[K(c)])) if K(c) is not None and K(c)<len(r) else None) for c in cols]
        out.append([sid,txt(r[7]),kec,tap,txt(r[12]),txt(r[8]),txt(r[11]),txt(r[14]),txt(r[4])]+[v])
    if len(out)<150:raise SystemExit(f'⛔ hanya {len(out)} site Rohil (harapan >150); struktur file berubah?')
    G={'tgl':tgl,'C':cols,'M':[[a,b,c,d,[ix[x] if x is not None else -1 for x in e]] for a,b,c,d,e in M],'R':[[a,b,c,[[l,ix[k],f] for l,k,f in d]] for a,b,c,d in RW],'S':out}
    open(out_f,'w').write('window.SP='+json.dumps(G,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'OK {len(out)} site; data {tgl}; kolom dipetakan ulang {off}; tanpa TAP: {miss}; {len(cols)} kolom -> {out_f}')
if __name__=='__main__':main(sys.argv)
