import sys,re,csv,io,datetime;sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=s.get(R.BASE+'/surya/detail-outlet?per_page=25',timeout=90);d=R.soup(r.text);print('PAGE',r.status_code,len(r.text))
for f in d.find_all('form'):
    print('FORM',f.get('action'),f.get('method'))
    for e in f.find_all(['select','input']):
        n=e.get('name')
        if e.name=='select':print('  select',n,[(o.get('value'),o.get_text(strip=True)) for o in e.find_all('option')][:30])
        elif e.get('type')!='hidden':print('  input',n,e.get('type'),e.get('value'))
for a in d.find_all('a',href=True):
    if 'export' in a['href'] or 'download' in a['href']:print('LINK',a['href'][:200],a.get_text(strip=True)[:40])
t=d.find('table')
if t:
    hs=[[R.tx(c) for c in tr.find_all(['th','td'])] for tr in t.find_all('tr')[:3]]
    for h in hs:print('ROW',len(h),h)
c=(R.wib()-datetime.timedelta(days=1)).isoformat()
x=s.get(R.BASE+f'/surya/detail-outlet/export?sales_cutoff={c}',timeout=240);print('EXP',x.status_code,x.headers.get('content-type'),len(x.content))
if 'csv' in x.headers.get('content-type',''):
    rows=list(csv.reader(io.StringIO(x.content.decode('utf-8-sig'))));print('HDR',len(rows[0]),rows[0])
