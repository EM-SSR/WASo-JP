// app.js の G0 の試験の形（?mode=poll）、ペアリングの拒否、ほかのハーネスのビュー、ビューの更新の失敗。
import test from 'node:test';
import assert from 'node:assert/strict';
import { install, settle, calls, replies, select } from './window.mjs';

// 2 秒ごとの読込みのタイマーが、試験の終わった後にプロセスを止めないようにする
const timer = setTimeout;
globalThis.setTimeout = (fn, ms, ...args) => {
  const t = timer(fn, ms, ...args);
  t.unref?.();
  return t;
};

// update で失敗するビューを 1 個持つハーネス。2 個目のハーネスは、モジュールを読めない
const HARNESS = `export function createExtra(root) {
  root.textContent = '追加のビュー';
  return { update() { throw new Error('壊れたビュー'); }, activate() {} };
}`;
replies['/api/harnesses'] = [
  { module: `data:text/javascript,${encodeURIComponent(HARNESS)}`, views: [{ id: 'extra', title: '追加', export: 'createExtra' }] },
  { module: 'data:text/javascript,throw new Error("読めないモジュール")', views: [] },
];
replies['/api/pair'] = Object.assign(new Error('先に受け取られた'), { status: 403 });

install('http://127.0.0.1:8768/?mode=poll#pair=tau-2');
console.error = () => {};
await import('../app.js');
await settle(50);

test('ペアリングを拒否されたら、上の帯に理由を出す', () => {
  assert.match(select('#summary').textContent, /ほかのクライアントが、先にセッショントークンを受け取りました/);
});

// 読めないモジュールの知らせは、後のビューの更新の失敗の知らせで上書きされるので、ここでは読まない
test('ほかのハーネスのビューをタブに追加する', () => {
  assert.ok(select('section[data-view="extra"]'));
  assert.ok([...document.querySelectorAll('#tabs a')].some((a) => a.textContent === '追加'));
});

test('2 秒ごとに状態を読み、ビューの更新の失敗を知らせる', async () => {
  assert.ok(calls.some((c) => c.path === '/api/state'));
  assert.match(select('#summary').textContent, /画面の更新でエラーが出ました: 壊れたビュー/);
});

test('今のハッシュのビューを開き直す', async () => {
  location.hash = '#agents';
  select('#tabs a').click();
  await settle(5);
  assert.equal(select('section[data-view="agents"]').hidden, false);
});
