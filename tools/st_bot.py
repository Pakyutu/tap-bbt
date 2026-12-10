#!/usr/bin/env python3
"""ST Digipos dari Bot ST Digipos (file ST_Digipos_YYYY-MM-DD_YYYY-MM-DD.xlsx, sheet "Detail RS") -> HQ.stb (tab 🤖 ST Bot, grup Trx).
Total PV & SA pcs per outlet, TANPA pemisahan Reg/By.U; berdiri sendiri, tidak menimpa ST Digipos/ST Product (D.O vr/vb/ss/sb).
  v[id] = [pv, sa, hari tgl ST terakhir, freq, T20, T100, OSAKA, OSB, REG] (profil dari kolom file, 1/0)
Pakai: python3 tools/st_bot.py <file.xlsx> "DD Des" """
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hq_simpan import simpan
def main(argv):
    import openpyxl
    from tapids import ALL as ids
    if len(argv)<3:sys.exit('Pakai: st_bot.py <file.xlsx> "DD Des"')
    wb=openpyxl.load_workbook(argv[1],read_only=True,data_only=True)
    if 'Detail RS' not in wb.sheetnames:sys.exit('❌ sheet "Detail RS" tidak ada')
    rows=list(wb['Detail RS'].iter_rows(values_only=True))
    hi=next((i for i,r in enumerate(rows[:6]) if r and str(r[0]).strip().lower().startswith('id rs')),None)
    if hi is None:sys.exit('❌ judul kolom ID RS Digipos tidak ketemu')
    h=[str(x or '').strip().lower() for x in rows[hi]]
    c=lambda k:h.index(k)
    ip,isa,il,ifr=c('st pv (pcs)'),c('st sa (pcs)'),c('tanggal st terakhir'),c('freq')
    fl=[c(k) for k in('top 20','top 100','osaka','osb','reg')]
    v={};n=0
    for r in rows[hi+1:]:
        i=str(r[0] or '').strip()
        if i.endswith('.0'):i=i[:-2]
        if not i.isdigit():continue
        n+=1
        if i in ids:v[i]=[int(r[ip] or 0),int(r[isa] or 0),(str(r[il] or '')[8:10].lstrip('0') or '0') if r[il] else '',str(r[ifr] or '')]+[1 if str(r[j]).strip().upper()=='YES' else 0 for j in fl]
    if not v:print(f'➖ ST Bot: {n} outlet di file, tidak ada outlet PJP Rohil. Data tidak diubah.');sys.exit(3)
    simpan('stb','ST Digipos Bot',argv[2],v,'ST Bot')
    print(f'✅ ST Bot: {len(v)} outlet Rohil dari {n} di file · data {argv[2]}')
if __name__=='__main__':main(sys.argv)
