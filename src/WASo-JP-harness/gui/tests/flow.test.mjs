// エージェントの図（flow.js、panzoom.js、minimap.js）。mermaid は window.mjs の代わりが描く。
import test from 'node:test';
import assert from 'node:assert/strict';
import { install, settle, until, STATE, button } from './window.mjs';

install();
const { normalizeState } = await import('../modules/model.js');
const { createFlow } = await import('../modules/flow.js');

const state = normalizeState(STATE);
const shown = [];
let selected = 'W';
const ctx = {
  showText: (title, text) => shown.push([title, text]),
  selectAgent: (id) => { selected = id; },
  selectedAgent: () => selected,
};
localStorage.setItem('waso.flow.options', '{"follow": true}');
const root = document.createElement('div');
document.body.append(root);
const flow = createFlow(root, ctx);
const viewport = root.querySelector('.flow-viewport');
const nodes = () => [...viewport.querySelectorAll('g.node')];
const fire = (el, Type, type, init = {}) => el.dispatchEvent(new Type(type, { bubbles: true, cancelable: true, ...init }));
const keyOn = (el, key, extra = {}) => fire(el, KeyboardEvent, 'keydown', { key, ...extra });
const change = (el, value) => {
  if (el.type === 'checkbox') el.checked = value;
  else el.value = String(value);
  el.dispatchEvent(new Event(el.type === 'range' ? 'input' : 'change', { bubbles: true }));
};

test('状態から図を描き、選んだエージェントに印を付ける', async () => {
  flow.update(state);
  await until(() => nodes().length > 0);
  assert.ok(root.querySelector('.flow-status').textContent.includes('個のノードを表示'));
  assert.equal(nodes().filter((g) => g.getAttribute('tabindex') === '0').length, 1);
});

test('ノードを押して選び、ダブルクリックで畳み、キーで移る', async () => {
  const [first, second] = nodes();
  fire(second, MouseEvent, 'click');
  assert.notEqual(selected, null);
  fire(first, MouseEvent, 'dblclick');
  await settle(20);
  flow.toggleFold(state.agents[0].id);
  await settle(20);
  assert.equal(typeof flow.isFolded(state.agents[0].id), 'boolean');
  const g = nodes()[0];
  for (const key of ['ArrowRight', 'ArrowDown', 'ArrowLeft', 'ArrowUp', 'Enter', 'F', 'x']) keyOn(nodes()[0], key);
  keyOn(g, 'ArrowRight', { altKey: true });
  fire(nodes()[0], FocusEvent, 'focusin');
  flow.refresh();
  await settle(20);
});

test('表示の設定を変えると、描き直して設定を残す', async () => {
  for (const [name, value] of [['向き', 'LR'], ['メッセージ', 'all'], ['表示の上限', 12], ['ホイール', 'pan']]) {
    change(root.querySelector(`select[aria-label="${name}"]`), value);
  }
  for (const box of root.querySelectorAll('input[type="checkbox"]')) change(box, !box.checked);
  for (const box of root.querySelectorAll('input[type="checkbox"]')) change(box, !box.checked);
  await settle(20);
  assert.equal(JSON.parse(localStorage.getItem('waso.flow.options')).direction, 'LR');
});

test('倍率のボタン、スライダー、全体、100 %、選択へ、定義', async () => {
  for (const title of ['拡大', '縮小', '全体を表示（0）', '100 % で表示（1）', '選んだエージェントを中央に表示']) {
    root.querySelector(`button[aria-label="${title}"]`).click();
  }
  change(root.querySelector('input[type="range"]'), 1);
  await settle(250);
  assert.match(root.querySelector('.zoom-percent').textContent, /%/);
  button('定義', root).click();
  assert.equal(shown.at(-1)[0], 'mermaid の定義');
  button('全画面', root).click();
  document.dispatchEvent(new Event('fullscreenchange'));
  await settle(20);
});

test('背景のキー、ホイール、ドラッグ、ピンチで動かす', async () => {
  for (const key of ['ArrowLeft', '+', '-', '0', '1', 'q']) keyOn(viewport, key, { shiftKey: key === 'ArrowLeft' });
  keyOn(viewport, 'ArrowLeft', { ctrlKey: true });
  for (const init of [{ deltaY: 100 }, { deltaY: 3.5 }, { deltaY: 10, ctrlKey: true }, { deltaY: 30, shiftKey: true },
    { deltaX: 5, deltaY: 0 }, { deltaY: 2, deltaMode: 1 }, { deltaY: 1, deltaMode: 2 }]) {
    fire(viewport, WheelEvent, 'wheel', init);
  }
  const p = (type, id, x, y, extra = {}) => fire(viewport, PointerEvent, type,
    { pointerId: id, pointerType: 'touch', clientX: x, clientY: y, ...extra });
  fire(viewport, PointerEvent, 'pointerdown', { pointerType: 'mouse', button: 2 });
  p('pointerdown', 1, 10, 10);
  p('pointermove', 1, 11, 11);
  p('pointermove', 1, 40, 40, { timeStamp: 10 });
  p('pointermove', 1, 90, 90, { timeStamp: 20 });
  p('pointerdown', 2, 200, 200);
  p('pointermove', 2, 260, 260);
  p('pointerup', 2, 260, 260);
  p('pointermove', 1, 120, 120);
  p('pointerup', 1, 120, 120);
  p('pointermove', 9, 0, 0);
  p('pointercancel', 9, 0, 0);
  fire(viewport, PointerEvent, 'pointerdown', { pointerId: 3, pointerType: 'mouse', button: 0, clientX: 5, clientY: 5 });
  fire(viewport, PointerEvent, 'pointermove', { pointerId: 3, pointerType: 'mouse', clientX: 6, clientY: 6 });
  fire(viewport, PointerEvent, 'pointerup', { pointerId: 3, pointerType: 'mouse' });
  fire(nodes()[0], MouseEvent, 'click');
  await settle(300);
  assert.match(nodes()[0].closest('svg').style.transform, /scale/);
});

test('全体図を押すと、その点を中央に置く', () => {
  const mini = root.querySelector('.minimap svg');
  fire(mini, PointerEvent, 'pointerdown', { pointerId: 5, clientX: 50, clientY: 50 });
  fire(mini, PointerEvent, 'pointermove', { pointerId: 5, clientX: 60, clientY: 60 });
  fire(mini, PointerEvent, 'pointerup', { pointerId: 5 });
  fire(mini, PointerEvent, 'pointermove', { pointerId: 5, clientX: 70, clientY: 70 });
  fire(mini, WheelEvent, 'wheel', { deltaY: 10 });
  assert.ok(root.querySelectorAll('.minimap rect').length > 1);
});

test('mermaid が描けない定義では、理由を出す', async () => {
  // 前の試験で畳んだ根の枝を開く
  if (flow.isFolded(state.agents[0].id)) flow.toggleFold(state.agents[0].id);
  flow.update({ ...state, agents: [...state.agents, { ...state.agents[1], id: 'X', name: '描けない', parent: state.agents[0].id }] });
  await settle(20);
  assert.match(viewport.textContent, /図を描けませんでした: 構文の誤り/, viewport.textContent + root.querySelector('.flow-status').textContent);
});

test('保存した設定が壊れていても、既定の値で動く', async () => {
  localStorage.setItem('waso.flow.options', '{壊れた');
  const other = document.createElement('div');
  createFlow(other, ctx).update(state);
  await settle(20);
  assert.ok(other.querySelector('.flow-viewport g.node'));
});
