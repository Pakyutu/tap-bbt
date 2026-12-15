#!/usr/bin/env python3
"""Report Harian Branch Dumai (2 Google Sheet publik) -> laporan-data.js (window.RH) + status.json + kabar Telegram.
Pakai: python3 tools/report_harian.py [--kering]   (hanya stdlib)
- Tiap tab diunduh sebagai CSV (export?format=csv&gid=..., header gabungan ikut terbaca), label kolom diambil dari sheet sendiri
  (baris grup = 2 baris di atas data, baris label = 1 baris di atas data) -> tidak ada label yang ditebak.
- Baris dipakai: TAP Bagan Batu (BBT), Bagan Siapi-api (BAA), Ujung Tanjung (UJT), Cluster Rokan Hilir (ALL), Branch Dumai (BR).
- Pengaman: tab ditolak bila baris BBT/ALL tak ada, kolom tanpa label >25%, atau tanggal data lebih lama dari yang sudah ada."""
import sys,os,re,csv,io,json,datetime,urllib.request
D=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(D);OUT=ROOT+'/laporan-data.js'
S1='1UyTGtApPt9wlM6YFIaTuw7ao_N2TPMJz2lg91DFJedQ';S2='1qYgJeIx10jKRpyx_erRfeMExoB-ZLY9OjwX_vckH_TA'
TABS=[ # id, nama, sheet, gid
 ('topline','Topline',S1,1913570470),('so','SO',S1,653572520),('vf','VF',S1,1742003765),('cvm','CVM',S1,1127045963),
 ('vfd','ST VF',S1,1572361675),('topline2','Topline Kec',S1,468112412),('so2','SO Kec',S1,647578793),('vf2','VF Kec',S1,553819741),('cvm2','CVM Kec',S1,1871178136),('vfytd','VF YTD',S1,1623787218),('vfyoy','VF YoY',S1,342680499),
 ('top20','Top 20',S2,1583569849),('top100','Top 100',S2,795400594),('osaka','OSAKA',S2,829646654),('osb','OSB',S2,832731318)]
KEY=[('BBT',r'BAGAN ?BATU'),('BAA',r'BAGAN SIAPI'),('UJT',r'UJUNG TANJUNG'),('ALL',r'^(CLUSTER )?ROKAN HILIR|^CLUSTER ROKAN HILIR'),('BR',r'^BRANCH DUMAI')]
BLN={'jan':1,'feb':2,'mar':3,'apr':4,'mei':5,'may':5,'jun':6,'jul':7,'agu':8,'aug':8,'sep':9,'okt':10,'oct':10,'nov':11,'des':12,'dec':12}
def unduh(sid,gid):
    rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{sid}/export?format=csv&gid={gid}',headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(rq,timeout=60) as r:return r.read().decode('utf-8','replace')
def bersih(x):return re.sub(r'\s+',' ',x or '').strip()
def tanggal(t):
    m=re.search(r'(\d{1,2})\s*([A-Za-z]{3,9})\.?\s*(20\d\d)',t or '')
    if not m or m.group(2)[:3].lower() not in BLN:return None
    try:return datetime.date(int(m.group(3)),BLN[m.group(2)[:3].lower()],int(m.group(1))).isoformat()
    except ValueError:return None
def baris_data(a):return bool(re.match(r'(BRANCH|SUB ?BRANCH|CLUSTER|CITY|TAP)\b',a,re.I)) or any(re.search(p,a,re.I) for _,p in KEY[:3])
def parse(teks):
    R=list(csv.reader(io.StringIO(teks)))
    num=lambda r:sum(1 for c in r[1:] if re.fullmatch(r'-?[\d.,]+%?',bersih(c)))
    d=next((i for i,r in enumerate(R) if r and baris_data(bersih(r[0])) and num(r)>=3),None)
    if d is None or d<1:raise ValueError('baris data tidak ditemukan')
    n=max(len(r) for r in R)
    def ff(r):
        o=[];c=''
        for j in range(n):
            v=bersih(r[j]) if j<len(r) else ''
            if j==0:o.append('');continue
            if v:c=v
            o.append(c)
        return o
    sub=[bersih(R[d-1][j]) if j<len(R[d-1]) else '' for j in range(n)]
    grp=ff(R[d-2]) if d>=2 else ['']*n
    judul='';tg=None
    for i in range(d):
        a=bersih(R[i][0]) if R[i] else ''
        if a and not re.fullmatch(r'\d{1,2} [A-Za-z]+ 20\d\d',a):judul=a;break
    tg=tanggal(judul)
    if not tg:
        for i in range(min(d,3)):
            for c in R[i]:
                tg=tg or tanggal(c)
    judul=re.sub(r'[<>]','',judul)
    if judul.upper() in('CLUSTER','TERITORY') or re.match(r'(BRANCH|CLUSTER|SUB ?BRANCH|CITY|TAP) ',judul,re.I) and not tanggal(judul):judul=''
    rows={}
    for r in R[d:]:
        a=bersih(r[0]) if r else ''
        for k,p in KEY:
            if k not in rows and re.search(p,a,re.I):rows[k]=[bersih(r[j]) if j<len(r) else '' for j in range(n)]
    for k in('BBT','ALL'):
        if k not in rows:raise ValueError(f'baris {k} tidak ada')
    lst=[];tp=None;mulai=False;sudah=set()
    for r in R[d:]:
        a=bersih(r[0]) if r else ''
        if not mulai:
            if re.search(r'^(CLUSTER )?ROKAN HILIR',a,re.I):mulai=True
            else:continue
        elif re.match(r'(CLUSTER|SUB ?BRANCH|BRANCH)\b',a,re.I) and not re.search(r'ROKAN HILIR',a,re.I):break
        if not a or a.upper() in sudah:continue
        sudah.add(a.upper());v=[bersih(r[j]) if j<len(r) else '' for j in range(n)]
        if re.search(r'ROKAN HILIR',a,re.I):
            if not any(x['t']=='ALL' for x in lst):lst.append({'n':'Cluster Rohil','t':'ALL','k':0,'i':v})
            tp='ALL';continue
        kk=next((k for k,pp in KEY[:3] if a.upper().startswith('TAP ') and re.search(pp,a,re.I)),None)
        if kk:tp=kk;lst.append({'n':a[4:].title(),'t':kk,'k':0,'i':v})
        elif tp and tp!='ALL':lst.append({'n':a.title(),'t':tp,'k':1,'i':v})
    pakai=[j for j in range(1,n) if any(rows[k][j] for k in rows)]
    if not pakai:raise ValueError('tidak ada kolom berisi')
    tanpa=[j for j in pakai if not sub[j] and not grp[j]]
    if len(tanpa)>0.25*len(pakai):raise ValueError(f'{len(tanpa)}/{len(pakai)} kolom tanpa label')
    cols=[]
    for j in pakai:
        g,l=grp[j],sub[j]
        if g.upper()==l.upper():g=''
        if not l:l,g=g,''
        if not l:l=f'Kolom {j+1}'
        cols.append([g,l])
    out={'judul':judul,'tgl':tg,'cols':cols,'rows':{k:[rows[k][j] for j in pakai] for k in rows}}
    if len(lst)>8:out['list']=[{'n':x['n'],'t':x['t'],'k':x['k'],'v':[x['i'][j] for j in pakai]} for x in lst]
    return out
RV_GID=553819741
def rv_sheet(kering):
    """Redeem vs ST semua TAP dari tab VF2 (format sama dengan paste laporan Branch) -> rv_tap.py. Mengembalikan (pesan_baru|None, pesan_gagal|None)."""
    sys.path.insert(0,D);import rv_tap
    try:
        teks=unduh(S1,RV_GID);R=list(csv.reader(io.StringIO(teks)))
        tg=None
        for r in R[:6]:
            for c in r[:2]:tg=tg or (tanggal(c) if 'VF' in c.upper() else None)
        if not tg:return None,'Redeem vs ST: tanggal VF2 tidak terbaca'
        i=next((k for k,r in enumerate(R) if r and bersih(r[0]).upper()=='CLUSTER ROKAN HILIR'),None)
        if i is None:return None,'Redeem vs ST: baris Cluster Rokan Hilir tidak ada'
        d=datetime.date.fromisoformat(tg);bln=tg[:7]
        px=ROOT+'/digipos-x.js';t0=open(px,encoding='utf-8').read()
        mm=re.search(r'^const RVM="([\d-]+)";$',t0,re.M);lama=mm.group(1) if mm else '2026-11'
        if lama==bln:
            ds=[int(x) for x in json.loads(re.search(r'^const RV=(\{.*\});$',t0,re.M).group(1))] if re.search(r'^const RV=(\{.*\});$',t0,re.M) else []
            if ds and d.day<max(ds):return None,f'Redeem vs ST: VF2 {lab(tg)} lebih lama dari data di aplikasi (dilewati)'
        elif lama>bln:return None,f'Redeem vs ST: VF2 {lab(tg)} lebih lama dari bulan di aplikasi (dilewati)'
        if kering:return None,None
        pf='/tmp/rv_vf2.tsv';open(pf,'w',encoding='utf-8').write('\n'.join('\t'.join(bersih(x) for x in r) for r in R[i:]))
        try:rv_tap.main(['rv_tap',pf,str(d.day),bln])
        except SystemExit as e:return None,f'Redeem vs ST: {e}'
        if open(px,encoding='utf-8').read()==t0:return None,None
        sp=ROOT+'/status.json';j=json.load(open(sp));it=next((x for x in j['items'] if x['n']=='Redeem vs ST (branch)'),None)
        if it:it['d']=tg;it.pop('c',None);json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
        return f'Redeem vs ST {lab(tg)}',None
    except Exception as e:return None,f'Redeem vs ST: {str(e)[:70]}'
def baca_lama():
    try:
        t=open(OUT,encoding='utf-8').read();return json.loads(t[t.index('{'):t.rindex('}')+1])
    except Exception:return {'tabs':{}}
def status(iso):
    sp=ROOT+'/status.json';j=json.load(open(sp));it=next((x for x in j['items'] if x['n']=='Report Harian'),None)
    jam=datetime.datetime.utcnow().strftime('%H:%M:%S')  # cap waktu: tab bertanggal lama yang baru muncul (mis. Top 20) tidak mengubah d, tapi status.json tetap harus berubah
    if it:it['d']=iso;it['j']=jam;it.pop('c',None)
    else:
        k=max((q for q,x in enumerate(j['items']) if x['g']=='DIGIPOS'),default=len(j['items'])-1);j['items'].insert(k+1,{'g':'DIGIPOS','n':'Report Harian','d':iso,'j':jam})
    json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
def lapor(L):
    t=os.environ.get('TG_TOKEN');c=os.environ.get('TG_CHAT')
    if not(t and c and L):return
    try:urllib.request.urlopen(urllib.request.Request(f'https://api.telegram.org/bot{t}/sendMessage',json.dumps({'chat_id':c,'text':'\n'.join(L)}).encode(),{'content-type':'application/json'}),timeout=20)
    except Exception as e:print('lapor gagal',e)
def lab(iso):
    d=datetime.date.fromisoformat(iso);return f'{d.day} {["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"][d.month-1]}'
def main(argv):
    kering='--kering' in argv;W=baca_lama();W.setdefault('tabs',{});baru=[];sama=[];gagal=[];lewat=[]
    P={}
    for tid,nm,sid,gid in TABS:
        try:P[tid]=parse(unduh(sid,gid))
        except Exception as e:gagal.append(f'{nm}: {str(e)[:70]}')
    for tid,nm,sid,gid in TABS:
        T=P.get(tid)
        if not T:continue
        if not T['tgl']:  # judul tab tanpa tanggal: pakai tanggal terbaru tab lain di sheet yang sama (ditandai ~)
            ds=[P[x[0]]['tgl'] for x in TABS if x[2]==sid and x[0] in P and P[x[0]]['tgl']]
            if ds:T['tgl']=max(ds);T['infer']=True
        T['nama']=nm;T['id']=tid;T['sheet']=sid;T['gid']=gid
        if not T['tgl']:gagal.append(f'{nm}: tanggal data tidak terbaca');continue
        lama=W['tabs'].get(tid)
        if lama:
            if lama.get('tgl') and T['tgl']<lama['tgl']:lewat.append(f"{nm} ({lab(T['tgl'])} < {lab(lama['tgl'])})");continue
            if {k:lama.get(k) for k in('cols','rows','tgl','list')}=={k:T.get(k) for k in('cols','rows','tgl','list')}:sama.append(nm);continue
        W['tabs'][tid]=T;baru.append(f"{nm} {lab(T['tgl'])}")
    rb,rg=rv_sheet(kering)
    if rb:baru.append(rb)
    if rg:(lewat if 'dilewati' in rg else gagal).append(rg.replace(' (dilewati)',''))
    print('baru',baru,'tetap',sama,'gagal',gagal,'dilewati',lewat)
    if kering:return 0
    if any(not x.startswith('Redeem') for x in baru):
        W['tabs']={t[0]:W['tabs'][t[0]] for t in TABS if t[0] in W['tabs']}
        top=W['tabs'].get('topline') or next(iter(W['tabs'].values()))
        W['tgl']=top['tgl'];W['upd']=(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))).strftime('%Y-%m-%d %H:%M')
        open(OUT,'w',encoding='utf-8').write('window.RH='+json.dumps(W,ensure_ascii=False,separators=(',',':'))+';\n')
        status(W['tgl'])
    L=[]
    if baru:L.append('✅ Diperbarui: '+'; '.join(baru))
    if lewat:L.append('⏭️ Dilewati (lebih lama dari data di aplikasi): '+'; '.join(lewat))
    if gagal:L.append('❌ Tidak terbaca (data lama dipakai): '+'; '.join(gagal))
    if L:lapor(['📊 Report Harian '+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%d %b %H:%M')+' WIB']+L)
    return 1 if gagal and not baru and not sama else 0
if __name__=='__main__':sys.exit(main(sys.argv))
