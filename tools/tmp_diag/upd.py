import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
r=R.get(s,'/surya/monitoring-st-digipos?page=1');d=R.soup(r.text);t=d.get_text(' ')
i=t.find('Update terakhir');print('RAW',repr(t[i:i+80]))
print('MJ',re.search(r'Update terakhir:.{0,40}?jam\s*(\d{1,2})[.:](\d{2})',t,re.S))
r=R.get(s,'/surya/monitoring-st-digipos?page=99');t=R.soup(r.text).get_text(' ');print('LAST',t.count('Update terakhir'))
