#!/usr/bin/env python3
"""Robot SURYA: login otomatis (SURYA_USER / SURYA_PASS dari GitHub Secrets) -> tarik data -> cek -> jalankan skrip pengolah.
Pakai: python3 tools/surya_robot.py [--kering] [--langkah st,soh,gudang,mom,tren]
  --kering = tarik & cek saja (hasil di /tmp/robot), TIDAK menulis file data.
Tiap langkah mandiri: gagal/janggal -> dilewati & dilaporkan (Telegram bila TG_TOKEN/TG_CHAT ada), data tidak diubah, tidak mengarang angka."""
import os,sys,re,json,subprocess,datetime,urllib.request,urllib.parse,html as H
BASE='https://www.inventorymsp.my.id'
OUT='/tmp/robot'
TAPS={'BBT':'BAGAN BATU','BAA':'BAGAN SIAPI-API','UJT':'UJUNG TANJUNG'}
class Gagal(Exception):pass

def sesi():
    import requests
    s=requests.Session();s.headers['User-Agent']='Mozilla/5.0 (X11; Linux x86_64) robot-surya'
    return s
def soup(t):
    from bs4 import BeautifulSoup
    return BeautifulSoup(t,'lxml')
def tx(c):return re.sub(r'\s+',' ',c.get_text(' ',strip=True)).strip()
def rows(t):return [[tx(c) for c in r.find_all(['td','th'],recursive=False)] for r in t.find_all('tr')]
def num(v):
    v=(v or '').strip()
    if v in('','-','–','—'):return 0
    m=re.match(r'^[+\-−]?\s*[\d.,]+',v)
    if not m:return 0
    x=m.group(0).replace(' ','').replace('−','-').replace('+','')
    x=re.sub(r'[.,](?=\d{3}(?!\d))','',x)  # pemisah ribuan titik/koma
    return int(float(x.replace(',','.')))

def get(s,u,**k):
    r=s.get(u if u.startswith('http') else BASE+u,timeout=60,**k)
    if r.status_code!=200:raise Gagal(f'{u} -> HTTP {r.status_code}')
    if 'name="password"' in r.text[:20000] and 'Inventory Login' in r.text[:20000]:raise Gagal('sesi SURYA habis / login ditolak')
    return r

def login(s):
    u,p=os.environ.get('SURYA_USER'),os.environ.get('SURYA_PASS')
    if not u or not p:raise Gagal('SURYA_USER/SURYA_PASS belum diisi di GitHub Secrets')
    r=s.get(BASE+'/',timeout=30);m=re.search(r'name="_token"\s+value="([^"]+)"',r.text)
    if not m:raise Gagal('halaman login berubah (token tidak ditemukan)')
    s.post(BASE+'/logins',data={'_token':m.group(1),'username':u,'password':p},timeout=30)
    r=s.get(BASE+'/surya/dashboard?sales_view=chart',timeout=60)
    if 'name="password"' in r.text or r.status_code!=200:raise Gagal('login SURYA gagal (username/password salah)')
    return r.text

def notif(t):
    tok,ch=os.environ.get('TG_TOKEN'),os.environ.get('TG_CHAT');print(t)
    if tok and ch:
        try:urllib.request.urlopen(urllib.request.Request(f'https://api.telegram.org/bot{tok}/sendMessage',urllib.parse.urlencode({'chat_id':ch,'text':t[:3500]}).encode()),timeout=20)
        except Exception as e:print('notif gagal',e)

BLN={'januari':1,'februari':2,'maret':3,'april':4,'mei':5,'juni':6,'juli':7,'agustus':8,'september':9,'oktober':10,'november':11,'desember':12}
def cutoff(html):
    m=re.search(r'Cutoff\s+(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})',html)
    if not m or m.group(2).lower() not in BLN:raise Gagal('tanggal cutoff dashboard tidak ditemukan')
    return datetime.date(int(m.group(3)),BLN[m.group(2).lower()],int(m.group(1)))
def wib():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).date()
def jalan(*a):
    r=subprocess.run([sys.executable,*map(str,a)],capture_output=True,text=True)
    print(r.stdout[-1500:],r.stderr[-800:])
    if r.returncode:raise Gagal(f'{a[0]} gagal: '+(r.stderr or r.stdout)[-300:])
    return r.stdout
def tulis(n,t):
    os.makedirs(OUT,exist_ok=True);p=f'{OUT}/{n}';open(p,'w').write(t);return p

ctx_st={}
# ---------- ST (ST Digipos per RS) ----------
def ambil_st(s):
    ST=[];UN=[];hal=1;tot=0
    while hal<200:
        r=get(s,f'/surya/monitoring-st-digipos?page={hal}');d=soup(r.text)
        t=next((t for t in d.find_all('table') if t.find('tr') and 'ID RS Digipos' in tx(t.find('tr'))),None)
        if not t:raise Gagal('tabel ST tidak ditemukan (format berubah)')
        R=rows(t)[1:];R=[x for x in R if x and re.fullmatch(r'\d+',x[0])]
        if not R:break
        w=d.find(attrs={'data-rs-products-url':True})
        if not w:raise Gagal('URL rincian ST tidak ada (format berubah)')
        j=s.get(H.unescape(w['data-rs-products-url']),headers={'Accept':'application/json','X-Requested-With':'XMLHttpRequest'},timeout=60)
        if j.status_code!=200:raise Gagal(f'rincian ST HTTP {j.status_code}')
        J=j.json()
        for x in R:
            i=x[0];v=J.get(i)
            if v is None:raise Gagal(f'rincian ST outlet {i} tidak ada')
            pv=num(x[13]);sa=num(x[17])
            if pv!=v['pv_regular']+v['pv_byu'] or sa!=v['sa_simpati']+v['sa_byu']+v.get('sa_unknown',0):
                raise Gagal(f'rincian ST {i} tidak cocok dengan total ({pv}/{sa} vs {v})')
            if v['pv_regular'] or v['pv_byu'] or v['sa_simpati'] or v['sa_byu']:
                ST.append(f"{i},{v['pv_regular']},{v['pv_byu']},{v['sa_simpati']},{v['sa_byu']}")
            if v['pv_byu_unlimited']:UN.append(f"{i},{v['pv_byu_unlimited']}")
            tot+=1
        hal+=1
    m=re.search(r'Update terakhir:\s*(\d{1,2})\s+([A-Za-z]{3})\w*\s+(\d{4})',d.get_text(' '))
    if m and m.group(2).lower() in BLN3:ctx_st['d']=datetime.date(int(m.group(3)),BLN3[m.group(2).lower()],int(m.group(1)))
    mj=re.search(r'Update terakhir:\s*\d{1,2}\s+\w+\s+\d{4}\s+jam\s*(\d{1,2})[.:](\d{2})',d.get_text(' '))
    if mj:ctx_st['j']=f'{(int(mj.group(1))-7)%24:02d}:{mj.group(2)}:00'  # jam update SURYA (WIB) disimpan sebagai UTC, sama seperti item status lain
    if tot==0 and wib().day<=3:return None  # awal bulan: halaman ST bulan baru masih kosong
    if tot<800:raise Gagal(f'outlet ST terlalu sedikit ({tot}) - dicurigai anomali')
    a=tulis('st.txt',';'.join(ST));b=tulis('unl.txt',';'.join(UN))
    print('ST outlet',tot,'ber-ST',len(ST),'unlimited',len(UN));return a,b,tot

# ---------- Stock on Hand ----------
def ambil_soh(s):
    out={};sisa=None
    for fam in('PV','SA'):
        for k,nm in TAPS.items():
            r=get(s,f'/surya/stock-on-hand?family={fam}'+('' if k=='BBT' else '&tap='+urllib.parse.quote(nm)))
            d=soup(r.text);t=next((t for t in d.find_all('table') if 'Nama SF' in tx(t.find('tr'))),None)
            if not t:raise Gagal('tabel Stock on Hand tidak ditemukan')
            R=[x for x in rows(t)[1:] if len(x)>=10 and x[1]==nm and x[9].startswith('STOCK')]
            m=re.search(r'sisa hari kerja \((\d+) hari\)',d.get_text(' '));sisa=sisa or (int(m.group(1)) if m else None)
            if not R:raise Gagal(f'SOH {fam} {k} kosong')
            out[(fam,k)]=R
    if not sisa:raise Gagal('sisa hari kerja tidak ditemukan')
    return out,sisa

# ---------- Stock Gudang (CSV) ----------
def ambil_gudang(s):
    a=get(s,'/sisastock/export/csv?mode=all').text;b=get(s,'/sisastock/export/csv?mode=sf').text
    if a.count('\n')<3 or b.count('\n')<30:raise Gagal('CSV stock gudang terlalu pendek')
    return tulis('sgall.csv',a),tulis('sgsf.csv',b)

# ---------- MoM Petugas ----------
KEYM={'pv_all':'PV','sa_all':'SA','pv_reg':'PVR','pv_byu':'PVB','sa_simpati':'SAS','sa_byu':'SAB'}
def ambil_mom(s,tgl):
    E={};hari=None
    for p in KEYM:
        r=get(s,f'/surya/dashboard?mom_date={tgl}&mom_product={p}&sales_view=chart');d=soup(r.text);T=d.find_all('table')
        k=next((i for i,t in enumerate(T) if 'LOKASI' in tx(t.find('tr')).upper()),None)
        if k is None:raise Gagal(f'tabel MoM {p} tidak ditemukan; url={r.url[-70:]} tabel={len(T)} header=' + ' / '.join(tx(t.find("tr"))[:25] for t in T[:25]))
        h=rows(T[k])[0][1];m=re.search(r'\((\d+) (\w+)\)',h)
        if not m:raise Gagal('header MoM tak terbaca: '+h)
        hr=int(m.group(1))
        if hari and hr!=hari:raise Gagal('hari MoM tidak konsisten antar produk')
        hari=hr
        E[p]={'tap':rows(T[k])[1:],'b':rows(T[k+1]),'a':rows(T[k+2]),'u':rows(T[k+3])}
        for q,kk in (('b','BBT'),('a','BAA'),('u','UJT')):  # cek: jumlah petugas = baris TAP
            tr=[x for x in E[p]['tap'] if x[0].replace('+','').strip().upper()==TAPS[kk]]
            if not tr:raise Gagal(f'baris TAP {kk} tidak ada di MoM {p}')
            sm=sum(num(x[1]) for x in E[p][q][1:] if x and x[0].upper()!='TOTAL')
            if sm!=num(tr[0][1]):raise Gagal(f'MoM {p} {kk}: jumlah petugas {sm} != baris TAP {num(tr[0][1])}')
    return tulis('mom.json',json.dumps(E,ensure_ascii=False)),hari

# ---------- Tren bulanan & inject ----------
MN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Ags','Sep','Okt','Nov','Des']
def bulan(R,baris):
    c=[i for i,x in enumerate(R[0]) if x in MN];return [num(baris[i]) for i in c]
def ambil_tren(s,hari):
    r=get(s,'/surya/dashboard?sales_view=chart');d=soup(r.text);T=[rows(t) for t in d.find_all('table')]
    TAP=[i for i,R in enumerate(T) if R and R[0] and R[0][0]=='NAMA TAP']
    PET=[i for i,R in enumerate(T) if R and R[0][:2]==['Nama Petugas','Jan']]
    if len(TAP)<2 or len(PET)<3:raise Gagal('tabel Tren tidak lengkap (format berubah)')
    out={'cut':hari,'TM':{},'TI':{},'PM':{},'SVM':{},'INJ':{},'SV':{}}
    def baris_tap(R,nm):
        x=[b for b in R[1:] if b and b[0].replace('+','').strip()==nm]
        if not x:raise Gagal('baris TAP Tren '+nm+' tidak ada')
        return x[0]
    def validity(R):
        o={}
        for b in R[1:]:
            if b[0] in('TOTAL','VOICE'):continue
            a=bulan(R,b)
            if any(a):o[b[0]]=a
        return o
    mv=next((R for R in T if R and R[0][:1]==['TAP'] and 'M-1' in R[0]),None)
    if not mv:raise Gagal('tabel MoM validity tidak ditemukan')
    ix=[0,1,2,3,4,6,7,8]
    for n,(k,nm) in enumerate(TAPS.items()):
        out['TM'][k]=bulan(T[TAP[0]],baris_tap(T[TAP[0]],nm));out['TI'][k]=bulan(T[TAP[1]],baris_tap(T[TAP[1]],nm))
        P=T[PET[n]];out['PM'][k]={b[0]:bulan(P,b) for b in P[1:] if b and b[0].upper()!='TOTAL'}
        out['SVM'][k]=validity(T[PET[n]+1]);out['INJ'][k]=validity(T[TAP[1]+1+n])
        b=next((x for x in mv[2:] if x and x[0].replace('+','').strip()==nm),None)
        if not b:raise Gagal('baris MoM validity '+nm+' tidak ada')
        out['SV'][k]={'m1':[num(b[1+j]) for j in ix],'mtd':[num(b[11+j]) for j in ix]}
        m=len(out['TM'][k])
        sp=[sum(v[i] for v in out['PM'][k].values()) for i in range(m)]
        sv=[sum(v[i] for v in out['SVM'][k].values()) for i in range(m)]
        if sp!=out['TM'][k]:raise Gagal(f'Tren {k}: jumlah petugas != penjualan bulanan')
        if any(abs(a-b)>5 for a,b in zip(out['TM'][k],sv)):raise Gagal(f'Tren {k}: jumlah validity != penjualan bulanan')
    return tulis('mx.json',json.dumps(out,ensure_ascii=False))

# ---------- Detail Outlet (export xlsx SURYA) ----------
def ambil_detail(s,tgl):
    r=s.get(f'{BASE}/surya/detail-outlet/export?sales_cutoff={tgl.isoformat()}',timeout=180)
    if r.status_code!=200 or r.content[:2]!=b'PK' or len(r.content)<50000:raise Gagal(f'export Detail Outlet tidak valid (HTTP {r.status_code}, {len(r.content)} byte)')
    os.makedirs(OUT,exist_ok=True);p=f'{OUT}/detail.xlsx';open(p,'wb').write(r.content);return p

# ---------- Outlet PV / SA / NGRS (export CSV) ----------
def unduh_csv(s,u,nama):
    r=s.get(BASE+u,timeout=240)
    if r.status_code!=200 or 'csv' not in r.headers.get('content-type','') or len(r.content)<100000:raise Gagal(f'export {nama} tidak valid (HTTP {r.status_code}, {len(r.content)} byte)')
    os.makedirs(OUT,exist_ok=True);p=f'{OUT}/{nama}';open(p,'wb').write(r.content);return p
def ngrs_tahun_cocok(p,tgl):
    import csv
    return '%d-%02d'%(tgl.year,tgl.month) in next(csv.reader(open(p,encoding='utf-8-sig')))
def ngrs_terisi(p,tgl):
    import csv
    R=list(csv.reader(open(p,encoding='utf-8-sig')));h=R[0];m='%d-%02d'%(tgl.year,tgl.month);i=h.index(m) if m in h else None
    if i is None:return False
    return sum(int(float(x[i] or 0)) for x in R[1:] if len(x)>i and x[4] in TAPS.values() or (len(x)>i and x[4] in('BAGAN BATU','BAGAN SIAPI-API','UJUNG TANJUNG')))>0

# ---------- status.json ----------
LAP=[]
BLN3={'jan':1,'feb':2,'mar':3,'apr':4,'mei':5,'jun':6,'jul':7,'agu':8,'ags':8,'sep':9,'okt':10,'nov':11,'des':12}
# ---------- Pecahan varian penjualan per outlet (RS Fundamental, tombol Rincian ST PV/ST SA) ----------
def ambil_fund(s,tgl):
    """Semua halaman /surya/detail-outlet dengan rincian terbuka -> /tmp/robot/fund.json. Dicocokkan dengan export (total PV/SA harus sama)."""
    import fund_varian as FV
    h0=None;rows=[];total=None
    for pg in range(1,41):
        r=get(s,f'/surya/detail-outlet?per_page=100&page={pg}&st_pv_detail=1&st_sa_detail=1&sales_cutoff={tgl.isoformat()}')
        d=soup(r.text);t=d.find('table')
        if t is None:raise Gagal(f'Fundamental halaman {pg}: tabel tidak ada')
        trs=t.find_all('tr')
        if h0 is None:
            h0=[tx(c) for c in trs[0].find_all(['th','td'],recursive=False)]
            m=re.search(r'dari\s+([\d.,]+)\s+outlet',r.text);total=FV.num(m.group(1)) if m else None
        data=[[tx(c) for c in x.find_all('td',recursive=False)] for x in trs if x.find('td')]
        if not data:break
        rows+=data
        if total and len(rows)>=total:break
    if not total or len(rows)!=total:raise Gagal(f'Fundamental: {len(rows)} baris terbaca, seharusnya {total}')
    P=FV.kolom(h0)
    # pembanding: export resmi pada cutoff yang sama (total PV & SA FM1/M1/MTD harus persis sama)
    import io,openpyxl
    x=s.get(f'{BASE}/surya/detail-outlet/export?sales_cutoff={tgl.isoformat()}',timeout=180)
    if x.status_code!=200 or x.content[:2]!=b'PK':raise Gagal('export pembanding Fundamental tidak valid')
    ws=openpyxl.load_workbook(io.BytesIO(x.content),read_only=True,data_only=True)['Detail Outlet'];E=list(ws.iter_rows(values_only=True));H=list(E[0])
    for fam in('PV','SA'):
        for k,nm in enumerate(('FM1','M1','MTD')):
            a=sum(FV.num(r[H.index(f'ST {fam} {nm}')]) for r in E[1:] if r and r[0] and str(r[0]).isdigit())
            b=sum(FV.num(r[P[f'ST {fam} Tutup']+k]) for r in rows if len(r)>1 and str(r[1]).isdigit())
            if a!=b:raise Gagal(f'Fundamental tidak cocok dengan export: ST {fam} {nm} {b} vs {a} (cutoff halaman beda?)')
    os.makedirs(OUT,exist_ok=True);p=f'{OUT}/fund.json'
    json.dump({'tgl':tgl.isoformat(),'h0':h0,'rows':rows},open(p,'w'),ensure_ascii=False);return p

def dmy(x):return f'{x.day} '+['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'][x.month-1]
def status(nama,d,c,label=None,jam=None):
    p='status.json';S=json.load(open(p));L=S['items'] if isinstance(S,dict) and 'items' in S else S
    for g in L:
        if isinstance(g,dict) and g.get('n')==nama:
            lama=g.get('d');g['d']=d;g['c']=c;g['j']=jam or datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S')  # jam data diambil dari SURYA (UTC)
            LAP.append(f"{label or nama}: {dmy(datetime.date.fromisoformat(d))} "+('(tetap, belum ada data baru)' if lama==d else '(baru)'));break
    else:print('item status tidak ada:',nama)
    json.dump(S,open(p,'w'),ensure_ascii=False,indent=0)

def libur_malam(jam=None):
    """01.00-06.59 WIB server SURYA sering mati: robot diliburkan (--paksa untuk tetap jalan)."""
    if jam is None:
        import datetime as D
        jam=(D.datetime.now(D.timezone.utc)+D.timedelta(hours=7)).hour
    return 1<=jam<7

def main(argv):
    if libur_malam() and '--paksa' not in argv:print('libur 01.00-07.00 WIB, tidak menghubungi SURYA');return 0
    kering='--kering' in argv
    lg=argv[argv.index('--langkah')+1].split(',') if '--langkah' in argv else ['st','soh','gudang','mom','tren','detail','outlet','varian','stokoutlet']
    s=sesi()
    html=None
    jeda=(30,60,120,240,300)  # server SURYA kadang tidak merespons beberapa menit: coba lagi s/d ~15 menit; password salah / secret kosong tidak diulang
    for k in range(len(jeda)+1):
        try:html=login(s);break
        except Gagal as e:
            if k==len(jeda) or 'salah' in str(e) or 'belum diisi' in str(e):notif('🤖 Robot SURYA: '+str(e));return 1
        except Exception as e:
            if k==len(jeda):notif('🤖 Robot SURYA: server SURYA tidak merespons, sudah dicoba '+str(k+1)+' kali ('+str(e)[:120]+')');return 1
        import time;time.sleep(jeda[k]);s=sesi()
    hr=wib()
    try:tgl_kemarin=cutoff(html)  # tanggal data terbaru di SURYA (bukan selalu kemarin)
    except Gagal as e:notif('🤖 Robot SURYA: '+str(e));return 1
    if (hr-tgl_kemarin).days>3:notif(f'🤖 Robot SURYA: data SURYA tertinggal (cutoff {tgl_kemarin}), dilewati');return 0
    iso=lambda x:x.isoformat()
    ok,gagal=[],[]
    def langkah(n,f):
        if n not in lg:return
        try:f();ok.append(n)
        except Gagal as e:gagal.append(f'{n}: {e}')
        except Exception as e:gagal.append(f'{n}: galat tak terduga {type(e).__name__}: {e}')
    ctx={}
    def st():
        x=ambil_st(s)
        if x is None:LAP.append('• ST: data bulan baru belum ada di SURYA');return
        a,b,t=x
        if not kering:
            os.environ['ST_TGL']=iso(ctx_st.get('d',tgl_kemarin));jalan('tools/st_surya.py',a,b);status('ST VF & SA',iso(ctx_st.get('d',tgl_kemarin)),iso(hr),'ST (SURYA update terakhir)',jam=ctx_st.get('j'))
    def soh():
        o,sisa=ambil_soh(s)
        for fam in('PV','SA'):
            tulis(f'soh_{fam}.txt',f'sisa hari kerja ({sisa} hari)\n'+'\n'.join('\t'.join(x) for x in o[(fam,'BBT')]))
        js={}
        for k in('BAA','UJT'):
            for fam in('PV','SA'):
                js[k+fam]=[[x[0],int(x[3].split()[0]) if fam=='PV' else x[3],num(x[4]),num(x[5]),num(x[6]),num(x[7]),num(x[8]),x[9].replace('STOCK ','')] for x in o[(fam,k)]]
        p=tulis('soh.json',json.dumps(js,ensure_ascii=False))
        if not kering:
            for fam in('PV','SA'):jalan('tools/surya_soh.py',f'{OUT}/soh_{fam}.txt',fam,tgl_kemarin.day,hr.day)
            jalan('tools/soh_tap.py',p,hr.day,tgl_kemarin.day,sisa);status('Stock on Hand',iso(hr),iso(hr),'Stock on Hand (snapshot)')
    def gudang():
        a,b=ambil_gudang(s)
        if not kering:
            jalan('tools/surya_sgall.py',a,hr.day);jalan('tools/surya_sgsf.py',b,hr.day);status('Stock Gudang',iso(hr),iso(hr),'Stock Gudang (snapshot)');status('Stok per SF (PV/ByU/SA)',iso(hr),iso(hr),'Stok per SF (snapshot)')
    def mom():
        p,hari=ambil_mom(s,iso(tgl_kemarin));ctx['hari']=hari
        if hari!=tgl_kemarin.day:raise Gagal(f'hari MoM {hari} != kemarin {tgl_kemarin.day}')
        if not kering:jalan('tools/mom_all.py',p,hari);status('Petugas (MoM)',iso(tgl_kemarin),iso(hr),'Petugas MoM (cutoff)')
    def tren():
        p=ambil_tren(s,tgl_kemarin.day)
        if not kering:jalan('tools/mx_tap.py',p);status('Tren bulanan & inject (semua TAP)',iso(tgl_kemarin),iso(hr),'Tren bulanan (cutoff)')
    def detail():
        p=ambil_detail(s,tgl_kemarin)
        if kering:return
        r=subprocess.run([sys.executable,'tools/detail_outlet.py',p,str(tgl_kemarin.day)],capture_output=True,text=True);print(r.stdout[-800:],r.stderr[-500:])
        if r.returncode==3:LAP.append(f'Detail Outlet: {dmy(tgl_kemarin)} (tetap, SURYA belum menambah data)');return
        if r.returncode:raise Gagal('detail_outlet.py kode '+str(r.returncode)+': '+(r.stdout+r.stderr)[-250:])
        for n_ in('CVM','Biometrik','Renewal By.U','Titip Jual'):status(n_,iso(tgl_kemarin),iso(hr),n_+' (Detail Outlet)')
        r2=subprocess.run([sys.executable,'tools/top20_apply.py',str(tgl_kemarin.day)],capture_output=True,text=True);print(r2.stdout[-400:],r2.stderr[-300:])
        if r2.returncode:LAP.append('⚠️ FR Biometric Top 20 gagal dihitung: '+(r2.stdout+r2.stderr)[-150:])
        else:status('FR Biometric',iso(tgl_kemarin),iso(hr),'FR Biometric Top 20 (dari Detail Outlet)')
    def outlet():
        c=tgl_kemarin.isoformat()
        pv=unduh_csv(s,f'/surya/transaksi-outlet/pv/export?cutoff={c}',f'Detail_Outlet_PV_{c}.csv')
        sa=unduh_csv(s,f'/surya/transaksi-outlet/sa/export?cutoff={c}',f'Detail_Outlet_SA_{c}.csv')
        ng=unduh_csv(s,f'/surya/ngrs/export?metric=trx&year={tgl_kemarin.year}',f'NGRS_TRX_{c}.csv')
        for n_,f_ in(('PV',pv),('SA',sa)):
            try:
                import csv as _c;h_=next(_c.reader(open(f_,encoding='utf-8-sig')));print('HEADER',n_,len(h_),'kolom:',h_)
            except Exception as e_:print('HEADER gagal',n_,e_)
        ng_ada=ngrs_tahun_cocok(ng,tgl_kemarin)  # di awal tahun export bisa sudah berisi tahun baru yang kosong
        if not ng_ada:LAP.append('• NGRS: export SURYA belum memuat bulan data, dilewati')
        pakai_ng=ng_ada and ngrs_terisi(ng,tgl_kemarin)
        if kering:return
        a=['--pv',pv,'--sa',sa]+(['--ngrs',ng] if pakai_ng else [])
        r=subprocess.run([sys.executable,'tools/surya_outlet.py',*a],capture_output=True,text=True);print(r.stdout[-800:],r.stderr[-500:])
        ng_tahan=''
        if r.returncode and pakai_ng and '⛔ NGRS' in (r.stdout+r.stderr):  # NGRS ditahan pengaman: PV/SA tetap diperbarui
            ng_tahan=[l for l in (r.stdout+r.stderr).splitlines() if '⛔ NGRS' in l][-1].strip();pakai_ng=False
            r=subprocess.run([sys.executable,'tools/surya_outlet.py','--pv',pv,'--sa',sa],capture_output=True,text=True);print(r.stdout[-800:],r.stderr[-500:])
        if r.returncode:raise Gagal('surya_outlet.py: '+(r.stdout+r.stderr)[-250:])
        jalan('tools/pj_tap.py','--pv',pv,'--sa',sa,*(['--ngrs',ng] if ng_ada else []))  # NGRS BAA/UJT selalu disegarkan (bulan penuh Feb-Nov + MoM + bulan ini)
        status('Outlet PV / SA',iso(tgl_kemarin),iso(hr),'Outlet PV/SA (cutoff)')
        if pakai_ng:status('NGRS',iso(tgl_kemarin),iso(hr),'NGRS')
        elif ng_tahan:LAP.append('⚠️ NGRS BBT ditahan (PV/SA tetap masuk): '+ng_tahan.replace('⛔ NGRS: ','')[:160])
        else:LAP.append('NGRS BBT: kolom bulan ini masih 0, tidak ditimpa (BAA/UJT disegarkan)')
    def varian():
        p=ambil_fund(s,tgl_kemarin)
        r=subprocess.run([sys.executable,'tools/fund_varian.py',p]+(['--dry'] if kering else []),capture_output=True,text=True);print(r.stdout[-900:],r.stderr[-500:])
        if r.returncode==3:LAP.append(f'Pecahan varian: {dmy(tgl_kemarin)} (tetap, cutoff lebih lama dari data)');return
        if r.returncode:raise Gagal('fund_varian.py: '+(r.stdout+r.stderr)[-250:])
        if not kering:status('Pecahan varian (RS Fundamental)',iso(tgl_kemarin),iso(hr),'Pecahan varian PV/SA (Fundamental)')
    def stokoutlet():
        r=s.get(f'{BASE}/surya/product-tracking/stock-outlet/download?product=PV',timeout=180)
        if r.status_code!=200 or 'csv' not in r.headers.get('content-type','') or len(r.content)<20000:raise Gagal(f'export Stock Outlet tidak valid (HTTP {r.status_code}, {len(r.content)} byte)')
        os.makedirs(OUT,exist_ok=True);pth=f'{OUT}/stock-outlet.csv';open(pth,'wb').write(r.content)
        if kering:return
        jalan('tools/stok_outlet.py',pth,iso(hr));LAP.append(f'Stok Outlet: {dmy(hr)} (snapshot)')
    for n,f in (('st',st),('soh',soh),('gudang',gudang),('mom',mom),('tren',tren),('detail',detail),('outlet',outlet),('varian',varian),('stokoutlet',stokoutlet)):langkah(n,f)
    jam=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%H:%M')
    m=f"🤖 Robot SURYA {dmy(hr)} {jam} WIB{' (dry run)' if kering else ''}\nCutoff penjualan SURYA: {dmy(tgl_kemarin)}\n✅ "+(', '.join(ok) or '-')+('\n'+'\n'.join('• '+x for x in LAP) if LAP else '')+('\n⚠️ '+'\n⚠️ '.join(gagal) if gagal else '')
    sm=os.environ.get('GITHUB_STEP_SUMMARY')
    if sm:open(sm,'a').write(m.replace('\n','\n\n')+'\n')
    notif(m);open(f'{OUT}/ringkas.txt','w').write(m) if os.path.isdir(OUT) else None
    return 1 if (gagal and not ok) else 0
if __name__=='__main__':sys.exit(main(sys.argv))
