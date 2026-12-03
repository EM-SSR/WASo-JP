// 「タスクの計画」のビュー。タスクの記録から書き出した TPL の、作業ごとの最も早い開始と終了の時刻、総余裕と、
// TPL のテスト結果を示す（bootstrap-docs-management-math-design.md「管理 GUI の 3 個の画面」）。

import { h, fill } from '/modules/dom.js';

export function createPlan(root, ctx) {
  const session = h('input', { type: 'text', placeholder: 'セッションの ID', 'aria-label': 'セッションの ID', size: 40 });
  const out = h('div', {});

  async function load() {
    if (!session.value.trim()) return;
    const data = await ctx.api.get('/api/waiso-for-management/plan', { session: session.value.trim() });
    fill(out,
      h('p', { class: 'hint' }, `TPL：${data.path}`),
      h('table', {}, h('thead', {}, h('tr', {}, ...['作業', '最も早い開始', '最も早い終了', '総余裕'].map((t) => h('th', {}, t)))),
        h('tbody', {}, ...data.tasks.map((t) => h('tr', {}, h('td', {}, t.id),
          ...[t.es, t.ef, t.tf].map((v) => h('td', {}, String(Math.round(v * 100) / 100))))))),
      h('h3', {}, 'テスト結果'),
      data.findings.length
        ? h('ul', {}, ...data.findings.map((f) => h('li', {}, `[${f.action || f.z}] ${f.rule}：${f.message}`)))
        : h('p', { class: 'hint' }, 'テスト結果に、指摘はありません。'));
  }

  const show = h('button', { type: 'button', class: 'button small primary',
    onclick: () => load().catch((err) => ctx.notify(err.message, 'error')) }, '計画を開く');
  fill(root, h('h2', { class: 'section-title' }, 'タスクの計画'), h('div', { class: 'toolbar' }, session, show), out);
  return { update() {}, activate() {} };
}
