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
