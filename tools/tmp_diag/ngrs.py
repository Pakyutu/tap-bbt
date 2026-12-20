import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=R.get(s,'/surya/ngrs');d=R.soup(r.text);T=d.find_all('table')
rw=R.rows(T[0]);h=rw[0];print('H',h[:16])
for x in rw[1:8]:print('ROW',x[:16])
for u in ('/surya/ngrs?tap=BAGAN+BATU','/surya/ngrs?tahun=2026&tap=BAGAN+BATU'):
    try:
        t=R.soup(R.get(s,u).text).find_all('table');q=R.rows(t[0]);print(u,[x[:1]+x[11:15] for x in q[:5]])
    except Exception as e:print(u,'ERR',str(e)[:80])
