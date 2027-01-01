# Tes untuk skrip tools/ yang logikanya sudah dibungkus main().
import os, sys, json, glob, datetime, importlib
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
TOOLS = os.path.join(ROOT, 'tools')
sys.path.insert(0, TOOLS)


def _snapshot():
    return {f: os.path.getmtime(f) for f in glob.glob(os.path.join(ROOT, '*')) if os.path.isfile(f)}


def test_impor_semua_skrip_tanpa_efek_samping(monkeypatch):
    """Mengimpor modul tools/ tidak boleh menjalankan skrip atau menulis file data di repo."""
    monkeypatch.setattr(sys, 'argv', ['pytest'])
    monkeypatch.delenv('TG_TOKEN', raising=False)
    monkeypatch.delenv('TG_CHAT', raising=False)
    before = _snapshot()
    gagal = []
    for f in sorted(glob.glob(os.path.join(TOOLS, '*.py'))):
        m = os.path.basename(f)[:-3]
        try:
            importlib.import_module(m)
        except SystemExit as e:
            gagal.append(f'{m}: SystemExit {e}')
        except Exception as e:
            gagal.append(f'{m}: {type(e).__name__} {e}')
    assert gagal == []
    assert _snapshot() == before, 'ada file di root repo yang berubah saat impor'


# --- surya_sgsf / surya_sgall ---
import surya_sgsf, surya_sgall


def test_sgsf_kolom_buang_total_dan_duplikat():
    h = ['no', 'TAP', 'SF', 'A', 'B', 'TOTAL X', 'A', 'GRAND TOTAL']
    assert surya_sgsf.kolom(h) == [(3, 'A'), (4, 'B')]


def test_sgsf_baris_per_tap_dan_unescape():
    h = ['no', 'TAP', 'SF', 'A', 'B']
    R = [h, ['1', 'BAGAN BATU', 'SF &amp; 1', '2', ''], ['1', 'LAIN', 'X', '1', '1']]
    rows = surya_sgsf.baris(R, surya_sgsf.kolom(h))
    assert rows['BAGAN BATU'] == [['SF & 1', [2, 0]]]
    assert rows['BAGAN SIAPI-API'] == [] and rows['UJUNG TANJUNG'] == []


def test_sgall_nama_kolom():
    assert surya_sgall.nm('REGULER SEGEL SEGEL') == ('Reguler', 'Segel')
    assert surya_sgall.nm('REGULER 30 HARI 10GB') == ('Reguler', '30 hari 10GB')
    assert surya_sgall.nm('BYU UNLIMITED 24 JAM X') == ('byU', 'UNLIMITED 24 JAM')
    assert surya_sgall.nm('SA SA SA 5GB') == ('SA', 'SA 5GB')
    assert surya_sgall.nm('LAIN') is None


def test_sgall_items_lewati_total_duplikat_dan_nol():
    h = ['no', 'TAP', 'REGULER SEGEL SEGEL', 'TOTAL A', 'REGULER SEGEL SEGEL', 'LAIN', 'BYU SEGEL BYU SEGEL']
    r = ['1', 'BB', '5', '9', '7', '3', '0']
    assert surya_sgall.items(h, r) == [['Reguler', 'Segel', 5]]


# --- cvm_csv / detail_outlet / surya_all ---
import cvm_csv, detail_outlet, surya_all


def test_cvm_tanggal_dari_nama_file():
    assert cvm_csv.tanggal('/x/Detail_Outlet_CVM_2026-11-28.csv') == 28
    assert cvm_csv.tanggal('cvm.csv') is None
    assert cvm_csv.n('-') == 0 and cvm_csv.n('12.0') == 12


def test_detail_outlet_titip_jual():
    r1 = ['111'] + ['0'] * 46 + ['1', '2', '3', '4', '5', '1,200']
    r2 = ['222'] + ['–'] * 52
    assert detail_outlet.titip([r1, r2]) == {'111': [1, 2, 3, 4, 5, 1200]}


def test_detail_outlet_program_pertahankan_outlet_lama():
    r = ['111'] + ['1'] * 52
    CV = {'g': ['CVM', 'Biometrik'], 'v': {'999': [[7, 7, 7], [8, 8, 8]]}}
    G, V = detail_outlet.program([r], CV)
    assert G == ['CVM', 'Super Seru', 'Comsak', 'Hot Promo', 'Biometrik', 'Renewal By.U']
    assert V['111'][0] == [1, 1, 1]
    assert V['999'] == [[7, 7, 7], [0, 0, 0], [0, 0, 0], [0, 0, 0], [8, 8, 8], [0, 0, 0]]


def test_surya_all_conv():
    c = surya_all.conv('BAA', {'t': [1, 2, 3, 4, 5, 6], 'r': [['Andi', 7, 8, 9, 10, 11, 12]]})
    assert c['tap'] == {'nm': 'BAGAN SIAPI-API', 'mtd': 1, 'm1': 2, 'full': 3, 'daily': 4, 'stok': 5, 'days': 6}
    assert c['rows'][0]['nm'] == 'Andi' and c['rows'][0]['days'] == 12


# --- site_pjp / tap_master / st_digipos / st_product ---
import site_pjp, tap_master, st_digipos, st_product


def test_site_override(tmp_path):
    f = tmp_path / 'ovr.txt'
    f.write_text('# komentar\n123 SITE9  # Toko\nbaris salah tiga kolom\n777 X\n')
    SI = {'123': ['S1', 'Kubu'], '456': ['S2', 'Pujud']}
    site_pjp.override(SI, str(f))
    assert SI == {'123': ['SITE9', 'Kubu'], '456': ['S2', 'Pujud']}


def test_site_override_file_asli_terbaca():
    # site_override.txt di repo: Pegasus Cellular & Riska Ponsel = UJT504
    SI = {'1201061183': ['LAMA', 'K'], '1201088043': ['LAMA', 'K']}
    site_pjp.override(SI)
    assert SI['1201061183'][0] == 'UJT504' and SI['1201088043'][0] == 'UJT504'


def test_tap_master_filter_pjp_dan_target():
    hdr = ['TAP', 'KET PJP', 'Outlet ID', 'Nama Outlet', 'No Rs', 'Hari', 'Nama Sf', 'Kecamatan', 'LOGIN CODE']
    R = [hdr,
         ['BAGAN SIAPI-API', 1, 101, ' Toko A ', '081', 'senin', 'tri kurnia', 'bangko', 'LC1'],
         ['BAGAN SIAPI-API', 0, 102, 'Toko B', '', 'senin', 'tri kurnia', 'bangko', None],
         ['BAGAN BATU', 1, 103, 'Toko C', '', 'senin', 'x', 'y', None]]
    out = tap_master.master(R)
    assert list(out) == ['BAA']
    assert out['BAA']['O'] == [['101', 'Toko A', '081', 'Senin', 'Tri Kurnia', 'Bangko', 0, 0, 0, 0]]
    assert out['BAA']['T'] == {'Tri Kurnia': [1, 0]} and out['BAA']['TS'] == {'Tri Kurnia': [1, 0]}
    assert out['BAA']['U'] == {'101': 'LC1'}


def test_st_digipos_fix_dan_n():
    assert st_digipos.fix('1200014168.0') == '1200014168'
    assert st_digipos.n('1,234') == 1234 and st_digipos.n('-') == 0 and st_digipos.n(None) == 0
    assert st_product.n(5.0) == 5 and st_product.n('x') == 0


# --- biometrik / pj_tap / surya_outlet / cekst_tap ---
import biometrik, pj_tap, surya_outlet, cekst_tap, outlet_bulan


def test_biometrik_hitung_trx():
    D = datetime.datetime
    base = [1, 0, 0, 0, 0, 0, 'SUKSES', 0, 'Outlet', '111', 0, 'Biometrik']
    rows = [base + [D(2026, 10, 5)], base + [D(2026, 10, 30)], base + [D(2026, 11, 3)], base + [D(2026, 11, 29)],
            base[:6] + ['GAGAL'] + base[7:] + [D(2026, 11, 3)], base + [D(2025, 11, 3)], base + [None]]
    assert dict(biometrik.hitung_trx(rows, 28)) == {'111': [2, 1, 1]}


def test_pj_tap_kategori():
    assert pj_tap.kat('Top 20 Outlet') == 'Top 20' and pj_tap.kat('Reguler') == 'Reguler'
    assert pj_tap.num('') == 0 and pj_tap.num('3.0') == 3


def test_surya_outlet_put_ganti_dan_sisip_cutoff():
    arr = [0] * 10 + [1, 2] + [3, 4]
    m10 = [9] * 10
    assert surya_outlet.put(arr, [5, 10], 10, m10, 7, 8, 2) == m10 + [1, 7] + [3, 8]
    assert surya_outlet.put(arr, [5, 10], 7, m10, 7, 8, 2) == m10 + [1, 7, 2] + [3, 8, 4]


def test_cekst_tap_expand():
    assert cekst_tap.expand([('2026-11-01', 'SF', 'P', '0001', '0003', 3)], 4) == [
        ('2026-11-01', '0001', 'P', 'SF'), ('2026-11-01', '0002', 'P', 'SF'), ('2026-11-01', '0003', 'P', 'SF')]


# --- mom_tap / surya_mom ---
import mom_tap, surya_mom


def test_mom_tap_conv_hitung_harian_dan_umur_stok():
    N = {'BAA': [['Andi', 150]]}
    c = mom_tap.conv('BAA', {'t': [100, 80, 300, 50], 'r': [[0, 60, 40, 20]]}, '20', N)
    assert c['tap'] == {'nm': 'BAGAN SIAPI-API', 'mtd': 100, 'm1': 80, 'full': 300, 'daily': 5, 'stok': 50, 'days': 10}
    assert c['rows'] == [{'nm': 'Andi', 'mtd': 60, 'm1': 40, 'full': 150, 'daily': 3, 'stok': 20, 'days': 7}]


def test_surya_mom_tabel_petugas():
    row = lambda nm, a='10': '\t'.join([nm, a, '8', '20', 'x', 'y', '2', '30', '5 hari'])
    L = ['judul', 'LOKASI (TAP / SF)\tMTD', row('BAGAN BATU', '1,234'), '---', row('Andi'), '', 'catatan tanpa tab']
    tap, rows = surya_mom.tabel_petugas(L)
    assert tap['nm'] == 'BAGAN BATU' and tap['mtd'] == 1234 and tap['days'] == 5
    assert [r['nm'] for r in rows] == ['Andi']


def test_surya_mom_n_strip():
    assert surya_mom.N('–') is None and surya_mom.N('1,000') == 1000


# --- cekst_terpakai_apply ---
import cekst_terpakai_apply as cta


def _ck(b, d):
    return {'G': {'VF NOV': {'sf': [{'n': 'A', 'd': d, 'p': [{'p': 'X', 'd': d, 'b': b}]}]}}}


def test_terpakai_pecah_rentang():
    CK = _ck(['0001-0005'], 5)
    rep = cta.terapkan(CK, {3})
    pr = CK['G']['VF NOV']['sf'][0]['p'][0]
    assert pr['b'] == ['0001-0002', '0004-0005'] and pr['d'] == 4
    assert rep == [('VF NOV', 'A', 'X', '0003')] and CK['G']['VF NOV']['tp'] == 1


def test_terpakai_ujung_rentang_dan_produk_habis():
    CK = _ck(['0001-0005'], 5)
    cta.terapkan(CK, {1, 5})
    assert CK['G']['VF NOV']['sf'][0]['p'][0]['b'] == ['0002-0004']
    CK = _ck(['0007'], 1)
    cta.terapkan(CK, {7})
    assert CK['G']['VF NOV']['sf'][0]['p'] == []


def test_terpakai_baca_file(tmp_path):
    f = tmp_path / 'tp.txt'
    f.write_text('# komentar\n100\n200-202  # rentang\n\n')
    assert cta.baca_tp(str(f)) == {100, 200, 201, 202}


# --- venice_edit / tgbot ---
import venice_edit, tgbot


def test_venice_hanya_file_kode(monkeypatch):
    monkeypatch.chdir(ROOT)
    fs = venice_edit.file_kode()
    assert 'digipos.html' in fs and 'ui.css' in fs and 'nav.js' in fs
    for x in ('sw.js', 'cekst-data.js', 'digipos-cvm.js', 'data-tap.js', 'penjualan-x.js', 'wl-tap.js'):
        assert x not in fs


def test_tgbot_pola_perintah():
    m = tgbot.CMD.match('mom pv 21')
    assert m.groups() == ('mom', 'pv', '21', None)
    assert tgbot.CMD.match('soh_sa_28_29').groups() == ('soh', 'sa', '28', '29')
    m = tgbot.LNK.match('link https://drive.google.com/file/d/abc data.xlsx')
    assert m.group(1).startswith('https://drive.google.com') and m.group(2) == 'data.xlsx'
    assert tgbot.QRY.match('/sn 123').group(1) == 'sn'


def test_tgbot_tanggal_caption():
    d, mo, iso = tgbot.tgl('19 Nov')
    assert (d, mo) == (19, 11) and iso.endswith('-11-19')


def test_tgbot_pemetaan_file_ke_skrip_dan_status():
    names = {i['n'] for i in json.load(open(os.path.join(ROOT, 'status.json')))['items']}
    for kunci, skrip, status in tgbot.RT:
        assert os.path.exists(os.path.join(TOOLS, skrip)), skrip
        for s in status:
            assert s in names, f'status "{s}" ({skrip}) tidak ada di status.json'
    for kunci, arg, status in tgbot.CSV:
        for s in status:
            assert s in names, f'status "{s}" ({kunci}) tidak ada di status.json'


# --- detail_outlet: export xlsx SURYA + pengaman ---
import openpyxl

HDR_DO = (['ID Outlet', 'Nama Outlet', 'Kecamatan', 'SF', 'TAP', 'Hari PJP', 'Kategori Outlet']
          + [f'{g} {c}' for g in ('ST SA', 'ST PV', 'CVM', 'Super Seru', 'Comsak', 'Hot Promo', 'Renewal BYU', 'Biometrik')
             for c in ('FM1', 'M1', 'MTD', 'Gap MoM', '%MoM')]
          + ['Titip Jual SA SIMPATI', 'Titip Jual SA BYU', 'Titip Jual SA ALL', 'Titip Jual PV REG', 'Titip Jual PV BYU', 'Titip Jual PV ALL'])


def _xlsx_do(tmp_path, rows, hdr=HDR_DO):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Detail Outlet'; ws.append(hdr)
    for r in rows: ws.append(r)
    wb.create_sheet('Outlet Non Digipos').append(['Outlet'])
    p = tmp_path / 'surya-detail-outlet-2026-11-29.xlsx'; wb.save(p); return str(p)


def test_detail_outlet_baca_xlsx_sama_dengan_format_json(tmp_path):
    assert len(HDR_DO) == 53 and HDR_DO[17] == 'CVM FM1' and HDR_DO[47] == 'Titip Jual SA SIMPATI'
    r = ['1201', 'Toko', 'Kubu', 'SF', 'BAGAN BATU', 'Senin', 'Reguler'] + [3] * 40 + [None, 0, 0, 1, 2, 3]
    r[11] = -12.5                                     # %MoM berupa desimal (tidak dibaca skrip)
    rows = detail_outlet.baca(_xlsx_do(tmp_path, [r]))
    assert rows[0][0] == '1201' and rows[0][17] == '3' and rows[0][11] == '-12.5' and rows[0][47] == '–' and len(rows[0]) == 53
    assert detail_outlet.titip(rows) == {'1201': [0, 0, 0, 1, 2, 3]}


def test_detail_outlet_tolak_format_berubah(tmp_path):
    bad = list(HDR_DO); bad[17] = 'CVM X'
    with pytest.raises(SystemExit):
        detail_outlet.baca(_xlsx_do(tmp_path, [], hdr=bad))


def test_detail_outlet_tahan_program_kosong_dan_tolak_data_sama():
    COL = detail_outlet.COL
    CV = {'g': [g for g, _ in COL], 'd': 27, 'v': {'1': [[5, 4, 3]] * 6}}
    r = ['1'] + ['0'] * 52
    for g, c in COL:
        if g != 'Renewal By.U': r[c], r[c + 1], r[c + 2] = '5', '4', '3'   # Renewal BYU kosong total
    G, V = detail_outlet.program([r], CV)
    tahan = detail_outlet.tahan_kosong([r], CV, V)
    assert tahan == ['Renewal By.U'] and V['1'][G.index('Renewal By.U')] == [5, 4, 3]
    assert detail_outlet.sama_dengan_lama(CV, V, tahan) is True      # MTD semua program sama = data SURYA belum bertambah
    r[19] = '9'; G, V = detail_outlet.program([r], CV); detail_outlet.tahan_kosong([r], CV, V)
    assert detail_outlet.sama_dengan_lama(CV, V, tahan) is False


# --- cekst_build: raw ST dibaca sekali (cache memori + pickle) ---
import cekst_build as cb
def test_raw_st_dibaca_sekali_dan_hasil_sama(tmp_path, monkeypatch):
    import tempfile
    monkeypatch.setattr(tempfile, 'tempdir', str(tmp_path))
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'detail'
    ws.append(['Laporan']); ws.append(['No', 'SN', 'Date', 'Tap', 'Outlet Name', 'Transaction Status'])
    ws.append([1, '000123', '2026-11-03 10:00:00', 'BAGAN BATU', 'Toko A', 'SUCCESS'])
    ws.append([2, '000124', '2026-11-04', 'KUBU', 'Toko B', 'FAILED'])
    ws.append([3, '000123', '2026-11-05', 'BAGAN SIAPI-API', 'Toko C', 'SUCCESS'])   # baris terakhir menang
    p = str(tmp_path / 'raw_st_pv.xlsx'); wb.save(p)
    cb._MEMO.clear()
    ST, mx = {}, {}
    cb.raw([p], {'123', '124', '999'}, ST, mx)
    assert ST == {'123': ['2026-11-05', 'BAGAN SIAPI-API', 'Toko C']} and mx == {p: '2026-11-05'}
    assert len(list(tmp_path.glob('cekst_raw_*.pkl'))) == 1
    cb._MEMO.clear()                                   # proses lain (cekst_tap) memakai pickle, bukan xlsx
    monkeypatch.setattr(cb, '_baca', lambda *a, **k: (_ for _ in ()).throw(AssertionError('xlsx dibaca ulang')))
    ST2 = {}; cb.raw([p], {'123'}, ST2, {})
    assert ST2 == {'123': ['2026-11-05', 'BAGAN SIAPI-API', 'Toko C']}


def test_tgbot_kenali_detail_outlet_xlsx():
    src = open(os.path.join(TOOLS, 'tgbot.py')).read()
    assert "'detail_outlet' in low" in src and "kind=='dm1'" in src and 'str(d-1)' in src


def test_calamine_sama_dengan_openpyxl(tmp_path):
    """Mesin baca cepat (python-calamine) harus memberi hasil identik dengan openpyxl, termasuk sel tanggal asli,
    SN berupa angka, status/sel kosong, dan dua blok kolom."""
    pytest.importorskip('python_calamine')
    import random
    random.seed(3)
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'detail'
    ws.append([None]); hdr = ['No', 'SN', 'Date', 'Tap', 'Outlet Name', 'Transaction Status']; ws.append(hdr + [None] + hdr)
    for k in range(400):
        sn = random.choice([901971320291 + k, str(901971320291 + k), f'{150000076533751 + k:016d}', None, ''])
        dt = random.choice([datetime.datetime(2026, 11, 1 + k % 28, 10, 5), datetime.date(2026, 10, 1 + k % 30), '2026-11-03 08:00:00', None])
        stt = random.choice(['SUCCESS', 'success ', 'FAILED', None, ''])
        ws.append([k, sn, dt, random.choice(['BAGAN BATU', None, 123]), random.choice(['Toko', None, 4567]), stt,
                   None, k, str(6200000000000000 + k), dt, 'UJUNG TANJUNG', 'X', stt])
    wb.create_sheet('kecil').append(['sn', 'date'])
    p = str(tmp_path / 'raw.xlsx'); wb.save(p)
    a, b = cb._baca(p, 'calamine'), cb._baca(p, 'openpyxl')
    assert a == b and len(b[0]) > 100


# --- xlsx_struktur: file baru yang belum dikenali bot ---
import xlsx_struktur


def test_struktur_ringkas_sheet_dan_judul(tmp_path):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Cuan PV'
    ws.append(['Judul program']); ws.append([]); ws.append(['ID Outlet', 'OA', 'trx'])
    for k in range(100): ws.append([1200014000 + k, 1, k])
    wb.create_sheet('Kosong')
    p = str(tmp_path / 'Program HQ.xlsx'); wb.save(p)
    t = xlsx_struktur.ringkas(p, baris=4)
    assert '== Sheet "Cuan PV": 103 baris × 3 kolom' in t and '3: ID Outlet | OA | trx' in t
    assert '1200014099' not in t                     # hanya baris teratas, bukan seluruh data
    assert '== Sheet "Kosong"' in t


def test_tgbot_file_baru_dicatat_bukan_ditolak():
    src = open(os.path.join(TOOLS, 'tgbot.py')).read()
    assert "kind='tools/xlsx_struktur.py',[],[],'unk'" in src and "inbox-struktur" in src


# --- klik_misi: file Program HQ Regional Sumbagteng ---
import klik_misi
def test_klik_misi_tanggal_dari_sel_date(tmp_path):
    wb = openpyxl.Workbook(); ws = wb.active
    ws.append([''] * 25 + ['Date', datetime.datetime(2026, 11, 27), 27]); ws.append(['id_outlet'])
    p = str(tmp_path / 'hq.xlsx'); wb.save(p)
    w = openpyxl.load_workbook(p, read_only=True, data_only=True)
    assert klik_misi.tanggal_sheet(w.active) == datetime.date(2026, 11, 27)
    assert ('Summary Dealing Misi Reguler', 'Dealing Misi byU') in klik_misi.SHEETS


def test_tgbot_program_hq_ke_klik_misi():
    src = open(os.path.join(TOOLS, 'tgbot.py')).read()
    assert "'program_hq' in low" in src and 'TANGGAL_DATA=' in src


# --- program_hq: Banjir Cuan / Sultan Sahabat / Cuan Renewal dari file Program HQ ---
import program_hq as ph


def _rows(rows):
    return iter([list(r) for r in rows])


def test_hq_banjir_cuan_baris_terbaru_dan_tanggal_maks():
    H = ['PROGRAM_CODE', 'PROGRAM_NAME', 'CHANNEL', 'PROGRAM_STATUS', 'TRX_DATE', 'PARTICIPANT_ID', 'AREA', 'REGIONAL', 'BRANCH',
         'CLUSTER_NAME', 'KABUPATEN', 'BASELINE', 'TOTAL_AMOUNT', 'TOTAL_TRX', 'GROWTH', 'STAR', 'ACHIEVEMENT']
    r = lambda i, d, a: ['G', 'Banjir Cuan Nov', 'DGP', 'AKTIF', d, i, '', '', '', '', '', 100, a, 5, 1.5, 0, 'IN PROGRESS']
    v, mx, nm = ph.banjir_cuan(_rows([H, r(111, '2026-11-20', 50), r(111, '2026-11-27', 90), r(999, '2026-11-28', 1)]), {'111'})
    assert v == {'111': [100, 90, 5, 1.5, 0, 'IN PROGRESS']} and mx == datetime.date(2026, 11, 28) and nm == 'Banjir Cuan Nov'


def test_hq_sultan_sahabat_kolom_dari_judul():
    top = [''] * 25 + ['Date', datetime.datetime(2026, 11, 27), 27]
    H = ['id_outlet'] + [''] * 18 + ['KANDIDAT MISI SULTAN', 'Target', 'PILIHAN PROGRAM', 'Target', 'Target Fix', 'Ach', 'Klik Misi', 'Ach', 'Runrate', 'Ket', 'Star']
    H[18] = 'PROGRAM_NAME'
    row = [111] + [''] * 17 + ['Sultan Sahabat', 'SAHABAT-1', 15000000, 'MISI', 15000000, 15000000, 9000000, 1, 0.6, 0.67, '50-99,9%', 0]
    v, mx, nm = ph.sultan_sahabat(_rows([top, H, row]), {'111'})
    assert v == {'111': ['SAHABAT-1', 15000000, 9000000, 1, 0.67, '50-99,9%', 0]} and mx == datetime.date(2026, 11, 27)


def test_hq_cuan_renewal_blok_per_outlet():
    top = [''] * 16 + ['PROGRAM_NAME', 'RENEWAL Cuan Digistar'] + [''] * 26 + ['judul', '', '', 'update', datetime.datetime(2026, 11, 28)]
    H = ['PROGRAM_CODE', 'TOTALREV', 'TOTALTRX'] + [''] * 19 + ['id_outlet', 'area', 'regional', 'branch', 'cluster', 'kabupaten', 'Rev', 'oa rev', 'Trx', 'Star Poin', 'trx CVM', 'oa cvm']
    row = ['RTP', 73000, 1] + [''] * 19 + [111, '', '', '', '', '', 591995, 1, 16, 15000, 10, 1]
    v, mx, nm = ph.cuan_renewal(_rows([top, H, row, ['RTP', 1, 1]]), {'111'})
    assert v == {'111': [591995, 1, 16, 15000, 10, 1]} and mx == datetime.date(2026, 11, 28) and nm == 'RENEWAL Cuan Digistar'


def test_tgbot_program_hq_jalankan_semua_program():
    src = open(os.path.join(TOOLS, 'tgbot.py')).read()
    assert "return proses_hq(nm,dst)" in src and "tools/program_hq.py" in src and 'def stat_tambah' in src


def test_tgbot_perintah_rv_redeem_vs_st():
    assert tgbot.RVC.match('rv 27').group(1) == '27' and tgbot.RVC.match('/redeem_21').group(1) == '21'
    assert not tgbot.RVC.match('rv') and not tgbot.RVC.match('mom pv 27')
    src = open(os.path.join(TOOLS, 'tgbot.py')).read()
    assert "'tools/rv_tap.py',['Redeem vs ST (branch)']" in src and '(?:rv|redeem)[\\s_]+\\d{1,2})\\s*$' in src


def test_outlet_bulan_ym_dan_info():
    assert outlet_bulan.ym_add('2026-11', 1) == '2026-12' and outlet_bulan.ym_add('2026-12', 1) == '2027-01' and outlet_bulan.ym_add('2026-02', -9) == '2025-05'
    h = ['ID Outlet', '2026-10', '2026-11', '2026-11 MoM 1-04', '2026-12']
    assert outlet_bulan.info(h) == ('2026-11', '2026-12', 4, 3)
    assert outlet_bulan.info(['2026-10 MoM 1-30'])[:3] == ('2026-10', '2026-11', 30)
    assert outlet_bulan.info(['2026-10']) is None


def test_outlet_bulan_load_pilih_baris_asal_bukan_infiltrasi(tmp_path):
    ms = [outlet_bulan.ym_add('2026-11', i - 9) for i in range(10)]
    h = ['ID Outlet', 'TAP'] + ms + ['2026-11 MoM 1-04', '2026-12']
    asal = ['1', 'BAGAN BATU'] + ['5'] * 10 + ['3', '0']
    inf = ['1', 'INFILTRASI ROHIL'] + ['0'] * 10 + ['0', '7']
    for urut in ([asal, inf], [inf, asal]):
        f = tmp_path / 'x.csv'
        f.write_text('\n'.join(','.join(r) for r in [h] + urut), encoding='utf-8')
        c, cur, m0, hh, M = outlet_bulan.load(str(f))
        assert (c, cur, m0) == (4, '2026-12', '2026-02') and M['1'][0] == [5] * 10 and M['1'][1:3] == (3, 0) and M['1'][4] is True


def test_validasi_st_urutan(tmp_path, monkeypatch):
    import datetime, json, sys
    sys.path.insert(0, 'tools')
    import validasi_st as V
    monkeypatch.setattr(V, 'DIR', str(tmp_path))
    row = ['', 'x', '', '', 'BBT', '', 5, 0, 0, 5]
    (tmp_path / '2026-12-17.json').write_text(json.dumps({'t': 0, 'rows': [row], 'sn': {'x': []}}))
    u = V.urutan(datetime.date(2026, 12, 30), 10**9)
    assert u[0] == '2026-12-30' and u.index('2026-12-17') < u.index('2026-10-01') and '2026-09-30' not in u


def test_outlet_bulan_penuh():
    import sys
    sys.path.insert(0, 'tools')
    import outlet_bulan as O
    h = ['ID Outlet', '2026-11', '2026-12']
    assert O.info_penuh(h, '/x/Detail_Outlet_PV_2026-12-31.csv') == ('2026-11', '2026-12', 31, 1)
    assert O.info_penuh(h, '/x/Detail_Outlet_PV_2026-12-30.csv') is None
    assert O.info_penuh(h, '/x/NGRS_2026_TRX.csv') is None
