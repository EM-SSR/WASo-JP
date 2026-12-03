// エージェントのグラフ。表示の範囲は graph.js が決め、mermaid が描く。
// ノードをクリックするとエージェントを選び、ダブルクリックすると枝を畳むか開く。
// ノードはキーボードでも操作できる。Tab でグラフに入り、矢印でその向きの近いノードへ移り、Enter で選び、F で畳む。

import { h, fill } from './dom.js';
import { buildView, DEFAULT_OPTIONS, PALETTES } from './graph.js';
import { createPanZoom, MIN, MAX } from './panzoom.js';
import { createMinimap } from './minimap.js';

const MERMAID_URL = 'https://cdn.jsdelivr.net/npm/mermaid@12.3.0/dist/mermaid.esm.min.mjs';
const STORE_KEY = 'waso.flow.options';
const VIEW_DEFAULTS = { wheel: 'auto', minimap: true, follow: false };
let mermaidPromise = null;

const loadMermaid = () => (mermaidPromise ??= import(MERMAID_URL).then((m) => m.default));

// 表示の設定は、人ごとの好みとしてブラウザーに残す。読み書きできないブラウザーでは既定の値で動く。
function savedOptions() {
  try {
    return { ...DEFAULT_OPTIONS, ...VIEW_DEFAULTS, ...JSON.parse(localStorage.getItem(STORE_KEY) ?? '{}') };
  } catch {
    return { ...DEFAULT_OPTIONS, ...VIEW_DEFAULTS };
  }
}

function saveOptions(opts) {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify(opts));
  } catch {
    // 保存できないときも、表示はそのまま続ける
  }
}

function choice(name, value, items, onChange) {
  const el = h('select', { 'aria-label': name, onchange: (e) => onChange(e.target.value) },
    items.map(([v, text]) => h('option', { value: v }, text)));
  el.value = String(value);
  return h('label', { class: 'field' }, h('span', {}, name), el);
}

function toggle(name, checked, onChange) {
  return h('label', { class: 'field check' },
    h('input', { type: 'checkbox', checked, onchange: (e) => onChange(e.target.checked) }), h('span', {}, name));
}

const button = (text, onclick, title) =>
  h('button', { type: 'button', class: 'button', onclick, title, 'aria-label': title ?? null }, text);

const HELP = [
  ['マウスのホイール', '拡大、縮小（ポインターの位置を中心に）'],
  ['タッチパッドの 2 本指のスワイプ', '移動'],
  ['ピンチ、Ctrl＋ホイール', '拡大、縮小'],
  ['Shift＋ホイール', '横に移動'],
  ['ドラッグ、1 本指のスワイプ', '移動（離すと少し滑る）'],
  ['クリック、ダブルクリック', 'エージェントを選ぶ、枝を畳むか開く'],
  ['Tab', 'グラフのノードに入る'],
  ['矢印（ノードの上）', 'その向きの近いノードへ移る'],
  ['矢印（背景の上）', '移動。Shift で 4 倍'],
  ['Enter、F', 'エージェントを選ぶ、枝を畳むか開く'],
  ['＋、−、0、1', '拡大、縮小、全体、100 %'],
];

function displayBar(opts, set) {
  return h('div', { class: 'flow-toolbar' },
    choice('向き', opts.direction, [['TD', '上から下'], ['LR', '左から右']], (v) => set('direction', v)),
    choice('メッセージ', opts.messages, [['none', '表示しない'], ['open', '検閲の途中'], ['all', '全て']], (v) => set('messages', v)),
    choice('表示の上限', opts.budget, [[12, '12'], [20, '20'], [40, '40'], [80, '80'], [1000, '制限なし']], (v) => set('budget', Number(v))),
    toggle('終了したエディターをまとめる', opts.groupEnded, (v) => set('groupEnded', v)),
    toggle('選んだエージェントの周りだけ', opts.focus, (v) => set('focus', v)));
}

// 倍率のスライダーは log2 の目盛りにする。0.1 倍から 4 倍までを同じ手の動きで動かせる。
function zoomControls(pan) {
  const slider = h('input', {
    type: 'range', min: Math.log2(MIN), max: Math.log2(MAX), step: 0.01, value: 0, 'aria-label': '倍率',
    oninput: (e) => pan.zoomTo(2 ** Number(e.target.value)),
  });
  const percent = h('output', { class: 'zoom-percent', 'aria-live': 'off' }, '100 %');
  pan.onChange((v) => {
    if (document.activeElement !== slider) slider.value = Math.log2(v.k);
    slider.setAttribute('aria-valuetext', `${Math.round(v.k * 100)} %`);
    percent.textContent = `${Math.round(v.k * 100)} %`;
  });
  return [button('−', () => pan.zoom(-1), '縮小'), slider, button('＋', () => pan.zoom(1), '拡大'), percent];
}

function viewBar(opts, set, pan, actions) {
  const help = h('details', { class: 'flow-help' }, h('summary', {}, '操作の説明'),
    h('dl', {}, HELP.map(([k, v]) => [h('dt', {}, k), h('dd', {}, v)])));
  return h('div', { class: 'flow-toolbar view-bar' },
    zoomControls(pan),
    button('全体', () => pan.fit(), '全体を表示（0）'), button('100%', () => pan.actual(), '100 % で表示（1）'),
    button('選択へ', actions.reveal, '選んだエージェントを中央に表示'),
    choice('ホイール', opts.wheel, [['auto', '自動'], ['zoom', '拡大縮小'], ['pan', '移動']], (v) => { pan.wheel = v; set('wheel', v, false); }),
    toggle('選択に追従', opts.follow, (v) => set('follow', v, false)),
    toggle('全体図', opts.minimap, (v) => { set('minimap', v, false); actions.minimap(v); }),
    h('span', { class: 'spacer' }),
    actions.fullscreen, button('定義', actions.definition, 'mermaid の定義を表示'), help);
}

// SVG のノードの要素から、graph.js が付けた ID（n0、n1、…）を取り出す。要素の ID は「<図の ID>-flowchart-n3-7」の形である。
function nodeIdOf(el) {
  return el?.id?.match(/(?:^|-)(n\d+)(?:-\d+)?$/)?.[1] ?? null;
}

// 今のノードから、矢印の向きにある近いノードを選ぶ。向きの軸の距離に、横のずれを 2 倍で足して比べる。
function nearest(from, nodes, key) {
  const dir = { ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowDown: [0, 1], ArrowUp: [0, -1] }[key];
  const c = (el) => { const r = el.getBoundingClientRect(); return [(r.left + r.right) / 2, (r.top + r.bottom) / 2]; };
  const [x0, y0] = c(from);
  let best = null;
  let score = Infinity;
  for (const n of nodes) {
    if (n === from) continue;
    const [x, y] = c(n);
    const along = (x - x0) * dir[0] + (y - y0) * dir[1];
    if (along <= 1) continue;
    const across = Math.abs((x - x0) * dir[1] + (y - y0) * dir[0]);
    if (along + 2 * across < score) { score = along + 2 * across; best = n; }
  }
  return best;
}

async function renderSvg(definition, dark, id) {
  const mermaid = await loadMermaid();
  mermaid.initialize({ startOnLoad: false, securityLevel: 'strict', theme: dark ? 'dark' : 'neutral',
    flowchart: { htmlLabels: true, curve: 'basis' } });
  try {
    return (await mermaid.render(id, definition)).svg;
  } catch (err) {
    document.getElementById(`d${id}`)?.remove();
    throw err;
  }
}

export function createFlow(root, ctx) {
  const dark = matchMedia('(prefers-color-scheme: dark)');
  const opts = savedOptions();
  const manual = new Map();
  const status = h('p', { class: 'flow-status', role: 'status' });
  const viewport = h('div', { class: 'flow-viewport', tabindex: '0', role: 'application',
    'aria-label': 'エージェントのグラフ。矢印で移動、＋と−で拡大縮小、Tab でノードに入る' });
  const pan = createPanZoom(viewport, { wheel: opts.wheel });
  const minimap = createMinimap(viewport, pan);
  minimap.el.hidden = !opts.minimap;
  const stage = h('div', { class: 'flow-stage' }, viewport, minimap.el);
  let state = null;
  let view = null;
  let definition = null;
  let seq = 0;
  let lastSelected = null;

  const set = (key, value, redraw = true) => { opts[key] = value; saveOptions(opts); if (redraw) render(); };
  const keyOf = (el) => view?.nodeMap.get(nodeIdOf(el));
  const nodes = () => [...viewport.querySelectorAll('g.node')];
  const selectedNode = () => nodes().find((g) => g.classList.contains('is-selected'));
  const toggleFold = (agentId) => { manual.set(agentId, !view?.collapsed.has(agentId)); render(); };

  const fullscreen = button('全画面', () => {
    if (document.fullscreenElement) document.exitFullscreen();
    else root.requestFullscreen?.();
  }, 'グラフを全画面で表示');
  document.addEventListener('fullscreenchange', () => {
    fullscreen.textContent = document.fullscreenElement === root ? '全画面を終了' : '全画面';
    requestAnimationFrame(() => minimap.refresh());
  });

  fill(root,
    displayBar(opts, set),
    viewBar(opts, set, pan, {
      reveal: () => { const g = selectedNode(); if (g) pan.reveal(g); },
      minimap: (on) => { minimap.el.hidden = !on; if (on && pan.content()) minimap.read(pan.content()); },
      fullscreen,
      definition: () => ctx.showText('mermaid の定義', definition ?? '', '表示している図の定義である。'),
    }),
    status, stage);

  function activate(g) {
    const key = keyOf(g);
    if (key?.type === 'agent') ctx.selectAgent(key.id);
    if (key?.type === 'group') ctx.selectAgent(key.parent);
  }

  viewport.addEventListener('click', (e) => {
    if (viewport.dataset.dragged) return;
    const g = e.target.closest('g.node');
    if (g) activate(g);
  });
  viewport.addEventListener('dblclick', (e) => {
    const key = keyOf(e.target.closest('g.node'));
    if (key?.type === 'agent') toggleFold(key.id);
  });
  viewport.addEventListener('keydown', (e) => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    const g = e.target.closest?.('g.node');
    if ((g && nodeKey(g, e.key)) || pan.key(e, !g)) e.preventDefault();
  });

  // ノードの上のキー操作。矢印で近いノードへ移り、Enter と空白で選び、F で枝を畳む。扱ったキーなら真を返す。
  function nodeKey(g, key) {
    if (key.startsWith('Arrow')) {
      const next = nearest(g, nodes(), key);
      if (next) { roving(next); next.focus({ preventScroll: true }); pan.reveal(next, 24); }
      return true;
    }
    if (key === 'Enter' || key === ' ') {
      activate(g);
      return true;
    }
    if (key !== 'f' && key !== 'F') return false;
    const k = keyOf(g);
    if (k?.type === 'agent') toggleFold(k.id);
    return true;
  }
  viewport.addEventListener('focusin', (e) => {
    const g = e.target.closest?.('g.node');
    // マウスで押したノードは動かさない。押した直後のドラッグと重なるため。
    if (g) { roving(g); if (g.matches(':focus-visible')) pan.reveal(g, 24); }
  });

  // Tab で入るノードは一つにする（roving tabindex）。ほかのノードへは矢印で移る。
  function roving(current) {
    for (const g of nodes()) g.setAttribute('tabindex', g === current ? '0' : '-1');
  }

  // 1 個のノードに、選んだ状態と、読み上げのための役割と名前を付ける。選んだエージェントのノードなら真を返す。
  function markNode(g, selected) {
    const key = keyOf(g);
    const on = key?.type === 'agent' && key.id === selected;
    g.classList.toggle('is-selected', on);
    g.setAttribute('role', 'button');
    // ラベルの行（名前、状態、ctx）を読点でつなぎ、読み上げで区切れるようにする
    const text = g.querySelector('.nodeLabel')?.innerText ?? g.textContent;
    g.setAttribute('aria-label', text.split(/\n+/).map((t) => t.trim()).filter(Boolean).join('、'));
    if (key?.type === 'agent') g.setAttribute('aria-pressed', String(on));
    return on;
  }

  // 選んだエージェントの強調は、描いた後の SVG に付ける。選ぶたびに描き直すと、配置が変わり、ダブルクリックも届かない。
  function mark() {
    const selected = ctx.selectedAgent();
    let first = null;
    for (const g of nodes()) {
      const on = markNode(g, selected);
      first ??= on ? g : null;
    }
    const focused = viewport.querySelector('g.node:focus');
    roving(focused ?? first ?? nodes()[0]);
    if (opts.follow && selected !== lastSelected && first) pan.reveal(first, 48);
    lastSelected = selected;
    if (opts.minimap) minimap.read(pan.content());
  }

  async function draw() {
    const run = ++seq;
    const focusedKey = JSON.stringify(keyOf(viewport.querySelector('g.node:focus')) ?? null);
    try {
      const svg = await renderSvg(definition, dark.matches, `flow-svg-${run}`);
      if (run !== seq) return;
      viewport.innerHTML = svg;
      const el = viewport.querySelector('svg');
      el.style.maxWidth = 'none';
      // mermaid の width は 100 % なので、viewBox の大きさを px で入れる。倍率 1 が図の本来の大きさになる。
      const box = el.viewBox.baseVal;
      if (box?.width) { el.setAttribute('width', box.width); el.setAttribute('height', box.height); }
      el.setAttribute('aria-hidden', 'false');
      pan.set(el);
      mark();
      // 描き直す前にフォーカスのあったノードへ、フォーカスを戻す
      const again = focusedKey !== 'null' && nodes().find((g) => JSON.stringify(keyOf(g)) === focusedKey);
      if (again) { roving(again); again.focus({ preventScroll: true }); }
    } catch (err) {
      if (run === seq) fill(viewport, h('p', { class: 'error' }, `図を描けませんでした: ${err.message ?? err}`));
    }
  }

  function render() {
    if (!state) return;
    view = buildView(state.agents, state.messages, opts, manual, ctx.selectedAgent(), dark.matches ? PALETTES.dark : PALETTES.light);
    const folded = view.collapsed.size;
    status.textContent = `${view.total} 体のうち ${view.shown} 個のノードを表示` + (folded ? `（${folded} 本の枝を畳んだ。ダブルクリックか F で開く）` : '');
    if (view.definition === definition) return mark();
    definition = view.definition;
    draw();
  }

  dark.addEventListener('change', () => { definition = null; render(); });

  return { update(next) { state = next; render(); }, refresh: render, toggleFold, isFolded: (id) => Boolean(view?.collapsed.has(id)) };
}
