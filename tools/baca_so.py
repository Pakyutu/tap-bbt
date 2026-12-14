import sys,urllib.request
sys.path.insert(0,'tools')
def main(argv):
    u='https://docs.google.com/spreadsheets/d/14FHxco2tDBBt9rQ_cGGHni_Xeh6jow6g/export?format=xlsx'
    open('/tmp/so.xlsx','wb').write(urllib.request.urlopen(u,timeout=300).read())
    import performa_so as p
    p.main(['x','/tmp/so.xlsx'])
if __name__=='__main__':main(sys.argv)
