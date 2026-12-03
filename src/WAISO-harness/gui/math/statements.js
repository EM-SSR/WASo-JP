// 「定理の文」のビュー。記録の行（定理とブランチの組）ごとに、形式の文と承認の状態を並べ、承認のボタンを置く（決定 59、変更 H6）。
// 承認の要求は、画面に表示した文の SHA-256 を送る。画面を開いた後に文が変わると、サーバーは承認を拒否する。

import { h, fill } from '/modules/dom.js';

export function createStatements(root, ctx) {
  const record = h('input', { type: 'text', placeholder: '定理と証明の対応の記録のパス', 'aria-label': '記録のパス', size: 60 });
  const table = h('div', {});

  async function approve(row) {
    await ctx.api.post('/api/waiso-for-math/statements/approve',
      { record: record.value.trim(), label: row.label, branch: row.branch, sha256: row.sha256 });
    ctx.notify(`定理 ${row.label} のブランチ ${row.branch} の文を承認しました`);
    await load();
  }

  function state(row) {
    if (row.status !== '承認') return '未承認';
    return row.sha256 === row.approved_sha256 ? '承認' : '承認の後に変わった';
  }

  function line(row) {
    const text = row.error ? h('span', { class: 'error' }, row.error) : h('code', {}, row.stmt);
    const button = h('button', { type: 'button', class: 'button small',
      onclick: () => approve(row).catch((err) => ctx.notify(err.message, 'error')) }, '承認する');
    const short = { style: 'white-space: nowrap' };
    return h('tr', {}, h('td', short, row.label), h('td', {}, row.document), h('td', short, row.branch),
      h('td', short, row.name), h('td', {}, text), h('td', short, state(row)), h('td', short, row.name && !row.error ? button : ''));
  }

  async function load() {
    if (!record.value.trim()) return;
    const rows = await ctx.api.get('/api/waiso-for-math/statements', { record: record.value.trim() });
    const heads = ['定理', 'ドキュメント', 'ブランチ', '宣言', '形式の文', '状態', ''];
    fill(table, h('table', {}, h('thead', {}, h('tr', {}, ...heads.map((t) => h('th', {}, t)))),
      h('tbody', {}, ...rows.map(line))));
  }

  const show = h('button', { type: 'button', class: 'button small primary',
    onclick: () => load().catch((err) => ctx.notify(err.message, 'error')) }, '記録を開く');
  fill(root, h('h2', { class: 'section-title' }, '定理の文'),
    h('p', { class: 'hint' }, 'ブランチごとの形式の文が、ドキュメントの定理の文と同じ意味であることを確認してから、承認してください。'),
    h('div', { class: 'toolbar' }, record, show), table);
  return { update() {}, activate() {} };
}
