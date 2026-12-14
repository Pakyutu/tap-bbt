import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def main(argv):
    import gdown
    from collections import Counter
    p='/tmp/f.xlsx';gdown.download('https://drive.google.com/uc?id='+argv[1],p,quiet=True)
    from program_hq import buka
    from tapids import ALL as ids
    S=buka(p)
    for n in ('Peserta','Sheet3','Sheet1'):
        rows=list(S[n]());hd=rows[0];print('==',n,len(rows)-1,'baris')
        oi=next(j for j,h in enumerate(hd) if str(h).lower() in('id_outlet','outlet_id'))
        ro=[r for r in rows[1:] if str(r[oi]).split('.')[0] in ids]
        print('outlet Rohil',len(ro),'dari',len(rows)-1)
        if n=='Peserta':
            print(Counter((r[13],r[14],r[15]) for r in rows[1:] if len(r)>15).most_common(6));continue
        print('program',Counter((r[1],r[2]) for r in rows[1:]).most_common(6))
        for j,h in enumerate(hd):
            if h in('JOIN_DATE',) or (j==14 and n=='Sheet3'):
                v=[str(r[j])[:10] for r in rows[1:] if len(r)>j and r[j] not in(None,'')]
                print(h or j,'min',min(v),'max',max(v),Counter(v).most_common(3))
        if ro:print('contoh Rohil',ro[0][:14]);print('total rev Rohil',sum(float(r[13] or 0) for r in ro),'trx',sum(float(r[12] or 0) for r in ro))
if __name__=='__main__':main(sys.argv)
