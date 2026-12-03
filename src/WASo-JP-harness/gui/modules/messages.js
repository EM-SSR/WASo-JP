// メッセージの一覧と詳細。確認待ちのメッセージは、ここで承認か差戻しを決める。

import { h, fill, badge, facts } from './dom.js';
import {
  MESSAGE_STATES, PENDING, ACT_LABELS, CENSOR_LABELS,
  label, toneOf, isState, newestFirst, jobsOf, answerState,
} from './model.js';

const PREVIEW_CHARS = 80;

export function createMessages(root, ctx) {
  const filterSelect = h('select', { id: 'msg-filter' },
    h('option', { value: '' }, 'すべて'),
    MESSAGE_STATES.map((s) => h('option', { value: s }, s)));
  const total = h('span', { class: 'count' });
  const list = h('ul', { class: 'msg-list' });
  const detail = h('div', { class: 'detail msg-detail' });
  fill(root,
    h('div', { class: 'toolbar' },
      h('label', { for: 'msg-filter' }, '状態で絞り込む'), filterSelect, total),
    h('div', { class: 'split' }, h('div', { class: 'msg-list-wrap' }, list), detail));

  let state = null;
  let selected = null;
  let listKey = '';
  let detailKey = '';
  const notes = new Map();   // メッセージの ID ごとの、書きかけのメモ
  const busy = new Set();

  filterSelect.addEventListener('change', () => render());

  // 開いているドロップダウンを保つため、既存の選択肢の文字を書き換える
  function countOptions(all) {
    for (const opt of filterSelect.options) {
      const n = opt.value ? all.filter((m) => isState(m, opt.value)).length : all.length;
      opt.textContent = `${opt.value || 'すべて'}（${n}）`;
    }
  }

  function renderList(all, filter) {
    const shown = newestFirst(filter ? all.filter((m) => isState(m, filter)) : all);
    total.textContent = `${shown.length} 件を表示`;
    const key = JSON.stringify([filter, selected, shown]);
    if (key === listKey) return;
    listKey = key;
    fill(list, shown.length ? shown.map(itemEl) : h('li', { class: 'empty' }, '該当するメッセージは 0 件です。'));
  }

  function render() {
    const all = state.messages;
    countOptions(all);
    renderList(all, filterSelect.value);
    const msg = all.find((m) => m.id === selected) ?? null;
    const jobs = msg ? jobsOf(state.censor_jobs, msg.id) : [];
    const dkey = JSON.stringify([msg, jobs, busy.has(selected)]);
    if (dkey !== detailKey) {
      detailKey = dkey;
      fill(detail, msg ? detailEl(msg, jobs) : h('p', { class: 'empty' }, '一覧からメッセージを選んでください。'));
    }
  }

  function itemEl(m) {
    const firstLine = String(m.content ?? '').split('\n')[0];
    const preview = firstLine.length > PREVIEW_CHARS ? `${firstLine.slice(0, PREVIEW_CHARS)}…` : firstLine;
    return h('li', {},
      h('button', {
        type: 'button', class: 'msg-item', 'aria-pressed': String(m.id === selected),
        onclick: () => { selected = m.id; render(); },
      },
      h('span', { class: 'msg-line' },
        h('code', {}, m.id),
        h('span', { class: 'msg-route' }, `${m.snd ?? ''} → ${m.rcv ?? ''}`),
        badge(m.state, toneOf(m.state))),
      h('span', { class: 'msg-line muted' },
        label(ACT_LABELS, m.act),
        m.round != null ? ` ・ ${m.round} 回目` : '',
        (m.findings?.length ?? 0) > 0 ? ` ・ 指摘 ${m.findings.length} 件` : ''),
      preview ? h('span', { class: 'msg-preview' }, preview) : null));
  }

  function detailEl(m, jobs) {
    const findings = m.findings ?? [];
    return [
      h('h3', {}, `メッセージ ${m.id} `, badge(m.state, toneOf(m.state))),
      facts([
        ['種類', label(ACT_LABELS, m.act)],
        ['送信元', m.snd],
        ['送信先', m.rcv],
        ['会話の ID', m.conv],
        ['返信先の ID', m.reply],
        ['検閲の回', m.round != null ? `${m.round} 回目` : null],
      ]),
      h('h4', {}, '本文'),
      h('pre', { class: 'text-body' }, m.content ?? ''),
      m.act === 'ask' ? answerPair(m) : null,
      h('h4', {}, `検閲の回（${jobs.length} 件）`),
      jobs.length ? table(
        ['回', 'エディター', '状態', '埋め込んだ違反'],
        [...jobs].sort((a, b) => (a.round ?? 0) - (b.round ?? 0)).map((j) => [
          j.round,
          `${j.censor}（${label(CENSOR_LABELS, j.censor)}）`,
          badge(j.state, toneOf(j.state)),
          j.valid === true ? badge('見付けた', 'ok') : j.valid === false ? badge('見逃した', 'danger') : '—',
        ])) : null,
      h('h4', {}, `指摘（${findings.length} 件）`),
      findings.length ? table(
        ['エディター', 'ルール', '該当箇所', '指摘'],
        findings.map((f) => [f.censor, h('code', {}, f.rule ?? ''), h('q', {}, f.quote ?? ''), f.message ?? ''])) : null,
      isState(m, PENDING) ? decisionForm(m) : null,
    ];
  }

  // 根拠の説明の要求 m_q と、その回答 m_r（reply が m_q の ID のメッセージ）の組（design-gui.md「3 個の操作の画面」）
  function answerPair(mq) {
    const replies = state.messages.filter((r) => r.reply === mq.id);
    return [
      h('h4', {}, '回答 ', badge(answerState(mq, state.messages, state.agents), 'info')),
      replies.length
        ? replies.map((r) => h('div', {}, h('p', {}, `メッセージ ${r.id}（${r.state}）`), h('pre', { class: 'text-body' }, r.content ?? '')))
        : h('p', { class: 'empty' }, '回答はまだありません。'),
    ];
  }

  function decisionForm(m) {
    const noteId = `note-${m.id}`;
    const note = h('textarea', {
      id: noteId, rows: 3, value: notes.get(m.id) ?? '', disabled: busy.has(m.id),
      oninput: (e) => notes.set(m.id, e.target.value),
    });
    const decide = async (decision) => {
      busy.add(m.id);
      render();
      try {
        await ctx.api.decide(m.id, decision, notes.get(m.id) ?? '');
        notes.delete(m.id);
        ctx.notify(`メッセージ ${m.id} を${decision === 'approve' ? '承認しました' : '差し戻しました'}`);
      } catch (err) {
        ctx.notify(`メッセージ ${m.id} を決められませんでした: ${err.message}`, 'error');
      } finally {
        busy.delete(m.id);
        await ctx.refresh();
      }
    };
    return h('div', { class: 'decision' },
      h('h4', {}, '確認'),
      h('label', { class: 'field-label', for: noteId }, 'メモ'),
      note,
      h('div', { class: 'actions' },
        h('button', { type: 'button', class: 'button primary', disabled: busy.has(m.id), onclick: () => decide('approve') }, '承認'),
        h('button', { type: 'button', class: 'button danger', disabled: busy.has(m.id), onclick: () => decide('reject') }, '差戻し')));
  }

  return {
    update(next) {
      state = next;
      render();
    },

    showPending() {
      filterSelect.value = PENDING;
      const first = newestFirst(state?.messages.filter((m) => isState(m, PENDING)) ?? [])[0];
      if (first) selected = first.id;
      if (state) render();
      root.closest('section')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    },
  };
}

function table(headers, rows) {
  return h('div', { class: 'table-wrap' },
    h('table', {},
      h('thead', {}, h('tr', {}, headers.map((t) => h('th', { scope: 'col' }, t)))),
      h('tbody', {}, rows.map((cells) => h('tr', {}, cells.map((c) => h('td', {}, c ?? '')))))));
}
