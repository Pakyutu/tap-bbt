# Program Dealing Misi Sultan Spesial SO (file "Monitoting_Program_Dealing_Misi_Sultan_Spesial_SO.xlsx", sheet Raw)
# Pakai: python3 tools/sultan_so.py <file.xlsx> "DD Nov"  -> baris const CSO=... di digipos-sso.js (outlet PJP semua TAP Rohil: BBT+BAA+UJT)
import sys,json,re,openpyxl
def n(v):return v if isinstance(v,(int,float)) else 0
def main(argv):
    from tapids import ALL as ids
    wb=openpyxl.load_workbook(argv[1],read_only=True,data_only=True)
    per=next((str(c) for c in next(wb['Raw'].iter_rows(max_row=1,values_only=True)) if c and 'tgl' in str(c)),'').replace('tgl ','').strip()
    if not per:  # format baru: dua sel tanggal (mulai, akhir)
        dd=[c for c in next(wb['Raw'].iter_rows(max_row=1,values_only=True)) if hasattr(c,'day')]
        if len(dd)>=2:per=f"{dd[0].day}-{dd[-1].day} {dd[-1].strftime('%b')} {dd[-1].year}"
    o={}
    for r in wb['Raw'].iter_rows(min_row=3,max_col=12,values_only=True):
        if r[0] and str(r[0]) in ids:o[str(r[0])]=[int(n(r[2])),int(n(r[6])),int(n(r[7])),round(float(n(r[10])),3)]
    p='digipos-sso.js';t=open(p).read()
    t=re.sub(r'const CSO=.*\n','const CSO='+json.dumps({'d':argv[2],'per':per,'o':o},ensure_ascii=False,separators=(',',':'))+';\n',t,count=1)
    open(p,'w').write(t)
    v=list(o.values());print('periode',per,'peserta',len(v),'target',sum(x[0] for x in v),'ach',sum(x[2] for x in v),'0 trx',sum(1 for x in v if not x[2]))
if __name__=='__main__':main(sys.argv)
