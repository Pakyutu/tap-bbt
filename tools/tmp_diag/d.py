import sys,io,datetime;sys.path.insert(0,'tools')
import surya_robot as R,openpyxl
s=R.sesi();R.login(s)
c=(R.wib()-datetime.timedelta(days=1)).isoformat()
for q in('','&st_pv_detail=1&st_sa_detail=1','&st_pv_detail=1','&st_detail=1'):
    x=s.get(R.BASE+f'/surya/detail-outlet/export?sales_cutoff={c}{q}',timeout=240)
    ok=x.content[:2]==b'PK'
    print('EXP',repr(q),x.status_code,len(x.content),ok)
    if ok:
        ws=openpyxl.load_workbook(io.BytesIO(x.content),read_only=True)['Detail Outlet'];r0=next(ws.iter_rows(values_only=True));print(' HDR',len(r0),[h for h in r0 if h and ('ST' in str(h))])
r=s.get(R.BASE+f'/surya/detail-outlet?per_page=100&page=2&st_pv_detail=1&st_sa_detail=1&sales_cutoff={c}',timeout=120);d=R.soup(r.text)
print('PAGE2',r.status_code,len(d.find('table').find_all('tr')))
for m in __import__('re').finditer(r'(sales_cutoff|Data (s/d|per)|cutoff)[^<]{0,80}',r.text):print('CUT',m.group(0)[:120]);break
print('PAG',[a.get_text(strip=True) for a in d.select('.pagination a,.pagination li')][:20])
import re
m=re.search(r'dari\s+([\d.,]+)\s+(data|outlet|hasil)',r.text);print('TOTAL',m.group(0) if m else None)
