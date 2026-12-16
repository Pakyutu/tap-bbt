import sys,re;sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();h=R.login(s);d=R.soup(h)
seen=set()
for a in d.find_all('a',href=True):
    t=a.get_text(' ',strip=True)[:50];k=(a['href'],t)
    if k in seen:continue
    seen.add(k);print('NAV',a['href'].replace(R.BASE,''),'|',t)
