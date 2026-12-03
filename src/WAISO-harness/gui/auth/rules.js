// 「規則」のビュー。規則の一覧を、状態で絞って表にする。承認と廃止は「承認リクエスト」のビューで行う。

import { h, fill, badge, select } from '/modules/dom.js';

export const STATE_TONE = { 提案: 'warn', 要確認: 'warn', 承認: 'ok', 廃止: 'muted' };
export const LEVEL_TONE = { 本文: 'ok', 無料: 'info', 知識: 'neutral' };

function row(r) {
  return h('tr', {},
    h('td', {}, h('code', {}, r.ID)), h('td', {}, `${r['規格']} ${r['箇条']}`),
    h('td', {}, badge(r['水準'], LEVEL_TONE[r['水準']])), h('td', {}, r['範囲']), h('td', {}, r['対象']),
    h('td', {}, r['検査']), h('td', {}, r['規則']), h('td', {}, badge(r.state, STATE_TONE[r.state])));
}

export function createRules(root, ctx) {
  const state = select([{ value: '', label: '全ての状態' }, ...Object.keys(STATE_TONE).map((s) => ({ value: s, label: s }))], '',
    { 'aria-label': '状態で絞る', onchange: () => load().catch((err) => ctx.notify(err.message, 'error')) });
  const body = h('div', { class: 'table-wrap' });
  async function load() {
    const rows = await ctx.api.get('/api/waiso-auth/rules', state.value ? { state: state.value } : {});
    fill(body, rows.length ? h('table', {},
      h('thead', {}, h('tr', {}, ['ID', '出典', '水準', '範囲', '対象', '検査', 'ルール', '状態'].map((t) => h('th', {}, t)))),
      h('tbody', {}, rows.map(row))) : h('p', { class: 'hint' }, '条件に合うルールはありません。'));
  }
  fill(root, h('h2', { class: 'section-title' }, 'ルール'),
    h('p', { class: 'hint' }, 'ルールの中身は docs/waiso/rules/ にあります。文が変わった承認済みのルールは「要確認」に戻ります。'),
    h('div', { class: 'toolbar' }, state), body);
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
