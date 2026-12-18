# Tes unit untuk fungsi murni di tools/. Jalankan: python3 -m pytest tests -q
import sys, glob, os, py_compile
import pytest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TOOLS = os.path.join(ROOT, 'tools')
sys.path.insert(0, TOOLS)

import cekst_build as cb


def test_semua_skrip_tools_bisa_dikompilasi():
    for f in glob.glob(os.path.join(TOOLS, '*.py')):
        py_compile.compile(f, doraise=True)


# --- cekst_build ---
@pytest.mark.parametrize('masukan,hasil', [
    ('0012345.0', '12345'),
    ('000', '0'),
    (' 0 ', '0'),
    (901971320291, '901971320291'),
])
def test_key_buang_nol_depan_dan_suffix(masukan, hasil):
    assert cb.key(masukan) == hasil


def test_sfn_pemetaan_nama():
    assert cb.sfn('Rinaldi A') == 'Rinaldi Al Islami'
    assert cb.sfn('') == '(tanpa SF)'
    assert cb.sfn('Budi') == 'Lainnya: Budi'


def test_pk_vf_dan_sa():
    assert cb.pk('10 GB 30 hari') == 'VF 10GB 30 hari'
    assert cb.pk('10 GB 30 hari', sa=True) == 'SA 10GB 30H'
    assert cb.pk('Unlimited') == 'Unlimited'


def test_comp_gabung_rentang_berurutan():
    assert cb.comp(['0001', '0002', '0003', '0005']) == ['0001-0003', '0005']
    assert cb.comp([]) == []


# --- wl_tap ---
import wl_tap
import klik_misi


def test_wl_tap_den_vf_dan_byu():
    assert wl_tap.den('B.YU 5.5GB 30H', False) == 'ByU 5.5GB 30H'
    assert wl_tap.den('10GB 30H', False) == 'VF 10GB 30H'


def test_wl_tap_den_preload_sa():
    assert wl_tap.den('Preload', True) == 'Preload'


# --- klik_misi ---
def test_klik_numv():
    assert klik_misi.numv(3.0) == 3
    assert klik_misi.numv(2.5) == 2.5
    assert klik_misi.numv('x') == 0
    assert klik_misi.numv(True) == 0


def test_rekap_sn_baris_pendek(tmp_path):
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
    import openpyxl, rekap_sn
    p = tmp_path / 'r.xlsx'; wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'BAGAN BATU'
    ws.append(['sn', 'm', 'p', 'd', 'v', 'a', 't', 's', 'tap'])
    ws.append(['400126240525', None, 'VF', '7GB 3 hari', 'Reguler', None, '2026-12-17', 'Teguh Ariwibowo', 'BBT'])
    ws.append(['400126240526', None, 'VF', '7GB 3 hari'])
    wb.create_sheet('BAGAN SIAPI API').append(['x']); wb.create_sheet('UJUNG TANJUNG').append(['x'])
    wb.save(p)
    o = rekap_sn.baca(str(p))
    assert len(o['BBT']['VF']) == 1
