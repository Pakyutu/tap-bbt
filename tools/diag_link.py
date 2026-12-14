import sys,io,time,hashlib,urllib.request,zipfile
sys.path.insert(0,'tools')
import link_sync as L
U='https://docs.google.com/spreadsheets/d/1-vx6dkKolB51HgcQBHaY_Mrj6FU07WXz_n6ISLnp4Vw/export?format=xlsx'
def get():return urllib.request.urlopen(U,timeout=300).read()
def vals(d):
    import openpyxl
    wb=openpyxl.load_workbook(io.BytesIO(d),read_only=True,data_only=True);h=hashlib.sha256();rows={}
    for ws in wb.worksheets:
        n=0
        for r in ws.iter_rows(values_only=True):
            h.update(repr(r).encode());n+=1
        rows[ws.title]=n
    return h.hexdigest()[:10],rows
def main(argv):
    a=get();time.sleep(20);b=get()
    print('lama',L.isi_xlsx(a)[:14],L.isi_xlsx(b)[:14],'nilai',vals(a)[0],vals(b)[0],vals(a)[1])
    za,zb=zipfile.ZipFile(io.BytesIO(a)),zipfile.ZipFile(io.BytesIO(b))
    for n in za.namelist():
        if n in zb.namelist() and za.read(n)!=zb.read(n):
            x,y=za.read(n),zb.read(n);i=next((k for k in range(min(len(x),len(y))) if x[k]!=y[k]),0);print('beda',n,len(x),len(y),x[max(0,i-80):i+80])
if __name__=='__main__':main(sys.argv)
