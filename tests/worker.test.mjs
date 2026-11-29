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

// KV palsu berbasis Map untuk menguji rute push.
function kvPalsu() {
  const m = new Map();
  return {
    m,
    get: async (k, t) => (m.has(k) ? (t === 'json' ? JSON.parse(m.get(k)) : m.get(k)) : null),
    put: async (k, v) => { m.set(k, typeof v === 'string' ? v : JSON.stringify(v)); },
    delete: async (k) => { m.delete(k); },
    list: async ({ prefix }) => ({ keys: [...m.keys()].filter((k) => k.startsWith(prefix)).map((name) => ({ name })) }),
  };
}

test('GET /vapid membuat kunci sekali lalu selalu sama', async () => {
  const e = { ...env, PUSH: kvPalsu() };
  const a = await (await worker.fetch(new Request('https://w.test/vapid'), e)).text();
  const b = await (await worker.fetch(new Request('https://w.test/vapid'), e)).text();
  assert.ok(a.length > 20);
  assert.equal(a, b);
  assert.ok(e.PUSH.m.has('vapid'));
});

test('POST /sub menyimpan langganan https dan menolak endpoint non-https', async () => {
  const e = { ...env, PUSH: kvPalsu() };
  const ok = await worker.fetch(new Request('https://w.test/sub', {
    method: 'POST', body: JSON.stringify({ endpoint: 'https://push.example/abc' }),
  }), e);
  assert.equal(ok.status, 200);
  assert.equal([...e.PUSH.m.keys()].filter((k) => k.startsWith('s:')).length, 1);
  const bad = await worker.fetch(new Request('https://w.test/sub', {
    method: 'POST', body: JSON.stringify({ endpoint: 'http://push.example/abc' }),
  }), e);
  assert.equal(bad.status, 400);
});

test('rute push tanpa KV PUSH mengembalikan 500', async () => {
  const r = await worker.fetch(new Request('https://w.test/vapid'), env);
  assert.equal(r.status, 500);
});
