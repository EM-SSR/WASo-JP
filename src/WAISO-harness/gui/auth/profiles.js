// 「プロファイル」のビュー。分野ごとの規格、規則の状態、検査、成果物の型、工程を並べる（formalization/gui.md）。
// 分野 0 の規格と規則（ドキュメントと工程）は、全ての分野に数える。

import { h, fill } from '/modules/dom.js';

function card(p) {
  const states = Object.entries(p.rules).map(([s, n]) => `${s} ${n}`).join('、');
  return h('section', { class: 'card stack' },
    h('h3', {}, `分野 ${p.domain}`),
    h('dl', { class: 'facts' },
      h('dt', {}, '規格'), h('dd', {}, `${p.standards} 本`),
      h('dt', {}, 'ルール'), h('dd', {}, states),
      h('dt', {}, '成果物の型'), h('dd', {}, p.types.join('、') || '—'),
      h('dt', {}, '検査'), h('dd', {}, p.checks.join('、')),
      h('dt', {}, '工程のモデル'), h('dd', {}, p.model ? `${p.model}（成果物 ${p.deliverables} 行）` : '成果物の表がまだない')));
}

export function createProfiles(root, ctx) {
  const body = h('div', { class: 'stack' });
  async function load() {
    const profiles = await ctx.api.get('/api/waiso-auth/profiles');
    fill(body, profiles.map(card));
  }
  fill(root, h('h2', { class: 'section-title' }, 'プロファイル'),
    h('p', { class: 'hint' }, '分野ごとの審査の材料です。ルールの承認は「承認リクエスト」で、所見は「所見」で見ます。'), body);
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
