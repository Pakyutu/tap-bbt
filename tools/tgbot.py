#!/usr/bin/env python3
"""Bot Telegram update dashboard (tanpa AI). Jalan dari GitHub Actions.
Kirim FILE ke bot (caption opsional "19 Nov"; kosong = hari ini WIB). Hanya chat TG_CHAT yang dilayani."""
import time,urllib.error,shutil,os,sys,json,re,subprocess,urllib.request,urllib.parse,datetime,pathlib
T=os.environ.get('TG_TOKEN','');CH=str(os.environ.get('TG_CHAT',''))
API=f'https://api.telegram.org/bot{T}/';R=pathlib.Path(__file__).resolve().parent.parent
OFF=R/'tools/.tg_offset'
BLN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
def retry(f,n=4):  # koneksi putus sesaat (Errno 104 dsb): ulangi beberapa kali
    for i in range(n):
        try:return f()
        except (urllib.error.URLError,ConnectionError,TimeoutError,OSError):
            if i==n-1:raise
            time.sleep(2*(i+1))
def call(m,**p):
    d=urllib.parse.urlencode(p).encode()
    return retry(lambda:json.load(urllib.request.urlopen(API+m,d,timeout=60)))
GAGAL=[]  # pesan yang diawali ❌/Error selama proses (untuk ringkasan hasil per link)
def say(t):
    if t.startswith(('❌','Error')):GAGAL.append(t)
    return call('sendMessage',chat_id=CH,text=t[:3500])['result']['message_id']
PG=[None]
LAST=['']
def pg(t):
    LAST[0]=t
    if t.startswith('❌'):GAGAL.append(t)
    try:
        if PG[0]:call('editMessageText',chat_id=CH,message_id=PG[0],text=t[:3500])
        else:PG[0]=say(t)
    except Exception:pass
def galat(e):  # pesan kemajuan (⏳ x%) tidak boleh menggantung: ubah jadi ❌ + alasan
    t=f'❌ Error: {str(e)[:300]}'
    GAGAL.append(t);i=PG[0] or ACK
    try:
        if not i:raise ValueError
        call('editMessageText',chat_id=CH,message_id=i,text=t[:3500])
    except Exception:say(t)
# (kata kunci nama file, skrip, nama status.json)
RT=[('performansi_so','performa_so.py',['Performa SO']),('st_digipos','st_digipos.py',['ST VF & SA']),('sn_stock_sf','wl_tap.py',['Dropingan SN per SF']),('monitoring_program_klik_misi','klik_misi.py',['Klik Misi']),('biometrik','biometrik.py',['Biometrik','FR Biometric']),
    ('sultan','sultan_so.py',['Sultan Spesial SO']),
    ('dealing_extra','extra_dealing.py',['Extra Dealing']),('extra','extra_dealing.py',['Extra Dealing']),
    ('cuan_pv','cuan_pv.py',['Cuan PV Redeem']),
    ('pareto','pareto_vf.py',[]),('outlet_sekolah','outlet_osaka.py',[]),('osaka','outlet_osaka.py',[]),('pastel','pastel.py',[]),('program_so','program_so.py',[]),
    ('obor','obor.py',[]),('roulet','roulet.py',[]),('st_nota','st_nota.py',[]),('rollover','roulet.py',[]),('7_5day','redeem75.py',[]),('7.5day','redeem75.py',[]),
    ('monitoring_performance','monitoring_perf.py',['Site ID & performa site','Performa Site (semua metrik)']),('site','site_rev.py',['Site ID & performa site'])]
CSV=[('detail_outlet_cvm','CVM',['CVM']),('detail_outlet_pv','--pv',['Outlet PV / SA']),('detail_outlet_sa','--sa',['Outlet PV / SA']),('ngrs','--ngrs',['NGRS'])]
def jam_utc():return datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S')
def stat(names,iso,cut=None):
    p=R/'status.json';j=json.loads(p.read_text())
    for i in j['items']:
        if i['n'] in names:
            i['d']=iso;i.pop('c',None);i['j']=jam_utc()  # jam file diproses (tampil WIB di Status data)
            if cut:i['c']=cut
            if i['n']=='Outlet PV / SA':
                s=(R/'penjualan.html').read_text();k=s.index('const D=')+8;c=json.JSONDecoder().raw_decode(s[k:])[0].get('C')
                if c:i['c']=f"{iso[:8]}{int(c):02d}"
    p.write_text(json.dumps(j,ensure_ascii=False,indent=0).replace('\n ','\n'))
def tgl(cap):
    m=re.search(r'(\d{1,2})\s*(Nov|Okt|Des)',cap or '',re.I)
    now=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)+datetime.timedelta(hours=7)
    d=now.day;mo=now.month
    if m:d=int(m.group(1));mo={'okt':10,'nov':11,'des':12}[m.group(2).lower()]
    return d,mo,f'{now.year}-{mo:02d}-{d:02d}'
def run(cmd):
    r=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip()
LNK=re.compile(r'^/?(?:link\s+)?(https?://\S+)(?:\s+(\S+\.(?:xlsx|csv|txt)))?\s*$',re.I)
def unduh_besar(chat,mid,dst):
    # Bot API HTTP dibatasi 20MB; MTProto (Telethon, login sebagai bot) bisa sampai 2GB
    import asyncio
    from telethon import TelegramClient
    async def go():
        c=TelegramClient('/tmp/botsess',int(os.environ['TG_API_ID']),os.environ['TG_API_HASH'])
        await asyncio.wait_for(c.start(bot_token=T),60)
        try:
            m=await asyncio.wait_for(c.get_messages(chat,ids=mid),60)
            if not m or not m.media:raise RuntimeError('pesan/file tidak ditemukan')
            last=[0.0];gerak=[time.time()]
            def prog(n,tot):  # progres unduhan tampil di Telegram (tiap ±4 dtk) supaya tidak terlihat macet
                gerak[0]=time.time()
                if tot and time.time()-last[0]>4:last[0]=time.time();pg(f'⏳ {10+int(14*n/tot)}% · mengunduh file besar {n/1048576:.0f}/{tot/1048576:.0f} MB')
            t=asyncio.ensure_future(c.download_media(m,file=str(dst),progress_callback=prog))
            while not t.done():  # pengaman: unduhan diam >75 dtk dianggap macet (dulu pernah tertahan 20 mnt & menahan antrean)
                await asyncio.sleep(5)
                if time.time()-gerak[0]>75:t.cancel();raise TimeoutError('unduhan macet')
            await t
        finally:await c.disconnect()
    for k in range(3):
        try:asyncio.run(go());return
        except (TimeoutError,asyncio.TimeoutError) as e:
            if k==2:raise RuntimeError('unduhan file besar macet 3x, coba kirim lewat link Drive')
            pg(f'⏳ unduhan macet, ulang ({k+2}/3)')
GSH=re.compile(r'docs\.google\.com/spreadsheets/d/([\w-]{20,})')
def gsheet(url,out):  # Google Sheets asli (bukan file xlsx di Drive): ekspor xlsx; nama file = judul sheet dari Content-Disposition
    i=GSH.search(url).group(1)
    rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',headers={'User-Agent':'Mozilla/5.0'})
    def dl():
        with urllib.request.urlopen(rq,timeout=600) as r:
            cd=r.headers.get('Content-Disposition') or ''
            if 'html' in (r.headers.get('Content-Type') or ''):raise RuntimeError('Sheet tidak bisa diakses (atur ke "siapa saja yang memiliki link")')
            if out:
                with open(out,'wb') as f:shutil.copyfileobj(r,f)
            return cd
    cd=retry(dl)
    m=re.search(r"filename\*=UTF-8''([^;]+)",cd) or re.search(r'filename="?([^";]+)',cd)
    return urllib.parse.unquote(m.group(1)) if m else 'sheet.xlsx'
def ambil(url,out):
    if GSH.search(url):gsheet(url,out);return
    if 'drive.google.com' in url or 'docs.google.com' in url:
        import gdown
        m=re.search(r'/d/([\w-]{20,})',url) or re.search(r'[?&]id=([\w-]{20,})',url)
        if not m:raise RuntimeError('ID file Drive tidak terbaca dari link')
        r=gdown.download(f'https://drive.google.com/uc?id={m.group(1)}',str(out),quiet=True)
        if not r:raise RuntimeError('Drive menolak (atur link ke "siapa saja yang memiliki link")')
    else:
        if 'dropbox.com' in url:url=re.sub(r'dl=0','dl=1',url)
        rq=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        def dl():
            with urllib.request.urlopen(rq,timeout=600) as r,open(out,'wb') as f:shutil.copyfileobj(r,f)
        retry(dl)
QRY=re.compile(r'^/?(status|sn|outlet)\b\s*(.*)',re.I|re.S)
def jl(f,k):
    t=(R/f).read_text();i=t.index(k)+len(k);return json.JSONDecoder().raw_decode(t[i:])[0]
def wib():return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)+datetime.timedelta(hours=7)
def q_status():
    j=json.loads((R/'status.json').read_text());n=wib().date();o=[]
    for i in j['items']:
        d=datetime.date.fromisoformat(i['d']);t=(n-d).days
        o.append(f"{'⚠️' if t>1 else '✅'} {i['n']}: {d.day} {BLN[d.month-1]}"+(f' ({t} hari lalu)' if t>1 else '')+(f" · data s/d {int(i['c'][8:])} {BLN[int(i['c'][5:7])-1]}" if i.get('c') else ''))
    return 'Status data (hari ini '+f'{n.day} {BLN[n.month-1]}):\n'+'\n'.join(o)
def q_sn(txt):
    sn=list(dict.fromkeys(re.findall(r'\d{10,}',txt)))[:40]
    if not sn:return 'Kirim nomor SN, contoh: sn 0150000076531300 (boleh banyak, satu per baris).'
    t=(R/'cekst-data.js').read_text();CK=json.JSONDecoder().raw_decode(t[t.index('{'):])[0];n=wib().date();o=[]
    for x in sn:
        v=int(x);hit=None
        for gk,g in CK['G'].items():
            for sf in g['sf']:
                for pr in sf['p']:
                    for r in pr.get('b',[]):
                        a,_,b=r.partition('-')
                        if int(a)<=v<=int(b or a):hit=(gk,sf['n'],pr['p']);break
                    if hit:break
                if hit:break
            if hit:break
        if not hit:o.append(f'✅ {x}: tidak ada di daftar belum ST (sudah ST / terpakai / bukan WL)');continue
        age=''
        for a,b,dt in CK['DM'].get(hit[0],[]):
            if a<=v<=b:
                dd=datetime.date.fromisoformat(dt);age=f' · drop {dd.day} {BLN[dd.month-1]} ({(n-dd).days} hari)';break
        o.append(f'⏳ {x}: BELUM ST · {hit[1]} · {hit[2]}{age}')
    return '\n'.join(o)+f"\n\n(data sampai {CK['cutVF']}; bukan cek langsung Digipos)"
def q_outlet(txt):
    q=txt.strip().lower()
    if not q:return 'Contoh: outlet 1200016545  atau  outlet nama toko'
    D=jl('penjualan.html','const D=');n=len(D['CP']);c=D['CP'][-1]
    h=[o for o in D['O'] if q==o['id'] or q in o['nm'].lower() or q in (o.get('rs') or '')][:5]
    if not h:return f'Tidak ada outlet PJP yang cocok dengan "{txt.strip()}".'
    out=[];bc=BLN[int(D['CM'][5:7])-1];bp=BLN[(int(D['CM'][5:7])-2)%12]
    for o in h:
        pv,sa=o['pv'],o['sa']
        out.append(f"{o['nm']} ({o['id']})\n{o['kec']} · SF {o['sf']} · PJP {o['pjp']} · {o['kat']}\nPV 1-{c} {bc} {pv[-1]:,} ({bp} {pv[10+n-1]:,}) · SA {sa[-1]:,} ({bp} {sa[10+n-1]:,})".replace(',','.'))
    return '\n\n'.join(out)
def kueri(m,k,a):
    PG[0]=ACK
    r={'status':lambda:q_status(),'sn':lambda:q_sn(a),'outlet':lambda:q_outlet(a)}[k]()
    pg(r)
CMD=re.compile(r'^(mom|soh)[\s_]+(pv|sa)[\s_]+(\d{1,2})(?:[\s_]+(\d{1,2}))?',re.I)
RVC=re.compile(r'^/?(?:rv|redeem)[\s_]+(\d{1,2})\s*$',re.I)  # Redeem vs ST: 'rv <hari>' + paste laporan Branch "VF <tgl>" tab Kecamatan
def ver_label(d,iso,bln='Nov'):
    f=R/'digipos.html';t=f.read_text()
    t=re.sub(r'update \d+ [A-Za-z]{3} 2026',f'update {d} {bln} 2026',t)
    now=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)+datetime.timedelta(hours=7)
    t=re.sub(r'"VER":"[^"]*"',f'"VER":"{iso}-{now:%H%M}"',t,count=1);f.write_text(t)
def stat_tambah(name,iso,g='DIGIPOS'):
    """Perbarui tanggal status; tambahkan item baru bila belum ada (program baru)."""
    p=R/'status.json';j=json.loads(p.read_text())
    it=next((i for i in j['items'] if i['n']==name),None)
    if it:it['d']=iso;it.pop('c',None);it['j']=jam_utc()
    else:j['items'].append({'g':g,'n':name,'d':iso,'j':jam_utc()})
    p.write_text(json.dumps(j,ensure_ascii=False,indent=0).replace('\n ','\n'))
def proses_hq(nm,dst):
    """File Program HQ Regional Sumbagteng: Klik Misi (klik_misi.py) + Banjir Cuan/Sultan Sahabat/Cuan Renewal (program_hq.py).
    Status tiap program memakai tanggal data dari isi file."""
    PY=sys.executable;hasil=[]
    for sc,lbl in (('tools/klik_misi.py','Klik Misi'),('tools/program_hq.py','Banjir Cuan · Sultan Sahabat · Cuan Renewal')):
        rc,out=run_p([PY,sc,str(dst)],'menghitung '+lbl)
        if rc:hasil.append(f'❌ {lbl}: '+(out.splitlines()[-1][:200] if out else 'gagal'));continue
        for m in re.finditer(r'^STATUS=([^=\n]+)=(\d{4}-\d\d-\d\d)$',out,re.M):stat_tambah(m.group(1),m.group(2))
        tm=re.search(r'TANGGAL_DATA=(\d{4}-\d\d-\d\d)',out)
        if tm and sc.endswith('klik_misi.py'):stat_tambah('Klik Misi',tm.group(1))
        hasil+=[l for l in out.splitlines() if l.startswith(('✅','➖','❌'))] or ['✅ '+(out.splitlines()[-1][:200] if out else lbl)]
    pg('⏳ 96% · menyimpan & deploy')
    ok,_=run(['git','diff','--quiet'])
    if ok==0:pg(f'➖ {nm}: tidak ada perubahan data.\n'+'\n'.join(hasil));return False
    pg(f'✅ 100% · {nm} (tayang ±1 mnt)\n'+'\n'.join(hasil));return True
def run_p(cmd,label,a=30,b=92):
    # jalankan perintah sambil menaikkan persen 1-demi-1 di pesan Telegram supaya terlihat berjalan
    import threading,time
    st=threading.Event()
    def tick():
        p=a
        while not st.wait(2.5):
            if p<b:p+=1
            if not st.is_set():pg(f'⏳ {p}% · {label}')
    th=threading.Thread(target=tick,daemon=True);th.start()
    try:return run(cmd)
    finally:st.set();th.join(timeout=5)
def wl_bangun(nm,extra,st,iso,PY,sc):
    """bangun ulang Cek WL (BBT + BAA/UJT) dari file yang tersimpan di .inbox; extra[0]=='rekap' -> wl-tap.js dulu"""
    INB=R/'.inbox';INB.mkdir(exist_ok=True)
    g=lambda r:sorted(str(x) for x in INB.glob(r+'__*'))
    wl,wln,adds,byu,pvs,sas=g('wl'),g('wlnov'),g('add'),g('byu'),g('pv'),g('sa');rks=g('rekap')
    if extra[0]=='rekap':  # BAA/UJT langsung ke wl-tap.js; BBT ikut dibangun ulang lewat cekst_build --rekap
        rc0,o0=run_p([PY,'tools/rekap_sn.py',rks[-1]],'membaca rekap SN dropingan',a=10,b=30)
        if rc0:pg('❌ rekap SN: '+(o0.splitlines()[-1][:250] if o0 else 'gagal'));return False
        if pvs and sas:  # Cek WL BAA/UJT tidak menunggu BBT: bangun dulu dari raw ST yang sudah ada
            rc3,o3=run_p([PY,'tools/cekst_tap.py','--pv']+pvs+['--sa']+sas,'membangun Cek WL BAA/UJT',a=32,b=60)
            if rc3:pg('⚠️ Cek WL BAA/UJT belum terbangun: '+(o3.splitlines()[-1][:200] if o3 else 'gagal'))
    if not((wl or wln) and pvs and sas):
        miss=[n for n,v in (('WL dasar',wl or wln),('raw ST PV',pvs),('raw ST SA',sas)) if not v]
        pg(f'📦 {nm} tersimpan. Cek WL belum dibangun, masih kurang: '+', '.join(miss));return False
    cmd=[PY,sc]+(['--wl',wl[-1]] if wl else [])+(['--wlnov',wln[-1]] if wln else [])+(['--add']+adds if adds else [])+(['--rekap']+rks if rks else [])+(['--byu',byu[-1]] if byu else [])+['--pv']+pvs+['--sa']+sas
    rc,out=run_p(cmd,'membangun Cek WL (beberapa menit)')
    if rc==3:pg('➖ '+(out.splitlines()[-1].lstrip('➖ ')[:300] if out else f'{nm}: tidak ada perubahan data'));return False  # kode 3 = tidak ada yang berubah, bukan error
    if rc:pg(f'❌ {nm}\n'+(out.splitlines()[-1][:300] if out else 'gagal'));return False
    if (R/'wl-tap.js').exists():  # BAA/UJT ikut dibangun dari raw ST yang sama (kirim sekali cukup)
        rc2,out2=run_p([PY,'tools/cekst_tap.py','--pv']+pvs+['--sa']+sas,'membangun Cek WL BAA/UJT',a=80,b=95)
        if rc2:pg('⚠️ Cek WL BAA/UJT belum terbangun: '+(out2.splitlines()[-1][:200] if out2 else 'gagal'))
    t=(R/'cekst-data.js').read_text();CK=json.JSONDecoder().raw_decode(t[t.index('const CK=')+9:])[0]
    iso=CK.get('cutVF') or iso;stat(st,iso)
    ok,_=run(['git','diff','--quiet'])
    if ok==0:pg(f'➖ {nm}: tidak ada perubahan data.');return False
    pg(f'✅ 100% · Cek WL dibangun (data sampai {iso}) — tayang ±1 mnt');return True
def proses(msg):
    try:
        import arsip_bulan;b=arsip_bulan.auto(wib().date())
        if b:say(f'📅 Arsip bulan {b} dibuat sebelum update')
    except Exception as e:print('arsip:',e)
    doc=msg.get('document');body=None
    if doc:
        nm=doc['file_name'];spec=re.sub(r'\.txt$','',nm,flags=re.I)
    else:
        t=(msg.get('text') or '').strip()
        ls=[u.rstrip(',;') for u in re.findall(r'https?://\S+',t)]
        if len(ls)>=2 and not re.sub(r'https?://\S+|/?link\b|[,;\s]+','',t,flags=re.I).strip():  # banyak link sekaligus -> proses satu per satu
            ub=False;ok=0;bad=[]
            for k,u in enumerate(ls,1):
                PG[0]=None;say(f'⏳ Memproses link {k}/{len(ls)} (tunggu tanda ✅ atau ❌)');g0=len(GAGAL)
                try:ub|=bool(proses({**msg,'text':u}))
                except Exception as e:say(f'Error link {k}: {str(e)[:200]}')
                if len(GAGAL)>g0:bad.append(k);PG[0]=None;say(f'❌ Link {k}/{len(ls)} GAGAL: {GAGAL[-1][:300]}')
                else:ok+=1;PG[0]=None;say(f'✅ Link {k}/{len(ls)} selesai diproses')
            PG[0]=None;say(f'Selesai {len(ls)} link: {ok} berhasil, {len(bad)} gagal'+(f' (link ke {", ".join(map(str,bad))})' if bad else '')+'.')
            return ub
        # paste panjang dipecah beberapa pesan: "mulai mom pv 21" -> bagian-bagian paste -> "selesai"
        BUF=R/'.inbox'/'paste.txt';BUF.parent.mkdir(exist_ok=True)
        if re.match(r'^/?bangun[\s_]*(?:ulang[\s_]*)?wl$',t,re.I):  # bangun ulang Cek WL dari file tersimpan (mis. setelah aturan tools/wl_mulai.txt diubah)
            PG[0]=ACK;pg('⏳ 5% · bangun ulang Cek WL dari file tersimpan')
            return wl_bangun('Cek WL',['none'],['WL vs ST (VF & SA)'],wib().date().isoformat(),sys.executable,'tools/cekst_build.py')
        if re.match(r'^/?tes[\s_]*notif(?:ikasi)?$',t,re.I):  # uji notifikasi push ke semua HP yang sudah mengaktifkan lonceng
            PG[0]=ACK
            try:
                u=json.load(urllib.request.urlopen(f'https://api.telegram.org/bot{T}/getWebhookInfo',timeout=20))['result']['url'].rstrip('/')
                rq=urllib.request.Request(u+'/notify',data=b'',method='POST',headers={'x-key':T,'User-Agent':'tap-bbt-bot/1.0'})
                r=json.load(urllib.request.urlopen(rq,timeout=30))
                pg(f"🔔 Notifikasi dikirim ke {r.get('ok',0)} perangkat" + (f" ({r['del']} langganan mati dibersihkan)" if r.get('del') else '') + '.' + (' Ditolak: '+'; '.join(r['st']) if r.get('st') else ''))
            except urllib.error.HTTPError as e:pg(f'Gagal kirim notifikasi: HTTP {e.code} {e.read()[:120].decode("utf8","ignore")}')
            except Exception as e:pg(f'Gagal kirim notifikasi: {e}')
            return False
        mm=re.match(r'^/?mulai\s+((?:mom|soh)[\s_]+(?:pv|sa)[\s_]+\d{1,2}(?:[\s_]+\d{1,2})?|(?:rv|redeem)[\s_]+\d{1,2})\s*$',t,re.I)
        if mm:
            BUF.write_text(mm.group(1)+'\n');PG[0]=ACK
            pg('📋 Siap menerima paste. Kirim bagian-bagiannya satu per satu (urut), lalu kirim: selesai');return False
        if BUF.exists() and re.match(r'^/?(selesai|proses|done)$',t,re.I):
            t=BUF.read_text();BUF.unlink()
        elif BUF.exists() and not (CMD.match(t) or RVC.match(t) or QRY.match(t) or LNK.match(t) or t.lower()=='batal'):
            BUF.write_text(BUF.read_text()+t+'\n');n=BUF.read_text().count('\n');PG[0]=ACK
            pg(f'📋 Bagian diterima (total {len(BUF.read_text())} karakter). Kirim bagian berikutnya, atau: selesai');return False
        elif BUF.exists() and t.lower()=='batal':
            BUF.unlink();PG[0]=ACK;pg('Paste dibatalkan.');return False
        nm,_,body=t.partition('\n');spec=nm.strip()
        lm=LNK.match(t)
        if lm:
            nm=lm.group(2);body=None
            r=None
            if not nm and not re.search(r'drive\.google\.com|docs\.google\.com',lm.group(1)):  # Dropbox/link langsung: nama file dari alamat
                nm=urllib.parse.unquote(urllib.parse.urlparse(lm.group(1)).path.rsplit('/',1)[-1])
                if not re.search(r'\.(xlsx|csv|txt)$',nm,re.I):
                    PG[0]=ACK;pg('❌ nama file tidak terbaca dari link. Tambahkan nama file di belakang link, contoh: <link> ST_DIGIPOS_NOV_2026.xlsx');return False
            if not nm and GSH.search(lm.group(1)):  # Google Sheets asli: nama = judul sheet (.xlsx)
                try:
                    PG[0]=ACK;pg('⏳ 3% · membaca Google Sheet')
                    nm=gsheet(lm.group(1),None)
                    if not nm.lower().endswith('.xlsx'):nm+='.xlsx'
                    r=None
                except Exception as e:  # file besar (HTTP 432) / ekspor Sheets gagal: coba unduh sebagai file Drive biasa
                    print('ekspor Sheets gagal, coba unduh Drive:',str(e)[:120]);nm=None;r=None
            if not nm:  # nama file tidak diberikan: ambil nama asli dari Drive
                try:
                    import gdown
                    mid=re.search(r'/d/([\w-]{20,})',lm.group(1)) or re.search(r'[?&]id=([\w-]{20,})',lm.group(1))
                    pre=pathlib.Path('/tmp/lnk');shutil.rmtree(pre,ignore_errors=True);pre.mkdir()
                    PG[0]=ACK;pg('⏳ 3% · membaca nama file dari link')
                    r=gdown.download(f'https://drive.google.com/uc?id={mid.group(1)}',str(pre)+'/',quiet=True)
                    nm=pathlib.Path(r).name
                except Exception as e:
                    PG[0]=ACK;pg('❌ link tidak terbaca: '+str(e)[:150]+' (pastikan akses "siapa saja yang memiliki link")');return False
            spec=nm;doc={'file_name':nm,'_url':lm.group(1),'_pre':(r if not lm.group(2) else None)}
        qm=QRY.match(t) if not lm else None
        if qm:kueri(msg,qm.group(1).lower(),qm.group(2));return False
        if not lm and not CMD.match(spec) and not RVC.match(spec):
            PG[0]=ACK;pg('Kirim FILE (xlsx/csv), atau perintah: status · bangun wl · tes notif · sn <nomor> · outlet <id/nama> · mom pv 20 · soh sa 19 · rv 27 + paste Redeem vs ST · mulai mom pv 21 / mulai rv 27 (paste panjang) · tempel link Drive saja (boleh banyak link sekaligus, satu per baris)');return False
    low=re.sub(r'[\s\-]+','_',nm.lower());cap=msg.get('caption')
    d,mo,iso=tgl(cap);fd=re.search(r'(\d{4})-(\d\d)-(\d\d)',nm)
    if fd and not cap:iso=fd.group(0);d=int(fd.group(3));mo=int(fd.group(2))
    lab=f'{d} {BLN[mo-1]}';PY=sys.executable;ext=pathlib.Path(nm).suffix.lower()
    cm=CMD.match(spec) if (not doc or (ext=='.txt' and not doc.get('_url'))) else None
    rvm=RVC.match(spec) if (not cm and (not doc or (ext=='.txt' and not doc.get('_url')))) else None
    if cm:
        k,pr,h1,h2=cm.group(1).lower(),cm.group(2).upper(),cm.group(3),cm.group(4)
        d=int(h1);iso=f'{iso[:8]}{d:02d}'
        job=('mom','Petugas (MoM)',[h1]) if k=='mom' else ('soh','Stock on Hand',[h1]+([h2] if h2 else []))
        sc='tools/surya_mom.py' if k=='mom' else 'tools/surya_soh.py';st=[job[1]];extra=[pr]+job[2];kind='txt'
    elif rvm:  # Redeem vs ST semua TAP (rv_tap.py)
        d=int(rvm.group(1));iso=f'{iso[:8]}{d:02d}';lab=f'{d} {BLN[mo-1]}'
        sc,st,extra,kind='tools/rv_tap.py',['Redeem vs ST (branch)'],[str(d)],'txt'
    elif ext=='.csv' and 'detail_outlet_cvm' in low:sc,st,extra,kind='tools/cvm_csv.py',['CVM'],[],'f'
    elif ext=='.csv' and 'detail_outlet_pv' in low:sc,st,extra,kind='tools/surya_outlet.py',['Outlet PV / SA'],['--pv'],'o'
    elif ext=='.csv' and 'detail_outlet_sa' in low:sc,st,extra,kind='tools/surya_outlet.py',['Outlet PV / SA'],['--sa'],'o'
    elif ext=='.csv' and 'ngrs' in low:sc,st,extra,kind='tools/surya_outlet.py',['NGRS'],['--ngrs'],'o'
    elif ext=='.csv' and 'stock_gudang_sf' in low:sc,st,extra,kind='tools/surya_sgsf.py',['Stok per SF (PV/ByU/SA)'],[],'d'
    elif ext=='.csv' and 'stock_gudang_all' in low:sc,st,extra,kind='tools/surya_sgall.py',['Stock Gudang'],[],'d'
    elif ext=='.xlsx' and any(k in low for k in ('raw_st_pv','raw_st_sp','wl_sa_byu','dropingan','wl_st_vf')):
        role=next(r for k,r in (('raw_st_pv','pv'),('raw_st_sp','sa'),('wl_sa_byu','byu'),('dropingan','wlx'),('wl_st_vf','wlx')) if k in low)
        sc,st,extra,kind='tools/cekst_build.py',['WL vs ST (VF & SA)'],[role],'inbox'
    elif ext=='.xlsx' and 'st_digipos' in low:sc,st,extra,kind='tools/st_digipos.py',['ST VF & SA'],[],'st'
    elif ext=='.xlsx' and ('st_product' in low or 'monitoring_st' in low):sc,st,extra,kind='tools/st_product.py',['ST VF & SA'],[],'st'
    elif ext=='.xlsx' and 'program_hq' in low:  # Program HQ Regional Sumbagteng (banyak program dalam satu file)
        sc,st,extra,kind='tools/klik_misi.py',['Klik Misi'],[],'hq'
    elif ext=='.xlsx' and ('detail_outlet' in low or 'detail-outlet' in low):  # export SURYA Detail Outlet (semua TAP): MTD s/d kemarin -> cutoff = tanggal file - 1
        if d<=1:PG[0]=ACK;pg(f'➖ {nm}: tanggal 1, MTD s/d kemarin masih bulan lalu. Tidak dimasukkan.');return False
        sc,st,extra,kind='tools/detail_outlet.py',['CVM','Biometrik','Renewal By.U','Titip Jual'],[],'dm1'
    else:
        rt=next((x for x in RT if x[0] in low),None)
        if not rt and ext in('.xlsx','.xlsm','.csv'):sc,st,extra,kind='tools/xlsx_struktur.py',[],[],'unk'  # file baru: unduh & catat strukturnya
        elif not rt:say(f'File "{nm}" belum dikenali bot (butuh sesi Claude).');return False
        else:sc,st,extra,kind='tools/'+rt[1],rt[2],[lab],'f'
    LALU=[('jan',),('feb',),('mar',),('apr',),('mei','may'),('jun',),('jul',),('agu','aug'),('sep',),('okt','oct'),('nov',),('des','dec')]
    if kind=='st' and re.search('|'.join(w for g in LALU[:mo-1] for w in g),low):
        PG[0]=ACK;pg(f'➖ {nm}: ini file bulan lalu, bukan data berjalan. Tidak dimasukkan supaya data {BLN[mo-1]} tidak tertimpa (kalau perlu, lewat sesi Claude).');return False
    BIG=bool(doc and not doc.get('_url') and doc.get('file_size',0)>19*1024*1024)
    if BIG and not(os.environ.get('TG_API_ID') and os.environ.get('TG_API_HASH')):say('File >20MB, batas Bot API. Kirim lewat link atau sesi Claude.');return False
    PG[0]=ACK;pg(f'⏳ 5% · {nm} diterima, mulai diproses')
    dst=pathlib.Path('/tmp')/('in_'+re.sub(r'[^\w.\-]','_',nm or 'paste')+('' if doc else '.txt'))
    if doc and doc.get('_url'):
        pg(f'⏳ 10% · mengunduh dari link')
        try:
            if doc.get('_pre'):shutil.copy(doc['_pre'],dst)
            else:ambil(doc['_url'],dst)
        except Exception as e:pg(f'❌ gagal unduh: {str(e)[:200]}');return False
    elif doc and BIG:
        pg(f'⏳ 10% · mengunduh file besar ({doc["file_size"]//1048576} MB)')
        try:unduh_besar(msg['chat']['id'],msg['message_id'],dst)
        except Exception as e:pg(f'❌ gagal unduh file besar: {str(e)[:200]}');return False
    elif doc:
        fp=call('getFile',file_id=doc['file_id'])['result']['file_path']
        dst.write_bytes(retry(lambda:urllib.request.urlopen(f'https://api.telegram.org/file/bot{T}/{fp}',timeout=120).read()))
    else:dst.write_text(body,encoding='utf-8')
    pg(f'⏳ 25% · {nm} terunduh')
    if kind=='unk':  # belum dikenali: simpan struktur (sheet + judul kolom, tanpa data lengkap) ke repo agar bisa dipetakan di sesi Claude
        rc,out=run([PY,sc,str(dst)])
        if rc:pg(f'❌ {nm} belum dikenali dan tidak bisa dibaca: '+(out.splitlines()[-1][:200] if out else 'gagal'));return False
        D_=R/'inbox-struktur';D_.mkdir(exist_ok=True);(D_/(re.sub(r'[^\w.\-]+','_',nm)+'.txt')).write_text(out+'\n',encoding='utf-8')
        pg(f'➖ {nm} belum dikenali bot. Struktur file dicatat di repo (inbox-struktur/) supaya bisa dipetakan lewat sesi Claude.\n\n'+out[:3000])
        return False
    if kind=='inbox':
        INB=R/'.inbox';INB.mkdir(exist_ok=True)
        if extra[0]=='wlx':  # tentukan WL utama / tambahan dari isi (nama sheet), bukan nama file
            import openpyxl
            sn=openpyxl.load_workbook(dst,read_only=True).sheetnames
            import rekap_sn
            extra=['rekap' if rekap_sn.adalah_rekap(sn) else 'wl' if 'VF NOV' in sn else 'add' if ('VF' in sn or 'WL Return' in sn) else 'wlnov' if any(re.match(r'^\d+[.,]\s?\d+',x) or 'target' in x.lower() for x in sn) else 'wl']
        shutil.move(str(dst),str(INB/f'{extra[0]}__{low}'))
        return wl_bangun(nm,extra,st,iso,PY,sc)
    if kind=='hq':return proses_hq(nm,dst)
    if kind=='txt':cmd=[PY,sc,str(dst)]+extra
    elif kind=='o':cmd=[PY,sc,extra[0],str(dst)]
    elif kind=='d':cmd=[PY,sc,str(dst),str(d)]
    elif kind=='dm1':cmd=[PY,sc,str(dst),str(d-1)]
    else:cmd=[PY,sc,str(dst)]+extra
    rc,out=run_p(cmd,'menghitung data')
    if rc==3:pg('➖ '+(out.splitlines()[-1].lstrip('➖ ')[:300] if out else f'{nm}: tidak ada perubahan data'));return False  # kode 3 = tidak ada yang berubah, bukan error
    if rc:pg(f'❌ {nm}\n'+(out.splitlines()[-1][:300] if out else 'gagal')+'\n(paste tidak sesuai format? Kalau ragu, lewat sesi Claude)');return False
    note=''
    tm=re.search(r'^TGL_DATA (\d{4}-\d\d-\d\d) (.+)$',out or '',re.M)  # skrip memberi tanggal data dari isi file
    if tm:iso,lab=tm.group(1),tm.group(2);d=int(iso[8:]);mo=int(iso[5:7])
    if 'STATUS_TAHAN' in (out or ''):st=[];lab='arsip';note=' · '+next((l for l in out.splitlines() if l.startswith('📦')),'')
    if kind=='dm1':  # program yang kolomnya kosong di file ditahan detail_outlet.py: statusnya jangan ikut diperbarui
        hm=re.search(r'data lama dipertahankan: (.+)',out)
        if hm:held=[x.strip() for x in hm.group(1).split(',')];st=[x for x in st if x not in held];note=' · ⚠️ kosong di file, tetap data lama: '+', '.join(held)
    if sc.endswith('sultan_so.py'):
        if '"per":""' in (R/'digipos-sso.js').read_text():
            run(['git','checkout','digipos-sso.js']);pg('❌ Sultan SO: kolom periode kosong, butuh dicek Claude. Tidak diubah.');return False
    if kind=='st':
        dm=[(BLN.index(b.title()),int(x)) for x,b in re.findall(r'(\d{1,2}) (Jan|Feb|Mar|Apr|Mei|Jun|Jul|Agu|Sep|Okt|Nov|Des) 2026',out,re.I)]
        bl=BLN[mo-1]
        if dm:mm,d=max(dm);mo=mm+1;bl=BLN[mm];iso=f'2026-{mo:02d}-{d:02d}';lab=f'{d} {bl}'
        ver_label(d,iso,bl)
    pg('⏳ 96% · menyimpan & deploy');stat(st,iso,cut=(f'{iso[:8]}{d-1:02d}' if kind=='dm1' else None))
    ok,_=run(['git','diff','--quiet'])
    if ok==0:pg(f'➖ {nm}: tidak ada perubahan data (file sama?).');return False
    pg(f'✅ 100% · {nm} masuk · {lab}{note} (tayang ±1 mnt)');return True
def tutup(ubah):  # pesan kemajuan (⏳ x%) tidak boleh tersisa setelah proses selesai
    if LAST[0].startswith('⏳') and PG[0]:
        pg('✅ Selesai diproses' if ubah else '➖ Selesai, tidak ada perubahan data')
ACK=int(os.environ.get('TG_ACK') or 0) or None
def bump():
    s=(R/'sw.js').read_text()
    s=re.sub(r'tap-bbt-v(\d+)',lambda x:f'tap-bbt-v{int(x.group(1))+1}',s,count=1)
    (R/'sw.js').write_text(s)
def main():
    if os.environ.get('TG_UPDATE'):  # mode webhook (Worker)
        m=json.loads(os.environ['TG_UPDATE']).get('message')
        if m and str(m['chat']['id'])==CH:
            PG[0]=None
            try:ubah=proses(m)
            except Exception as e:galat(e);ubah=False
            tutup(ubah)
            if ubah:bump()
        return

    o=int(OFF.read_text()) if OFF.exists() else 0
    try:ups=call('getUpdates',offset=o,timeout=0).get('result',[]);ubah=False
    except Exception:return  # webhook aktif: getUpdates ditolak Telegram, tidak apa-apa
    for u in ups:
        o=u['update_id']+1;m=u.get('message')
        if not m or str(m['chat']['id'])!=CH:continue
        PG[0]=None
        try:ubah|=proses(m)
        except Exception as e:galat(e)
        tutup(ubah)
    OFF.write_text(str(o))
    if ubah:bump()
if __name__=='__main__':
    if not T or not CH:sys.exit('TG_TOKEN / TG_CHAT belum di-set')
    main()
