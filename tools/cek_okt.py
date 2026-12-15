import sys,urllib.request,subprocess,json
F={'okt':'12kk0QVkYLwEoRJudL7lYkV2dYufxTSzo','des':'1iGaVXumQv-JmE8HBrV--N-qixMaj5j0E'}
def main(argv):
    for k,i in F.items():
        open(f'/tmp/{k}.xlsx','wb').write(urllib.request.urlopen(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',timeout=600).read())
    subprocess.run([sys.executable,'tools/site_perf.py','/tmp/des.xlsx','--out','/tmp/des.js'],check=True)
    a=json.loads(open('/tmp/des.js').read().split('=',1)[1].rstrip(';\n'));b=json.loads(open('siteperf-data.js').read().split('=',1)[1].rstrip(';\n'))
    print('DES sama dengan yang tayang:',{k:a[k]==b[k] for k in a})
    subprocess.run([sys.executable,'tools/site_perf.py','/tmp/okt.xlsx','--out','siteperf-2026-10.js'],check=True)
if __name__=='__main__':main(sys.argv)
