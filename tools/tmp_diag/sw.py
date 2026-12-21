import urllib.request,io,openpyxl
from openpyxl.utils import get_column_letter as L
i='1qYgJeIx10jKRpyx_erRfeMExoB-ZLY9OjwX_vckH_TA'
rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',headers={'User-Agent':'Mozilla/5.0'})
b=urllib.request.urlopen(rq,timeout=600).read()
wb=openpyxl.load_workbook(io.BytesIO(b),read_only=True,data_only=True)
w=wb['Detail Outlet'];hd=None;g=[]
for n,row in enumerate(w.iter_rows(min_row=1,max_row=7,values_only=True),1):
    if n in(4,5):
        g.append(row)
for n,row in enumerate(w.iter_rows(min_row=7,values_only=True),7):
    if row[0] and str(int(row[0])) =='1200014523' if isinstance(row[0],(int,float)) else False:
        for j,v in enumerate(row):
            if v not in (None,''):
                print('V',L(j+1),'|',g[0][j] if j<len(g[0]) else '','|',g[1][j] if j<len(g[1]) else '','|',v)
        break
