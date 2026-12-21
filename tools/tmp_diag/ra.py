import urllib.request,io,openpyxl,re
from openpyxl.utils import get_column_letter as L
i='1qYgJeIx10jKRpyx_erRfeMExoB-ZLY9OjwX_vckH_TA'
rq=urllib.request.Request(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',headers={'User-Agent':'Mozilla/5.0'})
b=urllib.request.urlopen(rq,timeout=600).read()
wb=openpyxl.load_workbook(io.BytesIO(b),read_only=True,data_only=True)
for nm in ('Asman-Top 20','TOP 100'):
    ws=wb[nm];rows=list(ws.iter_rows(min_row=1,max_row=60,values_only=True))
    print('SHEET',nm,'maxrow',ws.max_row)
    for r in range(0,8):
        print('HDR',nm,r+1,[(L(j+1),str(v)[:26]) for j,v in enumerate(rows[r]) if v not in (None,'')][:90])
    # contoh baris data tanpa kolom HP: tampilkan hanya yg bukan 10+ digit
    for r in range(8,14):
        print('ROWDATA',nm,r+1,[(L(j+1),str(v)[:20]) for j,v in enumerate(rows[r]) if v not in (None,'') and not re.fullmatch(r'\d{9,}(\.0)?',str(v))][:60])
