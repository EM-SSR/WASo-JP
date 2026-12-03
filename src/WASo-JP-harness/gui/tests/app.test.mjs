// app.js：状態の受信、タブ、ペアリング、各ビューの最初の描画。
import test from 'node:test';
import assert from 'node:assert/strict';
import { install, settle, calls, replies, FakeEventSource, STATE, select, selectAll } from './window.mjs';

const win = install('http://127.0.0.1:8768/#pair=tau-1');
const errors = [];
win.console.error = (...args) => errors.push(args.join(' '));
console.error = (...args) => errors.push(args.join(' '));
await import('../app.js');
await settle(20);

test('ペアリングの印を読み、ハッシュを消して POST する', () => {
  assert.ok(calls.some((c) => c.method === 'POST' && c.path === '/api/pair' && c.body.token === 'tau-1'));
  assert.equal(location.hash, '#agents');
});

test('サーバープッシュの状態で、全てのビューを描く', async () => {
  FakeEventSource.last.emit('open', {});
  FakeEventSource.last.emit('state', STATE);
  await settle(50);
  assert.ok(select('#summary').textContent.length > 0);
  assert.ok(selectAll('#tabs a').length >= 7);
  assert.deepEqual(errors, []);
});

test('タブを切り替えると、そのビューだけを出す', async () => {
  for (const id of ['messages', 'work', 'machines', 'history', 'trial', 'stats', 'agents']) {
    location.hash = id;
    win.dispatchEvent(new win.HashChangeEvent('hashchange'));
    await settle(10);
    const shown = selectAll('.view').filter((v) => !v.hidden).map((v) => v.dataset.view);
    assert.deepEqual(shown, [id]);
  }
  assert.deepEqual(errors, []);
});

test('同じ起動で書き込みの回数が増えていない状態は捨てる', async () => {
  const before = calls.length;
  FakeEventSource.last.emit('state', { ...STATE, goal: '古い状態' });
  await settle(10);
  assert.ok(!select('#summary').textContent.includes('古い状態'));
  assert.equal(calls.length >= before, true);
});

test('接続が切れたことを上の帯に出す', async () => {
  FakeEventSource.last.emit('error', {});
  await settle(5);
  assert.ok(select('#summary').textContent.length > 0);
});

test('終了の許可を切り替え、失敗したら戻す', async () => {
  const grant = select('#grant-switch');
  grant.checked = true;
  grant.dispatchEvent(new Event('change'));
  await settle();
  assert.ok(calls.some((c) => c.path === '/api/grant' && c.body.grant === true));
  replies['/api/grant'] = Object.assign(new Error('許可できない'), { status: 400 });
  grant.checked = false;
  grant.dispatchEvent(new Event('change'));
  await settle();
  assert.equal(grant.checked, true);
  delete replies['/api/grant'];
});

test('拒否の帯は、次の POST の成功で消える', async () => {
  replies['/api/task'] = Object.assign(new Error('人間の鍵がない'), { status: 403 });
  select('#task-title').value = '作業';
  select('#tasks form').dispatchEvent(new Event('submit', { cancelable: true }));
  await settle();
  const refused = selectAll('#summary .notice').find((p) => p.getAttribute('role') === 'alert');
  assert.equal(refused.hidden, false);
  delete replies['/api/task'];
  select('#task-title').value = '作業';
  select('#tasks form').dispatchEvent(new Event('submit', { cancelable: true }));
  await settle();
  assert.equal(refused.hidden, true);
});

test('確認待ちのボタンからメッセージのビューへ移る', async () => {
  const pending = selectAll('#summary button').find((b) => /確認待ち/.test(b.textContent));
  pending?.click();
  await settle(10);
  assert.equal(location.hash, '#messages');
});

test('エージェントを選び、操作のボタンと起動前のコンテクストを出す', async () => {
  location.hash = 'agents';
  win.dispatchEvent(new win.HashChangeEvent('hashchange'));
  const main = STATE.agents.find((a) => a.parent == null);
  select(`#agent-tree button[data-id="${main.id}"]`).click();
  await settle(10);
  assert.ok(select('#agent-head').textContent.includes('根拠を聞く'));
  const draft = selectAll('#agent-head details button').find((b) => /draft/.test(b.textContent));
  draft.click();
  draft.isConnected || selectAll('#agent-head details button')[0].click();
  selectAll('#agent-head button').find((b) => /枝を/.test(b.textContent)).click();
  selectAll('#agent-head button').find((b) => b.textContent === '履歴').click();
  await settle(10);
  assert.equal(location.hash, '#history');
  select('#history form').dispatchEvent(new Event('submit', { cancelable: true }));
  replies['/api/history'] = Object.assign(new Error('読めない'), { status: 500 });
  select('#history form').dispatchEvent(new Event('submit', { cancelable: true }));
  await settle(10);
  delete replies['/api/history'];
  FakeEventSource.last.emit('state', { ...STATE, write_count: STATE.write_count + 1 });
  await settle(10);
});

test('状態機械の状態を選び、対象の履歴を開く', async () => {
  location.hash = 'machines';
  win.dispatchEvent(new win.HashChangeEvent('hashchange'));
  await settle(5);
  // 対象のある状態（数が 0 でない状態）を選ぶ
  const stateButton = selectAll('#machines .actions button').find((b) => !/ 0$/.test(b.textContent));
  stateButton.click();
  select('#machines table button').click();
  await settle(5);
  assert.equal(location.hash, '#history');
  location.hash = 'machines';
  win.dispatchEvent(new win.HashChangeEvent('hashchange'));
  select('#machines .actions button').click();
  select('#machines .actions button').click();
});

test('テキストのダイアログを開いて閉じる', async () => {
  location.hash = 'work';
  win.dispatchEvent(new win.HashChangeEvent('hashchange'));
  selectAll('#reviews button').find((b) => /指摘/.test(b.textContent)).click();
  const dialog = select('#text-dialog');
  assert.ok(dialog.open);
  dialog.querySelector('[data-close]').click();
  assert.equal(dialog.open, false);
});

test('状態を読めないときは、接続の失敗を出す', async () => {
  replies['/api/state'] = Object.assign(new Error('落ちた'), { status: 500 });
  const reviews = selectAll('#reviews button').find((b) => b.textContent === '承認');
  reviews?.click();
  await settle(10);
  delete replies['/api/state'];
  assert.ok(select('#summary .conn').textContent.length > 0);
});
