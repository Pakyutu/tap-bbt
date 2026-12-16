import sys,re,json;sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
for q in('st_pv_detail=1','st_sa_detail=1','st_pv_detail=1&st_sa_detail=1'):
    r=s.get(R.BASE+f'/surya/detail-outlet?per_page=100&{q}',timeout=120);d=R.soup(r.text);t=d.find('table')
    trs=t.find_all('tr');print('Q',q,r.status_code,len(trs))
    for i in(0,1):print(' HDR%d'%i,[R.tx(c) for c in trs[i].find_all(['th','td'])])
    data=[x for x in trs if x.find('td')]
    for x in data[:3]:print(' ROW',[R.tx(c) for c in x.find_all('td')])
    H=[R.tx(c) for c in trs[1].find_all(['th','td'])]
