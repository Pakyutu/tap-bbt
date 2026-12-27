#!/usr/bin/env python3
"""SURYA > Validasi ST -> validasi/<tanggal>.json + validasi/index.json (menu Validasi ST).
Pakai: python3 tools/validasi_st.py [--menit 20] | --status
SURYA lambat, jadi diisi bertahap dalam batas menit: ringkasan per outlet dulu (tanggal terbaru),
baru nomor SN: tidak cocok (tab progress, kunci sn) dan cocok (tab approve, kunci ok). 3 hari terakhir disegarkan ulang. Hanya TAP Rohil.
--status = perbarui item 'Validasi ST' di status.json dari index.json."""
import sys,os,re,json,time,datetime
from concurrent.futures import ThreadPoolExecutor
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'tools'))
import surya_robot as R
DIR=os.path.join(ROOT,'validasi')
TAP={'BAGAN BATU':'BBT','BAGAN SIAPI-API':'BAA','UJUNG TANJUNG':'UJT'}
URL='/surya/product-tracking/sold-serials'
WIB=datetime.timezone(datetime.timedelta(hours=7))

def angka(t):
    d=re.sub(r'\D','',t.split('ST:')[0])
    return int(d) if d else 0

def baca(html,tgl,hal):
    """(baris outlet, ada_halaman_berikut). Baris: [jam,id,nama,kec,tap,sf,total,cocok,st,nonst]."""
    d=R.soup(html)
    t=next((t for t in d.find_all('table') if 'Waktu Visit' in t.get_text()),None)
    lanjut=any(re.search(rf'[?&]page={hal+1}\b.*#sold-outlet-results',a.get('href','')) for a in d.find_all('a'))
    if not t:
        if 'Validasi ST' not in html:raise R.Gagal('halaman Validasi ST berubah')
        return [],False
    out=[]
    for tr in t.find_all('tr'):
        c=tr.find_all('td',recursive=False);b=tr.find(class_='pt-view-outlet-sn')
        if len(c)<12:continue
        x=[R.tx(v) for v in c]
        if x[4].upper() not in TAP:continue
        total,cocok,beda=angka(x[7]),angka(x[8]),angka(x[9])
        st=int(b.get('data-st-qty') or 0) if b else 0;non=int(b.get('data-non-st-qty') or 0) if b else 0
        if total!=cocok+beda or (b and st+non!=beda):raise R.Gagal(f'angka janggal {tgl} {x[2]}: {total}/{cocok}/{beda}/{st}+{non}')
        nama='' if x[1].lower().startswith('nama outlet tidak') else x[1]
        out.append([x[0].replace(' WIB',''),x[2],nama,x[3].title() if x[3] not in('–','-') else '',TAP[x[4].upper()],x[5].title(),total,cocok,st,non])
    return out,lanjut

def ringkasan(s,tgl):
    rows=[];hal=1
    while hal<=40:
        r,lanjut=baca(R.get(s,f'{URL}?date={tgl}&page={hal}').text,tgl,hal)
        rows+=r
        if not lanjut:return rows
        hal+=1
    raise R.Gagal(f'halaman {tgl} terlalu banyak')

def sn_outlet(s,tgl,idn,tab='progress'):
    out=[];hal=1
    while hal<=30:
        j=R.get(s,f'{URL}/outlet-serials?date={tgl}&tab={tab}&id_outlet={idn}&page={hal}',headers={'Accept':'application/json'}).json()
        out+=[[x['start'],x['end'],int(x['qty']),x.get('denom') or '',1 if x.get('coverage')=='ST' else 0] for x in j['rows']]
        if not j.get('has_more'):return out
        hal+=1
    return out

def muat(p,d=None):
    try:return json.load(open(p,encoding='utf-8'))
    except FileNotFoundError:return d
def simpan(p,o):
    os.makedirs(DIR,exist_ok=True)
    with open(p,'w',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,separators=(',',':'))

def index():
    I=[]
    for n in sorted(os.listdir(DIR),reverse=True):
        if not re.fullmatch(r'\d{4}-\d\d-\d\d\.json',n):continue
        o=muat(f'{DIR}/{n}')
        if o['rows']:I.append([n[:-5],sum(r[6] for r in o['rows']),o['cek']])
    simpan(f'{DIR}/index.json',I)

def status():
    I=muat(f'{DIR}/index.json',[])
    if not I:return
    p=os.path.join(ROOT,'status.json');j=json.load(open(p,encoding='utf-8'))
    now=datetime.datetime.now(WIB)
    it=next((x for x in j['items'] if x['n']=='Validasi ST'),None)
    if not it:it={'g':'DIGIPOS','n':'Validasi ST'};j['items'].append(it)
    it.update(d=I[0][0],c=now.date().isoformat(),j=now.strftime('%H:%M:%S'))
    with open(p,'w',encoding='utf-8') as f:json.dump(j,f,ensure_ascii=False,indent=0);f.write('\n')

def isi(s,hari_ini,batas):
    mundur=max(hari_ini.day-1,6)  # sejak tanggal 1 bulan berjalan
    """Kerjakan sampai waktu habis. Kembalikan (tanggal diringkas, outlet diambil SN-nya, galat)."""
    n_tgl=n_sn=galat=0
    daftar=[(hari_ini-datetime.timedelta(days=i)).isoformat() for i in range(mundur+1)]
    for i,tgl in enumerate(daftar):
        if time.time()>batas:break
        p=f'{DIR}/{tgl}.json';lama=muat(p)
        if lama is None or (i<4 and time.time()-lama.get('t',0)>3*3600):
            try:rows=ringkasan(s,tgl)
            except Exception as e:print('ringkasan',tgl,'gagal:',e);galat+=1;continue
            sn={};ok={}
            if lama:
                q={r[1]:r[6:10] for r in lama['rows']}
                if lama['rows'] and not rows:print('lewati',tgl,': SURYA kosong, data lama dipertahankan');continue
                sn={r[1]:lama['sn'][r[1]] for r in rows if r[1] in lama['sn'] and q.get(r[1])==r[6:10]}
                ok={r[1]:lama['ok'][r[1]] for r in rows if r[1] in lama.get('ok',{}) and q.get(r[1])==r[6:10]}
            lama={'t':int(time.time()),'cek':datetime.datetime.now(WIB).strftime('%Y-%m-%d %H:%M'),'rows':rows,'sn':sn,'ok':ok}
            simpan(p,lama);n_tgl+=1
        lama.setdefault('ok',{})
        antre=[('sn',r[1],r[8]+r[9]) for r in lama['rows'] if r[8]+r[9] and r[1] not in lama['sn']]
        def satu(a):
            k,idn,qty=a
            if time.time()>batas:return a,None
            try:
                v=sn_outlet(s,tgl,idn,'approve' if k=='ok' else 'progress')
                if k=='ok' and sum(x[2] for x in v)!=qty:print('SN cocok',tgl,idn,'jumlah',sum(x[2] for x in v),'ringkasan',qty)
                return a,v
            except Exception as e:print('SN',tgl,idn,'gagal:',str(e)[:100]);return a,False
        with ThreadPoolExecutor(2) as ex:  # 2 sekaligus saja, server SURYA lambat
            for (k,idn,_),v in ex.map(satu,antre):
                if v is False:galat+=1
                elif v is not None:lama[k][idn]=v;n_sn+=1
        if antre:simpan(p,lama)
    return n_tgl,n_sn,galat

def intip(s):
    """SEMENTARA: cetak susunan halaman SN Approve (angka & nilai disamarkan)."""
    tgl=(datetime.datetime.now(WIB).date()-datetime.timedelta(days=1)).isoformat()
    samar=lambda t:re.sub(r'\d{5,}','#',t)
    h=R.get(s,f'{URL}?date={tgl}&tab=approve').text;d=R.soup(h)
    for t in d.find_all('table'):
        print('TABEL',[R.tx(x) for x in t.find_all('th')][:16])
    att=set()
    for e in d.find_all(True):
        if any(k.startswith('data-') and ('outlet' in k or 'qty' in k or 'sn' in k) for k in e.attrs):
            att.add((e.name,' '.join(e.get('class') or []),','.join(sorted(k for k in e.attrs if k.startswith('data-')))))
    for a in att:print('ATRIBUT',a)
    for l in h.splitlines():
        if re.search(r'fetch\(|URLSearchParams|sold-serials/|sold-serials\\/|item\.\w+|data\.\w+',l):print('JS',samar(l.strip())[:260])
def main(argv):
    if '--status' in argv:status();return 0
    menit=float(argv[argv.index('--menit')+1]) if '--menit' in argv else 20
    for k in range(3):  # gangguan sesaat diulang, seperti robot SURYA
        s=R.sesi()
        try:R.login(s);break
        except Exception as e:
            print('login gagal, percobaan',k+1,':',str(e)[:120])
            if k==2 or 'salah' in str(e):return 1  # jangan diulang: hindari akun terkunci
            time.sleep(30*(k+1))
    intip(s);return 0
    os.makedirs(DIR,exist_ok=True)
    a,b,g=isi(s,datetime.datetime.now(WIB).date(),time.time()+menit*60)
    index();print(f'Validasi ST: {a} tanggal diringkas, SN {b} outlet, {g} gagal')
    return 1 if g and not (a or b) else 0
if __name__=='__main__':sys.exit(main(sys.argv))
