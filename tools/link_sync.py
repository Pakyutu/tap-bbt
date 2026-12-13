#!/usr/bin/env python3
"""Sinkron link sumber (tools/sumber_link.txt: Dropbox / Google Sheet / Drive) -> bot (tools/tgbot.py, mode TG_UPDATE) -> Cek WL dsb.
Pakai: python3 tools/link_sync.py [--kering] [--semua]
Isi link diunduh & di-hash; hanya yang isinya berubah dari tools/link_state.json yang diproses lewat bot (urutan sesuai file).
--semua = proses semua (abaikan state, untuk mode cek); --kering = hanya tampilkan."""
import sys,os,re,json,hashlib,urllib.request,subprocess
D=os.path.dirname(os.path.abspath(__file__));STATE=D+'/link_state.json';SRC=D+'/sumber_link.txt'
def unduh_url(u):
    m=re.search(r'docs\.google\.com/spreadsheets/d/([\w-]{20,})',u)
    if m:u=f'https://docs.google.com/spreadsheets/d/{m.group(1)}/export?format=xlsx'
    elif 'dropbox.com' in u:u=re.sub(r'dl=0','dl=1',u)
    elif 'drive.google.com' in u:
        m=re.search(r'/d/([\w-]{20,})',u) or re.search(r'[?&]id=([\w-]{20,})',u);u=f'https://drive.google.com/uc?export=download&id={m.group(1)}'
    rq=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(rq,timeout=300) as r:
        cl=r.headers.get('Content-Length');ver=(r.headers.get('ETag') or '')+'|'+(r.headers.get('Last-Modified') or '')
        if cl and int(cl)>=5000 and ver!='|':  # cukup header (hemat unduhan file besar)
            return f'{cl}|{ver}',int(cl)
        data=r.read()
    n=len(data)
    if n<5000:raise RuntimeError(f'isi terlalu kecil ({n} byte), link tertutup/bukan file?')
    return isi_xlsx(data),n
def isi_xlsx(data):
    """Hash isi sel saja (sheet XML + sharedStrings), abaikan metadata/timestamp zip (export Google Sheet selalu beda byte)."""
    import zipfile,io
    try:
        z=zipfile.ZipFile(io.BytesIO(data));h=hashlib.sha256()
        for nm in sorted(z.namelist()):
            if nm.startswith('xl/worksheets/') or nm in('xl/sharedStrings.xml','xl/workbook.xml'):h.update(nm.encode());h.update(z.read(nm))
        return 'isi:'+h.hexdigest()
    except Exception:return hashlib.sha256(data).hexdigest()
def kirim_bot(u):
    ch=os.environ.get('TG_CHAT')
    env={**os.environ,'TG_UPDATE':json.dumps({'message':{'chat':{'id':int(ch)},'text':u}})}
    r=subprocess.run([sys.executable,'tools/tgbot.py'],env=env,capture_output=True,text=True);print(r.stdout[-500:],r.stderr[-500:]);return r.returncode==0
def main(argv):
    kering='--kering' in argv;semua='--semua' in argv
    L=[x.strip() for x in open(SRC) if x.strip() and not x.startswith('#')]
    S=json.load(open(STATE)) if os.path.exists(STATE) else {}
    ok_,gagal=[],[]
    for u in L:
        k=re.sub(r'[?&](st|rlkey|dl)=[^&]*','',u)
        try:h,n=unduh_url(u)
        except Exception as e:gagal.append(f'{k[-50:]}: gagal unduh ({str(e)[:70]})');continue
        baru=semua or S.get(k)!=h
        print(('PROSES' if baru else 'sama'),k[-60:],n,'byte')
        if not baru or kering:continue
        if kirim_bot(u):S[k]=h;ok_.append(k[-40:])
        else:gagal.append(k[-40:]+': bot gagal')
    if not kering and not semua:json.dump(S,open(STATE,'w'),indent=1)
    print('diproses',ok_,'gagal',gagal);return 1 if gagal else 0
if __name__=='__main__':sys.exit(main(sys.argv))
