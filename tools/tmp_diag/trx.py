import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=R.get(s,'/surya/dashboard?mom_date=2026-12-19&mom_product=pv_all&sales_view=chart');x=R.soup(r.text)
print('LEN',len(r.text))
T=x.find_all('table');k=next(i for i,t in enumerate(T) if 'LOKASI' in R.tx(t.find('tr')).upper())
for i in range(k,k+4):
    t=T[i];print('TBLATTR',i,t.get('id'),t.get('class'),'A:',[a.get('href') for a in t.find_all('a')][:5],'ONCLICK',[tr.get('onclick') or tr.get('data-href') or '' for tr in t.find_all('tr')][:3])
bb=[tr for tr in T[k+1].find_all('tr') if 'ASMAN' in tr.get_text().upper()]
print('ASMANROW',str(bb[0])[:700] if bb else None)
qs=sorted(set(re.findall(r'[?&]([a-z_]+)=',r.text)));print('PARAMS',qs)
print('DETAILS',[a.get('href') for a in x.find_all('a') if 'mom' in (a.get('href') or '') or 'petugas' in (a.get('href') or '').lower()][:15])
print('JSFETCH',sorted(set(re.findall(r"fetch\(['\"`]([^'\"`]+)",r.text)))[:15])
print('BTN',sorted({b.get_text(strip=True)[:20] for b in x.find_all('button')})[:30])
