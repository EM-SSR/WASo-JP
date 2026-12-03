// 「テーラリングの表」のビュー。成果物の行とレビューの列のセルで、テーラリングの表の値 x(δ, k) を変える。
// テーラリングは、規格の要求ごとに、プロジェクトで適用するかどうかを表に書く手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。
// 要求を適用しない（x = 1）にするときは、理由を必ず書く（management/formalization.md「テーラリング」）。

import { h, fill } from '/modules/dom.js';

export function createTailoring(root, ctx) {
  const project = h('input', { type: 'text', placeholder: 'プロジェクトのルート', 'aria-label': 'プロジェクトのルート', size: 50 });
  const reason = h('input', { type: 'text', placeholder: '適用しない理由', 'aria-label': '適用しない理由', size: 40 });
  const table = h('div', { class: 'table-wrap' });

  async function change(code, review, tailoredOut) {
    if (tailoredOut && !reason.value.trim()) {
      ctx.notify('適用しないときは、理由を書いてください。', 'error');
      await load();
      return;
    }
    await ctx.api.post('/api/waiso-for-management/tailoring',
      { root: project.value.trim(), code, review, tailored_out: tailoredOut, reason: reason.value.trim() });
    ctx.notify(`${code} の ${review} を「${tailoredOut ? '適用しない' : '適用する'}」にしました`);
  }

  function cell(row, review) {
    const box = h('input', { type: 'checkbox', 'aria-label': `${row.code} の ${review} で適用しない` });
    box.checked = Boolean(row.x[review]);
    box.addEventListener('change', () => change(row.code, review, box.checked).catch((err) => ctx.notify(err.message, 'error')));
    return h('td', {}, box);
  }

  async function load() {
    if (!project.value.trim()) return;
    const data = await ctx.api.get('/api/waiso-for-management/tailoring', { root: project.value.trim() });
    fill(table, h('table', {},
      h('thead', {}, h('tr', {}, h('th', {}, '成果物'), ...data.reviews.map((r) => h('th', {}, r)))),
      h('tbody', {}, ...data.rows.map((row) => h('tr', {}, h('th', {}, `${row.code} ${row.title}`),
        ...data.reviews.map((r) => cell(row, r)))))));
  }

  const show = h('button', { type: 'button', class: 'button small primary',
    onclick: () => load().catch((err) => ctx.notify(err.message, 'error')) }, '表を開く');
  fill(root, h('h2', { class: 'section-title' }, 'テーラリングの表'),
    h('p', { class: 'hint' }, '印を付けたセルのレビューでは、その成果物を求めません。印を付けるときは、先に理由を書いてください。'),
    h('div', { class: 'toolbar' }, project, show, reason), table);
  return { update() {}, activate() {} };
}
