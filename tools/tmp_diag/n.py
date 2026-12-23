import sys,csv,collections
sys.path.insert(0,'tools')
import surya_robot as R
s=R.sesi();R.login(s)
p=R.unduh_csv(s,'/surya/ngrs/export?metric=trx','n.csv')
rows=list(csv.reader(open(p,encoding='utf-8-sig')));h=rows[0];print('HEAD',h)
for c in [c for c in h if c.startswith('2026-12') or 'MoM' in c or c=='2026-11']:
    i=h.index(c);t=collections.Counter()
    for r in rows[1:]:
        if len(r)>i and r[4] in('BAGAN BATU','BAGAN SIAPI-API','UJUNG TANJUNG'):
            try:t[r[4]]+=int(float(r[i] or 0))
            except:pass
    print('SUM',c,dict(t))
print('TAPS',collections.Counter(r[4] for r in rows[1:] if len(r)>4).most_common(8))
