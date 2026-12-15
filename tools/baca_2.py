import sys,urllib.request,io
def main(argv):
    import openpyxl
    for i in ['1XjQQZVmy_oAM97CD7gUg4XQfqH8KpLLV','1HU2EJIdBejjkytm_Iz_FKr--4Lk7ouCZ']:
        try:
            r=urllib.request.urlopen(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',timeout=600);cd=r.headers.get('Content-Disposition','');d=r.read()
            print('NAMA',i[:8],cd.split("''")[-1][:120],len(d))
            wb=openpyxl.load_workbook(io.BytesIO(d),read_only=True,data_only=True);print('SHEET',wb.sheetnames[:12])
            if 'SITE LEVEL' in wb.sheetnames:
                for r_ in wb['SITE LEVEL'].iter_rows(min_row=1,max_row=6,values_only=True):
                    if r_ and str(r_[0] or '').strip()=='Data Update':print('DU',[x for x in r_ if x is not None])
        except Exception as e:print('GAGAL',i[:8],repr(e)[:200])
if __name__=='__main__':main(sys.argv)
