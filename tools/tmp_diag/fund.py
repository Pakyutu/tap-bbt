import sys,re,json,datetime;sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=s.get(R.BASE+'/surya/detail-outlet?per_page=25',timeout=90);d=R.soup(r.text)
t=d.find('table');tr=[x for x in t.find_all('tr') if x.find('td')][0]
tds=tr.find_all('td')
print('NCELL',len(tds))
for j,td in enumerate(tds[:16]):print('CELL',j,str(td)[:500].replace('\n',' '))
for k,v in d.find_all(True,attrs={'data-rincian-url':True})[0].attrs.items() if d.find_all(True,attrs={'data-rincian-url':True}) else []:print('ATTR',k,v[:200])
for w in d.find_all(True):
    for k,v in w.attrs.items():
        if isinstance(v,str) and k.startswith('data-') and ('url' in k or 'rincian' in k or 'detail' in k):print('DATA',w.name,k,v[:200]);break
    else:continue
    break
for m in re.finditer(r'(rincian|rs_products|st_cutoff)[^\n]{0,200}',r.text):print('JS',m.group(0)[:220]);
