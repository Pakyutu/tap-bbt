#!/usr/bin/env python3
"""Stok Outlet (SURYA Product Tracking > Stock Outlet, export gabungan PV+SA) -> stokoutlet-data.js + status.json.
Pakai: python3 tools/stok_outlet.py <stock-outlet-gabungan.csv> <YYYY-MM-DD>
Pengaman: header harus persis, >=300 baris TAP Rohil, >=95% baris konsisten (Sisa = ST - SO)."""
import sys,os,csv,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H=['ID Outlet','Nama Outlet','Kecamatan','TAP','Cluster','Sales Force','Kategori Outlet','Sisa Stock PV','ST PV','SO PV','SF ke Outlet PV (hari)','Outlet ke Pelanggan PV (hari)','Sisa Stock SA','ST SA','SO SA','SF ke Outlet SA (hari)','Outlet ke Pelanggan SA (hari)']
TAP={'BAGAN BATU':'BBT','BAGAN SIAPI-API':'BAA','UJUNG TANJUNG':'UJT'}
def n(x):
    x=(x or '').strip().replace(',','')
    if x in('','-'):return None
    try:return int(float(x))
    except ValueError:raise ValueError(f'angka tidak valid: {x!r}')
def main(argv):
    p,tgl=argv[1],argv[2]
    R=list(csv.reader(open(p,encoding='utf-8-sig')))
    if R[0]!=H:sys.exit('header Stock Outlet berubah: '+str(R[0])[:200])
    rows=[];ok=0;tot=0
    for r in R[1:]:
        if len(r)<17 or r[3].strip().upper() not in TAP:continue
        v=[n(x) for x in r[7:17]];tot+=1
        if v[0] is not None and v[1] is not None and v[2] is not None and v[0]==v[1]-v[2]:ok+=1
        rows.append([r[0].strip(),r[1].strip(),r[2].strip().title(),TAP[r[3].strip().upper()],r[5].strip().title(),r[6].strip()]+v)
    if len(rows)<300:sys.exit(f'baris TAP Rohil terlalu sedikit: {len(rows)}')
    if ok<0.95*tot:sys.exit(f'Sisa != ST-SO pada {tot-ok}/{tot} baris, data janggal')
    rows.sort(key=lambda x:(x[3],x[1]))
    open(os.path.join(ROOT,'stokoutlet-data.js'),'w',encoding='utf-8').write('window.SO='+json.dumps({'tgl':tgl,'rows':rows},ensure_ascii=False,separators=(',',':'))+';\n')
    sp=os.path.join(ROOT,'status.json');j=json.load(open(sp));it=next((x for x in j['items'] if x['n']=='Stok Outlet'),None)
    if it:it['d']=tgl;it['c']=tgl
    else:
        k=max((q for q,x in enumerate(j['items']) if x['g']=='Penjualan'),default=len(j['items'])-1);j['items'].insert(k+1,{'g':'Penjualan','n':'Stok Outlet','d':tgl,'c':tgl})
    json.dump(j,open(sp,'w'),ensure_ascii=False,indent=0)
    print('OK',len(rows),'outlet; konsisten',ok,'/',tot)
if __name__=='__main__':main(sys.argv)
