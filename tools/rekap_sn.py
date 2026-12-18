#!/usr/bin/env python3
"""Rekap SN Dropingan Cluster Rokan Hilir (xlsx: sheet BAGAN BATU / BAGAN SIAPI API / UJUNG TANJUNG, satu baris per SN;
kolom Seria Number, MSISDN, Product, Denom, Varian, Tgl Aktivasi, Tgl Order, Sales Force, TAP).
Tgl Order = tanggal drop. Dipakai dua jalur:
  - BBT: baca(path)['BBT'] -> cekst_build.py --rekap (menimpa SN yang sama di VF NOV / SA NOV)
  - BAA/UJT: python3 tools/rekap_sn.py <file.xlsx>  -> wl-tap.js (baris lama yang SN-nya tumpang tindih diganti)
Pakai: python3 tools/rekap_sn.py <file.xlsx>"""
import sys,os,re,json
SH={'BAGAN BATU':'BBT','BAGAN SIAPI API':'BAA','UJUNG TANJUNG':'UJT'}
def adalah_rekap(sheetnames):return sum(1 for s in sheetnames if s.upper() in SH)>=2
def _den(prod,var,dn):
    """-> (paket gaya cekst_build, denom gaya wl-tap)"""
    s=re.sub(r'\s+',' ',str(dn).upper().replace(',','.')).strip();byu='BYU' in s or 'BYU' in str(var).upper()
    s=re.sub(r'^(BYU|B\.YU|SIMPATI)\s+','',s)
    m=re.match(r'(\d+(?:\.\d+)?)\s*GB\s*(\d+)\s*[DH]\b',s)
    if prod=='SA':
        if 'PRELOAD' in s:return 'SA Preload','Preload'
        g=m.group(1) if m else (re.search(r'(\d+)\s*GB',s) or [0,''])[1]
        d=m.group(2) if m else ''
        return (f'SA {"BYU " if byu else ""}{g}GB'+(f' {d}H' if d else '')),(('SA ByU ' if byu else 'SA ')+f'{g}GB' if g else 'SA')
    if not m:return s.title(),s.title()
    g,d=m.groups()
    if byu:return f'BYU {g}GB {d}H',f'ByU {g}GB {d}H'
    return f'VF {g}GB {d} hari',f'VF {g}GB {d}H'
def baca(path):
    import openpyxl
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    from cekst_build import sfn as sfb
    wb=openpyxl.load_workbook(path,read_only=True,data_only=True);out={}
    for sh in wb.sheetnames:
        tp=SH.get(sh.upper())
        if not tp:continue
        R={'VF':[],'SA':[]}
        for i,r in enumerate(wb[sh].iter_rows(values_only=True)):
            if i==0 or not r or r[0] is None:continue
            r=tuple(r)+(None,)*max(0,9-len(r))  # baris pendek (kolom kosong di ujung) dilengkapi
            sn=str(r[0]).strip();sn=sn[:-2] if sn.endswith('.0') else sn
            if not re.fullmatch(r'\d{8,}',sn):continue
            prod=str(r[2]).strip().upper();tg=str(r[6])[:10]
            if not re.match(r'\d{4}-\d{2}-\d{2}',tg):continue  # tanpa tanggal order: dilewati (bukan dimasukkan dengan tanggal 'None')
            pk,dw=_den(prod,r[4],r[3]);sf=str(r[7] or '').strip()
            R['SA' if prod=='SA' else 'VF'].append((tg,sn,pk,dw,sfb(sf) if tp=='BBT' else (sf.title() if sf else '(tanpa SF)')))
        out[tp]=R
    return out
def rentang(rows):
    """[(tgl,sn,pk,dw,sf)] -> [[tgl,sf,dw,awal,akhir,qty]] (SN berurutan, panjang sama, tgl/sf/denom sama)"""
    o=[]
    for tg,sn,pk,dw,sf in sorted(rows,key=lambda x:(len(x[1]),int(x[1]))):
        if o and o[-1][0]==tg and o[-1][1]==sf and o[-1][2]==dw and len(o[-1][4])==len(sn) and int(sn)==int(o[-1][4])+1:o[-1][4]=sn;o[-1][5]+=1
        else:o.append([tg,sf,dw,sn,sn,1])
    return o
def main(argv):
    if len(argv)<2:sys.exit('Pakai: rekap_sn.py <Rekap_SN_Dropingan.xlsx>')
    D=baca(argv[1]);p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','wl-tap.js')
    try:t=open(p).read();W=json.loads(t[t.index('const WLT=')+10:].rstrip().rstrip(';'))
    except Exception:W={}
    for tp,R in D.items():
        print(tp,'VF',len(R['VF']),'SA',len(R['SA']),'SN, tgl',sorted({x[0] for k in R for x in R[k]}))
        if tp=='BBT':continue
        w=W.setdefault(tp,{'upd':'','VF':[],'SA':[],'X':[]})
        for k in('VF','SA'):
            nw=rentang(R[k])
            if not nw:continue
            iv=[(len(r[3]),int(r[3]),int(r[4])) for r in nw]
            ov=lambda r:any(len(r[3])==L and int(r[3])<=b and a<=int(r[4]) for L,a,b in iv)
            w[k]=[r for r in w[k] if not ov(r)]+nw
        w['upd']=max([w['upd']]+[r[0] for k in('VF','SA') for r in w[k]])
    import wl_mulai;W=wl_mulai.saring_wlt(W)
    open(p,'w').write('// Dropingan SN per SF (TAP selain BBT), dibuat dari tools/wl_tap.py / rekap_sn.py\nconst WLT='+json.dumps(W,ensure_ascii=False,separators=(',',':'))+';\n')
    print('wl-tap.js:',{k:(v['upd'],len(v['VF']),len(v['SA'])) for k,v in W.items()})
if __name__=='__main__':main(sys.argv)
