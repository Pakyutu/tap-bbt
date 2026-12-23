import sys,datetime
sys.path.insert(0,'tools')
import drive_sync as D
for f in D.daftar(D.PARENT):
    print('P',f['nama'],f['ubah'],f['folder'])
    if f['folder'] and 'esember' in f['nama']:
        for g in D.daftar(f['id']):print('  F',g['nama'],'|',g['ubah'],'| kenal' if D.kenal(g['nama']) else '| -')
