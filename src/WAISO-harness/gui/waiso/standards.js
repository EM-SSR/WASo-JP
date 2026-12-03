// 「規格」のビュー。規格ごとの版、JIS との対応、無料の原文の数、水準ごとの規則の数を表にする。

import { h, fill } from '/modules/dom.js';

const GROUPS = { document: 'ドキュメントと工程', electrotechnical: '電気技術のドキュメント', pcb: 'プリント基板と組立て' };

function row(s) {
  const jis = s.jis ? `${s.jis}（${s.jis_relation}）` : 'なし';
  return h('tr', {},
    h('td', {}, h('strong', {}, s.id), h('div', { class: 'hint' }, s.title)),
    h('td', {}, GROUPS[s.group] ?? s.group), h('td', {}, s.edition), h('td', {}, jis),
    h('td', {}, `${s.files.length} 個`),
    h('td', {}, `${s.rules['知識']} ／ ${s.rules['無料']} ／ ${s.rules['本文']}`));
}

export function createStandards(root, ctx) {
  const body = h('div', { class: 'table-wrap' });
  async function load() {
    const rows = await ctx.api.get('/api/waiso/standards');
    fill(body, h('table', {},
      h('thead', {}, h('tr', {}, ['規格', '群', '版', 'JIS', '無料の原文', '規則（知識／無料／本文）'].map((t) => h('th', {}, t)))),
      h('tbody', {}, rows.map(row))));
  }
  fill(root, h('h2', { class: 'section-title' }, '規格'),
    h('p', { class: 'hint' }, '本文を買った規格は、規則を本文と照らして水準を「本文」に上げます（docs/waiso/formalization.md「根拠の水準を上げる作業」）。'),
    body);
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
