// 「所見」のビュー。Σ の所見を、分類 χ、判定の値 z、判定者 η、分野 d で絞る（formalization/gui.md）。
// 判定者が人間（H）で「人の確認」の所見は、このビューで人間が判定の値を決める。

import { h, fill, badge, select } from '/modules/dom.js';

const CHI_TONE = { 重大な不適合: 'danger', 軽微な不適合: 'warn', 懸念事項: 'info' };
const FILTERS = {
  chi: ['分類', ['重大な不適合', '軽微な不適合', '懸念事項']],
  z: ['判定の値', ['違反', '情報不足', '人の確認']],
  eta: ['判定者', ['P', 'L', 'H', 'LH']],
  domain: ['分野', ['0', 'PCB', 'CAD', 'Design', 'SW', 'NW']],
};

function humanDecision(f, send) {
  const verdict = select(['合格', '違反', '対象外'].map((v) => ({ value: v, label: v })), '合格', { 'aria-label': '人間の判定の値' });
  const note = h('input', { type: 'text', placeholder: 'メモ（任意）', 'aria-label': '判定のメモ' });
  const save = h('button', { type: 'button', class: 'button small primary',
    onclick: () => send({ rule: f.rule, sha256: f.sha256, z: verdict.value, note: note.value.trim() }) }, '決める');
  return h('div', { class: 'inline' }, verdict, note, save);
}

function row(f, send) {
  const decide = f.eta === 'H' && f.z === '人の確認' ? humanDecision(f, send) : null;
  return h('tr', {},
    h('td', {}, h('code', {}, f.path)), h('td', {}, h('code', {}, f.rule)), h('td', {}, f.domain || '0'),
    h('td', {}, badge(f.chi, CHI_TONE[f.chi])), h('td', {}, f.z), h('td', {}, f.eta), h('td', {}, f.action),
    h('td', {}, f.location || ''), h('td', {}, f.message, decide));
}

export function createFindings(root, ctx) {
  const pickers = Object.fromEntries(Object.entries(FILTERS).map(([key, [label, values]]) => [key,
    select([{ value: '', label: `全ての${label}` }, ...values.map((v) => ({ value: v, label: v }))], '',
      { 'aria-label': `${label}で絞る`, onchange: () => load().catch((err) => ctx.notify(err.message, 'error')) })]));
  const count = h('p', { class: 'hint', role: 'status' });
  const body = h('div', { class: 'table-wrap' });
  async function load() {
    const query = Object.fromEntries(Object.entries(pickers).filter(([, p]) => p.value).map(([k, p]) => [k, p.value]));
    const rows = await ctx.api.get('/api/waiso-auth/findings', query);
    fill(count, `${rows.length} 件`);
    fill(body, rows.length ? h('table', {},
      h('thead', {}, h('tr', {}, ['成果物', 'ルール', '分野', '分類', '判定の値', '判定者', '扱い', '箇所', '記述'].map((t) => h('th', {}, t)))),
      h('tbody', {}, rows.map((f) => row(f, send)))) : h('p', { class: 'hint' }, '条件に合う所見はありません。'));
  }
  async function send(payload) {
    try {
      await ctx.api.post('/api/waiso-auth/findings/decide', payload);
      ctx.notify('判定を記録しました。次の審査（waiso_check）から使われます。', 'info');
    } catch (err) {
      ctx.notify(err.message.replace(/^POST \S+: \d+ /, ''), 'error');
    }
  }
  fill(root, h('h2', { class: 'section-title' }, '所見'),
    h('p', { class: 'hint' }, '審査（waiso_check）が記録した所見です。重大な不適合と軽微な不適合は差戻し、懸念事項は注意です。'),
    h('div', { class: 'toolbar' }, ...Object.values(pickers)), count, body);
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
