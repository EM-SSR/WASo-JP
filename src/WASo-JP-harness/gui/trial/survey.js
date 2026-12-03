// SUS の 10 項目と、TLX の 6 尺度と 15 通りの一対比較の質問紙（docs/society/design-trial.md「試験の画面」）。
// SUS の項目は Brooke（1996）の英語の原文のまま使う（WAISO-Auth の gui-usability.md「SUS の得点」）。

import { h } from '../modules/dom.js';

export const SUS_ITEMS = [
  'I think that I would like to use this system frequently.',
  'I found the system unnecessarily complex.',
  'I thought the system was easy to use.',
  'I think that I would need the support of a technical person to be able to use this system.',
  'I found the various functions in this system were well integrated.',
  'I thought there was too much inconsistency in this system.',
  'I would imagine that most people would learn to use this system very quickly.',
  'I found the system very cumbersome to use.',
  'I felt very confident using the system.',
  'I needed to learn a lot of things before I could get going with this system.',
];
export const TLX_SCALES = ['知的な要求', '身体的な要求', '時間的な切迫', '作業の成績', '努力', '不満'];

export function pairs() {
  const out = [];
  for (let i = 0; i < TLX_SCALES.length; i += 1) {
    for (let j = i + 1; j < TLX_SCALES.length; j += 1) out.push([i, j]);
  }
  return out;
}

// SUS の回答（1〜5）。答えない項目は null で返す。
export function susForm() {
  const rows = SUS_ITEMS.map((text, k) => h('fieldset', {},
    h('legend', {}, `${k + 1}. ${text}`),
    [1, 2, 3, 4, 5].map((v) => h('label', {}, h('input', { type: 'radio', name: `sus-${k}`, value: v }), ` ${v}`))));
  const read = () => SUS_ITEMS.map((_, k) => {
    const checked = rows[k].querySelector('input:checked');
    return checked ? Number(checked.value) : null;
  });
  return { el: h('div', { class: 'stack' }, h('p', {}, '1 は「強く同意しない」、5 は「強く同意する」です。'), rows), read };
}

// TLX の評価（0〜100 の 5 刻み）と、一対比較で選んだ尺度の数 w_i。
export function tlxForm() {
  const ratings = TLX_SCALES.map((name, i) => h('label', { class: 'stack' }, `${name}`,
    h('input', { type: 'range', min: 0, max: 100, step: 5, value: 50, name: `tlx-${i}` })));
  const comparisons = pairs().map(([a, b], n) => h('fieldset', {},
    h('legend', {}, `作業の負荷に、より大きく効いた方`),
    h('label', {}, h('input', { type: 'radio', name: `pair-${n}`, value: a }), ` ${TLX_SCALES[a]}`),
    h('label', {}, h('input', { type: 'radio', name: `pair-${n}`, value: b }), ` ${TLX_SCALES[b]}`)));
  const read = () => {
    const weights = TLX_SCALES.map(() => 0);
    for (const f of comparisons) {
      const checked = f.querySelector('input:checked');
      if (checked) weights[Number(checked.value)] += 1;
    }
    return { ratings: ratings.map((l) => Number(l.querySelector('input').value)), weights };
  };
  return { el: h('div', { class: 'stack' }, ratings, h('h4', {}, '一対比較（15 通り）'), comparisons), read };
}
