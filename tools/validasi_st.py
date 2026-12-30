#!/usr/bin/env python3
"""SURYA > Validasi ST -> validasi/<tanggal>.json + validasi/index.json (menu Validasi ST).
Pakai: python3 tools/validasi_st.py [--menit 20] | --status
SURYA lambat, jadi diisi bertahap dalam batas menit: ringkasan per outlet dulu (tanggal terbaru),
baru nomor SN outlet yang tidak cocok. 3 hari terakhir disegarkan ulang; tanggal lama yang masih
ada SN tidak cocok dicek ulang tiap hari. Jangkauan 3 bulan. Hanya TAP Rohil.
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

def sn_outlet(s,tgl,idn):
    out=[];hal=1
    while hal<=30:
        j=R.get(s,f'{URL}/outlet-serials?date={tgl}&tab=progress&id_outlet={idn}&page={hal}',headers={'Accept':'application/json'}).json()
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

def urutan(hari_ini,sekarang):
    """Tanggal yang dikerjakan, berurutan: 3 hari terakhir, lalu tanggal lama
    yang masih punya SN tidak cocok dan sudah >20 jam tidak dicek (paling basi dulu),
    baru tanggal yang belum pernah diambil. Jangkauan 3 bulan: bulan berjalan + 2 bulan sebelumnya."""
    b=hari_ini.year*12+hari_ini.month-3
    awal=datetime.date(b//12,b%12+1,1)
    baru,lama,kosong=[],[],[]
    for i in range((hari_ini-awal).days+1):
        tgl=(hari_ini-datetime.timedelta(days=i)).isoformat();o=muat(f'{DIR}/{tgl}.json')
        umur=sekarang-(o or {}).get('t',0)
        if o is None:(baru if i<4 else kosong).append(tgl)
        elif i<4 and umur>3*3600:baru.append(tgl)
        elif i>=4 and umur>20*3600 and any(r[8]+r[9] for r in o['rows']):lama.append((o.get('t',0),tgl))
        elif any(r[8]+r[9] and r[1] not in o['sn'] for r in o['rows']):baru.append(tgl)  # SN belum lengkap
    return baru+[t for _,t in sorted(lama)]+kosong

def isi(s,hari_ini,batas):
    """Kerjakan sampai waktu habis. Kembalikan (tanggal diringkas, outlet diambil SN-nya, galat)."""
    n_tgl=n_sn=galat=0
    sekarang=time.time()
    for tgl in urutan(hari_ini,sekarang):
        if time.time()>batas:break
        p=f'{DIR}/{tgl}.json';lama=muat(p)
        i=(hari_ini-datetime.date.fromisoformat(tgl)).days
        umur=sekarang-(lama or {}).get('t',0)
        if lama is None or (i<4 and umur>3*3600) or (i>=4 and umur>20*3600 and any(r[8]+r[9] for r in lama['rows'])):
            try:rows=ringkasan(s,tgl)
            except Exception as e:print('ringkasan',tgl,'gagal:',e);galat+=1;continue
            sn={}
            if lama:
                q={r[1]:r[6:10] for r in lama['rows']}
                if lama['rows'] and not rows:print('lewati',tgl,': SURYA kosong, data lama dipertahankan');continue
                sn={r[1]:lama['sn'][r[1]] for r in rows if r[1] in lama['sn'] and q.get(r[1])==r[6:10]}
            lama={'t':int(time.time()),'cek':datetime.datetime.now(WIB).strftime('%Y-%m-%d %H:%M'),'rows':rows,'sn':sn}
            simpan(p,lama);n_tgl+=1
        antre=[r[1] for r in lama['rows'] if r[8]+r[9] and r[1] not in lama['sn']]
        def satu(idn):
            if time.time()>batas:return idn,None
            try:return idn,sn_outlet(s,tgl,idn)
            except Exception as e:print('SN',tgl,idn,'gagal:',str(e)[:100]);return idn,False
        with ThreadPoolExecutor(2) as ex:  # 2 sekaligus saja, server SURYA lambat
            for idn,v in ex.map(satu,antre):
                if v is False:galat+=1
                elif v is not None:lama['sn'][idn]=v;n_sn+=1
        if antre:simpan(p,lama)
    return n_tgl,n_sn,galat

def main(argv):
    if '--status' in argv:status();return 0
    if R.libur_malam() and '--paksa' not in argv:print('libur 01.00-07.00 WIB');return 0
    menit=float(argv[argv.index('--menit')+1]) if '--menit' in argv else 20
    for k in range(3):  # gangguan sesaat diulang, seperti robot SURYA
        s=R.sesi()
        try:R.login(s);break
        except Exception as e:
            print('login gagal, percobaan',k+1,':',str(e)[:120])
            if k==2 or 'salah' in str(e):return 1  # jangan diulang: hindari akun terkunci
            time.sleep(30*(k+1))
    os.makedirs(DIR,exist_ok=True)
    a,b,g=isi(s,datetime.datetime.now(WIB).date(),time.time()+menit*60)
    index();print(f'Validasi ST: {a} tanggal diringkas, SN {b} outlet, {g} gagal')
    return 1 if g and not (a or b) else 0
if __name__=='__main__':sys.exit(main(sys.argv))
