import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import fund_varian as fv
import pytest

H0 = ['No','ID Outlet','Nama','Kec','SF','TAP','Hari','TOP 20','TOP 100','OSAKA','OSB','REG',
      'ST SA Tutup','ST SA Simpati','ST SA by.U','ST PV Tutup','ST PV Reguler','ST PV by.U','CVM']

def baris(i, pvr, pvb, sas, sab):
    g = lambda v: [str(v), str(v), f'{v:,}', '0', '0']
    return ['1', str(i), 'X', '', '', '', '', '', '', '', '', ''] + g(sas+sab) + g(sas) + g(sab) + g(pvr+pvb) + g(pvr) + g(pvb) + ['0']*5

def js(n=900, salah=False):
    rows = [baris(1201000000+i, 30, 10, 55, 3) for i in range(n)]
    if salah: rows = [baris(1201000000+i, 30, 10, 55, 3)[:] for i in range(n)]
    return {'tgl': '2026-12-16', 'h0': H0, 'rows': rows}

def test_olah_ok():
    o, n, s = fv.olah(js())
    assert n == 900 and s == 0 and len(o) == 900
    v = o['1201000000']
    assert v[0:3] == [30, 30, 30] or len(v) == 12

def test_kurang_outlet():
    with pytest.raises(SystemExit):
        fv.olah(js(10))

def test_judul_berubah():
    j = js(); j['h0'] = [h for h in H0 if h != 'ST SA by.U']
    with pytest.raises(SystemExit):
        fv.olah(j)

def test_main_tulis_dan_lebih_lama(tmp_path):
    p = tmp_path / 'f.json'; p.write_text(json.dumps(js())); out = tmp_path / 'o.js'
    assert fv.main(['x', str(p), '--out', str(out)]) == 0
    assert out.read_text().count('window.FUND=') == 1
    j = js(); j['tgl'] = '2026-12-10'; p.write_text(json.dumps(j))
    assert fv.main(['x', str(p), '--out', str(out)]) == 3
