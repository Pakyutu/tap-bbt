#!/usr/bin/env python3
# Cek sebelum deploy/push (sesuai CLAUDE.md):
#  1. Ada file aplikasi yang berubah -> versi cache V di sw.js harus dinaikkan.
#  2. Ada file data yang berubah -> status.json harus ikut berubah (tanggal Status data).
#  3. status.json valid dan setiap item punya g, n, d (d = YYYY-MM-DD).
#  4. Semua .js yang berubah lolos `node --check`.
# Pakai: python3 tools/cek_deploy.py [base]   (base default: origin/main)
import sys, re, json, subprocess, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
IGNORE_DIR = ('tools/', 'tests/', 'worker/', '.github/', 'validasi/')  # validasi/: data robot, dimuat langsung dari server
NON_APP = {'sw.js', 'status.json', 'CLAUDE.md', 'README.md'}
# File data yang ditulis skrip tools/ (bukan kode tampilan seperti digipos-bio.js / digipos-nav.js).
DATA_FILES = {'report-action-data.js', 'ngrs-data.js', 'penjualan-fund.js', 'cekst-data.js', 'cekst-sn.js', 'wl-tap.js', 'penjualan-x.js', 'digipos-cuan.js', 'digipos-cvm.js',
              'digipos-site.js', 'digipos-sso.js', 'digipos-tj.js', 'digipos-x.js', 'digipos-xd.js',
              'digipos-hq.js', 'digipos-pfso.js'}


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True).stdout


def v_of(sw_text):
    m = re.search(r'const V = "tap-bbt-v(\d+)"', sw_text or '')
    return int(m.group(1)) if m else None


def is_app(path):
    return not path.startswith(IGNORE_DIR) and path not in NON_APP and not path.endswith('.md') and not path.startswith('.')


def is_data(path):
    return '/' not in path and (path in DATA_FILES or path.startswith('data-'))


def cek(changed, base_v, cur_v, status_changed, status_text):
    """Kembalikan daftar masalah (kosong = lolos)."""
    problems = []
    if any(is_app(p) for p in changed) and cur_v is not None and base_v is not None and cur_v <= base_v:
        problems.append(f'sw.js: V belum dinaikkan (masih v{cur_v}, base v{base_v})')
    if any(is_data(p) for p in changed) and not status_changed:
        problems.append('status.json: file data berubah tapi tanggal Status data belum diperbarui')
    try:
        items = json.loads(status_text)['items']
        for it in items:
            if not all(k in it for k in ('g', 'n', 'd')):
                problems.append(f'status.json: item tanpa g/n/d: {it}')
            elif not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(it['d'])):
                problems.append(f'status.json: format tanggal salah di "{it["n"]}": {it["d"]}')
    except (ValueError, KeyError, TypeError) as e:
        problems.append(f'status.json tidak valid: {e}')
    return problems


def main(base='origin/main'):
    changed = [p for p in git('diff', '--name-only', base).split('\n') if p]
    cur_sw = open(os.path.join(ROOT, 'sw.js')).read()
    base_sw = git('show', f'{base}:sw.js')
    status_text = open(os.path.join(ROOT, 'status.json')).read()
    problems = cek(changed, v_of(base_sw), v_of(cur_sw), 'status.json' in changed, status_text)
    for p in changed:
        if p.endswith('.js') and not p.startswith(('tests/', 'worker/')):
            if not os.path.exists(os.path.join(ROOT, p)):continue  # file dihapus
            r = subprocess.run(['node', '--check', os.path.join(ROOT, p)], capture_output=True, text=True)
            if r.returncode != 0:
                problems.append(f'sintaks JS salah: {p}\n{r.stderr.strip()[:300]}')
    if problems:
        print('GAGAL:'); [print(' -', p) for p in problems]
        return 1
    print(f'OK: {len(changed)} file berubah, lolos semua cek.')
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
