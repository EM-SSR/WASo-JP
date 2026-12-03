// 上の帯。目標、タスクの数、人が決める件数、見逃しの率、終了の許可、サーバーとの接続を出す。
// 人が決める件数は、確認待ちのメッセージ、確認待ちのレビュー、ハーネスのビュー（承認リクエストなど）ごとに出し、押すとそのビューを開く。
// 色を付けるのは、人の判断が要る値と接続の失敗である。

import { h, fill, badge } from './dom.js';
import { TASK_STATES, CENSORS, PENDING, countBy, isState, formatRate } from './model.js';

function figure(name, value) {
  return h('span', { class: 'figure' }, h('span', { class: 'figure-name' }, name), value);
}

function pendingItems(state, ctx) {
  return [
    { title: '確認待ちのメッセージ', count: state.messages.filter((m) => isState(m, PENDING)).length, open: () => ctx.showPending() },
    { title: '確認待ちのレビュー', count: state.reviews.filter((r) => r.state === '確認待ち').length, open: () => ctx.show('work') },
    ...state.pending.map((p) => ({ ...p, open: () => ctx.show(p.view) })),
  ];
}

const pendingButton = (i) => h('button', {
  type: 'button', class: 'figure figure-button', 'data-tone': i.count > 0 ? 'warn' : '', onclick: i.open,
}, h('span', { class: 'figure-name' }, i.title), h('strong', {}, String(i.count)));

export function createSummary(root, ctx) {
  const goal = h('p', { class: 'goal' });
  const tasks = h('strong', {});
  const pending = h('span', { class: 'inline' });
  let pendingKey = '';
  const rates = h('strong', {});
  const grant = h('input', { type: 'checkbox', role: 'switch', id: 'grant-switch' });
  const conn = h('span', { class: 'conn', role: 'status' }, '読込み中');
  const starts = h('strong', {});
  const refused = h('p', { class: 'notice', role: 'alert', 'data-tone': 'danger', hidden: true });
  const notice = h('p', { class: 'notice', role: 'status', 'aria-live': 'polite', hidden: true });
  let grantBusy = false;
  let noticeTimer = null;

  grant.addEventListener('change', async () => {
    grantBusy = true;
    grant.disabled = true;
    try {
      await ctx.api.grant(grant.checked);
      ctx.notify(grant.checked ? '終了を許可しました' : '終了の許可を取り消しました');
      await ctx.refresh();
    } catch (err) {
      grant.checked = !grant.checked;
      ctx.notify(`終了の許可を変えられませんでした: ${err.message}`, 'error');
    } finally {
      grantBusy = false;
      grant.disabled = false;
    }
  });

  fill(root,
    h('div', { class: 'bar-main' },
      h('h1', { class: 'title' }, 'WASo 管理'), goal),
    h('div', { class: 'bar-figures' },
      figure('タスク', tasks), pending, figure('見逃しの率', rates), figure('サーバーの起動', starts),
      h('label', { class: 'switch', for: 'grant-switch' }, grant, h('span', {}, '終了を許可')), conn),
    refused, notice);

  function forbidden(text) {
    fill(refused, badge('拒否', 'danger'), ' ', text);
    refused.hidden = false;
  }
  globalThis.addEventListener('waso-forbidden', (e) => forbidden(`管理システムが要求を拒否しました：${e.detail}`));
  globalThis.addEventListener('waso-post-ok', () => { refused.hidden = true; });

  return {
    update(state) {
      goal.textContent = state.goal ? `目標：${state.goal}` : '';
      const counts = countBy(state.tasks, 'state', TASK_STATES);
      tasks.textContent = TASK_STATES.map((s) => `${s} ${counts.get(s)}`).join(' / ');
      const items = pendingItems(state, ctx);
      const key = JSON.stringify(items.map((i) => [i.title, i.count]));
      if (key !== pendingKey) {
        pendingKey = key;
        fill(pending, items.map(pendingButton));
      }
      rates.textContent = CENSORS.map((c) => `${c} ${formatRate(state.miss_rate[c])}`).join(' / ');
      if (!grantBusy) grant.checked = state.grant;
      starts.textContent = `${state.server_starts} 回`;
    },

    forbidden,

    setConnection({ ok, at, error, dropped }) {
      conn.dataset.tone = ok ? '' : 'danger';
      if (ok) conn.textContent = `更新 ${at.toLocaleTimeString('ja-JP')}`;
      else conn.textContent = dropped ? '接続が切断されました。ブラウザーが再接続します。' : `サーバーに接続できません（${error.message}）`;
    },

    notify(text, kind = 'info') {
      clearTimeout(noticeTimer);
      fill(notice, kind === 'error' ? badge('エラー', 'danger') : null, ' ', text);
      notice.hidden = false;
      if (kind !== 'error') noticeTimer = setTimeout(() => { notice.hidden = true; }, 6000);
    },
  };
}
