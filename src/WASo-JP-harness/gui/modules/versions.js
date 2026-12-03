// コンテクストの版の一覧と、変更の取消し（docs/society/design-gui.md「3 個の操作の画面」の変更の取消し）。
// 版の行を選ぶと、その版の内容を編集中の内容にする。「この版に取り消す」は、POST /api/context/{id}/revert を呼ぶ。

import { h, fill } from './dom.js';
import { formatTime } from './model.js';

export function createVersions(ctx, loadDraft) {
  const el = h('details', { class: 'versions' });
  let key = '';

  async function load(contextId, version) {
    try {
      const rows = await ctx.api.versions(contextId);
      const v = rows.find((r) => r.version === version);
      if (v) loadDraft(v);
    } catch (err) {
      ctx.notify(`版を読めませんでした: ${err.message}`, 'error');
    }
  }

  async function revert(contextId, version) {
    try {
      const out = await ctx.api.revert(contextId, version);
      ctx.notify(`版 ${version} の内容で、版 ${out.version} を作りました`);
      await ctx.refresh();
    } catch (err) {
      ctx.notify(`取り消せませんでした: ${err.message}`, 'error');
    }
  }

  return {
    el,
    update(context, versions) {
      const mine = context ? versions.filter((v) => v.context_id === context.id) : [];
      const next = JSON.stringify([context?.id, context?.status, mine]);
      if (next === key) return;
      key = next;
      el.hidden = !mine.length;
      const last = Math.max(...mine.map((v) => v.version), 0);
      const draft = context?.status === 'draft';
      fill(el, h('summary', {}, `版の一覧（${mine.length} 個）`),
        h('table', { class: 'stats-table' },
          h('thead', {}, h('tr', {}, ['版', '作った者', '戻した版', '時刻', ''].map((c) => h('th', {}, c)))),
          h('tbody', {}, mine.map((v) => h('tr', {},
            h('td', {}, String(v.version)), h('td', {}, v.author ?? ''), h('td', {}, v.reverts ?? ''),
            h('td', {}, formatTime(v.created)),
            h('td', {},
              draft ? h('button', { type: 'button', class: 'button small', onclick: () => load(context.id, v.version) }, '内容を読み込む') : null,
              draft && v.version < last
                ? h('button', { type: 'button', class: 'button small', onclick: () => revert(context.id, v.version) }, 'この版に取り消す')
                : null))))));
    },
  };
}
