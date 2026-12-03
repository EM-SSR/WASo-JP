// エージェントの停止と、根拠の説明の要求のダイアログ（docs/society/design-gui.md「3 個の操作の画面」）。
// 停止は、dry_run の変わる対象の一覧 Eff を確認のダイアログに出してから行う。質問は、確認のダイアログを出さない。

import { h, fill } from './dom.js';

const EFF_LABELS = { agents: 'エージェント', messages: 'メッセージ', reviews: 'レビュー', jobs: 'エディターの job',
  rebuttals: '反論', tasks: 'タスク（持ち主を人間にする）' };

function modal(title, ...content) {
  const dlg = h('dialog', { 'aria-label': title },
    h('div', { class: 'dialog-head' }, h('h2', {}, title),
      h('button', { type: 'button', class: 'button', onclick: () => dlg.close() }, '閉じる')),
    ...content);
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg);
  dlg.showModal();
  return dlg;
}

export async function confirmStop(agent, ctx) {
  let eff;
  try {
    eff = await ctx.api.stop(agent.id, { dry_run: true });
  } catch (err) {
    ctx.notify(`停止の対象を読めませんでした: ${err.message}`, 'error');
    return;
  }
  const note = h('textarea', { rows: 3, id: 'stop-note' });
  const list = h('dl', { class: 'facts' }, Object.entries(EFF_LABELS).map(([k, label]) =>
    [h('dt', {}, `${label}（${eff[k].length} 件）`), h('dd', {}, eff[k].join('、') || '―')]));
  const run = async () => {
    try {
      await ctx.api.stop(agent.id, { note: note.value.trim() });
      ctx.notify(`${agent.name} を停止しました`);
      dlg.close();
      await ctx.refresh();
    } catch (err) {
      ctx.notify(`停止できませんでした: ${err.message}`, 'error');
    }
  };
  const dlg = modal(`${agent.name} を停止する`, h('p', {}, '次の対象の状態が変わります。'), list,
    h('label', { for: 'stop-note' }, 'メモ'), note,
    h('div', { class: 'actions' }, h('button', { type: 'button', class: 'button danger', onclick: run }, '停止する')));
}

export function askReason(agent, ctx) {
  const text = h('textarea', { rows: 4, id: 'ask-text' });
  const send = async () => {
    try {
      const out = await ctx.api.ask(agent.id, text.value);
      ctx.notify(`${agent.name} に根拠の説明を求めました（メッセージ ${out.msg}）`);
      dlg.close();
      await ctx.refresh();
    } catch (err) {
      ctx.notify(`根拠の説明を求められませんでした: ${err.message}`, 'error');
    }
  };
  const dlg = modal(`${agent.name} に根拠を聞く`, h('label', { for: 'ask-text' }, '説明を求める判断'), text,
    h('div', { class: 'actions' }, h('button', { type: 'button', class: 'button primary', onclick: send }, '送る')));
}

// エージェントへの質問の一覧と、回答の状態 ans(m_q)。
export function questionList(agent, state, answerState) {
  const asked = state.messages.filter((m) => m.act === 'ask' && m.rcv === agent.name);
  if (!asked.length) return null;
  const body = h('ul', {});
  fill(body, asked.map((m) => h('li', {}, `${m.content}（${answerState(m, state.messages, state.agents)}）`)));
  return h('details', {}, h('summary', {}, `根拠の説明の要求（${asked.length} 件）`), body);
}
