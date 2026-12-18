import sys,re,os
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
t=R.soup(R.get(s,'/surya/monitoring-st-digipos?page=1').text).get_text(' ')
for m in re.finditer(r'(?i)update|diperbarui|terakhir',t):
    print('CTX:',re.sub(r'\s+',' ',t[max(0,m.start()-60):m.end()+90]))
