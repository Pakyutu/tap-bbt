import sys,os,zipfile,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def main(argv):
    import gdown
    p='/tmp/f.xlsx';gdown.download('https://drive.google.com/uc?id='+argv[1],p,quiet=True)
    print('ukuran',os.path.getsize(p))
    z=zipfile.ZipFile(p)
    for n in ('docProps/core.xml',):
        print(re.sub(r'<[^>]+>',' ',z.read(n).decode())[:300])
    from program_hq import buka
    S=buka(p);print('sheet',list(S))
    for n in S:
        if n=='Raw':
            it=S[n]();hd=next(it);print('RAWHDR',hd[:20]);print('RAW1',next(it)[:20]);mx={}
            for r in it:
                for j,x in enumerate(r[:20]):
                    if isinstance(x,str) and re.match(r'20\d\d-\d\d-\d\d',x):mx[j]=max(mx.get(j,''),x[:10])
            print('RAWMAX',mx)
        if False:
            for i,r in enumerate(S[n]()):
                if i<8:print(i,[x for x in r[:25] if x not in(None,'')][:14])
                else:break
if __name__=='__main__':main(sys.argv)
