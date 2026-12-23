#!/usr/bin/env python3
"""Sinkron folder Google Drive "Summary Program" -> bot (tools/tgbot.py, mode TG_UPDATE) -> data dashboard.
Pakai: python3 tools/drive_sync.py [--baseline] [--kering]
- Baca folder bulan berjalan (nama "<Bulan> <tahun>", mis. "Desember 2026") di folder induk publik (embeddedfolderview).
- Tiap file bernama dikenal: unduh bila stempel ubah (id+jam ubah) berubah, hitung sha256; proses lewat bot hanya kalau isinya benar-benar baru.
- Pertama kali (tanpa tools/drive_state.json) atau --baseline: hanya catat kondisi sekarang (TIDAK memproses file lama).
- --kering: tampilkan rencana saja, tidak mengunduh/memproses."""
import sys,os,re,json,hashlib,subprocess,datetime,urllib.request,urllib.parse,html as H
PARENT='15ZgOTyQkp7Oaxed24U-a1v4CyT03tZJe'
STATE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'drive_state.json')
BLN=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
BLN3=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
KENAL=('performansi_so','program_hq','cuan_pv','pastel','sultan','7_5day','7.5day','pareto','program_so','obor','st_nota','dealing_extra','extra_dealing')  # sama dengan RT di tgbot.py
def ambil(u):
    rq=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(rq,timeout=60).read().decode('utf-8','ignore')
def daftar(fid):
    t=ambil('https://drive.google.com/embeddedfolderview?id='+fid)
    out=[]
    for m in re.finditer(r'<div class="flip-entry" id="entry-([^"]+)".*?href="([^"]+)".*?flip-entry-title">([^<]+)<.*?flip-entry-last-modified"><div>([^<]*)<',t,re.S):
        out.append({'id':m.group(1),'folder':'/drive/folders/' in m.group(2),'nama':H.unescape(m.group(3)).strip(),'ubah':m.group(4).strip()})
    return out
def kenal(n):
    low=re.sub(r'[\s\-]+','_',n.lower())
    return n.lower().endswith('.xlsx') and any(k in low for k in KENAL)
def tanggal_nama(n):
    """Tanggal data dari nama file -> '9 Des' (untuk caption bot); None = pakai hari ini."""
    m=re.search(r'(20\d\d)(\d\d)(\d\d)',n)
    if m and 1<=int(m.group(2))<=12 and 1<=int(m.group(3))<=31:return f'{int(m.group(3))} {BLN3[int(m.group(2))-1]}'
    m=re.search(r'(\d{2})(\d{2})(20\d\d)',n)
    if m and 1<=int(m.group(2))<=12 and 1<=int(m.group(1))<=31:return f'{int(m.group(1))} {BLN3[int(m.group(2))-1]}'
    m=re.search(r'(\d{1,2})\s+('+'|'.join(BLN)+r')\s+20\d\d',n,re.I)
    if m:return f'{int(m.group(1))} {BLN3[[b.lower() for b in BLN].index(m.group(2).lower())]}'
    return None
def tanggal_ubah(u):
    """'Dec 7' / '12/6/26' (format daftar Drive) -> '7 Des'; jam hari ini ('10:32 pm') -> None (= hari ini)."""
    m=re.match(r'^([A-Z][a-z]{2}) (\d{1,2})$',u or '')
    EN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    if m and m.group(1) in EN:return f'{int(m.group(2))} {BLN3[EN.index(m.group(1))]}'
    m=re.match(r'^(\d{1,2})/(\d{1,2})/(\d{2})$',u or '')
    if m:return f'{int(m.group(2))} {BLN3[int(m.group(1))-1]}'
    return None
ITEM=[('performansi_so','Performa SO'),('cuan_pv','Cuan PV Redeem'),('pareto','Pareto Kompetitor'),('7_5day','Redeem PV 7,5D'),('7.5day','Redeem PV 7,5D'),('sultan','Sultan Spesial SO'),('pastel','Pastel'),('program_so','Program SO')]
def terlalu_lama(nama,tgl,now):
    """True bila tanggal file (mis. '9 Des') lebih lama dari tanggal data item itu di status.json (jangan menimpa data lebih baru)."""
    if not tgl:return False
    low=re.sub(r'[\s\-]+','_',nama.lower());it=next((n for k,n in ITEM if k in low),None)
    if not it:return False
    try:
        d,b=tgl.split();dt=datetime.date(now.year,BLN3.index(b)+1,int(d))
        cur=next(i['d'] for i in json.load(open(os.path.join(os.path.dirname(STATE),'..','status.json')))['items'] if i['n']==it)
        return dt<datetime.date.fromisoformat(cur)
    except Exception:return False
def tanggal_isi(p,nama):
    """7,5D: tanggal data = tanggal transaksi terakhir (created_at) di sheet Raw; None bila tak terbaca."""
    if not re.search(r'7[_.]5',nama):return None
    try:
        sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
        from program_hq import buka
        S=buka(p);it=S['Raw']();hd=[str(x).lower() for x in next(it)];j=hd.index('created_at');mx=None
        for r in it:
            x=r[j] if j<len(r) else None
            if isinstance(x,str):
                try:d=datetime.datetime.strptime(x[:9].title(),'%d-%b-%y').date()
                except Exception:continue
                if not mx or d>mx:mx=d
        return f'{mx.day} {BLN3[mx.month-1]}' if mx else None
    except Exception as e:
        print('tanggal isi gagal:',str(e)[:80]);return None
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def unduh(fid,dst,coba=5):
    """Unduh dari Drive; koneksi putus sesaat (RemoteDisconnected, timeout) diulang dengan jeda bertambah. File besar bisa lama, jadi sabar."""
    import gdown,time
    err=None
    for k in range(coba):
        try:
            if os.path.exists(dst):os.remove(dst)
            r=gdown.download(f'https://drive.google.com/uc?id={fid}',dst,quiet=True)
            if r and os.path.exists(r) and os.path.getsize(r)>0:return r
            err=RuntimeError('Drive menolak unduhan')
        except Exception as e:err=e
        print(f'unduh gagal ({k+1}/{coba}): {str(err)[:80]}')
        if k<coba-1:time.sleep(10*(k+1))
    raise err
def kirim_bot(fid,tgl):
    ch=os.environ.get('TG_CHAT')
    m={'chat':{'id':int(ch)},'text':f'https://drive.google.com/file/d/{fid}/view'}
    if tgl:m['caption']=tgl
    env={**os.environ,'TG_UPDATE':json.dumps({'message':m})}
    r=subprocess.run([sys.executable,'tools/tgbot.py'],env=env,capture_output=True,text=True)
    print(r.stdout[-600:],r.stderr[-600:]);return r.returncode==0
def lapor(judul,diproses,gagal,lewat=()):
    """Kabar ringkas ke Telegram hanya bila ada yang berubah/gagal/dilewati (tanpa spam saat tidak ada yang baru)."""
    if not(diproses or gagal or lewat):return
    import urllib.request as U
    t=os.environ.get('TG_TOKEN');c=os.environ.get('TG_CHAT')
    if not(t and c):return
    L=[f'🔄 {judul}']
    if diproses:L.append('✅ Diproses: '+'; '.join(map(str,diproses)))
    if lewat:L.append('⏭️ Dilewati (lebih lama dari data di aplikasi): '+'; '.join(map(str,lewat)))
    if gagal:L.append('❌ Gagal: '+'; '.join(map(str,gagal)))
    try:U.urlopen(U.Request(f'https://api.telegram.org/bot{t}/sendMessage',json.dumps({'chat_id':c,'text':'\n'.join(L)}).encode(),{'content-type':'application/json'}),timeout=20)
    except Exception as e:print('lapor gagal',e)
def main(argv):
    kering='--kering' in argv;now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
    bulan=f'{BLN[now.month-1]} {now.year}'
    fo=next((x for x in daftar(PARENT) if x['folder'] and x['nama'].lower()==bulan.lower()),None)
    if not fo:print('folder bulan tidak ditemukan:',bulan);return 0
    F=daftar(fo['id']);print(f'{bulan}: {len(F)} entri')
    S=json.load(open(STATE)) if os.path.exists(STATE) else None
    semua='--semua' in argv  # proses SEMUA file dikenal, abaikan state (untuk mode cek)
    baseline=('--baseline' in argv or S is None) and not semua
    if S is None:S={}
    os.makedirs('/tmp/drive',exist_ok=True);diproses=[];gagal=[];tak_dikenal=[];lewat=[]
    for f in F:
        if f['folder']:continue
        if not kenal(f['nama']):tak_dikenal.append(f['nama']);continue
        rec=S.get(f['id'],{})
        if not semua and rec.get('ubah')==f['ubah'] and rec.get('sha'):continue
        print('cek',f['nama'],f['ubah'],'(baseline)' if baseline else '')
        if kering:continue
        try:
            p=unduh(f['id'],f'/tmp/drive/{f["id"]}.xlsx');h=sha(p)
        except Exception as e:gagal.append(f"{f['nama']}: gagal unduh ({str(e)[:80]})");continue
        baru=semua or rec.get('sha')!=h
        S[f['id']]={'nama':f['nama'],'ubah':f['ubah'],'sha':h}
        if baseline or not baru:continue
        tg=tanggal_isi(p,f['nama']) or tanggal_nama(f['nama']) or tanggal_ubah(f['ubah'])
        if 'sultan' in f['nama'].lower():tg=tanggal_ubah(f['ubah']) or tg  # tanggal di nama file Sultan tidak diperbarui (selalu 12122026)
        if terlalu_lama(f['nama'],tg,now):
            print(f"LEWATI {f['nama']}: tanggal file {tg} lebih lama dari data di aplikasi (tidak menimpa)");lewat.append(f"{f['nama']} ({tg})");continue
        ok=kirim_bot(f['id'],tg)
        (diproses if ok else gagal).append(f['nama'])
    if not kering and not semua:json.dump(S,open(STATE,'w'),ensure_ascii=False,indent=1)
    print('baseline' if baseline else 'proses',diproses,'gagal',gagal,'dilewati (lebih lama dari data)',lewat,'tak dikenal',tak_dikenal)
    if not kering and not semua and not baseline:lapor('Sinkron Drive '+now.strftime('%d %b %H:%M')+' WIB',diproses,gagal,lewat)
    return 1 if gagal else 0
if __name__=='__main__':sys.exit(main(sys.argv))
