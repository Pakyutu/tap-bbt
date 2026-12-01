# Bangun data dashboard "Cek WL vs ST" (cekst-data.js).
# Pakai: python3 tools/cekst_build.py --wl WL_VF_SA_ST_Dropingan.xlsx [--byu WL_SA_BYU.xlsx] --pv raw_st_pv*.xlsx --sa raw_st_sp*.xlsx
# WL: sheet "VF NOV","VF OKT","SA NOV","SA OKT" (header baris 3: NO,TGL,SN,PAKET,SF / NO,TGL,MSISDN,SN,PAKET,SF).
# Raw ST: sheet berisi kolom No..SN..Date..Tap (PV: 'detail', bisa 2 blok kolom; SA: 'DETAIL NOMOR').
import sys,os,json,re,collections,datetime,argparse,openpyxl
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def key(v):
    s=str(v).strip();s=s[:-2] if s.endswith('.0') else s
    return s.lstrip('0') or '0'
def sfn(n):
    u=str(n or '').upper()
    for k,v in [('RINALDI','Rinaldi Al Islami'),('SYARIF','Ahmad Syarif Rambe'),('SAYRIF','Ahmad Syarif Rambe'),('SYARF','Ahmad Syarif Rambe'),('AFIF','Afif Alwan Syahridho'),('AFI ALWAN','Afif Alwan Syahridho'),('ALDI','Afif Alwan Syahridho'),('RIO','Rio Pranata Dani'),('NGIO','Rio Pranata Dani'),('MULKAN','Mulkan Azhar'),('MULKAB','Mulkan Azhar'),('IHSAN','Khoirul Ihsan Harahap'),('KHOIRUL','Khoirul Ihsan Harahap'),('GUSTI','Gusti Edwin'),('TEGUH','Teguh Ariwibowo'),('HERMAN','Herman Syahputra Harahap'),('TENGKU','Tengku Muhammad Sobry Amri'),('SOBRY','Tengku Muhammad Sobry Amri')]:
        if k in u:return v
    return ('Lainnya: '+str(n).strip()) if n else '(tanpa SF)'
def pk(p,sa=False):
    s=re.sub(r'\s+',' ',str(p).upper()).strip()
    m=re.match(r'(\d+)\s*GB\s*(\d+)\s*(H|HARI)\b',s)
    if m:return f'SA {m.group(1)}GB {m.group(2)}H' if sa else f'VF {m.group(1)}GB {m.group(2)} hari'
    if 'UNL' in s:return s.title()
    if 'SA' in s:
        g=re.search(r'(\d+)\s*GB',s);d=re.search(r'(\d+)\s*H\b',s)
        return 'SA '+('BYU ' if 'BYU' in s else '')+(g.group(1)+'GB' if g else '')+(' '+d.group(1)+'H' if d else '')
    return str(p).strip()
def comp(a):
    a=sorted(set(a),key=lambda x:(len(x),x));o=[]
    for s in a:
        if o and len(s)==len(o[-1][1]) and int(s)==int(o[-1][1])+1:o[-1][1]=s
        else:o.append([s,s])
    return [x[0] if x[0]==x[1] else x[0]+'-'+x[1] for x in o]
def ftime(path):
    import zipfile
    try:
        c=zipfile.ZipFile(path).read('docProps/core.xml').decode();m=re.search(r'<dcterms:modified[^>]*>([^<]+)',c)
        t=datetime.datetime.strptime(m.group(1)[:19],'%Y-%m-%dT%H:%M:%S')+datetime.timedelta(hours=7);return t.strftime('%Y-%m-%dT%H:%M')
    except Exception:return ''
def wl_sheet(wb,sheet,snc,pc,sfc,dc=1,start=3):
    out=[]
    if sheet not in wb.sheetnames:return out
    for i,r in enumerate(wb[sheet].iter_rows(values_only=True)):
        if i<start or len(r)<=snc or r[snc] is None:continue
        sn=str(r[snc]).strip();sn=sn[:-2] if sn.endswith('.0') else sn
        if not re.fullmatch(r'\d{8,}',sn):continue
        out.append((str(r[dc])[:10] if dc is not None else '',sn,pk(r[pc],sheet.startswith('SA') or sheet.upper().find('SA')>=0 and dc is None),sfn(r[sfc]) if sfc is not None else '(tanpa SF)'))
    return out
_MEMO={}
def _sel(r,i):return r[i] if i is not None and i<len(r) else None
def _baca(path,mesin):
    """Parse raw ST. mesin='calamine' (python-calamine, ±12x lebih cepat) atau 'openpyxl'.
    Sel calamine dinormalkan ke bentuk openpyxl: '' -> None, float bulat -> int (presisi sama: Excel menyimpan angka sebagai double)."""
    idx={};mxd='';cnt=[]
    if mesin=='calamine':
        from python_calamine import CalamineWorkbook
        cw=CalamineWorkbook.from_path(path)
        sheets=[(nm,sh.height,sh.iter_rows()) for nm in cw.sheet_names for sh in [cw.get_sheet_by_name(nm)]]
        V=lambda v:None if v=='' else (int(v) if isinstance(v,float) and v.is_integer() else v)
    else:
        wb=openpyxl.load_workbook(path,read_only=True,data_only=True)
        sheets=((ws.title,ws.max_row,ws.iter_rows(values_only=True)) for ws in wb.worksheets)
        V=lambda v:v
    for title,mr,it in sheets:
        hdr=None;blocks=[]
        for r in it:
            h=[str(x or '').strip().lower() for x in r]
            if 'sn' in h and 'date' in h:hdr=h;break
            if mr and mr<5:break
        if not hdr:continue
        for b,x in enumerate(hdr):
            if x=='sn':
                st_=max([k for k in range(b+1) if hdr[k]=='no'] or [0]);seg=hdr[st_:st_+31]
                g=lambda n:(st_+seg.index(n)) if n in seg else None
                blocks.append((b,g('date'),g('tap'),g('outlet name'),g('transaction status')))
        n=0
        for r in it:
            for sn,dt,tp,ol,ts in blocks:
                if len(r)<=sn:continue
                v=V(r[sn])
                if v is None:continue
                if ts is not None and str(V(_sel(r,ts))).strip().upper() not in('SUCCESS',''):continue
                dv=V(_sel(r,dt))
                idx[key(v)]=[str(dv)[:10],str(V(_sel(r,tp)) or '').strip() if tp is not None else '',str(V(_sel(r,ol)) or '').strip() if ol is not None else '']
                n+=1
                if dt is not None and dv is not None:
                    d=str(dv)[:10]
                    if re.fullmatch(r'\d{4}-\d\d-\d\d',d) and d>mxd:mxd=d
        cnt.append((title,n))
    return idx,mxd,cnt
def _index(path):
    """Baca satu file raw ST SEKALI -> (sig, {sn: [tgl, tap, outlet]} (baris terakhir menang), tanggal maks, [(sheet, jumlah baris)]).
    Hasil disimpan di memori dan di file sementara (pickle), supaya refresh_okt() dan cekst_tap.py di run yang sama
    tidak membaca ulang xlsx yang sama (membaca xlsx besar = bagian paling lambat bot)."""
    import pickle,tempfile,hashlib
    st=os.stat(path);sig=(os.path.abspath(path),st.st_size,st.st_mtime_ns)
    if sig in _MEMO:return _MEMO[sig]
    cf=os.path.join(tempfile.gettempdir(),'cekst_raw_'+hashlib.md5(repr(sig).encode()).hexdigest()+'.pkl')
    try:
        with open(cf,'rb') as f:res=pickle.load(f)
        if res[0]==sig:_MEMO[sig]=res;return res
    except Exception:pass
    try:idx,mxd,cnt=_baca(path,'calamine')
    except Exception:idx,mxd,cnt=_baca(path,'openpyxl')   # calamine tidak terpasang / gagal membaca: pakai openpyxl
    res=(sig,idx,mxd,cnt);_MEMO[sig]=res
    try:
        with open(cf,'wb') as f:pickle.dump(res,f,protocol=pickle.HIGHEST_PROTOCOL)
    except Exception:pass
    return res
def raw(paths,need,ST,mx):
    for path in paths:
        sig,idx,mxd,cnt=_index(path)
        for k in need:
            v=idx.get(k)
            if v is not None:ST[k]=list(v)
        if mxd and mxd>mx.get(path,''):mx[path]=mxd
        for title,n in cnt:print(path.split('/')[-1],title,'baris',n,file=sys.stderr)
def build(rows,ST,home='BAGAN BATU'):
    by=collections.OrderedDict();dd=collections.defaultdict(lambda:[0,0]);mon=collections.Counter();lain=collections.Counter()
    for d,s,p,n in rows:
        o=by.setdefault(n,{});x=o.setdefault(p,{'d':0,'s':0,'b':[]})
        x['d']+=1;st=ST.get(key(s))
        if st:
            x['s']+=1;mon[st[0][:7]]+=1
            if st[1] and st[1].upper()!=home:lain[st[1]]+=1
        else:x['b'].append(s)
        if d:dd[d][0]+=1;dd[d][1]+=bool(st)
    R=[]
    for n,o in by.items():
        P=[{'p':p,'d':x['d'],'s':x['s'],'b':comp(x['b'])} for p,x in sorted(o.items(),key=lambda z:-z[1]['d'])]
        R.append({'n':n,'d':sum(x['d'] for x in P),'s':sum(x['s'] for x in P),'p':P})
    R.sort(key=lambda o:(o['n'].startswith(('Lainnya','(tanpa')),-o['d']))
    return {'sf':R,'tgl':sorted([k,v[0],v[1]] for k,v in dd.items()),'mon':sorted(mon.items()),'lain':lain.most_common(10)}
def wl_nov(wb):
    """WL dasar format baru (WL_ST_VF__SA_<bulan>): satu sheet per tanggal; blok VF di kiri (SN,PAKET,SF) dan blok SA di kanan (MSISDN,SN,PAKET,SF); tanggal drop di baris 1; sheet TARGET ikut. Duplikat SN: ambil yang pertama."""
    V,S,sv,ss=[],[],set(),set()
    for ws in wb.worksheets:
        R=list(ws.iter_rows(values_only=True))
        if len(R)<4:continue
        h=[str(c).strip().upper() if c is not None else '' for c in R[2]]
        sns=[i for i,c in enumerate(h) if c=='SN']
        if not sns:continue
        dts=[str(c)[:10] for c in R[0] if c is not None and re.fullmatch(r'\d{4}-\d\d-\d\d.*',str(c))]
        for bi,c in enumerate(sns[:2]):
            d=dts[min(bi,len(dts)-1)] if dts else ''
            out,seen,sa=(V,sv,False) if bi==0 else (S,ss,True)
            for r in R[3:]:
                if len(r)<=c+2 or r[c] is None:continue
                sn=str(r[c]).strip();sn=sn[:-2] if sn.endswith('.0') else sn
                if not re.fullmatch(r'\d{8,}',sn) or key(sn) in seen:continue
                seen.add(key(sn));out.append((d,sn,pk(r[c+1],sa),sfn(r[c+2])))
    return V,S
def assemble(a):
    if a.wl:
        wb=openpyxl.load_workbook(a.wl,read_only=True,data_only=True)
        L={'VF NOV':wl_sheet(wb,'VF NOV',2,3,4),'VF OKT':wl_sheet(wb,'VF OKT',2,3,4),'SA NOV':wl_sheet(wb,'SA NOV',3,4,5),'SA OKT':wl_sheet(wb,'SA OKT',3,4,5)}
    else:L={'VF NOV':[],'VF OKT':[],'SA NOV':[],'SA OKT':[]}
    if getattr(a,'wlnov',None):  # WL dasar baru menggantikan VF NOV & SA NOV; OKT tetap dari --wl (kalau ada)
        L['VF NOV'],L['SA NOV']=wl_nov(openpyxl.load_workbook(a.wlnov,read_only=True,data_only=True))
    # WL tambahan (format baru: sheet VF / SA / WL Return, tanggal drop di baris 1 kolom C, data mulai baris 4)
    seen=set()
    for f in sorted(a.add,key=lambda f:str(next(openpyxl.load_workbook(f,read_only=True)['VF'].iter_rows(max_row=1,values_only=True))[2])):
        w=openpyxl.load_workbook(f,read_only=True,data_only=True)
        def tg(sh):
            try:return str(next(w[sh].iter_rows(max_row=1,values_only=True))[2])[:10]
            except Exception:return ''
        def rows(sh,snc,pc,sfc):
            out=[]
            if sh not in w.sheetnames:return out
            d=tg(sh)
            for i,r in enumerate(w[sh].iter_rows(values_only=True)):
                if i<3 or len(r)<=max(snc,sfc) or r[snc] is None:continue
                sn=str(r[snc]).strip();sn=sn[:-2] if sn.endswith('.0') else sn
                if re.fullmatch(r'\d{8,}',sn):out.append((d,sn,pk(r[pc],sh=='SA'),sfn(r[sfc])))
            return out
        ret={key(x[1]) for x in rows('WL Return',1,2,3)}
        nv=rows('VF',1,2,3);ns=rows('SA',2,3,4)
        kv={key(x[1]) for x in nv};ks={key(x[1]) for x in ns}
        b0=len(L['VF NOV'])
        # file --add bersifat kumulatif (tanggal header = tanggal file): SN yang sudah ada dari file --add sebelumnya tetap pakai tanggal drop pertamanya
        # SN yang sudah ada (WL dasar atau file --add sebelumnya) tetap pakai tanggal drop paling awal (file --add bisa memuat ulang SN lama dengan tanggal file)
        od={key(x[1]):x[0] for k in ('VF NOV','SA NOV') for x in L[k] if x[0]}
        mn=lambda x:(min(od[key(x[1])],x[0]) if x[0] else od[key(x[1])]) if key(x[1]) in od else x[0]
        nv=[(mn(x),)+x[1:] for x in nv];ns=[(mn(x),)+x[1:] for x in ns];seen|=kv|ks
        L['VF NOV']=[x for x in L['VF NOV'] if key(x[1]) not in ret|kv]+nv
        L['SA NOV']=[x for x in L['SA NOV'] if key(x[1]) not in ks]+ns
        print(f.split('/')[-1],'VF +',len(nv),'SA +',len(ns),'return',len(ret),'VF NOV',b0,'->',len(L['VF NOV']),file=sys.stderr)
    for f in sorted(getattr(a,'rekap',None) or []):  # Rekap SN Dropingan (satu baris per SN, tgl = Tgl Order): menimpa SN yang sama di VF NOV / SA NOV
        import rekap_sn
        R=rekap_sn.baca(f).get('BBT') or {'VF':[],'SA':[]}
        nv=[(x[0],x[1],x[2],x[4]) for x in R['VF']];ns=[(x[0],x[1],x[2],x[4]) for x in R['SA']]
        kv={key(x[1]) for x in nv}|{key(x[1]) for x in ns}
        L['VF NOV']=[x for x in L['VF NOV'] if key(x[1]) not in kv]+nv
        L['SA NOV']=[x for x in L['SA NOV'] if key(x[1]) not in kv]+ns
        print(f.split('/')[-1],'rekap VF +',len(nv),'SA +',len(ns),file=sys.stderr)
    if a.byu:
        b=openpyxl.load_workbook(a.byu,read_only=True,data_only=True)
        L['SA BYU']=wl_sheet(b,b.sheetnames[0],2,3,None,dc=None,start=4)
    for k in('VF OKT','SA OKT'):L.pop(k,None)  # WL Oktober tidak dipakai lagi (Cek WL hanya bulan berjalan)
    import wl_mulai  # dropingan sebelum tools/wl_mulai.txt dibuang (bulan berjalan)
    for k in('VF NOV','SA NOV'):
        n0=len(L[k]);L[k]=[x for x in L[k] if wl_mulai.ok(x[0])]
        if n0!=len(L[k]):print(k,'dibuang (sebelum',wl_mulai.mulai()+'):',n0-len(L[k]),file=sys.stderr)
    return wl_mulai.per_bulan(L)
def dm(L):
    # peta tanggal drop per rentang SN berurutan: {grup:[[sn_awal,sn_akhir,'YYYY-MM-DD'],...]} (angka tanpa nol di depan) -> umur SN belum ST di cekst.html
    D={}
    for k,rows in L.items():
        iv=[]
        for n,d in sorted((int(key(x[1])),x[0]) for x in rows if x[0]):
            if iv and iv[-1][2]==d and n==iv[-1][1]+1:iv[-1][1]=n
            else:iv.append([n,n,d])
        D[k]=iv
    return D
def drop_tp(L):
    TP=set()
    try:
        for ln in open(__file__.rsplit('/',1)[0]+'/cekst_terpakai.txt'):
            ln=ln.split('#')[0].strip()
            if not ln:continue
            x,_,y=ln.partition('-');y=y or x
            for v in range(int(x),int(y)+1):TP.add(key(str(v)))
    except FileNotFoundError:pass
    tpn={}
    for k in L:
        b=len(L[k]);L[k]=[x for x in L[k] if key(x[1]) not in TP];tpn[k]=b-len(L[k])
    return tpn
def refresh_okt(out,L,pv,sa):
    # Okt yang disalin dari build lama: cocokkan ulang SN "belum" ke raw ST terbaru (ST susulan setelah Okt ditutup)
    for gk in ('VF OKT','SA OKT'):
        if gk in L and L[gk]:continue
        g=out['G'].get(gk);paths=pv if gk.startswith('VF') else sa
        if not g or not paths:continue
        exp=lambda r:[str(v).zfill(len(r.split('-')[0])) for v in range(int(r.split('-')[0]),int(r.split('-')[-1])+1)]
        need={key(sn) for o in g['sf'] for p in o['p'] for r in p['b'] for sn in exp(r)}
        S2={};raw(paths,need,S2,{})
        iv=out['DM'].get(gk,[]);dget=lambda n:next((d for x,y,d in iv if x<=n<=y),None)
        tgl={t[0]:t for t in g['tgl']};mon=collections.Counter(dict(g['mon']));lain=collections.Counter(dict(g['lain']));mv=0
        for o in g['sf']:
            for p in o['p']:
                nb=[]
                for r in p['b']:
                    for sn in exp(r):
                        st=S2.get(key(sn))
                        if st:
                            p['s']+=1;o['s']+=1;mon[st[0][:7]]+=1;mv+=1
                            if st[1] and st[1].upper()!='BAGAN BATU':lain[st[1]]+=1
                            d=dget(int(key(sn)))
                            if d in tgl:tgl[d][2]+=1
                        else:nb.append(sn)
                p['b']=comp(nb)
        g['tgl']=sorted(tgl.values());g['mon']=sorted(mon.items());g['lain']=lain.most_common(10)
        print(gk,'dicocokkan ulang ke ST baru:',mv,'SN',file=sys.stderr)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--wl');ap.add_argument('--wlnov');ap.add_argument('--byu');ap.add_argument('--add',nargs='*',default=[]);ap.add_argument('--rekap',nargs='*',default=[]);ap.add_argument('--pv',nargs='*',default=[]);ap.add_argument('--sa',nargs='*',default=[]);a=ap.parse_args()
    L=assemble(a)
    STv,STs,mx={},{},{}
    raw(a.pv,{key(x[1]) for k in L if k.startswith('VF') for x in L[k]},STv,mx)
    raw(a.sa,{key(x[1]) for k in L if k.startswith('SA') for x in L[k]},STs,mx)
    out={'upd':(datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)+datetime.timedelta(hours=7)).strftime('%Y-%m-%dT%H:%M'),'cutVF':max([v for k,v in mx.items() if k in a.pv] or ['']),'cutSA':max([v for k,v in mx.items() if k in a.sa] or ['']),'G':{}}
    out['ft']={'wl':max([ftime(f) for f in [a.wl,a.wlnov] if f]+[ftime(f) for f in a.add]+[ftime(f) for f in a.rekap]),'pv':max([ftime(p) for p in a.pv] or ['']),'sa':max([ftime(p) for p in a.sa] or [''])}
    tpn=drop_tp(L);out['DM']=dm(L)
    # Oktober tidak dibangun ulang bila WL lama tidak diberikan: salin dari hasil sebelumnya (bulan sudah selesai)
    try:
        t0=open('cekst-data.js').read();old=json.JSONDecoder().raw_decode(t0[t0.index('const CK=')+9:])[0]
        pass  # Oktober tidak lagi disalin dari hasil lama (WL Oktober dibuang)
    except Exception:pass
    for k,rows in L.items():
        if not rows:continue
        st=STv if k.startswith('VF') else STs
        if not (a.pv if k.startswith('VF') else a.sa):continue
        out['G'][k]=build(rows,st)
        if tpn.get(k):out['G'][k]['tp']=tpn[k]
        print(k,sum(o['s'] for o in out['G'][k]['sf']),'/',len(rows),file=sys.stderr)
    try:
        import cekst_sn
        cekst_sn.emit('BBT',{k:rows for k,rows in L.items() if rows},{**STv,**STs},key=key)
    except Exception as e:print('cekst_sn gagal:',e,file=sys.stderr)
    refresh_okt(out,L,a.pv,a.sa)
    try:out['TAP']=old.get('TAP',{})
    except Exception:pass
    open('cekst-data.js','w').write('// Hasil cek WL dropingan vs ST Digipos (dibuat dari tools/cekst_build.py)\nconst CK='+json.dumps(out,separators=(',',':'),ensure_ascii=False)+';\n')
