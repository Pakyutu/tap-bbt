import sys,os,datetime,json
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','tools'))
import arsip_bulan as A
def test_ambil_json():
    assert A.ambil('const X={"a":[1,2]};\nconst Y=1;','X')=={'a':[1,2]}
    assert A.ambil('window.TAPD={"b":1};','TAPD')=={'b':1}
    assert A.ambil('const Z=1','X') is None
def test_auto_tidak_arsip_bulan_berjalan(tmp_path):
    b=A.bulan_data()
    h=datetime.date(int(b[:4]),int(b[5:]),15)
    assert A.auto(h) is None   # bulan data = bulan berjalan -> tidak diarsipkan
def test_index_arsip_nov_ada():
    idx=json.load(open(os.path.join(A.R,'arsip','index.json')))
    assert any(x['b']=='2026-11' for x in idx)
    assert os.path.exists(os.path.join(A.R,'arsip','2026-11','digipos.json'))
