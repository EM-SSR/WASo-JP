// レビューの一覧。「終わっていない」と「全て」を切り替える。人間が、確認待ちのレビューの残った指摘を読み、承認（完了）か取下げを決める。
// 同じ形の判断を 1 件ずつ押させないため、確認待ちの全てをまとめて承認するボタンも置く。

import { h, fill } from './dom.js';
import { showReview } from './reviewdetail.js';

const OPEN = ['確認待ち', '対応中', '検閲中', '強いルールで差戻し'];

const findingsOf = (r) => (typeof r.findings === 'string' ? JSON.parse(r.findings || '[]') : r.findings ?? []);

function findingsText(r) {
  return findingsOf(r).map((f) => `- ${f.fid ?? ''} [${f.censor ?? ''}] ${f.rule ?? ''}：「${f.quote ?? ''}」 ${f.basis ?? ''}`).join('\n');
}

export function createReviews(root, ctx) {
  const all = h('button', { type: 'button', class: 'button primary' }, '確認待ちを全て承認');
  const list = h('div', { class: 'task-list' });
  const scope = h('select', { 'aria-label': '表示するレビュー' },
    h('option', { value: 'open' }, '終わっていない'), h('option', { value: 'all' }, '全て'));
  fill(root, h('div', { class: 'inline' }, scope, all), list);

  let key = '';
  let pending = [];
  let state = null;
  scope.addEventListener('change', () => { key = ''; if (state) render(state); });

  async function decide(ids, decision) {
    all.disabled = true;
    try {
      for (const id of ids) await ctx.api.decideReview(id, decision);
      ctx.notify(`レビュー ${ids.join('、')} を「${decision === 'approve' ? '完了' : '取下げ'}」にしました`);
    } catch (err) {
      ctx.notify(`レビューを決められませんでした: ${err.message}`, 'error');
    } finally {
      all.disabled = false;
      await ctx.refresh();
    }
  }

  all.addEventListener('click', () => {
    if (pending.length && confirm(`確認待ちのレビュー ${pending.length} 件を承認します。`)) decide(pending.map((r) => r.id), 'approve');
  });

  function row(r) {
    const n = findingsOf(r).length;
    return h('tr', {},
      h('td', {}, h('code', {}, r.id)),
      h('td', {}, r.owner ?? ''),
      h('td', {}, `${r.state}（${r.round} 回目）`),
      h('td', {}, h('button', { type: 'button', class: 'button', onclick: () => ctx.showText(`レビュー ${r.id} の指摘（${n} 件）`, findingsText(r), r.paths ?? '') }, `指摘 ${n} 件`),
        h('button', { type: 'button', class: 'button', onclick: () => showReview(r, state) }, '詳細')),
      // ライターがまだ検閲を受けているレビューは、閉じると作業が止まるので決めさせない
      h('td', {}, r.state === '確認待ち'
        ? [h('button', { type: 'button', class: 'button', onclick: () => decide([r.id], 'approve') }, '承認'),
          h('button', { type: 'button', class: 'button', onclick: () => decide([r.id], 'withdraw') }, '取下げ')]
        : (OPEN.includes(r.state) ? 'ライターが対応中' : '')));
  }

  function render(s) {
      const open = scope.value === 'all' ? s.reviews : s.reviews.filter((r) => OPEN.includes(r.state));
      const next = JSON.stringify([scope.value, open.map((r) => [r.id, r.state, r.round])]);
      if (next === key) return;
      key = next;
      pending = open.filter((r) => r.state === '確認待ち');
      all.hidden = pending.length === 0;
      fill(list, open.length
        ? h('div', { class: 'table-wrap' }, h('table', {},
          h('thead', {}, h('tr', {}, ['ID', 'ライター', '状態', '指摘', '決める'].map((t) => h('th', { scope: 'col' }, t)))),
          h('tbody', {}, open.map(row))))
        : h('p', { class: 'empty' }, 'レビューは 0 件です。'));
  }

  return {
    update(next) {
      state = next;
      render(next);
    },
  };
}
