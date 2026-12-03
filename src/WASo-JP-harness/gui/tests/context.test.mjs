// コンテクストの編集、連結の順序の図、版の一覧（context.js、contextmap.js、versions.js）。
import test from 'node:test';
import assert from 'node:assert/strict';
import { install, settle, calls, replies, FIXTURES, STATE, button } from './window.mjs';

install();
const { api } = await import('../modules/api.js');
const { normalizeState } = await import('../modules/model.js');
const { createContextPanel } = await import('../modules/context.js');

const state = normalizeState(STATE);
const notes = [];
const shown = [];
const ctx = {
  api,
  refresh: async () => {},
  notify: (text, kind) => notes.push([text, kind]),
  showText: (title, text) => shown.push([title, text]),
  latest: () => state,
};
const agent = state.agents.find((a) => a.id === 'W');
const context = state.contexts.find((c) => c.id === agent.context_id);
const PARTS = FIXTURES[`/api/context/${context.id}/parts`];
// 2 個のファイルの順序を入れ替えた、編集中の部分
const SWAPPED = { ...PARTS, parts: [PARTS.parts[0], { ...PARTS.parts[2], start: 90 }, { ...PARTS.parts[1], start: 849 }, PARTS.parts[3]] };

const root = document.createElement('div');
document.querySelector('main').append(root);
const panel = createContextPanel(root, ctx);
const posted = (path) => calls.filter((c) => c.method === 'POST' && c.path === path);
const lastNote = () => notes.at(-1);
const input = (el, value) => { el.value = value; el.dispatchEvent(new Event('input')); };
const segs = () => [...root.querySelectorAll('.strip-now [data-key]')];
const pointer = (el, type, x) => el.dispatchEvent(new MouseEvent(type, { bubbles: true, clientX: x }));
const keyOn = (el, key, extra = {}) => el.dispatchEvent(new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true, ...extra }));

test('エージェントの見出しと、保存済みの部分の図を出す', async () => {
  panel.update(null, null);
  assert.ok(root.textContent.includes('左の木からエージェントを選んでください'));
  panel.update(agent, context);
  await settle(5);
  assert.ok(root.textContent.includes('コンテクストの ID'));
  assert.equal(segs().length, PARTS.parts.length);
  assert.ok(root.textContent.includes('C ='));
});

test('要点を編集すると、編集中の図と変更の注意を出す', async () => {
  replies[`/api/context/${context.id}/preview`] = SWAPPED;
  input(root.querySelector('#ctx-points'), '一\n二\n三\n四\n五\n六');
  assert.ok(root.textContent.includes('保存していない変更があります'));
  assert.ok(root.querySelector('.hint.over'));
  await settle(300);
  assert.ok(root.textContent.includes('前後が入れ替わった対'));
  input(root.querySelector('#ctx-instruction'), '新しい指示');
  assert.equal(panel.canLeave(), true);
});

test('ファイルの段階、順序、追加、削除を変える', () => {
  const sel = root.querySelector('select[aria-label$="の段階"]');
  sel.value = '1';
  sel.dispatchEvent(new Event('change'));
  root.querySelector('button[aria-label$="を下へ"]:not([disabled])')?.click();
  root.querySelector('button[aria-label$="を上へ"]:not([disabled])')?.click();
  const path = root.querySelector('#ctx-new-path');
  path.value = 'docs/new.md';
  keyOn(path, 'Enter');
  assert.ok(root.textContent.includes('docs/new.md'));
  const again = root.querySelector('#ctx-new-path');
  again.value = 'docs/new.md';
  button('追加', root.querySelector('.add-row')).click();
  assert.equal(lastNote()[1], 'error');
  button('追加', root.querySelector('.add-row')).click();
  root.querySelector('button[aria-label="docs/new.md を削除"]').click();
  assert.ok(!root.textContent.includes('docs/new.md'));
});

test('図の帯をキーとドラッグで操作する', async () => {
  await settle(300);
  const [first] = segs();
  keyOn(first, 'ArrowRight');
  keyOn(segs()[1], 'ArrowLeft');
  keyOn(segs()[0], 'End');
  keyOn(segs()[0], 'Home');
  keyOn(segs()[0], 'ArrowLeft');
  keyOn(segs()[0], 'x');
  const file = segs().find((g) => g.dataset.key.startsWith('file:'));
  keyOn(file, 'ArrowRight', { altKey: true });
  const fileNow = segs().find((g) => g.dataset.key.startsWith('file:'));
  pointer(fileNow, 'pointerdown', 100);
  pointer(fileNow, 'pointermove', 101);
  pointer(fileNow, 'pointermove', 300);
  pointer(fileNow, 'pointerup', 300);
  fileNow.dispatchEvent(new Event('focusin', { bubbles: true }));
  root.querySelector('.cmap-chip').click();
  root.querySelector('.cmap-chip').dispatchEvent(new MouseEvent('mouseenter'));
  assert.ok(root.querySelector('.cmap-detail').textContent.length > 0);
});

test('部分を開くと、保存済みの本文から切り出す', async () => {
  const head = segs()[0];
  keyOn(head, 'Enter');
  await settle(5);
  assert.match(shown.at(-1)[0], /z/);
  head.dispatchEvent(new MouseEvent('dblclick', { bubbles: true }));
  await settle(5);
  replies[`/api/context/${context.id}/text`] = Object.assign(new Error('読めない'), { status: 500 });
  keyOn(segs()[0], ' ');
  await settle(5);
  assert.equal(lastNote()[1], 'error');
  delete replies[`/api/context/${context.id}/text`];
});

test('図を大きく表示し、連結した後の本文を開く', async () => {
  button('大きく表示', root).click();
  const big = document.getElementById('figure-dialog');
  assert.ok(big.open);
  big.close();
  big.dispatchEvent(new Event('close'));
  button('連結した後の本文を開く', root).click();
  await settle(5);
  assert.ok(document.getElementById('text-dialog').querySelector('[data-body]').textContent.length > 0);
  replies[`/api/context/${context.id}/text`] = Object.assign(new Error('読めない'), { status: 500 });
  button('連結した後の本文を開く', root).click();
  await settle(5);
  assert.match(document.getElementById('text-dialog').querySelector('[data-body]').textContent, /読み込めませんでした/);
  delete replies[`/api/context/${context.id}/text`];
});

test('保存の失敗と成功、変更の破棄', async () => {
  replies[`/api/context/${context.id}`] = Object.assign(new Error('保存できない'), { status: 400 });
  button('保存', root).click();
  await settle(5);
  assert.equal(lastNote()[1], 'error');
  delete replies[`/api/context/${context.id}`];
  panel.update(agent, { ...context, instruction: 'サーバーで変えた指示' });
  assert.ok(root.textContent.includes('サーバー側でコンテクストが変わりました'));
  button('保存', root).click();
  await settle(5);
  assert.deepEqual(Object.keys(posted(`/api/context/${context.id}`).at(-1).body), ['files', 'points', 'instruction']);
  input(root.querySelector('#ctx-points'), '捨てる要点');
  button('変更を破棄', root).click();
  assert.ok(root.querySelector('.banner').hidden);
});

test('版の内容を読み込み、前の版に取り消す', async () => {
  root.querySelector('details.versions').open = true;
  button('内容を読み込む', root).click();
  await settle(5);
  assert.ok(root.textContent.includes('保存していない変更'));
  replies[`/api/context/${context.id}/revert`] = { version: 2 };
  button('この版に取り消す', root).click();
  await settle(5);
  assert.match(lastNote()[0], /版 2 を作りました/);
  replies[`/api/context/${context.id}/revert`] = Object.assign(new Error('取り消せない'), { status: 400 });
  button('この版に取り消す', root).click();
  await settle(5);
  assert.equal(lastNote()[1], 'error');
  replies[`/api/context/${context.id}/versions`] = Object.assign(new Error('読めない'), { status: 500 });
  button('内容を読み込む', root).click();
  await settle(5);
  assert.equal(lastNote()[1], 'error');
});

test('送信済みのコンテクストは読むだけにし、部分を読めないときは理由を出す', async () => {
  panel.update(agent, { ...context, status: 'sent' });
  assert.ok(root.textContent.includes('コンテクストが送信済みになりました'));
  button('変更を破棄', root).click();
  assert.ok(root.textContent.includes('要点'));
  replies[`/api/context/${context.id}/parts`] = Object.assign(new Error('HTTP 404'), { status: 404 });
  panel.update(agent, { ...context, status: 'sent', length: 999999 });
  await settle(5);
  assert.match(root.textContent, /再起動すると表示します/);
  replies[`/api/context/${context.id}/parts`] = Object.assign(new Error('壊れた'), { status: 500 });
  panel.update(agent, { ...context, status: 'sent', length: 1 });
  await settle(5);
  assert.match(root.textContent, /部分の位置と長さを読めません：壊れた/);
  delete replies[`/api/context/${context.id}/parts`];
  panel.update(agent, null);
});
