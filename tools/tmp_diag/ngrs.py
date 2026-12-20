import sys,csv,io,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=s.get(R.BASE+'/surya/ngrs/export?metric=trx',timeout=240)
t=r.content.decode('utf-8-sig');rows=list(csv.reader(io.StringIO(t)));h=rows[0]
print('HDR',h)
print('rows',len(rows))
from collections import Counter
for col in ('2026-11','2026-12'):
    if col in h:
        j=h.index(col);c=Counter();n=Counter()
        for x in rows[1:]:
            v=float(x[j] or 0);c[x[4]]+=v;n[x[4]]+= v>0
        print(col,dict(c),dict(n))
print('SAMPLE',rows[1][:8],rows[1][-4:])
for u in ('/surya/ngrs','/surya/ngrs?metric=trx'):
    try:
        r=R.get(s,u);d=R.soup(r.text)
        print(u,len(r.text),'|',re.sub(r'\s+',' ',d.get_text(' ',strip=True))[:900])
        print('TBL',len(d.find_all('table')),[R.tx(t.find('tr'))[:200] for t in d.find_all('table')[:3]])
    except Exception as e:print(u,'ERR',str(e)[:100])
