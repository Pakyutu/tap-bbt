# Tes logika data (cekst_build), cek sebelum deploy (cek_deploy), dan aturan CLAUDE.md.
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import cekst_build as cb
import cek_deploy as cd

APP = ['digipos.html', 'ui.css']


def test_build_hitung_drop_dan_st():
    rows = [
        ('2026-11-01', '1001', '10GB 30H', 'Rinaldi A'),
        ('2026-11-01', '1002', '10GB 30H', 'Rinaldi A'),
        ('2026-11-02', '1003', '10GB 30H', 'Rinaldi A'),
    ]
    ST = {'1001': ('2026-11-03 10:00', 'BAGAN BATU')}
    r = cb.build(rows, ST)
    sf = r['sf'][0]
    assert sf['n'] == 'Rinaldi A' and sf['d'] == 3 and sf['s'] == 1
    assert sf['p'][0]['b'] == ['1002-1003']  # SN belum ST, rentang digabung
    assert r['tgl'] == [['2026-11-01', 2, 1], ['2026-11-02', 1, 0]]


def test_build_tanpa_sf_diurutkan_terakhir():
    # nama SF sudah dipetakan sfn() sebelum masuk build()
    rows = [('2026-11-01', '1', 'X', '(tanpa SF)'), ('2026-11-01', '2', 'X', 'Lainnya: X'), ('2026-11-01', '3', 'X', 'Budi')]
    names = [o['n'] for o in cb.build(rows, {})['sf']]
    assert names == ['Budi', '(tanpa SF)', 'Lainnya: X']


def test_comp_pisah_rentang_tidak_berurutan():
    assert cb.comp(['0001', '0002', '0004', '0005', '0006']) == ['0001-0002', '0004-0006']


def test_dm_gabung_rentang_tanggal_sama():
    L = {'G': [('2026-11-01', '0010'), ('2026-11-01', '0011'), ('2026-11-02', '0012')]}
    assert cb.dm(L) == {'G': [[10, 11, '2026-11-01'], [12, 12, '2026-11-02']]}


def test_drop_tp_buang_sn_terpakai():
    # 901971320291 ada di tools/cekst_terpakai.txt -> harus dibuang
    L = {'G': [('2026-11-01', '901971320291'), ('2026-11-01', '901971320292')]}
    tpn = cb.drop_tp(L)
    assert tpn == {'G': 1}
    assert L['G'] == [('2026-11-01', '901971320292')]


def test_cek_deploy_minta_v_naik_saat_app_berubah():
    p = cd.cek(['digipos.html'], 277, 277, False, json.dumps({'items': []}))
    assert any('V belum dinaikkan' in x for x in p)
    assert cd.cek(['digipos.html'], 277, 278, False, json.dumps({'items': []})) == []


def test_cek_deploy_data_wajib_update_status():
    st = json.dumps({'items': [{'g': 'DIGIPOS', 'n': 'Klik Misi', 'd': '2026-11-27'}]})
    p = cd.cek(['digipos-cvm.js'], 1, 2, False, st)
    assert any('status.json' in x for x in p)
    assert cd.cek(['digipos-cvm.js'], 1, 2, True, st) == []


def test_cek_deploy_abaikan_tools_dan_tests():
    assert cd.cek(['tools/cek_deploy.py', 'tests/test_logika.py'], 1, 1, False,
                  json.dumps({'items': []})) == []


def test_cek_deploy_format_status():
    bad = json.dumps({'items': [{'g': 'DIGIPOS', 'n': 'X', 'd': '27/11/2026'}]})
    assert any('format tanggal' in x for x in cd.cek([], 1, 1, False, bad))
    assert any('tidak valid' in x for x in cd.cek([], 1, 1, False, '{'))


# --- rv_tap ---
import rv_tap as rt


def test_rv_tap_n_angka_paste():
    assert rt.n('12.5%') == 12.5
    assert rt.n('-') == 0.0
    assert rt.n('') == 0.0
    assert rt.n('1,234') == 1234.0


def test_rv_tap_pack_memetakan_kolom():
    row = ['TAP X'] + [str(i) for i in range(1, 34)]  # kolom ke-i berisi i
    src = {'TAP X': row}
    p = rt.pack(src, ['TAP X'])
    assert p['B'] == [['TAP X', 14.0, 15.0, 17.0, 18.0, 19.0, 21.0, 22.0]]
    assert p['S'] == [['TAP X', 23.0, 24.0, 26.0, 27.0]]
    assert p['U'] == [['TAP X', 28.0, 29.0, 31.0, 32.0]]


# --- rv_varian, mom_all, mx_tap ---
import rv_varian as rvv
import mom_all as mom
import mx_tap as mx


def test_rv_varian_n_format_koma_dan_titik():
    assert rvv.n('12,5%') == 12.5          # koma desimal
    assert rvv.n('1.234,5%') == 1234.5    # titik ribuan + koma desimal
    assert rvv.n('1,234') == 1234.0       # koma ribuan
    assert rvv.n('-') == 0.0


def test_mom_days_dan_n():
    assert mom.N('1,234 orang') == 1234
    assert mom.N('–') == 0
    assert mom.days('5 hari') == 5
    assert mom.days('-') is None


def test_mx_num_dan_petugas():
    assert mx.num('1,200') == 1200
    assert mx.num('-') == 0
    tb = [['hdr'], ['Andi', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'x', '12'], ['TOTAL', '0']]
    assert mx.petugas(tb) == {'Andi': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]}


# --- sgf_tap, soh_tap, surya_soh, extra_dealing, sultan_so, cuan_pv ---
import surya_soh as ss
import extra_dealing as ed
import sultan_so as sso
import cuan_pv as cp


def test_surya_soh_baca_paste_dan_sisa_hk():
    txt = 'sisa hari kerja (7 hari)\nX\tBAGAN BATU\tx\t5 hari\t1\t2\t3\t4\t5\tSTOCK OK\n'
    sisa, rows = ss.baca(txt, 'PV')
    assert sisa == 7
    assert rows == [['X', 5, 1, 2, 3, 4, 5, 'OK']]


def test_extra_dealing_n():
    assert ed.n(12) == 12 and ed.n(12.5) == 12
    assert ed.n('abc') == 0 and ed.n(None) == 0


def test_sultan_so_n():
    assert sso.n(3) == 3 and sso.n(None) == 0 and sso.n('x') == 0


def test_cuan_pv_n():
    assert cp.n(7.0) == 7.0 and cp.n('x') == 0


def test_cek_deploy_kode_tampilan_bukan_data():
    # digipos-bio.js / digipos-nav.js = kode tab, tidak mewajibkan update status.json
    assert not cd.is_data('digipos-bio.js') and not cd.is_data('digipos-nav.js')
    assert cd.is_data('digipos-cvm.js') and cd.is_data('data-tap-pj.js') and cd.is_data('cekst-data.js')
    assert cd.cek(['digipos-bio.js'], 277, 278, False, json.dumps({'items': []})) == []


def test_cek_deploy_dotfile_bukan_app():
    assert not cd.is_app('.gitignore') and not cd.is_app('.github/workflows/tes.yml')
