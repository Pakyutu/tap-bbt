"""Top 100 Outlet (tools/top100.txt) -> top100.js (window.TOP100). Filter Top 100 di app membaca daftar ini."""
import os,sys,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def main(argv):
    ids=[l.split('\t')[0] for l in open(R+'/tools/top100.txt') if l.strip() and not l.startswith('#')]
    open(R+'/top100.js','w').write('window.TOP100='+json.dumps(ids)+';\n')
    print(len(ids),'outlet Top 100')
if __name__=='__main__':
    main(sys.argv)
    import kategori_outlet;kategori_outlet.main([])  # label kategori di detail outlet
