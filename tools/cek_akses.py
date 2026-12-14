import sys,urllib.request,urllib.error
def main(argv):
    for i in argv[1:]:
        for nm,u in (('drive',f'https://drive.google.com/uc?id={i}&export=download'),('sheet',f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx')):
            try:
                r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60)
                print(i,nm,r.status,r.headers.get('Content-Type','')[:40],(r.headers.get('Content-Disposition') or '')[:80])
            except urllib.error.HTTPError as e:print(i,nm,'HTTP',e.code)
            except Exception as e:print(i,nm,'ERR',str(e)[:60])
if __name__=='__main__':main(sys.argv)
