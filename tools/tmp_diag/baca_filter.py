import sys,os,re,csv,io;sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
import datetime
c=(R.wib().date()-datetime.timedelta(days=1)).isoformat()
for fam in('pv','sa'):
    r=s.get(R.BASE+f'/surya/transaksi-outlet/{fam}',timeout=60);t=r.text;print('==',fam,r.status_code,len(t))
    d=R.soup(t)
    for f in d.find_all('form'):
        print('FORM',f.get('action'),f.get('method'))
        for e in f.find_all(['select','input']):
            n=e.get('name')
            if e.name=='select':print('  select',n,[(o.get('value'),o.get_text(strip=True)) for o in e.find_all('option')][:25])
            elif e.get('type') not in('hidden',):print('  input',n,e.get('type'),e.get('value'))
    for a in d.find_all('a',href=True):
        if 'export' in a['href'] or 'download' in a['href']:print('LINK',a['href'],a.get_text(strip=True)[:40])
    for w in d.find_all(attrs=True):
        for k,v in w.attrs.items():
            if isinstance(v,str) and k.startswith('data-') and ('url' in k or 'product' in k or 'produk' in k):print('DATA',k,v[:120])
def tot(u):
    r=s.get(R.BASE+u,timeout=240)
    if r.status_code!=200 or 'csv' not in r.headers.get('content-type',''):return (r.status_code,r.headers.get('content-type'),len(r.content))
    rows=list(csv.reader(io.StringIO(r.content.decode('utf-8-sig'))));h=rows[0]
    j=[i for i,x in enumerate(h) if x==h[-9]][0] if False else None
    k=[i for i,x in enumerate(h) if re.fullmatch(r'2026-12',x)]
    return (len(rows)-1,h[3:6],sum(int(float(x[k[0]] or 0)) for x in rows[1:] if len(x)>k[0]) if k else 'nokol')
for fam in('pv','sa'):
    print('BASE',fam,tot(f'/surya/transaksi-outlet/{fam}/export?cutoff={c}'))
    for p in('product','produk','mom_product','rs_products[]','products[]','jenis','varian','type'):
        for v in(('pv_reg','pv_byu') if fam=='pv' else ('sa_simpati','sa_byu')):
            print(p,v,tot(f'/surya/transaksi-outlet/{fam}/export?cutoff={c}&{p}={v}'))
