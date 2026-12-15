import sys,urllib.request,subprocess
sys.path.insert(0,'tools')
F={'okt':'12kk0QVkYLwEoRJudL7lYkV2dYufxTSzo','des':'1iGaVXumQv-JmE8HBrV--N-qixMaj5j0E'}
def main(argv):
    import openpyxl,site_perf as P
    H={}
    for k,i in F.items():
        open(f'/tmp/{k}.xlsx','wb').write(urllib.request.urlopen(f'https://docs.google.com/spreadsheets/d/{i}/export?format=xlsx',timeout=600).read())
        ws=openpyxl.load_workbook(f'/tmp/{k}.xlsx',read_only=True,data_only=True)['SITE LEVEL']
        hd=list(ws.iter_rows(min_row=1,max_row=8,values_only=True));i0=next(j for j,r in enumerate(hd) if r and 'Revenue ALL' in [str(x or '').strip() for x in r]);H[k]=[hd[i0],hd[i0+2]];print(k,'judul di baris',i0+1)
    off=[str(x or '').strip() for x in H['okt'][0]].index('Revenue ALL')-16;print('off',off)
    cols=sorted({c for m in P.M for c in m[4] if c is not None}|{c for r in P.RW for _,c,_ in r[3]})
    # judul grup (baris 3) terakhir yang tidak kosong di kiri kolom
    def grp(h,c):
        j=c
        while j>=0 and not h[0][j]:j-=1
        return f"{h[0][j] if j>=0 else ''}/{h[1][c] if c<len(h[1]) else ''}"
    import json
    print('PETA '+json.dumps({c:grp(H['des'],c) for c in cols},ensure_ascii=False))
    ok={}
    for j in range(len(H['okt'][1])):ok.setdefault(grp(H['okt'],j),j)
    print('OKTMISS',[ (c,grp(H['des'],c)) for c in cols if grp(H['des'],c) not in ok])
    beda=0
    for c in cols:
        a=grp(H['des'],c);b=grp(H['okt'],c+off if c>=15 else c)
        if a.lower().replace(' ','')!=b.lower().replace(' ',''):beda+=1;print('BEDA',c,'|',a,'|',b)
    print('kolom',len(cols),'beda',beda)
    return
    subprocess.run([sys.executable,'tools/site_perf.py','/tmp/okt.xlsx','--out','siteperf-2026-10.js'],check=True)
if __name__=='__main__':main(sys.argv)
