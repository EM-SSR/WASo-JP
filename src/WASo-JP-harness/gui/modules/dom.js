// DOM を組み立てる関数。データの文字列は textContent として入れる。

// 1 個の属性か、イベントの受け手か、プロパティーを要素に付ける。null と false は付けない。
function setProp(el, key, value) {
  if (value == null || value === false) return;
  if (key === 'class') el.className = value;
  else if (key.startsWith('on') && typeof value === 'function') el.addEventListener(key.slice(2), value);
  else if (key === 'value' || key === 'checked') el[key] = value;
  else el.setAttribute(key, value === true ? '' : String(value));
}

export function h(tag, props = {}, ...children) {
  const el = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) setProp(el, key, value);
  el.append(...flat(children));
  return el;
}

export function fill(el, ...children) {
  el.replaceChildren(...flat(children));
  return el;
}

function flat(children) {
  return children
    .flat(Infinity)
    .filter((c) => c != null && c !== false)
    .map((c) => (c instanceof Node ? c : String(c)));
}

// tone は style.css の [data-tone] の色に対応する。
export function badge(text, tone = 'neutral') {
  return h('span', { class: 'badge', 'data-tone': tone }, text);
}

// options は [{value, label}]。
export function select(options, value, props = {}) {
  const el = h('select', props, options.map((o) => h('option', { value: o.value }, o.label)));
  el.value = String(value);
  return el;
}

// 項目名と値の組を <dl> にする。値が空の組は省く。
export function facts(pairs) {
  return h('dl', { class: 'facts' },
    pairs
      .filter(([, v]) => v != null && v !== '')
      .map(([k, v]) => [h('dt', {}, k), h('dd', {}, v)]));
}
