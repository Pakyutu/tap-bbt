# ST per outlet (VF Reg/By.U, SA Simpati/By.U) dari SURYA "ST Digipos per RS" (klik + di kolom ST PV/ST SA; semua TAP).
# Input teks: "id,pv_reg,pv_byu,sa_simpati,sa_byu;..." (PV by.U sudah termasuk Unlimited). Outlet yang tidak ada = 0.
# Pakai: python3 tools/st_surya.py <data.txt> -> kolom vr/vb/ss/sb D.O (BBT, digipos.html) + BAA/UJT (data-tap.js)
import sys,json
def main(argv):
    M={}
    for r in open(argv[1]).read().strip().split(';'):
        x=r.split(',');M[x[0]]=[int(v) for v in x[1:5]]
    f='digipos.html';s=open(f).read();a=s.find('const D=')+8;D,e=json.JSONDecoder().raw_decode(s[a:])
    old=[sum(o[k] for o in D['O']) for k in (6,7,8,9)]
    for o in D['O']:o[6:10]=M.get(o[0],[0,0,0,0])
    open(f,'w').write(s[:a]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[a+e:])
    print('BBT lama',old,'baru',[sum(o[k] for o in D['O']) for k in (6,7,8,9)])
    tp=open('data-tap.js').read();TD=json.loads(tp[len('window.TAPD='):tp.rindex(';')]);hit=set(o[0] for o in D['O'])
    for k,x in TD.items():
        for o in x['O']:o[6:10]=M.get(o[0],[0,0,0,0]);hit.add(o[0])
        print(k,[sum(o[j] for o in x['O']) for j in (6,7,8,9)])
    open('data-tap.js','w').write('window.TAPD='+json.dumps(TD,ensure_ascii=False,separators=(',',':'))+';\n')
    print('ID SURYA tidak ada di master PJP:',len([i for i in M if i not in hit]),'| total file',[sum(v[j] for v in M.values()) for j in range(4)])
if __name__=='__main__':main(sys.argv)
