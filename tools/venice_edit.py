#!/usr/bin/env python3
"""Ubah aplikasi lewat Venice AI. Pakai: VENICE_API_KEY=... python3 tools/venice_edit.py "<perintah>" [model]
Hanya menyentuh file kode (html/js/css) - bukan file data, status.json, sw.js. Hasil: edit di working tree (workflow lalu membuka PR)."""
import sys,os,re,json,glob,urllib.request
URL='https://api.venice.ai/api/v1/chat/completions'
DATA=re.compile(r'^(data-.*|cekst-data|digipos-(cvm|tj|cuan|xd|sso|so|bio|kunj|bc|hq)|penjualan-(x|tgt)|wl-tap|c128|qr)\.js$')
def file_kode():
    return [f for f in sorted(glob.glob('*.html')+glob.glob('*.js')+glob.glob('*.css')) if f!='sw.js' and not DATA.match(f)]
def ask(system,user,model,key):
    r=urllib.request.Request(URL,json.dumps({'model':model,'temperature':0,'messages':[{'role':'system','content':system},{'role':'user','content':user}]}).encode(),{'Authorization':'Bearer '+key,'Content-Type':'application/json','User-Agent':'tap-bbt'})
    t=json.load(urllib.request.urlopen(r,timeout=300))['choices'][0]['message']['content']
    m=re.search(r'\{.*\}',t,re.S)
    return json.loads(m.group(0))
def main(argv):
    cmd=argv[1];model=argv[2] if len(argv)>2 else os.environ.get('VENICE_MODEL','llama-3.3-70b')
    KEY=os.environ['VENICE_API_KEY']
    files=file_kode()
    sizes='\n'.join(f'{f} {os.path.getsize(f)}' for f in files)
    p=ask('Kamu asisten kode untuk PWA statis (HTML/JS/CSS). Balas HANYA JSON.',
     f'Perintah: {cmd}\n\nFile (nama ukuranByte):\n{sizes}\n\nPilih file yang perlu diubah (maks 4) dan kata kunci (maks 6, string persis dari kode) untuk mencari bagian terkait. Format: {{"files":[...],"keywords":[...]}}',model,KEY)
    ctx=[]
    for f in p['files'][:4]:
        if f not in files: continue
        L=open(f,encoding='utf-8').read().split('\n')
        if os.path.getsize(f)<=60000: body='\n'.join(L)
        else:
            keep=set()
            for i,l in enumerate(L):
                if any(k and k in l for k in p.get('keywords',[])): keep.update(range(max(0,i-12),min(len(L),i+13)))
            body='\n'.join(L[i][:300] for i in sorted(keep)[:400])
        ctx.append(f'=== {f} ===\n{body}')
    e=ask('Kamu asisten kode. Balas HANYA JSON: {"edits":[{"file":"..","old":"..","new":".."}]}. "old" harus potongan PERSIS dari file, unik, sependek mungkin. Jangan ubah hal di luar perintah.',
     f'Perintah: {cmd}\n\n'+'\n\n'.join(ctx),model,KEY)
    ok=0
    for x in e['edits']:
        f=x['file']
        if f not in files: print('SKIP file',f);continue
        s=open(f,encoding='utf-8').read()
        if s.count(x['old'])!=1: print('SKIP tidak unik/tidak ketemu di',f,repr(x['old'][:60]));continue
        open(f,'w',encoding='utf-8').write(s.replace(x['old'],x['new'],1));ok+=1;print('OK',f)
    if ok:
        s=open('sw.js').read();open('sw.js','w').write(re.sub(r'tap-bbt-v(\d+)',lambda m:'tap-bbt-v%d'%(int(m.group(1))+1),s,1))
    else: sys.exit('Tidak ada edit yang bisa diterapkan')
if __name__=='__main__':main(sys.argv)
