// コンテクストの図。連結の式、部分の位置と長さの帯、保存済みと編集中の順序の比較を描く。
// 帯の上のファイルは、同じ段階の中でドラッグして並べ替えられる。キーボードでは ← → で部分を移り、Alt＋← → でファイルを動かす。
// 段階は濃さと模様の両方で表す。色だけに頼らない（WCAG 2.2 の 1.4.1）。

import { h, fill } from './dom.js';
import { segmentsOf, numbering, orderFreedom, compareOrders, percent, chars } from './contextlayout.js';

const NS = 'http://www.w3.org/2000/svg';
const BAR = 30;
const GAP = 44;
const LABEL = 16;
let uid = 0;

const s = (tag, attrs = {}, ...kids) => {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) if (v != null) el.setAttribute(k, String(v));
  el.append(...kids.flat().filter(Boolean));
  return el;
};

const stageClass = (seg) => (seg.stage < 0 ? 'stage-z' : `stage-${Math.min(seg.stage, 3)}`);

// 段階ごとの模様。濃さの差に、点、斜線、無地の差を重ねる。
function patterns(id) {
  return s('defs', {},
    s('pattern', { id: `${id}-z`, width: 6, height: 6, patternUnits: 'userSpaceOnUse' },
      s('rect', { width: 6, height: 6, class: 'pat-bg' }), s('circle', { cx: 3, cy: 3, r: 1.1, class: 'pat-ink' })),
    s('pattern', { id: `${id}-1`, width: 6, height: 6, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' },
      s('rect', { width: 6, height: 6, class: 'pat-bg' }), s('line', { x1: 0, y1: 0, x2: 0, y2: 6, class: 'pat-line' })));
}

const fillOf = (id, seg) => (seg.stage < 0 ? `url(#${id}-z)` : seg.stage === 1 ? `url(#${id}-1)` : null);

function describe(seg) {
  const where = `${percent(seg.from)}〜${percent(seg.to)}`;
  return `${seg.symbol} ${seg.name}。段階は${seg.stageName}、${chars(seg.length)}、位置は${where}` + (seg.error ? `。読めない：${seg.error}` : '');
}

// 一本の帯。x は 0〜width の px、部分の幅は長さに比例する。細い部分も見えるよう、幅は 2 px 以上にする。
function strip(id, segs, width, y, opts) {
  const g = s('g', { class: 'strip' });
  const first = opts.active ?? segs[0]?.key;
  for (const seg of segs) g.append(segItem(id, seg, width, y, opts, first));
  return g;
}

// 帯の 1 個の部分。Tab で止まるのは、選んだ部分か、最初の部分の 1 個である。
function segItem(id, seg, width, y, opts, first) {
  const x = seg.from * width;
  const w = Math.max(2, (seg.to - seg.from) * width);
  const fill = fillOf(id, seg);
  const focus = opts.focusable ? { tabindex: first === seg.key ? 0 : -1, role: 'button', 'aria-label': describe(seg) } : {};
  return s('g', { class: segClass(seg, opts), 'data-key': seg.key, ...focus },
    s('rect', { x, y, width: w, height: BAR, style: fill ? `fill:${fill}` : null }),
    w >= 22 ? segLabel(seg, x + w / 2, y + BAR / 2) : null,
    s('title', {}, describe(seg)));
}

function segClass(seg, opts) {
  return ['seg', stageClass(seg), seg.error ? 'is-error' : '', opts.active === seg.key ? 'is-active' : '',
    opts.marks?.has(seg.key) ? 'is-moved' : ''].join(' ');
}

function segLabel(seg, cx, cy) {
  return s('text', { x: cx, y: cy, class: 'seg-label', 'dominant-baseline': 'central', 'text-anchor': 'middle' },
    seg.base, seg.index ? s('tspan', { class: 'seg-sub', dy: 4 }, seg.index) : null);
}

// 保存済みの並びと編集中の並びが違うか。順序、追加、削除、長さのどれかが違えば真である。
function isChanged(cmp, old, now) {
  if (!cmp) return false;
  return Boolean(cmp.dis || cmp.added.length || cmp.removed.length || now.some((x, i) => x.length !== old[i]?.length));
}

// 保存済みの帯と、編集中の帯へつなぐ帯。高さは LABEL + BAR + GAP である。
function savedRows(id, old, now, width, cmp) {
  const y = LABEL + BAR + GAP;
  return [
    s('text', { x: 0, y: 11, class: 'strip-name' }, '保存済み'),
    strip(id, old, width, LABEL, { marks: cmp.swapped }),
    ribbons(old, now, width, LABEL + BAR, y - LABEL, cmp.swapped),
    s('text', { x: 0, y: y - 4, class: 'strip-name' }, '編集中'),
  ];
}

function axis(width, y, total, limit) {
  const g = s('g', { class: 'axis' });
  for (const t of [0, 0.25, 0.5, 0.75, 1]) {
    const x = Math.min(width - 0.5, Math.max(0.5, t * width));
    g.append(s('line', { x1: x, x2: x, y1: y, y2: y + 4 }));
  }
  g.append(
    s('text', { x: 0, y: y + 16, 'text-anchor': 'start' }, '先頭'),
    s('text', { x: width / 2, y: y + 16, 'text-anchor': 'middle' }, `${chars(total)}（上限 ${chars(limit)}）`),
    s('text', { x: width, y: y + 16, 'text-anchor': 'end' }, '末尾'));
  return g;
}

// 保存済みの帯と編集中の帯を、同じ部分どうしの帯でつなぐ。帯が交差した所が、順序を入れ替えた所である。
function ribbons(before, after, width, y0, y1, swapped) {
  const at = new Map(after.map((x) => [x.key, x]));
  return s('g', { class: 'ribbons' }, before.filter((b) => at.has(b.key)).map((b) => {
    const a = at.get(b.key);
    const [p0, p1, q0, q1] = [b.from * width, Math.max(b.from * width + 2, b.to * width), a.from * width, Math.max(a.from * width + 2, a.to * width)];
    const m = (y0 + y1) / 2;
    const d = `M${p0},${y0} C${p0},${m} ${q0},${m} ${q0},${y1} L${q1},${y1} C${q1},${m} ${p1},${m} ${p1},${y0} Z`;
    return s('path', { d, class: swapped.has(b.key) ? 'ribbon is-moved' : 'ribbon', 'data-key': b.key });
  }));
}

function freedomText(f) {
  if (f.n <= 1 || f.accepted === 1n) return `ファイルの並べ方は 1 通りに決まる（ファイル ${f.n} 件）。`;
  const parts = f.stages.filter((x) => x.count > 1).map((x) => `${x.name} ${x.count} 件`).join('、');
  const fact = f.stages.filter((x) => x.count > 1).map((x) => `${x.count}!`).join('·');
  return `同じ段階の中の並べ方は ${parts} で ${fact} = ${f.accepted.toLocaleString('ja-JP')} 通りある。`
    + `段階の順を無視した ${f.n}! = ${f.all.toLocaleString('ja-JP')} 通りのうち、管理システムが受け付けるのはこの ${f.accepted.toLocaleString('ja-JP')} 通りである。`;
}

function compareText(cmp, after) {
  const sym = (key) => after.find((x) => x.key === key)?.symbol ?? key;
  const lines = [];
  lines.push(cmp.pairs
    ? `前後が入れ替わった対：${cmp.dis} / ${cmp.pairs} 組（Kendall の τ = ${cmp.tau.toFixed(2)}）`
    : '比べられる対がない。');
  if (cmp.maxShift.key && cmp.maxShift.shift) {
    const v = cmp.maxShift.shift;
    lines.push(`位置が最も動いた部分：${sym(cmp.maxShift.key)}（${v > 0 ? '末尾へ' : '先頭へ'} ${chars(Math.abs(v))}）`);
  }
  if (cmp.added.length || cmp.removed.length) lines.push(`追加 ${cmp.added.length} 件、削除 ${cmp.removed.length} 件`);
  return lines;
}

function table(segs) {
  return h('details', { class: 'cmap-table' }, h('summary', {}, '表で見る'),
    h('div', { class: 'table-wrap' }, h('table', {},
      h('thead', {}, h('tr', {}, ['記号', '部分', '段階', '字数', '位置'].map((t, i) => h('th', { class: i >= 3 ? 'num' : null }, t)))),
      h('tbody', {}, segs.map((x) => h('tr', {},
        h('td', {}, x.symbol), h('td', {}, h('code', {}, x.name)), h('td', {}, x.stageName),
        h('td', { class: 'num' }, x.length.toLocaleString('ja-JP')), h('td', { class: 'num' }, `${percent(x.from)}〜${percent(x.to)}`)))))));
}

export function createContextMap({ onMove, onStep, onOpen, large = false }) {
  const id = `cmap${uid += 1}`;
  const formula = h('p', { class: 'cmap-formula' });
  const figure = h('div', { class: 'cmap-figure' });
  const detail = h('p', { class: 'cmap-detail', 'aria-live': 'polite' });
  const notes = h('div', { class: 'cmap-notes' });
  const legend = h('ul', { class: 'cmap-legend', 'aria-label': '段階の模様' });
  const tableBox = h('div', {});
  const el = h('div', { class: `cmap${large ? ' is-large' : ''}` }, formula, figure, detail, legend, notes, tableBox);

  let data = null;       // { saved, draft, editable }
  let active = null;     // 選んでいる部分のキー
  let drag = null;

  const current = () => (data?.draft ? segmentsOf(data.draft, numbering(segmentsOf(data.saved))) : segmentsOf(data?.saved));
  const before = () => (data?.draft ? segmentsOf(data.saved) : null);

  function setActive(key, focus = false) {
    active = key;
    const seg = current().find((x) => x.key === key);
    detail.textContent = seg ? describe(seg) : '';
    for (const g of el.querySelectorAll('[data-key]')) g.classList.toggle('is-active', g.dataset.key === key);
    for (const g of figure.querySelectorAll('.strip-now [data-key]')) g.setAttribute('tabindex', g.dataset.key === key ? '0' : '-1');
    if (focus) figure.querySelector(`.strip-now [data-key="${CSS.escape(key)}"]`)?.focus();
  }

  function renderFormula(segs) {
    fill(formula, h('span', { class: 'cmap-eq' }, 'C ='), segs.map((x, i) => [
      i ? h('span', { class: 'cmap-op', 'aria-hidden': 'true' }, '⊕') : null,
      h('button', {
        type: 'button', class: `cmap-chip ${stageClass(x)}`, 'data-key': x.key, title: describe(x), 'aria-label': describe(x),
        onclick: () => setActive(x.key, true), onmouseenter: () => setActive(x.key),
      }, x.base, x.index ? h('sub', {}, x.index) : null),
    ]));
  }

  function renderFigure() {
    const width = Math.max(160, figure.clientWidth || 320);
    const now = current();
    const old = before();
    const cmp = old ? compareOrders(old, now) : null;
    const changed = isChanged(cmp, old, now);
    const { length: total, limit } = data.draft ?? data.saved;
    const rows = changed ? savedRows(id, old, now, width, cmp) : [];
    let y = changed ? LABEL + BAR + GAP : 0;
    const nowStrip = strip(id, now, width, y, { focusable: true, active, marks: cmp?.swapped });
    nowStrip.classList.add('strip-now');
    if (data.editable) nowStrip.classList.add('is-editable');
    rows.push(nowStrip);
    y += BAR;
    rows.push(axis(width, y + 2, total, limit));
    y += 24;
    const svg = s('svg', { width, height: y, viewBox: `0 0 ${width} ${y}`, class: 'cmap-svg', role: 'group',
      'aria-label': `コンテクストの部分の並び。${now.length} 部分、${chars(total)}` }, patterns(id), rows);
    bindStrip(svg, nowStrip, now, width);
    fill(figure, svg);
    fill(notes,
      h('p', {}, freedomText(orderFreedom(now))),
      changed ? compareText(cmp, now).map((t) => h('p', { class: 'cmap-change' }, t)) : null,
      now.some((x) => x.error) ? h('p', { class: 'error' }, '読めないファイルがある。パスを確かめてください。') : null);
    if (active) setActive(active);
  }

  // 帯の上のドラッグ。同じ段階のファイルの境目にだけ差し込める。
  function bindStrip(svg, nowStrip, segs, width) {
    const marker = s('line', { class: 'insert-marker', y1: nowStrip.querySelector('rect')?.getAttribute('y') ?? 0, visibility: 'hidden' });
    marker.setAttribute('y2', Number(marker.getAttribute('y1')) + BAR);
    svg.append(marker);
    const local = (e) => e.clientX - svg.getBoundingClientRect().left;
    const slots = (seg) => {
      const same = segs.filter((x) => x.kind === 'file' && x.stage === seg.stage);
      return [...same.map((x) => ({ x: x.from * width, target: x.path, after: false })),
        { x: same[same.length - 1].to * width, target: same[same.length - 1].path, after: true }];
    };

    nowStrip.addEventListener('pointerdown', (e) => {
      const key = e.target.closest('[data-key]')?.dataset.key;
      const seg = segs.find((x) => x.key === key);
      setActive(key);
      if (!data.editable || seg?.kind !== 'file') return;
      drag = { seg, x: local(e), slot: null, moved: false };
      nowStrip.setPointerCapture(e.pointerId);
    });
    nowStrip.addEventListener('pointermove', (e) => {
      if (!drag) return;
      const x = local(e);
      if (!drag.moved && Math.abs(x - drag.x) < 4) return;
      drag.moved = true;
      drag.slot = slots(drag.seg).reduce((b, sl) => (Math.abs(sl.x - x) < Math.abs(b.x - x) ? sl : b));
      marker.setAttribute('x1', drag.slot.x);
      marker.setAttribute('x2', drag.slot.x);
      marker.setAttribute('visibility', 'visible');
    });
    const end = () => {
      if (drag?.moved && drag.slot && drag.slot.target !== drag.seg.path) onMove?.(drag.seg.path, drag.slot.target, drag.slot.after);
      marker.setAttribute('visibility', 'hidden');
      drag = null;
    };
    nowStrip.addEventListener('pointerup', end);
    nowStrip.addEventListener('pointercancel', end);
    nowStrip.addEventListener('dblclick', (e) => {
      const seg = segs.find((x) => x.key === e.target.closest('[data-key]')?.dataset.key);
      if (seg) onOpen?.(seg);
    });
    nowStrip.addEventListener('focusin', (e) => { const k = e.target.closest('[data-key]')?.dataset.key; if (k && k !== active) setActive(k); });
    nowStrip.addEventListener('keydown', (e) => {
      const i = segs.findIndex((x) => x.key === e.target.closest('[data-key]')?.dataset.key);
      if (i >= 0 && keyAction(e, segs, i)) e.preventDefault();
    });
  }

  // 帯の上のキー操作。扱ったキーなら真を返す。Alt か Ctrl と矢印は、同じ段階の中でファイルを動かす。
  function keyAction(e, segs, i) {
    const dir = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
    if (dir) return arrowAction(e, segs, i, dir);
    if (e.key === 'Home' || e.key === 'End') {
      setActive(segs[e.key === 'Home' ? 0 : segs.length - 1].key, true);
      return true;
    }
    if (e.key !== 'Enter' && e.key !== ' ') return false;
    onOpen?.(segs[i]);
    return true;
  }

  function arrowAction(e, segs, i, dir) {
    if ((e.altKey || e.ctrlKey) && data.editable && segs[i].kind === 'file') {
      onStep?.(segs[i].path, dir);
      return true;
    }
    if (!segs[i + dir]) return false;
    setActive(segs[i + dir].key, true);
    return true;
  }

  function renderLegend() {
    const items = [{ stage: -1, stageName: '要点' }, ...[0, 1, 2, 3].map((st) => ({ stage: st, stageName: ['原則', '方針', '資料', '指示'][st] }))];
    fill(legend, items.map((x) => h('li', {}, h('span', { class: `swatch ${stageClass(x)}`, 'aria-hidden': 'true' }), x.stageName)));
  }

  const observer = new ResizeObserver(() => { if (data) renderFigure(); });
  observer.observe(figure);

  return {
    el,
    // saved と draft は /api/context/:id/parts と preview の結果。draft は編集中だけ渡す。
    update(next) {
      // 帯の部分にフォーカスがあれば、描き直した後も同じ部分に戻す
      const focused = el.contains(document.activeElement) ? document.activeElement.closest?.('.strip-now [data-key]')?.dataset.key : null;
      data = next;
      if (!data?.saved) { fill(formula); fill(figure); fill(notes); fill(tableBox); detail.textContent = ''; return; }
      const segs = current();
      if (active && !segs.some((x) => x.key === active)) active = null;
      renderFormula(segs);
      renderLegend();
      renderFigure();
      fill(tableBox, table(segs));
      if (focused) setActive(focused, true);
    },
    disconnect() { observer.disconnect(); },
  };
}
