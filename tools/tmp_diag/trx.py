import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();h=R.login(s)
for u in ('/surya/product-tracking/sold-serials','/surya/product-tracking/stock-outlet'):
    try:
        r=R.get(s,u);x=R.soup(r.text)
        print('PAGE',u,len(r.text))
        print('FORM',[(i.get('name'),i.get('type'),(i.get('value') or '')[:20]) for i in x.find_all(['input','select']) if i.get('name')][:30])
        print('SELOPT',[(sl.get('name'),[o.get_text(strip=True)[:25] for o in sl.find_all('option')][:15]) for sl in x.find_all('select')][:8])
        for t in x.find_all('table')[:2]:
            rw=R.rows(t);print('TBL',rw[0][:20]);print('R1',rw[1][:20] if len(rw)>1 else None)
        i=r.text.find('Logout');print('TXT',re.sub(r'\s+',' ',x.get_text(' ',strip=True))[330:1100])
    except Exception as e:print(u,'ERR',str(e)[:100])
