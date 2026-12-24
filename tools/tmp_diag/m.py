import sys
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
for d in('2026-12-22','2026-12-23','2026-12-24'):
    for p in('pv_all','sa_all','sa_simpati','sa_byu','pv_reg'):
        try:
            r=s.get(R.BASE+f'/surya/dashboard?mom_date={d}&mom_product={p}&sales_view=chart',timeout=120)
            print('RES',d,p,r.status_code,len(r.text),r.text[:0])
        except Exception as e:print('RES',d,p,'ERR',str(e)[:80])
r=s.get(R.BASE+'/surya/dashboard?mom_date=2026-12-23&mom_product=sa_all&sales_view=chart',timeout=120)
import re
print('BODY',re.sub(r'\s+',' ',r.text)[:500])
