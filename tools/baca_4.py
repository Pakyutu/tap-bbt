import sys,urllib.request,openpyxl,io
IDS=['12kk0QVkYLwEoRJudL7lYkV2dYufxTSzo','1HU2EJIdBejjkytm_Iz_FKr--4Lk7ouCZ','1XjQQZVmy_oAM97CD7gUg4XQfqH8KpLLV','1iGaVXumQv-JmE8HBrV--N-qixMaj5j0E']
def main(argv):
    for i in IDS:
        print('#####',i)
        try:
            r=urllib.request.urlopen(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',timeout=300)
            cd=r.headers.get('Content-Disposition','');d=r.read();print('nama:',cd[-120:],len(d))
            wb=openpyxl.load_workbook(io.BytesIO(d),read_only=True,data_only=True)
            for ws in wb.worksheets:
                n=0;roh=0;sample=[]
                for r_ in ws.iter_rows(values_only=True):
                    n+=1
                    if n<=8:sample.append([c for c in r_][:18])
                    if any(isinstance(c,str) and ('ROKAN HILIR' in c.upper() or 'ROHIL' in c.upper() or 'BAGAN BATU' in c.upper()) for c in r_):
                        roh+=1
                        if roh<=2:sample.append(['ROHIL>']+[c for c in r_][:18])
                print('== sheet',ws.title,'baris',n,'rohil',roh)
                for x in sample:
                    while x and x[-1] is None:x.pop()
                    if x:print('  ',[ (round(c,3) if isinstance(c,float) else c) for c in x])
        except Exception as e:print('GAGAL',repr(e)[:300])
if __name__=='__main__':main(sys.argv)
