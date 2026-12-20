import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import ngrs_data as nd

def test_baris_bbt_dan_tap_lain():
    bbt = [{'id': 1, 'nm': 'A', 'rs': '628111', 'kat': 'Top 20', 'v': list(range(10)) + [5, 6, 7, 1, 2, 3]}]
    r = nd.baris(bbt, [10, 16, 17])
    assert r[0][3] == 7 and r[0][4] == 3 and r[0][5:15] == list(range(10)) and r[0][15] == '628111'
    baa = [{'id': 2, 'nm': 'B', 'kat': 'Reguler', 'v': list(range(10)) + [8, 9]}]
    r = nd.baris(baa, [17])
    assert r[0][3] == 8 and r[0][4] == 9

def test_data_nyata_konsisten():
    d = nd.hitung(open(os.path.join(nd.R, 'penjualan.html'), encoding='utf-8').read(), open(os.path.join(nd.R, 'data-tap-pj.js'), encoding='utf-8').read())
    assert set(d['T']) == {'BBT', 'BAA', 'UJT'} and all(len(v) > 100 for v in d['T'].values())
