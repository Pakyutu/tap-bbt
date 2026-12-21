import urllib.request,io,openpyxl
from openpyxl.utils import get_column_letter as L
i='1qYgJeIx10jKRpyx_erRfeMExoB-ZLY9OjwX_vckH_TA'
rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',headers={'User-Agent':'Mozilla/5.0'})
b=urllib.request.urlopen(rq,timeout=600).read();print('BYTES',len(b))
wb=openpyxl.load_workbook(io.BytesIO(b),read_only=True,data_only=True)
for w in wb.worksheets:
    if 'SALES PLAN' in w.title.upper() or w.title.upper().startswith('DETAIL OUTLET'):
        print('SHEET',w.title,w.max_row,w.max_column)
        for n,row in enumerate(w.iter_rows(min_row=1,max_row=9,values_only=True),1):
            print('ROW',n,[(L(j+1),str(v)[:30]) for j,v in enumerate(row) if v not in (None,'')][:60])
