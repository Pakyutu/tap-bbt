import sys,re
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
h=R.get(s,'/surya/dashboard?sales_view=chart').text
us=sorted(set(re.findall(r'href="(?:https?://[^/"]+)?(/surya/[^"#?]+)',h)))
print('PAGE links',len(us),us)
for u in us[:45]:
    try:
        s.timeout=30;t=R.soup(R.get(s,u).text).get_text(' ')
    except Exception as e:print('PAGE',u,'ERR',str(e)[:60]);continue
    ms=[re.sub(r'\s+',' ',t[max(0,m.start()-50):m.end()+25]) for m in re.finditer(r'jam\s*\d{1,2}[.:]\d{2}',t)]
    print('PAGE',u,len(ms),ms[:2])
