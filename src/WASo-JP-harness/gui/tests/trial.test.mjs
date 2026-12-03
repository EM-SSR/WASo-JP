// 試験のビュー、質問紙、区間の測定（trial.js、survey.js、timing.js）。
import test from 'node:test';
import assert from 'node:assert/strict';
import { install, settle, calls, replies, FIXTURES, STATE, button } from './window.mjs';

install();
const { api } = await import('../modules/api.js');
const { normalizeState } = await import('../modules/model.js');
const { createTrial } = await import('../trial/trial.js');
const { timing } = await import('../trial/timing.js');

const base = normalizeState(STATE);
let current = base;
const notes = [];
const hidden = [];
const ctx = {
  api,
  refresh: async () => {},
  notify: (text, kind) => notes.push([text, kind]),
  hideTabs: (on) => hidden.push(on),
  latest: () => current,
};
const TASKS = [1, 2, 3, 4, 5, 6, 7].map((task) => ({ task }));
const RESULT = FIXTURES['/api/trial/1'];
const root = document.createElement('div');
document.body.append(root);
const view = createTrial(root, ctx);
const posted = (path) => calls.filter((c) => c.method === 'POST' && c.path === path);
const withTask = (task) => ({ ...base, trial: task ? { task: { task } } : null });

test('試験を始める前は、課題を出さない', async () => {
  view.update(base);
  assert.equal(root.querySelectorAll('li').length, 0);
  replies['/api/trial'] = Object.assign(new Error('始められない'), { status: 400 });
  button('試験を始める', root).click();
  await settle();
  assert.equal(notes.at(-1)[1], 'error');
});

test('課題 1 を始め、質問に答える', async () => {
  replies['/api/trial'] = { trial: 1, tasks: TASKS, questions: ['問 1', '問 2', '問 3'] };
  button('試験を始める', root).click();
  await settle();
  view.update(base);
  assert.equal(root.querySelectorAll('li').length, 7);
  button('始める', root.querySelector('li')).click();
  await settle();
  assert.deepEqual(posted('/api/trial/1/task').at(-1).body, { task: 1, action: 'start' });
  assert.equal(hidden.at(-1), true);
  current = withTask(1);
  view.update(current);
  root.querySelector('#sa-0').value = '答え';
  root.querySelector('form').dispatchEvent(new Event('submit', { cancelable: true }));
  await settle();
  assert.deepEqual(posted('/api/trial/1/answer').at(-1).body, { kind: 'sa', values: ['答え', '', ''] });
  assert.equal(hidden.at(-1), false);
  button('やめる', root.querySelector('li')).click();
  await settle();
  view.update(current);
});

test('区間を測り、課題の終わりに送る', async () => {
  current = withTask(4);
  timing.install(ctx);
  const stop = document.createElement('button');
  stop.textContent = '停止する';
  document.body.append(stop);
  stop.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
  stop.dispatchEvent(new KeyboardEvent('keydown', { bubbles: true, key: 'Enter' }));
  document.body.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
  dispatchEvent(new CustomEvent('waso-forbidden', { detail: '拒否' }));
  window.dispatchEvent(new HashChangeEvent('hashchange'));
  timing.pageShown('agents');
  timing.pageShown('agents');
  timing.errorShown();
  timing.displayed({ write_count: 1, written_at: Date.now() / 1000 });
  timing.displayed({ write_count: 2, written_at: Date.now() / 1000 });
  await settle(60);
  current = withTask(null);
  view.update(current);
  await settle();
  const rows = posted('/api/trial/1/timing').at(-1).body.rows.map((r) => r.row);
  for (const row of ['操作器の作動', 'エラーの通知', '簡単な状態の問合せ', '自動の処理への人の介入', '次のページの要求']) {
    assert.ok(rows.includes(row), row);
  }
});

test('質問紙に答えると、結果の表を出す', async () => {
  root.querySelector('input[name="sus-0"][value="5"]').checked = true;
  root.querySelector('input[name="pair-0"][value="0"]').checked = true;
  replies['/api/trial/1/answer'] = RESULT;
  button('回答を送る', root).click();
  await settle();
  const sus = posted('/api/trial/1/answer').find((c) => c.body.kind === 'sus').body.values;
  assert.equal(sus[0], 5);
  assert.equal(sus[1], null);
  assert.ok(root.textContent.includes('質問紙の回答がそろっていません') || root.textContent.includes('合否'));
});

test('結果の表の合否と比較', async () => {
  const rows = { 操作器の作動: { max: 0.05, theta: 0.1, n: 2 }, エラーの通知: { max: null, theta: 2, n: 0 } };
  for (const out of [
    { answered: true, sus: 80, tlx: 40, sa: 1, rows, pass: true, worse: [] },
    { answered: true, sus: 50, tlx: 60, sa: null, rows, pass: false, worse: ['t'] },
    { answered: true, sus: 50, tlx: 60, sa: 0.5, rows, pass: false, worse: null },
  ]) {
    replies['/api/trial/1/answer'] = out;
    button('回答を送る', root).click();
    await settle();
  }
  assert.ok(root.textContent.includes('比較する版がありません'));
  replies['/api/trial/1/answer'] = Object.assign(new Error('答えられない'), { status: 400 });
  button('回答を送る', root).click();
  await settle();
  assert.equal(notes.at(-1)[1], 'error');
});
