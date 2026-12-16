import sys,re,io,json,datetime;sys.path.insert(0,'tools')
import surya_robot as R,openpyxl
s=R.sesi();R.login(s)
c=(R.wib()-datetime.timedelta(days=1)).isoformat()
x=s.get(R.BASE+f'/surya/detail-outlet/export?sales_cutoff={c}',timeout=240)
wb=openpyxl.load_workbook(io.BytesIO(x.content),data_only=True);print('SHEETS',wb.sheetnames,c)
ws=wb[wb.sheetnames[0]];R_=[[('' if v is None else v) for v in r] for r in ws.iter_rows(values_only=True)]
for i in range(4):print('R%d'%i,len(R_[i]),R_[i][:70])
H=R_[0];data=[r for r in R_[1:] if r and str(r[0]).startswith('1')]
ix={h:j for j,h in enumerate(H)}
bbt=[r for r in data if str(r[4]).upper()=='BAGAN BATU'];print('DATA',len(data),'BBT',len(bbt))
def n(v):
    try:return float(v)
    except:return 0
for k in('ST SA FM1','ST SA M1','ST SA MTD','ST PV FM1','ST PV M1','ST PV MTD'):print('SUM BBT',k,round(sum(n(r[ix[k]]) for r in bbt)))
s_=open('penjualan.html').read();i=s_.index('const D=')+8;D,_=json.JSONDecoder().raw_decode(s_[i:]);nn=len(D['CN'])
O={o['id']:o for o in D['O']}
L=lambda a,k:sum(O[r[0]][a][k] for r in bbt if r[0] in O)
print('PENJUALAN app PV  Nov full',L('pv',9),'Nov periode',L('pv',10),'Des MTD',L('pv',10+nn+nn-1),'| SA Nov full',L('sa',9),'Des MTD',L('sa',10+nn+nn-1))
d_=open('digipos.html').read();j=d_.index('const D=')+8;DG,_=json.JSONDecoder().raw_decode(d_[j:]);G={o[0]:o for o in DG['O']}
print('DIGIPOS ST Des vr',sum(G[r[0]][6] for r in bbt if r[0] in G),'vb',sum(G[r[0]][7] for r in bbt if r[0] in G),'ss',sum(G[r[0]][8] for r in bbt if r[0] in G),'sb',sum(G[r[0]][9] for r in bbt if r[0] in G))
import itertools
print('KORELASI per outlet (ST PV MTD vs penjualan Des MTD vs ST digipos vr+vb):')
rows=[(n(r[ix['ST PV MTD']]),O[r[0]]['pv'][10+nn+nn-1] if r[0] in O else None,(G[r[0]][6]+G[r[0]][7]) if r[0] in G else None) for r in bbt]
rows=[x for x in rows if x[1] is not None and x[2] is not None]
print('n',len(rows),'sama dgn penjualan',sum(1 for a,b,c in rows if a==b),'sama dgn ST digipos',sum(1 for a,b,c in rows if a==c))
print('contoh',sorted(rows,key=lambda x:-x[0])[:8])
