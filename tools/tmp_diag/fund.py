import sys,re,io,json,datetime;sys.path.insert(0,'tools')
import surya_robot as R,openpyxl
s=R.sesi();R.login(s)
c=(R.wib()-datetime.timedelta(days=1)).isoformat()
x=s.get(R.BASE+f'/surya/detail-outlet/export?sales_cutoff={c}',timeout=240)
wb=openpyxl.load_workbook(io.BytesIO(x.content),data_only=True);print('SHEETS',wb.sheetnames,c)
ws=wb[wb.sheetnames[0]];R_=[[('' if v is None else v) for v in r] for r in ws.iter_rows(values_only=True)]
for i in range(4):print('R%d'%i,len(R_[i]),R_[i][:70])
h0=R_[0];h1=R_[1]
# label kolom: gabung baris judul (isi sel merge ke kanan)
lab=[];cur=''
for j in range(len(h1)):
    if j<len(h0) and h0[j]!='':cur=h0[j]
    lab.append((cur,h1[j] if j<len(h1) else ''))
data=[r for r in R_[2:] if r and str(r[1]).startswith('1')]
print('DATA',len(data))
def n(v):
    try:return float(str(v).replace('%','').replace('+',''))
    except:return 0
bbt=[r for r in data if str(r[5]).upper()=='BAGAN BATU']
print('BBT',len(bbt))
for j in range(len(R_[2])):
    t=sum(n(r[j]) for r in bbt if j<len(r))
    if t:print('COL',j,lab[j] if j<len(lab) else '',round(t,1))
# banding dengan data aplikasi
s_=open('penjualan.html').read();i=s_.index('const D=')+8;D,_=json.JSONDecoder().raw_decode(s_[i:]);nn=len(D['CN'])
O={o['id']:o for o in D['O']}
pv=sum(O[r[1]]['pv'][10+nn+nn-1] for r in bbt if r[1] in O);sa=sum(O[r[1]]['sa'][10+nn+nn-1] for r in bbt if r[1] in O)
print('PENJUALAN app Des (kolom terakhir) PV',pv,'SA',sa)
d_=open('digipos.html').read();m=re.search(r'"vr":\d+',d_)
i=d_.index('const D=')if 'const D=' in d_ else -1
print('digipos D idx',i)
