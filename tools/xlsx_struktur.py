#!/usr/bin/env python3
"""Ringkas struktur file xlsx/csv yang belum dikenali bot: nama sheet, ukuran, dan beberapa baris teratas (judul kolom).
Dipakai tgbot.py untuk file baru supaya bisa dipetakan ke skrip (hasil di inbox-struktur/<file>.txt). Data lengkap tidak disalin.
Pakai: python3 tools/xlsx_struktur.py <file.xlsx|csv> [baris=6]"""
import sys,os,csv
def _sel(v,n=40):
    if v is None or v=='':return ''
    if isinstance(v,float) and v.is_integer():v=int(v)
    s=' '.join(str(v).split())
    return s if len(s)<=n else s[:n-1]+'…'
def _baris(r,maxcols):
    c=[_sel(v) for v in r]
    while c and c[-1]=='':c.pop()
    if not c:return None
    return ' | '.join(c[:maxcols])+(f' | …(+{len(c)-maxcols} kolom)' if len(c)>maxcols else '')
def ringkas(path,baris=6,maxcols=60):
    out=[f'File: {os.path.basename(path)} ({os.path.getsize(path)/1048576:.1f} MB)']
    if path.lower().endswith('.csv'):
        with open(path,encoding='utf-8-sig',errors='replace') as f:R=list(csv.reader(f))
        out.append(f'== CSV: {len(R)} baris × {max((len(r) for r in R),default=0)} kolom')
        for i,r in enumerate(R[:baris],1):
            b=_baris(r,maxcols)
            if b:out.append(f'  {i}: {b}')
        return '\n'.join(out)
    try:
        from python_calamine import CalamineWorkbook
        wb=CalamineWorkbook.from_path(path)
        for nm in wb.sheet_names:
            sh=wb.get_sheet_by_name(nm);out.append(f'== Sheet "{nm}": {sh.height} baris × {sh.width} kolom')
            if not sh.height or not sh.width:continue  # sheet kosong: calamine panik di iter_rows
            for i,r in enumerate(sh.iter_rows(),1):
                if i>baris:break
                b=_baris(r,maxcols)
                if b:out.append(f'  {i}: {b}')
    except ImportError:
        import openpyxl
        wb=openpyxl.load_workbook(path,read_only=True,data_only=True)
        for ws in wb.worksheets:
            out.append(f'== Sheet "{ws.title}": {ws.max_row} baris × {ws.max_column} kolom')
            for i,r in enumerate(ws.iter_rows(values_only=True,max_row=baris),1):
                b=_baris(r,maxcols)
                if b:out.append(f'  {i}: {b}')
    return '\n'.join(out)
def main(argv):
    print(ringkas(argv[1],int(argv[2]) if len(argv)>2 else 6))
if __name__=='__main__':main(sys.argv)
