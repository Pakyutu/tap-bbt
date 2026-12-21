import urllib.request,io,openpyxl,re
i='1qYgJeIx10jKRpyx_erRfeMExoB-ZLY9OjwX_vckH_TA'
rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',headers={'User-Agent':'Mozilla/5.0'})
b=urllib.request.urlopen(rq,timeout=600).read();print('BYTES',len(b))
wb=openpyxl.load_workbook(io.BytesIO(b),read_only=True,data_only=True)
print('SHEETS',[(w.title,w.max_row,w.max_column) for w in wb.worksheets])
ws=next(w for w in wb.worksheets if 'REPORT' in w.title.upper())
rows=list(ws.iter_rows(min_row=1,max_row=8,values_only=True))
from openpyxl.utils import get_column_letter as L
for r in (1,2,3,4,5,6):
    row=rows[r-1];print('ROW',r,[(L(j+1),str(v)[:28]) for j,v in enumerate(row) if v not in (None,'')][:140])
