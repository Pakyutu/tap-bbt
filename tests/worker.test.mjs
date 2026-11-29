// Tes Worker Telegram (worker/tg-worker.js). Jalankan: node --test tests/worker.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
// File worker memakai `export default`, jadi disalin ke .mjs di folder sementara agar bisa diimpor.
const dir = mkdtempSync(join(tmpdir(), 'tgworker-'));
const file = join(dir, 'worker.mjs');
writeFileSync(file, readFileSync(join(here, '..', 'worker', 'tg-worker.js'), 'utf8'));
const { default: worker } = await import(pathToFileURL(file).href);

const env = { HOOK_SECRET: 'rahasia', TG_CHAT: '111', TG_TOKEN: 'x', GH_TOKEN: 'y' };

test('OPTIONS mengembalikan header CORS', async () => {
  const r = await worker.fetch(new Request('https://w.test/sub', { method: 'OPTIONS' }), env);
  assert.equal(r.status, 200);
  assert.match(r.headers.get('access-control-allow-methods'), /POST/);
});

test('GET ke path lain dijawab ok', async () => {
  const r = await worker.fetch(new Request('https://w.test/', { method: 'GET' }), env);
  assert.equal(await r.text(), 'ok');
});

test('POST webhook tanpa secret ditolak 403', async () => {
  const r = await worker.fetch(new Request('https://w.test/', { method: 'POST', body: '{}' }), env);
  assert.equal(r.status, 403);
});

test('POST webhook dengan secret salah ditolak 403', async () => {
  const r = await worker.fetch(new Request('https://w.test/', {
    method: 'POST', body: '{}', headers: { 'X-Telegram-Bot-Api-Secret-Token': 'salah' },
  }), env);
  assert.equal(r.status, 403);
});
