// メッセージ、タスク、指示、レビュー、停止と質問のダイアログ。ビューを ctx の代わりと共に作り、操作の POST を読む。
import test from 'node:test';
import assert from 'node:assert/strict';
import { install, settle, calls, replies, STATE, button } from './window.mjs';

install();
const { api } = await import('../modules/api.js');
const { normalizeState } = await import('../modules/model.js');
const { createMessages } = await import('../modules/messages.js');
const { createTasks } = await import('../modules/tasks.js');
const { createInstructions } = await import('../modules/instructions.js');
const { createReviews } = await import('../modules/reviews.js');
const { confirmStop, askReason, questionList } = await import('../modules/operations.js');

const state = normalizeState(STATE);
const notes = [];
const shown = [];
const ctx = {
  api,
  refresh: async () => {},
  notify: (text, kind) => notes.push([text, kind]),
  showText: (title, text) => shown.push([title, text]),
};

function view(create) {
  const root = document.createElement('div');
  // jsdom は #id を文書の最初の要素で探すので、前の試験のビューを消す
  document.body.replaceChildren(root);
  const panel = create(root, ctx);
  panel.update(state);
  return { root, panel };
}

const posted = (path) => calls.filter((c) => c.method === 'POST' && c.path === path);
const lastNote = () => notes.at(-1);
const fail = (path, message, status = 400) => { replies[path] = Object.assign(new Error(message), { status }); };
const unfail = (path) => { delete replies[path]; };

test('メッセージを選び、確認待ちを承認と差戻しで決める', async () => {
  const { root, panel } = view(createMessages);
  const pending = state.messages.find((m) => m.state === '確認待ち');
  panel.showPending();
  assert.ok(root.textContent.includes(`メッセージ ${pending.id}`));
  root.querySelector('textarea').value = 'メモ';
  root.querySelector('textarea').dispatchEvent(new Event('input'));
  button('承認', root.querySelector('.decision')).click();
  await settle();
  assert.deepEqual(posted('/api/decide').at(-1).body, { msg_id: pending.id, decision: 'approve', note: 'メモ' });
  // 送る間はボタンを無効にするので、状態の更新で描き直してから押す
  panel.update(state);
  fail('/api/decide', '決められない');
  button('差戻し', root.querySelector('.decision')).click();
  await settle();
  assert.equal(lastNote()[1], 'error');
  unfail('/api/decide');
});

test('メッセージを状態で絞り込み、根拠の説明の要求と回答を出す', () => {
  const { root } = view(createMessages);
  const filter = root.querySelector('#msg-filter');
  filter.value = '取下げ';
  filter.dispatchEvent(new Event('change'));
  assert.ok(root.textContent.includes('該当するメッセージは 0 件'));
  filter.value = '';
  filter.dispatchEvent(new Event('change'));
  const ask = state.messages.find((m) => m.act === 'ask');
  [...root.querySelectorAll('.msg-item')].find((b) => b.textContent.includes(String(ask.id))).click();
  assert.ok(root.textContent.includes('回答はまだありません'));
  const sent = state.messages.find((m) => m.findings.length);
  [...root.querySelectorAll('.msg-item')].find((b) => b.querySelector('code').textContent === String(sent.id)).click();
  assert.ok(root.textContent.includes('指摘（1 件）'));
});

test('タスクを追加し、状態を変える', async () => {
  const { root, panel } = view(createTasks);
  const form = root.querySelector('form');
  form.dispatchEvent(new Event('submit', { cancelable: true }));
  assert.equal(posted('/api/task').length, 0);
  root.querySelector('#task-title').value = '新しい作業';
  form.dispatchEvent(new Event('submit', { cancelable: true }));
  await settle();
  assert.equal(posted('/api/task').at(-1).body.title, '新しい作業');
  fail('/api/task', '追加できない');
  root.querySelector('#task-title').value = '失敗する作業';
  form.dispatchEvent(new Event('submit', { cancelable: true }));
  await settle();
  assert.equal(lastNote()[1], 'error');
  const sel = root.querySelector('tbody select');
  sel.value = '完了';
  sel.dispatchEvent(new Event('change'));
  await settle();
  assert.equal(lastNote()[1], 'error');
  unfail('/api/task');
  sel.value = '完了';
  sel.dispatchEvent(new Event('change'));
  await settle();
  assert.match(lastNote()[0], /完了/);
  panel.update({ ...state, tasks: [] });
  assert.ok(root.textContent.includes('タスクは 0 件'));
});

test('指示を送る', async () => {
  const { root, panel } = view(createInstructions);
  const text = root.querySelector('#instruction-text');
  text.value = '次の指示';
  text.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', ctrlKey: true, cancelable: true }));
  await settle();
  assert.equal(posted('/api/instruction').at(-1).body.text, '次の指示');
  root.querySelector('form').dispatchEvent(new Event('submit', { cancelable: true }));
  fail('/api/instruction', '送れない');
  text.value = '失敗する指示';
  root.querySelector('form').dispatchEvent(new Event('submit', { cancelable: true }));
  await settle();
  assert.equal(lastNote()[1], 'error');
  unfail('/api/instruction');
  panel.update({ ...state, instructions: [] });
  assert.ok(root.textContent.includes('送った指示は 0 件'));
});

test('レビューの指摘と詳細を開き、確認待ちを決める', async () => {
  const { root, panel } = view(createReviews);
  const scope = root.querySelector('select');
  scope.value = 'all';
  scope.dispatchEvent(new Event('change'));
  button('指摘', root).click();
  assert.match(shown.at(-1)[0], /の指摘/);
  button('詳細', root).click();
  assert.ok(document.querySelector('dialog[open]').textContent.includes('反論と判定'));
  button('閉じる', document.querySelector('dialog[open]')).click();
  button('確認待ちを全て承認', root).click();
  await settle();
  assert.equal(posted(`/api/review/${state.reviews.find((r) => r.state === '確認待ち').id}`).at(-1).body.decision, 'approve');
  fail('/api/review/', '閉じられない');
  button('取下げ', root).click();
  await settle();
  assert.equal(lastNote()[1], 'error');
  unfail('/api/review/');
  panel.update({ ...state, reviews: [] });
  assert.ok(root.textContent.includes('レビューは 0 件'));
});

test('停止の確認のダイアログに、変わる対象を出してから停止する', async () => {
  const agent = state.agents.find((a) => a.id === 'W');
  replies['/api/agent/W/stop'] = { agents: ['W', 'E'], messages: [], reviews: [], jobs: [1], rebuttals: [], tasks: [] };
  await confirmStop(agent, ctx);
  const dlg = document.querySelector('dialog[open]');
  assert.ok(dlg.textContent.includes('エージェント（2 件）'));
  dlg.querySelector('#stop-note').value = '止める理由';
  button('停止する', dlg).click();
  await settle();
  assert.equal(posted('/api/agent/W/stop').at(-1).body.note, '止める理由');
  fail('/api/agent/W/stop', '止められない');
  await confirmStop(agent, ctx);
  assert.equal(lastNote()[1], 'error');
  unfail('/api/agent/W/stop');
});

test('停止の失敗を知らせる', async () => {
  const agent = state.agents.find((a) => a.id === 'W');
  replies['/api/agent/W/stop'] = { agents: [], messages: [], reviews: [], jobs: [], rebuttals: [], tasks: [] };
  await confirmStop(agent, ctx);
  const dlg = document.querySelector('dialog[open]');
  fail('/api/agent/W/stop', '止められない');
  button('停止する', dlg).click();
  await settle();
  assert.match(lastNote()[0], /停止できませんでした/);
  unfail('/api/agent/W/stop');
  dlg.close();
});

test('根拠の説明を求める', async () => {
  const agent = state.agents.find((a) => a.id === 'W');
  replies['/api/agent/W/ask'] = { msg: 77 };
  askReason(agent, ctx);
  let dlg = document.querySelector('dialog[open]');
  dlg.querySelector('#ask-text').value = '理由を聞く';
  button('送る', dlg).click();
  await settle();
  assert.match(lastNote()[0], /メッセージ 77/);
  fail('/api/agent/W/ask', '聞けない');
  askReason(agent, ctx);
  dlg = document.querySelector('dialog[open]');
  button('送る', dlg).click();
  await settle();
  assert.equal(lastNote()[1], 'error');
  unfail('/api/agent/W/ask');
  const main = state.agents.find((a) => a.role === 'オーケストレーター');
  assert.ok(questionList(main, state, () => '回答待ち'));
  assert.equal(questionList(agent, state, () => ''), null);
});
