// タスクの一覧、追加、状態の変更。

import { h, fill, select } from './dom.js';
import { TASK_STATES, toneOf } from './model.js';

const STATE_OPTIONS = TASK_STATES.map((s) => ({ value: s, label: s }));

export function createTasks(root, ctx) {
  const title = h('input', { type: 'text', id: 'task-title', placeholder: '例: COGA の残りのユニットを訳す' });
  const addButton = h('button', { type: 'submit', class: 'button primary' }, '追加');
  const form = h('form', { class: 'inline' }, title, addButton);
  const list = h('div', { class: 'task-list' });
  fill(root, h('label', { class: 'field-label', for: 'task-title' }, 'タスクを追加'), form, list);

  let key = '';

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const text = title.value.trim();
    if (!text) return;
    addButton.disabled = true;
    try {
      await ctx.api.addTask(text);
      title.value = '';
      ctx.notify(`タスク「${text}」を追加しました`);
      await ctx.refresh();
    } catch (err) {
      ctx.notify(`タスクを追加できませんでした: ${err.message}`, 'error');
    } finally {
      addButton.disabled = false;
    }
  });

  async function change(task, sel) {
    sel.disabled = true;
    try {
      await ctx.api.setTask(task.id, sel.value);
      ctx.notify(`タスク ${task.id} を「${sel.value}」にしました`);
    } catch (err) {
      sel.value = task.state;
      ctx.notify(`タスク ${task.id} の状態を変えられませんでした: ${err.message}`, 'error');
    } finally {
      sel.disabled = false;
      await ctx.refresh();
    }
  }

  function row(t) {
    const sel = select(STATE_OPTIONS, t.state, { 'aria-label': `${t.title} の状態`, 'data-tone': toneOf(t.state) });
    sel.addEventListener('change', () => change(t, sel));
    return h('tr', {},
      h('td', {}, h('code', {}, t.id)),
      h('td', {}, t.title),
      h('td', {}, t.owner ?? ''),
      h('td', {}, sel));
  }

  return {
    update(state) {
      const next = JSON.stringify(state.tasks);
      if (next === key) return;
      key = next;
      fill(list, state.tasks.length
        ? h('div', { class: 'table-wrap' }, h('table', {},
          h('thead', {}, h('tr', {}, ['ID', 'タイトル', '担当', '状態'].map((t) => h('th', { scope: 'col' }, t)))),
          h('tbody', {}, state.tasks.map(row))))
        : h('p', { class: 'empty' }, 'タスクは 0 件です。'));
    },
  };
}
