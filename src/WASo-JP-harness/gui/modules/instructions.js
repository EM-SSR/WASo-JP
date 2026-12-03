// メインエージェントへの指示の入力と、送った指示の一覧。

import { h, fill, badge } from './dom.js';
import { INSTRUCTION_STATES, label, toneOf, newestFirst, formatTime } from './model.js';

export function createInstructions(root, ctx) {
  const text = h('textarea', { id: 'instruction-text', rows: 4 });
  const sendButton = h('button', { type: 'submit', class: 'button primary' }, '送信');
  const form = h('form', { class: 'stack' },
    h('label', { class: 'field-label', for: 'instruction-text' }, '指示'),
    text,
    h('div', { class: 'actions' }, sendButton, h('span', { class: 'hint' }, 'Ctrl+Enter でも送信できます')));
  const list = h('ol', { class: 'instruction-list' });
  fill(root, form, h('h3', {}, '送った指示'), list);

  let key = '';

  async function send() {
    const value = text.value.trim();
    if (!value) return;
    sendButton.disabled = true;
    try {
      await ctx.api.sendInstruction(value);
      text.value = '';
      ctx.notify('指示を送りました');
      await ctx.refresh();
    } catch (err) {
      ctx.notify(`指示を送れませんでした: ${err.message}`, 'error');
    } finally {
      sendButton.disabled = false;
    }
  }

  form.addEventListener('submit', (e) => { e.preventDefault(); send(); });
  text.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); send(); }
  });

  return {
    update(state) {
      const next = JSON.stringify(state.instructions);
      if (next === key) return;
      key = next;
      fill(list, state.instructions.length
        ? newestFirst(state.instructions).map((i) => h('li', {},
          h('div', { class: 'msg-line' },
            badge(label(INSTRUCTION_STATES, i.state), toneOf(i.state)),
            h('span', { class: 'muted' }, formatTime(i.created))),
          h('p', { class: 'instruction-text' }, i.text)))
        : h('li', { class: 'empty' }, '送った指示は 0 件です。'));
    },
  };
}
