// 「やり直し」のビュー。評価の結果で ISO 9241-210 の活動に戻ったとき、戻った活動を終えるレビューから後の
// 承認済みの成果物を「要更新」に戻す（決定 39、design/formalization.md の redo(p)）。

import { h, fill, select } from '/modules/dom.js';

export function createRedo(root, ctx) {
  const project = h('input', { type: 'text', placeholder: 'プロジェクトのルート', 'aria-label': 'プロジェクトのルート', size: 50 });
  const activity = select([], '', { 'aria-label': '戻る活動' });
  const result = h('p', { class: 'hint', role: 'status' });
  async function loadActivities() {
    const table = await ctx.api.get('/api/waiso-for-design/activities', {});
    fill(activity, ...Object.entries(table).map(([a, review]) => h('option', { value: a }, `${a}（${review} からやり直す）`)));
  }
  async function redo() {
    if (!project.value.trim()) return;
    const out = await ctx.api.post('/api/waiso-for-design/redo', { root: project.value.trim(), activity: activity.value });
    fill(result, out.reopened.length ? `「要更新」に戻した成果物：${out.reopened.join('、')}` : '戻す承認済みの成果物はありません。');
  }
  const run = h('button', { type: 'button', class: 'button small primary',
    onclick: () => redo().catch((err) => ctx.notify(err.message, 'error')) }, 'やり直す');
  fill(root, h('h2', { class: 'section-title' }, 'やり直し'),
    h('p', { class: 'hint' }, '戻る活動を選ぶと、その活動を終えるレビューから後のレビューで出す承認済みの成果物が「要更新」に戻ります。'),
    h('div', { class: 'toolbar' }, project, activity, run), result);
  return {
    update() {},
    activate(on) {
      if (on) loadActivities().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
