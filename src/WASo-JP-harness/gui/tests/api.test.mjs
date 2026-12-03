// api.js の request（docs/society/design-tests.md「管理 GUI の JavaScript の試験」）。
import test from 'node:test';
import assert from 'node:assert/strict';
import { request } from '../modules/api.js';

function respond(status, body) {
  globalThis.fetch = async () => ({ ok: status < 400, status, text: async () => JSON.stringify(body) });
}

test('403 は forbidden の印を持つ Error になる', async () => {
  respond(403, { error: '人間の鍵がない' });
  await assert.rejects(request('POST', '/api/grant', {}), (err) => err.forbidden === true && err.message === '人間の鍵がない');
});

test('400 は理由を持つ Error になる', async () => {
  respond(400, { error: 'メインエージェントは停止できない' });
  await assert.rejects(request('POST', '/api/agent/o/stop', {}),
    (err) => !err.forbidden && err.status === 400 && err.message.includes('メインエージェント'));
});

test('200 は本体の JSON を返す', async () => {
  respond(200, { ok: true });
  assert.deepEqual(await request('GET', '/api/state'), { ok: true });
});
