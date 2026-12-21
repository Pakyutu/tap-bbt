"""Report Action dari Google Sheet REPORT ACTION Branch Dumai (xlsx): Sales Plan SP/Voucher (TAP Rohil) + daftar outlet Top 100/OSB/OSAKA -> report-action-data.js, status.json.
Pakai: python3 tools/report_action.py <file.xlsx>"""
import json,os,sys,datetime
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(D)
BARIS=['CLUSTER ROKAN HILIR','BAGAN BATU','BAGAN SIAPI-API','UJUNG TANJUNG']
GRP=('TARGET','ACTUAL','ACH','GAP')
def n2(v):
    if isinstance(v,(int,float)):return round(float(v),2)
    return None
def plan(ws):
    rows=list(ws.iter_rows(min_row=1,max_row=60,values_only=True))
    tgl=rows[1][1];hari=rows[1][2]
    g=p=None;cols=[]
    for j in range(2,len(rows[2])):
        if rows[2][j] not in (None,''):g=str(rows[2][j]).strip().upper()
        if rows[3][j] not in (None,''):p=' '.join(str(rows[3][j]).split())
        s=rows[4][j] if j<len(rows[4]) else None
        if g in GRP and s not in (None,''):cols.append((j,g,p,str(s).strip()))
    out={}
    st=False
    for r in rows[5:]:
        nm=str(r[1]).strip().upper() if r[1] else ''
        if nm=='CLUSTER ROKAN HILIR':st=True
        elif nm.startswith('SUB BRANCH ROKUKA'):st=False
        if st and nm in BARIS and nm not in out:out[nm]=[n2(r[j]) if j<len(r) else None for j,_,_,_ in cols]
    return {'tgl':tgl.strftime('%Y-%m-%d') if hasattr(tgl,'strftime') else None,'hari':hari,'cols':[[g,p,s] for _,g,p,s in cols],'rows':out}
def flags(ws):
    t100=[];osb=[];osk=[];ku={}
    h4=h5=None
    for n,r in enumerate(ws.iter_rows(min_row=4,max_row=5,values_only=True)):
        if n==0:h4=r
        else:h5=r
    st=next((j for j,v in enumerate(h4) if str(v).strip().upper()=='MTD'),None)
    ci=[]
    if st is not None:
        for nm in ('KONSINYASI BYU 3GB UNLIMITED','KONSINYASI PV BYU UNLIMITED'):
            ci.append(next((j for j in range(st,len(h5)) if h5[j] and ' '.join(str(h5[j]).upper().split())==nm),None))
    for k,r in enumerate(ws.iter_rows(min_row=7,values_only=True)):
        if not isinstance(r[0],(int,float)):continue
        i=str(int(r[0]))
        if ci and all(c is not None for c in ci):
            v=[(r[c] if c<len(r) and isinstance(r[c],(int,float)) else 0) for c in ci]
            if any(v):ku[i]=[int(x) for x in v]
        if str(r[10]).upper()=='YES':t100.append(i)
        if str(r[11]).upper()=='YES':osb.append(i)
        if str(r[12]).upper()=='YES':osk.append(i)
    return t100,osb,osk,ku
def main(argv):
    import openpyxl
    wb=openpyxl.load_workbook(argv[1],read_only=True,data_only=True)
    sp=plan(wb['SALES PLAN SP']);vf=plan(wb['SALES PLAN VOUCHER'])
    t100,osb,osk,ku=flags(wb['Detail Outlet'])
    if not sp['rows'] or not t100:print('TIDAK ADA DATA Rohil/flag, tidak diubah');return 3
    d=datetime.datetime.strptime(sp['tgl'],'%Y-%m-%d')
    RA={'d':sp['tgl'],'hari':sp['hari'],'sp':sp,'vf':vf,'t100':t100,'osb':osb,'osk':osk,'ku':ku}
    open(os.path.join(R,'report-action-data.js'),'w').write('const RA='+json.dumps(RA,ensure_ascii=False,separators=(',',':'))+';\n')
    sj=os.path.join(R,'status.json');raw=open(sj).read();j=json.loads(raw)
    jam=datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S');nm='Report Action (Sales Plan, Top 100, OSB, OSAKA)'
    it=next((x for x in j['items'] if x['n']==nm),None)
    if it:it['d']=sp['tgl'];it.pop('c',None);it['j']=jam
    else:
        k=max((q for q,x in enumerate(j['items']) if x['g']=='Penjualan'),default=len(j['items'])-1);j['items'].insert(k+1,{'g':'Penjualan','n':nm,'d':sp['tgl'],'j':jam})
    open(sj,'w').write(json.dumps(j,ensure_ascii=False,indent=0)+('\n' if raw.endswith('\n') else ''))
    print('OK',sp['tgl'],{k:len(v['rows']) for k,v in (('sp',sp),('vf',vf))},len(t100),len(osb),len(osk),len(ku));return 0
if __name__=='__main__':sys.exit(main(sys.argv))
