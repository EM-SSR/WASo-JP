// レビューの詳細のダイアログ（docs/society/design-gui.md「レビューの詳細」）。
// エディターの job の表と、反論と判定の表を出す。ジャッジのカナリアの行は、反論の表に入れない。

import { h } from './dom.js';

function table(heads, rows) {
  return h('table', { class: 'stats-table' },
    h('thead', {}, h('tr', {}, heads.map((c) => h('th', { scope: 'col' }, c)))),
    h('tbody', {}, rows.map((cells) => h('tr', {}, cells.map((c) => h('td', {}, String(c ?? '')))))));
}

export function showReview(review, state) {
  const jobs = state.censor_jobs.filter((j) => j.target === 'review' && j.target_id === review.id);
  const rebuttals = state.rebuttals.filter((r) => r.review_id === review.id && r.canary_of == null);
  const dlg = h('dialog', { 'aria-label': `レビュー ${review.id} の詳細` },
    h('div', { class: 'dialog-head' }, h('h2', {}, `レビュー ${review.id}（${review.state}、${review.round} 回目）`),
      h('button', { type: 'button', class: 'button', onclick: () => dlg.close() }, '閉じる')),
    h('h3', {}, `エディターの job（${jobs.length} 件）`),
    table(['回', 'エディター', '状態', 'カナリアに気付いたか'], jobs.map((j) => [j.round, j.censor, j.state,
      j.valid == null ? '―' : (j.valid ? '気付いた' : '見逃した')])),
    h('h3', {}, `反論と判定（${rebuttals.length} 件）`),
    table(['回', '指摘', '反論の理由', '状態', '判定', '判定の理由'], rebuttals.map((r) => [r.round,
      r.finding?.fid ?? (typeof r.finding === 'string' ? r.finding : ''), r.reason, r.state, r.decision, r.judge_reason])));
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg);
  dlg.showModal();
}
