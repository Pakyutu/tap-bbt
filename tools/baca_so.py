import sys,urllib.request,openpyxl,collections
def main(argv):
    u='https://docs.google.com/spreadsheets/d/14FHxco2tDBBt9rQ_cGGHni_Xeh6jow6g/export?format=xlsx'
    open('/tmp/so.xlsx','wb').write(urllib.request.urlopen(u,timeout=300).read())
    wb=openpyxl.load_workbook('/tmp/so.xlsx',read_only=True,data_only=True)
    print(wb.sheetnames)
    for n in wb.sheetnames[1:]:
        print('==',n)
        for i,r in enumerate(wb[n].iter_rows(values_only=True)):
            if i>70:break
            r=[c for c in r]
            while r and r[-1] is None:r.pop()
            if r:print(i,[ (round(c,2) if isinstance(c,float) else c) for c in r][:22])
    ws=wb[wb.sheetnames[0]];H=None;C=collections.Counter();ex=[]
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        if i==0:H=r;print(list(H)[:14]);continue
        if i<4:print(r[:14])
        if r[2] and 'ROKAN' in str(r[2]).upper():C[(r[3],r[4])]+=1
        if len(ex)<0:pass
    print(C.most_common(60))
if __name__=='__main__':main(sys.argv)
