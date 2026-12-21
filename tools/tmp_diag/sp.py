import urllib.request,io,openpyxl
from openpyxl.utils import get_column_letter as L
i='1qYgJeIx10jKRpyx_erRfeMExoB-ZLY9OjwX_vckH_TA'
rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',headers={'User-Agent':'Mozilla/5.0'})
b=urllib.request.urlopen(rq,timeout=600).read()
wb=openpyxl.load_workbook(io.BytesIO(b),read_only=True,data_only=True)
for t in ('SALES PLAN SP','SALES PLAN VOUCHER'):
    w=wb[t];print('SHEET',t)
    for n,row in enumerate(w.iter_rows(min_row=6,max_row=140,max_col=12,values_only=True),6):
        if row[1] not in (None,''): print('NAME',n,row[1],[str(v)[:8] for v in row[2:9]])
w=wb['Detail Outlet'];from collections import Counter;c=Counter();k=0
hd=None
for n,row in enumerate(w.iter_rows(min_row=5,values_only=True),5):
    if n==5: hd=row;continue
    if n==6: continue
    if row[5] and 'BAGAN' in str(row[5]).upper() or (row[5] and 'UJUNG' in str(row[5]).upper()):
        c[(row[5],row[9],row[10],row[11],row[12])]+=1
for kk,v in sorted(c.items(),key=lambda x:str(x)):print('CNT',kk,v)
print('TAPS',)
