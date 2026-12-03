// model.js の normalizeState と answerState（docs/society/design-tests.md「管理 GUI の JavaScript の試験」）。
import test from 'node:test';
import assert from 'node:assert/strict';
import { normalizeState, answerState } from '../modules/model.js';

test('欠けた項目は、空の列か 0 になる', () => {
  const s = normalizeState({ launches: [{ id: 1 }], write_count: 7, boot: 3 });
  assert.deepEqual(s.launches, [{ id: 1 }]);
  assert.deepEqual(s.rebuttals, []);
  assert.equal(s.write_count, 7);
  assert.equal(s.boot, 3);
  assert.equal(normalizeState(null).server_starts, 0);
  assert.equal(normalizeState(undefined).trial, null);
});

test('ans(m_q) は、回答済み、未回答、回答待ちを返す', () => {
  const mq = { id: 10, rcv: 'ライター-1' };
  const agents = [{ name: 'ライター-1', state: '作業中' }];
  assert.equal(answerState(mq, [{ reply: 10, state: '送信済み' }], agents), '回答済み');
  assert.equal(answerState(mq, [{ reply: 10, state: '検閲中' }], agents), '回答待ち');
  assert.equal(answerState(mq, [], [{ name: 'ライター-1', state: '停止' }]), '未回答');
  assert.equal(answerState(mq, [], [{ name: 'ライター-1', state: '終了' }]), '未回答');
});
