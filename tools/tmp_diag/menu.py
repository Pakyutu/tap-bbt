import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();h=R.login(s)
S=R.soup(h);seen={}
for a in S.find_all('a',href=True):
    t=R.tx(a)
    if a['href'] and not a['href'].startswith('#'):seen[a['href']]=t
for k,v in sorted(seen.items()):print('LINK',k,'|',v[:60])
for u in ('/surya/dashboard?sales_view=chart',):
    for w in re.findall(r'(?i)(sales plan|top ?100|osb|osaka|report action|konsinyasi)',h):pass
print('KW',sorted(set(w.lower() for w in re.findall(r'(?i)(sales plan|top ?100|osb|osaka|report action|konsinyasi)',h))))
