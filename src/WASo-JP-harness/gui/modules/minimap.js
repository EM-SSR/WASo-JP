// 図の全体図。ノードの箱と、いま見ている範囲の枠を描く。全体図を押すかドラッグすると、その点を中央に置く。
// 概要を先に見せる（Shneiderman 1996、visualization.md「設計指針」）。

import { h } from './dom.js';
import { sizeOf } from './panzoom.js';

const NS = 'http://www.w3.org/2000/svg';
const W = 168;
const H = 112;

const svgEl = (tag, attrs) => {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
  return el;
};

export function createMinimap(viewport, pan) {
  const svg = svgEl('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
  const boxes = svgEl('g', {});
  const frame = svgEl('rect', { class: 'minimap-frame' });
  svg.append(boxes, frame);
  const root = h('div', { class: 'minimap', role: 'img', 'aria-label': '図の全体と、いま見ている範囲' }, svg);
  let size = null;   // 図の大きさ（倍率 1 の px）と、全体図への縮尺

  // 図の座標は、倍率 1 のときの SVG の左上からの px である
  function read(content) {
    if (!content) return;
    const k = pan.view.k;
    const origin = content.getBoundingClientRect();
    const { w, h: hgt } = sizeOf(content);
    const s = Math.min(W / w, H / hgt);
    size = { w, h: hgt, s, ox: (W - w * s) / 2, oy: (H - hgt * s) / 2 };
    boxes.replaceChildren(...[...content.querySelectorAll('g.node')].map((g) => {
      const r = g.getBoundingClientRect();
      return svgEl('rect', {
        class: `minimap-node ${[...g.classList].filter((c) => ['attn', 'ended', 'summary', 'is-selected'].includes(c)).join(' ')}`,
        x: size.ox + ((r.left - origin.left) / k) * s,
        y: size.oy + ((r.top - origin.top) / k) * s,
        width: Math.max(2, (r.width / k) * s),
        height: Math.max(2, (r.height / k) * s),
      });
    }));
    draw(pan.view);
  }

  function draw(v) {
    if (!size) return;
    const x = (-v.x / v.k) * size.s + size.ox;
    const y = (-v.y / v.k) * size.s + size.oy;
    frame.setAttribute('x', x);
    frame.setAttribute('y', y);
    frame.setAttribute('width', (viewport.clientWidth / v.k) * size.s);
    frame.setAttribute('height', (viewport.clientHeight / v.k) * size.s);
  }

  const lookAt = (e) => {
    if (!size) return;
    // 狭い画面では CSS で全体図を縮めるので、画面の px を viewBox の単位に直す
    const r = svg.getBoundingClientRect();
    const x = (e.clientX - r.left) * (W / r.width);
    const y = (e.clientY - r.top) * (H / r.height);
    pan.lookAt((x - size.ox) / size.s, (y - size.oy) / size.s);
  };
  let dragging = false;
  svg.addEventListener('pointerdown', (e) => {
    dragging = true;
    try { svg.setPointerCapture(e.pointerId); } catch { /* 捕まえなくても押した点へは動かせる */ }
    lookAt(e);
    e.stopPropagation();
  });
  svg.addEventListener('pointermove', (e) => { if (dragging) lookAt(e); });
  svg.addEventListener('pointerup', () => { dragging = false; });
  svg.addEventListener('wheel', (e) => e.stopPropagation(), { passive: true });

  pan.onChange(draw);
  return { el: root, read, refresh: () => draw(pan.view) };
}
