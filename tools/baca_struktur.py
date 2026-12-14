import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def main(argv):
    import gdown,zipfile,re
    p='/tmp/f.xlsx';gdown.download('https://drive.google.com/uc?id='+argv[1],p,quiet=True)
    print('ukuran',os.path.getsize(p))
    print(re.sub(r'<[^>]+>',' ',zipfile.ZipFile(p).read('docProps/core.xml').decode())[:200])
    from program_hq import buka
    S=buka(p);print('sheet',list(S))
    for n in S:
        print('==',n)
        for i,r in enumerate(S[n]()):
            if i<5:print(i,[x for x in r[:30] if x not in(None,'')][:16])
            else:break
if __name__=='__main__':main(sys.argv)
