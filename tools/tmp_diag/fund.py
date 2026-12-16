import sys,re,json,datetime;sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=s.get(R.BASE+'/surya/detail-outlet?per_page=25',timeout=90);t=r.text
for m in re.finditer(r'Buka rincian ST PV',t):print('CTX',t[max(0,m.start()-700):m.start()+900].replace('\n',' ')[:1600])
d=R.soup(t)
th=d.find('table').find_all('tr')[0]
print('TH0',str(th)[:1800].replace('\n',' '))
for u in('/surya/detail-outlet/sales-summary',):
    x=s.get(R.BASE+u,timeout=120,headers={'Accept':'application/json','X-Requested-With':'XMLHttpRequest'});print('SUM',x.status_code,x.headers.get('content-type'),x.text[:1500])
