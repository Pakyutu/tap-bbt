import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
for u in ['/surya/dashboard?sales_view=chart','/surya/monitoring-st-digipos?page=1','/surya/detail-outlet?per_page=100&page=1','/surya/stock-on-hand?family=PV','/surya/transaksi-outlet/pv','/surya/ngrs','/surya/stock-gudang']:
    try:t=R.soup(R.get(s,u).text).get_text(' ')
    except Exception as e:print('PAGE',u,'ERR',e);continue
    ms=[re.sub(r'\s+',' ',t[max(0,m.start()-10):m.end()+60]) for m in re.finditer(r'(?i)update terakhir|terakhir diperbarui|last update',t)]
    print('PAGE',u,len(ms),ms[:3])
