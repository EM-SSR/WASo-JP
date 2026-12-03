// machines.js の状態と辺（docs/society/design-tests.md「管理 GUI の JavaScript の試験」）。
import test from 'node:test';
import assert from 'node:assert/strict';
import { MACHINES, edgeCounts, outside, stateCounts } from '../modules/machines.js';

// state-machine.md「状態機械ごとの状態」の状態。改訂済み、強いルール、rejected、judged は、決定 73 と canary.md で加えた値である
const DEFINED = {
  agent: ['起動', '作業中', '検閲待ち', '停止', '終了'],
  msg: ['下書き', '強いルールで差戻し', '検閲中', '差戻し', '送信済み', '確認待ち', '取下げ', '改訂済み'],
  task: ['未着手', '作業中', '完了', '取下げ'],
  review: ['検閲中', '強いルールで差戻し', '対応中', '確認待ち', '完了', '取下げ', '強いルール'],
  job: ['ready', 'launched', 'done', 'missed', 'cancelled'],
  rebut: ['ready', 'launched', 'done', 'cancelled', 'judged'],
  ctx: ['draft', 'sent', 'rejected'],
};

test('全ての辺の両端は、状態の列か ⊥ である', () => {
  for (const [name, m] of Object.entries(MACHINES)) {
    for (const [a, b] of m.edges) {
      assert.ok(a === null || m.states.includes(a), `${name}: ${a}`);
      assert.ok(m.states.includes(b), `${name}: ${b}`);
    }
  }
});

test('state-machine.md の全ての状態が、状態の列にある', () => {
  for (const [name, states] of Object.entries(DEFINED)) {
    for (const s of states) assert.ok(MACHINES[name].states.includes(s), `${name}: ${s}`);
  }
});

test('版の遷移は draft → draft にまとめ、定義の外の辺と状態を見付ける', () => {
  const counts = [
    { machine: 'ctx', from_state: '版 0', to_state: '版 1', n: 2 },
    { machine: 'ctx', from_state: '版 1', to_state: '版 2', n: 1 },
    { machine: 'task', from_state: '完了', to_state: '作業中', n: 1 },
  ];
  assert.equal(edgeCounts('ctx', counts).get('draft→draft'), 3);
  const extra = outside('task', counts, [{ state: '保留' }]);
  assert.deepEqual(extra, { edges: ['完了→作業中'], states: ['保留'] });
  assert.equal(stateCounts('task', [{ state: '保留' }, { state: '完了' }]).get('保留'), 1);
});
