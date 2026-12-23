import sys
sys.path.insert(0,'tools')
import drive_sync as D,subprocess
p=D.unduh('1FBVLRkWNNbP_T7VzA1HzEi4EqNE5rTrR','/tmp/s.xlsx');print('sha',D.sha(p))
print('tgl isi',D.tanggal_isi(p,'Dealing Misi Sultan Desember_12122026.xlsx'))
r=subprocess.run(['python3','tools/sultan_so.py',p,'20 Des'],capture_output=True,text=True);print('RC',r.returncode,r.stdout[-1500:],r.stderr[-1500:])
print(open('digipos-sso.js').read()[:600])
