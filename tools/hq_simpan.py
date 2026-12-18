"""Simpan satu program ke HQ (digipos-hq.js) + tanggal status.json (item ditambah bila belum ada). Dipakai pareto_vf.py, obor.py, redeem75.py."""
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from program_hq import baca_lama,P
BL=['jan','feb','mar','apr','mei','jun','jul','agu','sep','okt','nov','des']
def iso_dari(lab):
    dd,mm=lab.split()[:2];return f'2026-{BL.index(mm.lower()[:3])+1:02d}-{int(dd):02d}'
def lab_dari(d):return f'{d.day} {["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"][d.month-1]}'
def simpan(key,nm,lab,v,status):
    HQ=baca_lama();HQ[key]={'d':lab,'nm':nm,'v':v}
    t=open(P).read();i=t.index('const HQ=')
    open(P,'w').write(t[:i]+'const HQ='+json.dumps(HQ,ensure_ascii=False,separators=(',',':'))+';\n')
    sp=os.path.join(os.path.dirname(P) or '.','status.json');iso=iso_dari(lab)
    j=json.load(open(sp));it=next((x for x in j['items'] if x['n']==status),None)
    jam=__import__('datetime').datetime.now(__import__('datetime').timezone.utc).strftime('%H:%M:%S')
    if it:it['d']=iso;it.pop('c',None);it['j']=jam
    else:
        k=max((q for q,x in enumerate(j['items']) if x['g']=='DIGIPOS'),default=len(j['items'])-1);j['items'].insert(k+1,{'g':'DIGIPOS','n':status,'d':iso,'j':jam})
    json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
