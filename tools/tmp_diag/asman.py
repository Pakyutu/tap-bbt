import sys,re,datetime
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();h=R.login(s)
d=R.soup(h)
print('NAV',sorted({(a.get_text(' ',strip=True)[:30],a.get('href')) for a in d.find_all('a') if a.get('href','').startswith(('/surya','http'))})[:80])
for p in ('pv','pv_reg','pv_byu'):
  for day in range(1,20):
    t=f'2026-12-{day:02d}'
    try:
      r=R.get(s,f'/surya/dashboard?mom_date={t}&mom_product={p}&sales_view=chart');T=R.soup(r.text).find_all('table')
      k=next(i for i,x in enumerate(T) if 'LOKASI' in R.tx(x.find('tr')).upper())
      a=[x for x in R.rows(T[k+1]) if x and x[0].upper().startswith('ASMAN')]
      print(p,t,a[0][:5] if a else None)
    except Exception as e:print(p,t,'ERR',str(e)[:80])
