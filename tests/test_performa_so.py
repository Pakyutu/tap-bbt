import sys,os,datetime
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','tools'))
import performa_so as p
def S():
    d=datetime.datetime
    return {'Sheet1':lambda:iter([['kabupaten_vol','cluster_vol','kecamatan_vol','brand','first_payload_date','cat_denom','unique_msisdn_count','rev','Month'],
        ['ROKAN HILIR','ROKAN HILIR','BANGKO','pra',d(2026,12,11),'MICRO',6,100,'202612'],['PADANG','X','Y','pra',d(2026,12,11),'MICRO',9,1,'202612'],
        ['ROKAN HILIR','ROKAN HILIR','BANGKO','byu',d(2026,11,10),'SD',2,50,'202611']]),
      'Sheet2':lambda:iter([[None,'Teritory','Target','MtD','MoM','Ach','GAP MoM','M-3','MoM to Sept','MtD Simpati','MoM Simpati','MtD byU','MoM byU','MtD','MoM'],
        [None,'ROKAN HILIR',9366,3859,-.05,.41,-35,4334,-.11,3635,-.04,224,-.18,3917,.42],[None,'Grand Total',1]]),
      'Sheet3':lambda:iter([['Row Labels',11,12],['ROKAN HILIR',2753,3917]])}
def test_baca():
    P,n=p.baca(S())
    assert n==2 and P['t']=='2026-12-11' and P['bln']=={'11':2753,'12':3917}
    assert P['kec']['202612']['BANGKO']['pra']==[6,100] and P['kec']['202611']['BANGKO']['byu']==[2,50]
    assert P['den']['202611']['BANGKO']=={'SD':2} and P['hari']['2026-12-11']['BANGKO']=={'pra':6}
def test_rohil_hilang():
    s=S();s['Sheet2']=lambda:iter([[None,'Teritory','Target'],[None,'BATAM',1]])
    try:p.baca(s);assert False
    except ValueError as e:assert 'ROKAN HILIR' in str(e)
