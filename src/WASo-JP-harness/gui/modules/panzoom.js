// 図の拡大、縮小、移動。図を描き直しても、人が決めた位置と倍率を保つ。
// 位置を保つと、更新の後もノードを追いやすい（visualization.md「配置の変化とメンタルマップ」）。
//
// 入力と動作の対応（wheel の設定が auto のとき）
//   マウスのホイール：拡大縮小　タッチパッドの 2 本指のスワイプ：移動　タッチパッドのピンチ、Ctrl＋ホイール：拡大縮小
//   ドラッグ、タッチの 1 本指のスワイプ：移動　タッチの 2 本指：ピンチで拡大縮小と移動
//   キー：矢印で移動（Shift で 4 倍）、＋ と − で拡大縮小、0 で全体、1 で 100 %

export const MIN = 0.1;
export const MAX = 4;
const STEP = 1.2;
const KEY_STEP = 48;
const DRAG_SLOP = 4;
const ANIM_MS = 180;
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');

const clampK = (k) => Math.min(MAX, Math.max(MIN, k));

// 図の大きさ（倍率 1 の px）。SVG の要素は offsetWidth を持たないので、width と height の属性を読む。
export function sizeOf(el) {
  const w = el.width?.baseVal?.value ?? el.offsetWidth;
  const h = el.height?.baseVal?.value ?? el.offsetHeight;
  return { w: w || 1, h: h || 1 };
}

// マウスのホイールは、1 段ごとに 1 回、縦だけの大きい量（100 px に画面の倍率を掛けた値など）を送る。
// タッチパッドは、横の量、小数、40 px 未満の小さい量を続けて送る。macOS の Chrome では wheelDeltaY = −3 × deltaY も満たす。
// 一続きの wheel（間が 250 ms 未満）は、最初の判定を保つ。判定が途中で変わると、拡大と移動が混ざるため。
export function isPad(e) {
  if (e.deltaMode !== 0) return false;
  if (e.deltaX !== 0 || !Number.isInteger(e.deltaY) || Math.abs(e.deltaY) < 40) return true;
  return Boolean(e.wheelDeltaY) && e.wheelDeltaY === -3 * e.deltaY;
}

function wheelSource() {
  let kind = 'mouse';
  let at = 0;
  return (e) => {
    const now = performance.now();
    if (now - at > 250) kind = isPad(e) ? 'pad' : 'mouse';
    at = now;
    return kind;
  };
}

// 捕まえられないポインター（離した直後のものなど）は、そのまま続ける
function capture(el, id) {
  try { if (!el.hasPointerCapture(id)) el.setPointerCapture(id); } catch { /* 捕まえなくても動く */ }
}

// 指とマウスのポインター。1 本で移動し、2 本でピンチする。離したときの速さで慣性を付ける。
function bindPointers(viewport, pz) {
  const points = new Map();
  let pan = null;
  let pinch = null;
  let samples = [];

  const startPan = (p) => { pan = { x: p.x, y: p.y, vx: pz.view.x, vy: pz.view.y, moved: false }; samples = []; };
  const startPinch = () => {
    const [a, b] = [...points.values()];
    pinch = { d: Math.hypot(a.x - b.x, a.y - b.y) || 1, mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2, view: { ...pz.view } };
    pan = null;
  };
  const local = (e) => {
    const r = viewport.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  };

  viewport.addEventListener('pointerdown', (e) => {
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    // 外で離したマウスは pointerup が来ないことがあるので、押し直しで数え直す
    if (e.pointerType === 'mouse') points.clear();
    pz.stop();
    pz.touch();
    points.set(e.pointerId, local(e));
    viewport.dataset.dragged = '';
    if (points.size === 1) startPan(points.get(e.pointerId));
    if (points.size === 2) {
      for (const id of points.keys()) capture(viewport, id);
      startPinch();
    }
  });

  viewport.addEventListener('pointermove', (e) => {
    if (!points.has(e.pointerId)) return;
    const p = local(e);
    points.set(e.pointerId, p);
    if (pinch && points.size >= 2) {
      const [a, b] = [...points.values()];
      const k = clampK(pinch.view.k * Math.hypot(a.x - b.x, a.y - b.y) / pinch.d);
      const mx = (a.x + b.x) / 2;
      const my = (a.y + b.y) / 2;
      // ピンチを始めた点の下にあった図の点を、今の 2 本の指の中点に置く
      const wx = (pinch.mx - pinch.view.x) / pinch.view.k;
      const wy = (pinch.my - pinch.view.y) / pinch.view.k;
      pz.place({ x: mx - wx * k, y: my - wy * k, k });
      viewport.dataset.dragged = 'true';
      return;
    }
    if (!pan) return;
    const dx = p.x - pan.x;
    const dy = p.y - pan.y;
    // 押しただけではポインターを捕まえない。捕まえると、クリックの対象がノードから外れる。
    if (!pan.moved && Math.abs(dx) + Math.abs(dy) > DRAG_SLOP) {
      pan.moved = true;
      viewport.dataset.dragged = 'true';
      capture(viewport, e.pointerId);
    }
    if (!pan.moved) return;
    pz.place({ ...pz.view, x: pan.vx + dx, y: pan.vy + dy });
    samples.push({ t: e.timeStamp, x: p.x, y: p.y });
    samples = samples.filter((s) => e.timeStamp - s.t < 100);
  });

  const end = (e) => {
    if (!points.delete(e.pointerId)) return;
    if (points.size === 1) {
      pinch = null;
      startPan(points.values().next().value);
      pan.moved = true;
      return;
    }
    if (points.size === 0) {
      if (pan?.moved && samples.length > 1) {
        const a = samples[0];
        const b = samples[samples.length - 1];
        const dt = Math.max(b.t - a.t, 1);
        pz.glide((b.x - a.x) / dt, (b.y - a.y) / dt);
      }
      pan = null;
      pinch = null;
    }
  };
  viewport.addEventListener('pointerup', end);
  viewport.addEventListener('pointercancel', end);
}

export function createPanZoom(viewport, { wheel = 'auto' } = {}) {
  let content = null;
  let placed = false;
  let frame = 0;
  const listeners = new Set();
  const pz = { view: { x: 0, y: 0, k: 1 }, wheel };

  const apply = () => {
    if (content) content.style.transform = `translate(${pz.view.x}px, ${pz.view.y}px) scale(${pz.view.k})`;
    for (const fn of listeners) fn(pz.view);
  };

  pz.stop = () => { cancelAnimationFrame(frame); frame = 0; };
  pz.place = (v) => { pz.view = { ...v, k: clampK(v.k) }; apply(); };
  // 人が動かした後は、描き直しても全体に合わせ直さない
  pz.touch = () => { placed = true; };

  // ボタンとキーの操作は短く動かす。動きを減らす設定の環境では、すぐに移す。
  const animateTo = (target) => {
    pz.stop();
    if (reduceMotion.matches) return pz.place(target);
    const from = { ...pz.view };
    const t0 = performance.now();
    const tick = (now) => {
      const u = Math.min(1, (now - t0) / ANIM_MS);
      const e = 1 - (1 - u) ** 3;
      pz.place({ x: from.x + (target.x - from.x) * e, y: from.y + (target.y - from.y) * e, k: from.k + (target.k - from.k) * e });
      frame = u < 1 ? requestAnimationFrame(tick) : 0;
    };
    frame = requestAnimationFrame(tick);
  };

  // 速さ（px/ms）から始めて、減速しながら動かす
  pz.glide = (vx, vy) => {
    if (reduceMotion.matches || Math.hypot(vx, vy) < 0.15) return;
    let last = performance.now();
    const tick = (now) => {
      const dt = now - last;
      last = now;
      pz.place({ ...pz.view, x: pz.view.x + vx * dt, y: pz.view.y + vy * dt });
      const decay = 0.92 ** (dt / 16);
      vx *= decay;
      vy *= decay;
      frame = Math.hypot(vx, vy) > 0.02 ? requestAnimationFrame(tick) : 0;
    };
    frame = requestAnimationFrame(tick);
  };

  const zoomed = (k, cx, cy) => {
    const kk = clampK(k);
    const v = pz.view;
    return { x: cx - (cx - v.x) * (kk / v.k), y: cy - (cy - v.y) * (kk / v.k), k: kk };
  };
  const center = () => [viewport.clientWidth / 2, viewport.clientHeight / 2];

  function fitView() {
    const { w, h: hgt } = sizeOf(content);
    const vw = viewport.clientWidth;
    const vh = viewport.clientHeight;
    const k = clampK(Math.min(1, (vw - 32) / w, (vh - 32) / hgt));
    return { x: (vw - w * k) / 2, y: Math.max(16, (vh - hgt * k) / 2), k };
  }

  const source = wheelSource();
  viewport.addEventListener('wheel', (e) => {
    e.preventDefault();
    pz.stop();
    pz.touch();
    const kind = source(e);
    let [dx, dy] = wheelDelta(e);
    if (wheelZooms(e, kind)) {
      const r = viewport.getBoundingClientRect();
      // ピンチの deltaY は小さいので連続に、ホイールの 1 段は STEP 倍に近づける
      const f = Math.min(STEP, Math.max(1 / STEP, Math.exp(-dy * (e.ctrlKey && kind === 'pad' ? 0.01 : 0.002))));
      pz.place(zoomed(pz.view.k * f, e.clientX - r.left, e.clientY - r.top));
      if (dx) pz.place({ ...pz.view, x: pz.view.x - dx });
      return;
    }
    if (e.shiftKey && !dx) [dx, dy] = [dy, 0];
    pz.place({ ...pz.view, x: pz.view.x - dx, y: pz.view.y - dy });
  }, { passive: false });

  // ホイールの移動量（px）。deltaMode が行なら 16 px、ページならビューの高さを単位にする。
  function wheelDelta(e) {
    const unit = { 1: 16, 2: viewport.clientHeight }[e.deltaMode] ?? 1;
    return [e.deltaX * unit, e.deltaY * unit];
  }

  // ホイールで拡大縮小するか。Ctrl か Meta は常に拡大縮小、Shift は常に移動、ほかは設定と入力の種類で決める。
  function wheelZooms(e, kind) {
    if (e.ctrlKey || e.metaKey) return true;
    if (e.shiftKey) return false;
    return pz.wheel === 'zoom' || (pz.wheel === 'auto' && kind === 'mouse');
  }

  bindPointers(viewport, pz);

  return {
    get view() { return { ...pz.view }; },
    get wheel() { return pz.wheel; },
    set wheel(mode) { pz.wheel = mode; },
    onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    // 新しい図を置く。人がまだ動かしていなければ、全体が収まるように置く。
    set(el) {
      content = el;
      content.style.transformOrigin = '0 0';
      if (placed) apply();
      else { pz.view = fitView(); apply(); }
    },
    content: () => content,
    fit() { if (content) { placed = false; animateTo(fitView()); } },
    zoom(dir) { pz.touch(); animateTo(zoomed(pz.view.k * (dir > 0 ? STEP : 1 / STEP), ...center())); },
    zoomTo(k) { pz.stop(); pz.touch(); pz.place(zoomed(k, ...center())); },
    actual() { pz.touch(); animateTo(zoomed(1, ...center())); },
    panBy(dx, dy) { pz.touch(); animateTo({ ...pz.view, x: pz.view.x + dx, y: pz.view.y + dy }); },
    // 図の座標（倍率 1 の px）の点を、ビューの中央に置く
    lookAt(wx, wy) { pz.stop(); pz.touch(); pz.place({ ...pz.view, x: viewport.clientWidth / 2 - wx * pz.view.k, y: viewport.clientHeight / 2 - wy * pz.view.k }); },
    // 要素をビューの中央に置く。margin を渡すと、要素が端から margin の内側にあるときは動かさない。
    reveal(el, margin = null) {
      const v = viewport.getBoundingClientRect();
      const r = el.getBoundingClientRect();
      const inside = margin != null && r.left >= v.left + margin && r.right <= v.right - margin
        && r.top >= v.top + margin && r.bottom <= v.bottom - margin;
      if (inside) return;
      pz.touch();
      const cx = (r.left + r.right) / 2 - v.left;
      const cy = (r.top + r.bottom) / 2 - v.top;
      animateTo({ ...pz.view, x: pz.view.x + viewport.clientWidth / 2 - cx, y: pz.view.y + viewport.clientHeight / 2 - cy });
    },
    // 矢印、＋、−、0、1 のキー。扱ったら true を返す。
    key(e, arrows = true) {
      const step = e.shiftKey ? KEY_STEP * 4 : KEY_STEP;
      const moves = { ArrowLeft: [step, 0], ArrowRight: [-step, 0], ArrowUp: [0, step], ArrowDown: [0, -step] };
      if (arrows && moves[e.key]) { this.panBy(...moves[e.key]); return true; }
      const actions = { '+': () => this.zoom(1), '=': () => this.zoom(1), ';': () => this.zoom(1),
        '-': () => this.zoom(-1), _: () => this.zoom(-1), 0: () => this.fit(), 1: () => this.actual() };
      actions[e.key]?.();
      return e.key in actions;
    },
  };
}
