# tap-bbt

Dashboard statis (HTML + JS) untuk Cluster Rohil: Digipos, Penjualan, Cek WL vs ST, dan Kalkulator. Data dihasilkan oleh skrip Python di `tools/` dari file Excel/CSV, lalu disimpan sebagai file JS/JSON di root.

## Struktur

- `*.html`, `ui.css`, `nav.js`, `tabgroup.js`: halaman dan tampilan.
- `data-*.js`, `digipos-*.js`, `cekst-data.js`, `wl-tap.js`: data hasil skrip (jangan diedit manual).
- `status.json`: tanggal "Status data" di menu utama.
- `sw.js`: service worker. Versi cache `V` harus dinaikkan setiap deploy.
- `tools/`: skrip pengolah data. Alur tiap data ada di `CLAUDE.md`.
- `worker/tg-worker.js`: Cloudflare Worker. Menerima webhook Telegram dan memicu GitHub Actions.
- `.github/workflows/tgbot.yml`: bot update data (dipicu Worker).
- `tests/`: tes pytest untuk `tools/` dan tes Node untuk Worker.

## Menjalankan tes

```
python3 -m pytest tests -q
node --test tests/worker.test.mjs
```

## Sebelum push/deploy

```
python3 tools/cek_deploy.py          # dibanding origin/main
```

Skrip ini memeriksa: `V` di `sw.js` sudah naik kalau aplikasi berubah, `status.json` ikut diperbarui kalau data berubah, format tanggal `status.json`, dan sintaks JS.

## Update data

- Lewat bot Telegram: kirim file ke bot. Worker memicu `tgbot.yml`, lalu hasilnya di-commit ke branch default.
- Manual: jalankan skrip yang sesuai di `CLAUDE.md`, lalu `python3 tools/cek_deploy.py`, lalu commit.

## Catatan

- Workflow bot selalu berjalan dari branch default karena `repository_dispatch` tidak mendukung `ref`.
- Dependensi bot ada di `tools/requirements-bot.txt`.
