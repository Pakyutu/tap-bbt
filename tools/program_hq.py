#!/usr/bin/env python3
"""Program dari file "Program HQ Regional Sumbagteng YYYYMMDD.xlsx" -> digipos-hq.js (const HQ), outlet PJP Rohil semua TAP.
  bjc  Banjir Cuan     (sheet "Raw Banjir cuan")       v[id] = [baseline, revenue, trx, growth %, bintang, status]
  sts  Sultan Sahabat  (sheet "Summary Sultan")        v[id] = [tier, target fix, ach, klik misi, runrate, ket, star]
  crn  Cuan Renewal    (sheet "Cuan Renewal Outlet")   v[id] = [revenue, oa rev, trx, star, trx cvm, oa cvm]
Kolom dicari dari nama judul (bukan posisi). Program yang sheet-nya tidak ada di file tetap memakai data lama.
Cetak STATUS=<nama status>=<YYYY-MM-DD> per program (dipakai tgbot.py untuk status.json).
Klik Misi dari file yang sama diproses klik_misi.py.
Pakai: python3 tools/program_hq.py <file.xlsx>"""
import sys,os,json,re,datetime
P='digipos-hq.js'
BLN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
NAMA={'bjc':'Banjir Cuan','sts':'Sultan Sahabat','crn':'Cuan Renewal'}
def _v(v):
    if v=='':return None
    if isinstance(v,float) and v.is_integer():return int(v)
    return v
def buka(path):
    """-> {nama sheet: fungsi pembuat iterator baris (list, sel dinormalkan)}; calamine bila ada (cepat), kalau tidak openpyxl."""
    try:
        from python_calamine import CalamineWorkbook
        wb=CalamineWorkbook.from_path(path)
        return {n:(lambda n=n:([_v(x) for x in r] for r in wb.get_sheet_by_name(n).iter_rows())) for n in wb.sheet_names}
    except ImportError:
        import openpyxl
        wb=openpyxl.load_workbook(path,read_only=True,data_only=True)
        return {ws.title:(lambda ws=ws:([_v(x) for x in r] for r in ws.iter_rows(values_only=True))) for ws in wb.worksheets}
def low(x):return ' '.join(str(x).split()).lower() if x is not None else ''
def num(x):
    if isinstance(x,bool)or x is None:return 0
    if isinstance(x,(int,float)):return int(x) if float(x).is_integer() else round(float(x),4)
    try:
        f=float(str(x).replace(',',''));return int(f) if f.is_integer() else round(f,4)
    except ValueError:return 0
def oid(x):
    if x is None:return ''
    if isinstance(x,float):x=int(x)
    s=str(x).strip();return s[:-2] if s.endswith('.0') else s
def tgl(x):
    if isinstance(x,datetime.datetime):return x.date()
    if isinstance(x,datetime.date):return x
    if isinstance(x,(int,float)) and 20200101<=int(x)<=20991231:x=str(int(x))
    s=str(x or '').strip()
    m=re.match(r'(\d{4})-?(\d\d)-?(\d\d)',s)
    if m:
        try:return datetime.date(int(m.group(1)),int(m.group(2)),int(m.group(3)))
        except ValueError:return None
    return None
def cari_header(it,kunci,maks=6):
    """Baris judul = baris pertama (<= maks) yang memuat semua nama di `kunci`. -> (judul lowercase, baris-baris sebelumnya)."""
    atas=[]
    for k,r in enumerate(it):
        h=[low(c) for c in r]
        if all(x in h for x in kunci):return h,atas
        atas.append(r)
        if k>=maks:break
    return None,atas
def tanggal_atas(atas,kata=('date','update')):
    for r in atas:
        for j,c in enumerate(r[:-1]):
            if low(c) in kata:
                d=tgl(r[j+1])
                if d:return d
    return None
def ix(h,nama,mulai=0):
    try:return h.index(nama,mulai)
    except ValueError:return None
def g(r,j):return r[j] if j is not None and j<len(r) else None

def banjir_cuan(rows,ids):
    h,_=cari_header(rows,('participant_id','baseline','total_amount'))
    if not h:raise ValueError('judul kolom Raw Banjir cuan tidak ketemu')
    c={k:ix(h,k) for k in ('participant_id','trx_date','baseline','total_amount','total_trx','growth','star','achievement','program_name')}
    v={};last={};mx=None;nm=''
    for r in rows:
        i=oid(g(r,c['participant_id']))
        if not i:continue
        d=tgl(g(r,c['trx_date']))
        if d and (mx is None or d>mx):mx=d
        if i not in ids:continue
        if i in last and d and last[i] and d<last[i]:continue   # baris ganda: pakai tanggal terbaru
        last[i]=d;nm=nm or str(g(r,c['program_name']) or '')
        v[i]=[num(g(r,c['baseline'])),num(g(r,c['total_amount'])),num(g(r,c['total_trx'])),num(g(r,c['growth'])),num(g(r,c['star'])),str(g(r,c['achievement']) or '').strip()]
    return v,mx,nm
def sultan_sahabat(rows,ids):
    h,atas=cari_header(rows,('id_outlet','target fix','klik misi'))
    if not h:raise ValueError('judul kolom Summary Sultan tidak ketemu')
    tf=ix(h,'target fix');c={'id':ix(h,'id_outlet'),'tier':ix(h,'kandidat misi sultan'),'nm':ix(h,'program_name'),'tf':tf,'ach':ix(h,'ach',tf),
       'kl':ix(h,'klik misi',tf),'rr':ix(h,'runrate',tf),'ket':ix(h,'ket',tf),'star':ix(h,'star',tf)}
    mx=tanggal_atas(atas);v={};nm=''
    for r in rows:
        i=oid(g(r,c['id']))
        if not i or i not in ids:continue
        nm=nm or str(g(r,c['nm']) or '')
        v[i]=[str(g(r,c['tier']) or '').strip(),num(g(r,c['tf'])),num(g(r,c['ach'])),num(g(r,c['kl'])),num(g(r,c['rr'])),str(g(r,c['ket']) or '').strip(),num(g(r,c['star']))]
    return v,mx,nm
def cuan_renewal(rows,ids):
    h,atas=cari_header(rows,('id_outlet','oa rev','star poin'))
    if not h:raise ValueError('judul kolom Cuan Renewal Outlet tidak ketemu')
    b=ix(h,'id_outlet');c={k:ix(h,k,b) for k in ('rev','oa rev','trx','star poin','trx cvm','oa cvm')}
    nm=''
    for r in atas:
        for j,x in enumerate(r[:-1]):
            if low(x)=='program_name' and r[j+1]:nm=str(r[j+1])
    mx=tanggal_atas(atas,('update','date'));v={}
    for r in rows:
        i=oid(g(r,b))
        if not i or i not in ids:continue
        v[i]=[num(g(r,c['rev'])),num(g(r,c['oa rev'])),num(g(r,c['trx'])),num(g(r,c['star poin'])),num(g(r,c['trx cvm'])),num(g(r,c['oa cvm']))]
    return v,mx,nm
PROG=[('bjc','Raw Banjir cuan',banjir_cuan),('sts','Summary Sultan',sultan_sahabat),('crn','Cuan Renewal Outlet',cuan_renewal)]

def baca_lama(path=P):
    try:
        t=open(path).read();i=t.index('const HQ=')+9;return json.JSONDecoder().raw_decode(t[i:])[0]
    except Exception:return {}
def main(argv):
    from tapids import ALL as ids
    S=buka(argv[1]);HQ=baca_lama();ada=0
    low_names={low(n):n for n in S}
    for k,sh,fn in PROG:
        n=low_names.get(low(sh))
        if not n:print(f'➖ {NAMA[k]}: sheet "{sh}" tidak ada, data lama dipertahankan');continue
        try:v,mx,nm=fn(S[n](),ids)
        except ValueError as e:print(f'❌ {NAMA[k]}: {e}');continue
        if not v:print(f'➖ {NAMA[k]}: tidak ada outlet PJP Rohil di file, data lama dipertahankan');continue
        d=f'{mx.day} {BLN[mx.month-1]}' if mx else ''
        HQ[k]={'d':d,'nm':nm,'v':v};ada+=1
        print(f'✅ {NAMA[k]}: {len(v)} outlet Rohil'+(f' · data s/d {d}' if d else ''))
        if mx:print(f'STATUS={NAMA[k]}={mx:%Y-%m-%d}')
    if not ada:print('Tidak ada program HQ yang terbaca.');sys.exit(3)
    open(P,'w').write('// Program HQ Regional Sumbagteng per outlet (dibuat tools/program_hq.py): Banjir Cuan, Sultan Sahabat, Cuan Renewal\nconst HQ='+json.dumps(HQ,ensure_ascii=False,separators=(',',':'))+';\n')
if __name__=='__main__':main(sys.argv)
