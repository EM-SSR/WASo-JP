// 画面の試験の環境（docs/society/design-tests.md「管理 GUI の JavaScript の試験」）。
// jsdom で index.html を開き、ブラウザーの大域の名前を globalThis に置く。サーバーの代わりに、
// fixtures/state.json（tests/gui_fixture.py が試験の Σ から書き出す）を GET の応答として返す。
// jsdom は npm のキャッシュにあり、言語のアダプターが NODE_PATH に入れる（tests/npm-packages.txt）。
import { createRequire, register } from 'node:module';
import { readFileSync } from 'node:fs';

const require = createRequire(import.meta.url);
const { JSDOM } = require('jsdom');

// flow.js が CDN から読む mermaid の代わり。定義のノード（n0、n1、…）ごとに g.node を置いた SVG を返す。
// 定義に「描けない」を含むと、構文の誤りとして失敗する。data-x と data-y は、試験が位置に使う。
const MERMAID = `export default {
  initialize() {},
  async render(id, definition) {
    if (definition.includes('描けない')) throw new Error('構文の誤り');
    const ids = [...definition.matchAll(/^\\s*(n\\d+)[[(]/gm)].map((m) => m[1]);
    const nodes = ids.map((n, i) => '<g class="node" id="' + id + '-flowchart-' + n + '-' + i + '" data-x="' + (i % 4) * 100
      + '" data-y="' + Math.floor(i / 4) * 80 + '"><rect width="80" height="40"></rect><text class="nodeLabel">' + n + '</text></g>');
    return { svg: '<svg id="' + id + '" viewBox="0 0 400 240">' + nodes.join('') + '</svg>' };
  },
};`;
const HOOKS = `export async function resolve(specifier, context, next) {
  if (specifier.startsWith('https://cdn.jsdelivr.net/npm/mermaid')) {
    return { url: 'data:text/javascript,' + encodeURIComponent(${JSON.stringify(MERMAID)}), shortCircuit: true };
  }
  return next(specifier, context);
}`;
register(`data:text/javascript,${encodeURIComponent(HOOKS)}`);

export const FIXTURES = JSON.parse(readFileSync(new URL('./fixtures/state.json', import.meta.url), 'utf8'));
export const STATE = FIXTURES['/api/state'];

// 送った要求の記録。試験は、ボタンが送った POST を読む。
export const calls = [];
// POST の応答を、パスの前方一致で変える。値が Error なら、その状態の番号で失敗を返す。
export const replies = {};

function respond(status, body) {
  return { ok: status < 400, status, text: async () => (body === undefined ? '' : JSON.stringify(body)) };
}

async function fakeFetch(path, init = {}) {
  const method = init.method ?? 'GET';
  calls.push({ method, path, body: init.body ? JSON.parse(init.body) : undefined });
  // 最も長く一致するパスの応答を使う
  const key = Object.keys(replies).filter((p) => path.startsWith(p)).sort((a, b) => b.length - a.length)[0];
  if (key) {
    const r = replies[key];
    return r instanceof Error ? respond(r.status ?? 400, { error: r.message }) : respond(200, r);
  }
  if (method === 'POST') return respond(200, { ok: true });
  const bare = path.split('?')[0];
  return respond(200, FIXTURES[path] ?? FIXTURES[bare] ?? {});
}

// サーバープッシュの代わり。試験は emit で状態を送る。
export class FakeEventSource {
  static last = null;
  constructor(url) { this.url = url; this.listeners = {}; FakeEventSource.last = this; }
  addEventListener(name, fn) { (this.listeners[name] ??= []).push(fn); }
  emit(name, data) { for (const fn of this.listeners[name] ?? []) fn({ data: JSON.stringify(data) }); }
}

class FakeResizeObserver { observe() {} unobserve() {} disconnect() {} }

const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8').replace(/<script[^>]*app\.js[^>]*><\/script>/, '');

// jsdom の窓を作り、大域の名前を置き換える。url の検索文字列とハッシュで、app.js の動き方を選ぶ。
export function install(url = 'http://127.0.0.1:8768/#agents') {
  const dom = new JSDOM(html, { url, pretendToBeVisual: true });
  const w = dom.window;
  w.HTMLDialogElement.prototype.showModal ??= function showModal() { this.open = true; };
  w.HTMLDialogElement.prototype.close ??= function close() { this.open = false; };
  w.confirm = () => true;
  w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
  // jsdom は配置を計算しない。data-x と data-y を持つ要素は 80×40 の箱、ほかは 800×600 の箱とする
  w.Element.prototype.getBoundingClientRect = function rect() {
    const x = Number(this.getAttribute('data-x') ?? 0);
    const y = Number(this.getAttribute('data-y') ?? 0);
    const [width, height] = this.hasAttribute('data-x') ? [80, 40] : [800, 600];
    return { left: x, top: y, right: x + width, bottom: y + height, width, height, x, y };
  };
  w.Element.prototype.setPointerCapture = () => {};
  w.Element.prototype.hasPointerCapture = () => false;
  w.Element.prototype.releasePointerCapture = () => {};
  w.EventSource = FakeEventSource;
  w.ResizeObserver = FakeResizeObserver;
  w.fetch = fakeFetch;
  const names = ['window', 'document', 'location', 'history', 'localStorage', 'navigator', 'Node', 'Element', 'HTMLElement',
    'SVGElement', 'HTMLDialogElement', 'Event', 'CustomEvent', 'KeyboardEvent', 'MouseEvent', 'PointerEvent', 'WheelEvent',
    'DOMParser', 'getComputedStyle', 'requestAnimationFrame', 'cancelAnimationFrame', 'confirm', 'matchMedia',
    'EventSource', 'ResizeObserver', 'fetch', 'URLSearchParams', 'FocusEvent', 'HashChangeEvent'];
  for (const name of names) {
    Object.defineProperty(globalThis, name, { value: name === 'window' ? w : w[name], configurable: true, writable: true });
  }
  // jsdom は CSS.escape を持たない。試験のセレクターの文字は、英数字と記号だけである
  globalThis.CSS = { escape: (text) => String(text).replace(/[^\w-]/g, (c) => `\\${c}`) };
  globalThis.addEventListener = w.addEventListener.bind(w);
  globalThis.dispatchEvent = w.dispatchEvent.bind(w);
  return w;
}

// 非同期の処理（fetch の応答と描画）が終わるまで待つ。
export const settle = (ms = 0) => new Promise((resolve) => setTimeout(resolve, ms));

// 条件が成り立つまで待つ。試験のファイルを並べて走らせると、モジュールの読込みが遅れるからである
export async function until(condition, ms = 5000) {
  for (const start = Date.now(); !condition(); await settle(10)) {
    if (Date.now() - start > ms) throw new Error('待つ条件が成り立たなかった');
  }
}

export const select = (sel) => document.querySelector(sel);
export const selectAll = (sel) => [...document.querySelectorAll(sel)];

export function click(el) {
  el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
}

export function key(el, name, extra = {}) {
  el.dispatchEvent(new KeyboardEvent('keydown', { key: name, bubbles: true, cancelable: true, ...extra }));
}

// ボタンを文字で探す。
export function button(text, root = document) {
  return [...root.querySelectorAll('button')].find((b) => b.textContent.includes(text));
}
