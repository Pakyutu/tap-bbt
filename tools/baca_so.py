import sys,urllib.request,json
sys.path.insert(0,'tools')
def main(argv):
    u='https://docs.google.com/spreadsheets/d/14FHxco2tDBBt9rQ_cGGHni_Xeh6jow6g/export?format=xlsx'
    open('/tmp/so.xlsx','wb').write(urllib.request.urlopen(u,timeout=300).read())
    import performa_so as p
    from program_hq import buka
    P,n=p.baca(buka('/tmp/so.xlsx'));print(n,P['t'],P['bln'],P['tot'],P['den']);print([t for t in P['ter'] if t[0]=='ROKAN HILIR'])
    print(json.dumps(P['kec'],ensure_ascii=False));print(P['hari'])
if __name__=='__main__':main(sys.argv)
