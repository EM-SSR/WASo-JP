// 「評定」のビュー。判定者が LH の規則（美しさ、分かりやすさ、色の調和。決定 41）を、人間が成果物ごとに評定する。
// 途中の成果物では評定は任意で、評定するとエディターの判定より優先する。最終成果物では、人間の評定が必要である。

import { h, fill, badge, select } from '/modules/dom.js';

function row(r, send) {
  const verdict = select(['合格', '違反'].map((v) => ({ value: v, label: v })), r.human || '合格', { 'aria-label': '評定の値' });
  const note = h('input', { type: 'text', value: r.note || '', placeholder: '理由（任意）', 'aria-label': '評定の理由' });
  const save = h('button', { type: 'button', class: 'button small primary',
    onclick: () => send({ rule: r.rule, sha256: r.sha256, z: verdict.value, note: note.value.trim() }) }, '評定する');
  const who = r.eta === 'H' ? badge('人間が判定', 'warn') : badge('エディターが判定', 'info');
  return h('tr', {},
    h('td', {}, h('code', {}, r.rule)), h('td', {}, r.standard), h('td', {}, r.text), h('td', {}, who),
    h('td', {}, r.human ? badge(r.human, r.human === '違反' ? 'danger' : 'ok') : '未評定'),
    h('td', {}, h('div', { class: 'inline' }, verdict, note, save)));
}

export function createRatings(root, ctx) {
  const path = h('input', { type: 'text', placeholder: '成果物のパス（リポジトリーのルートから）', 'aria-label': '成果物のパス',
    size: 60 });
  const status = h('p', { class: 'hint', role: 'status' });
  const body = h('div', { class: 'table-wrap' });
  async function load() {
    if (!path.value.trim()) return;
    const rows = await ctx.api.get('/api/waiso-auth/ratings', { path: path.value.trim() });
    const final = rows.length && rows[0].final;
    fill(status, rows.length ? `${rows.length} 個のルール。${final ? '最終成果物なので、人間の評定が必要です。' : '途中の成果物なので、評定は任意です。'}` : '');
    fill(body, rows.length ? h('table', {},
      h('thead', {}, h('tr', {}, ['ルール', '出典', 'ルールの文', '今の判定者', '人間の評定', '評定する'].map((t) => h('th', {}, t)))),
      h('tbody', {}, rows.map((r) => row(r, send)))) : h('p', { class: 'hint' }, 'この成果物に当てる、判定者が LH の承認したルールはありません。'));
  }
  async function send(payload) {
    try {
      await ctx.api.post('/api/waiso-auth/findings/decide', payload);
      ctx.notify('評定を記録しました。成果物を書き換えると、評定は使われなくなります。', 'info');
      await load();
    } catch (err) {
      ctx.notify(err.message.replace(/^POST \S+: \d+ /, ''), 'error');
    }
  }
  const open = h('button', { type: 'button', class: 'button small',
    onclick: () => load().catch((err) => ctx.notify(err.message, 'error')) }, '読む');
  fill(root, h('h2', { class: 'section-title' }, '評定'),
    h('p', { class: 'hint' }, '美しさ、分かりやすさ、色の調和のルールを、成果物ごとに評定します。評定は成果物の SHA-256 に結び付きます。'),
    h('div', { class: 'toolbar' }, path, open), status, body);
  return { update() {}, activate() {} };
}
