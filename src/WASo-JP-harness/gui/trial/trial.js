// ビュー「試験」（docs/society/design-trial.md「試験の画面」）。
// 版の番号を入れて試験を始め、課題ごとに「始める」と「やめる」を押す。課題 1 では、ほかのビューのタブを隠し、3 個の質問を出す。
// 最後に SUS と TLX の質問紙に答え、結果の表（得点、行ごとの最大値、合否、前の版との比較）を出す。

import { h, fill, badge } from '../modules/dom.js';
import { susForm, tlxForm } from './survey.js';
import { timing } from './timing.js';

const TASK_TEXT = {
  1: '3 個の質問に答える',
  2: '起動前のコンテクストで、同じ段階のファイルを並べ替え、保存する',
  3: '課題 2 の変更を取り消す',
  4: '試験のライターを停止する',
  5: 'メインエージェントに、判断の根拠の説明を求める',
  6: '確認待ちのメッセージを 1 件、承認か差戻しに決める',
  7: 'メインエージェントの終了を許可する',
};

function resultTable(out) {
  if (!out.answered) return h('p', {}, '質問紙の回答がそろっていません。');
  const rows = Object.entries(out.rows).map(([r, v]) => h('tr', {},
    h('td', {}, r), h('td', {}, v.n ? v.max.toFixed(3) : '測定なし'), h('td', {}, String(v.theta)), h('td', {}, String(v.n))));
  return h('div', { class: 'stack' },
    h('p', {}, `SUS ${out.sus}、TLX ${out.tlx.toFixed(1)}、SA ${out.sa == null ? '―' : out.sa.toFixed(2)}`),
    h('table', { class: 'stats-table' },
      h('thead', {}, h('tr', {}, ['行', '最大値（秒）', '最大値の上限（秒）', '測定の数'].map((c) => h('th', {}, c)))),
      h('tbody', {}, rows)),
    h('p', {}, '合否：', badge(out.pass ? '合格' : '不合格', out.pass ? 'ok' : 'danger')),
    h('p', {}, '前の版との比較：', out.worse == null ? '比較する版がありません。'
      : (out.worse.length ? `悪くなった値：${out.worse.join('、')}` : '悪くなった値はありません。')));
}

// 試験の操作。t は { ctx, trial } で、trial は POST /api/trial の応答である。
async function send(t, fn) {
  try {
    return await fn();
  } catch (err) {
    t.ctx.notify(`試験の操作ができませんでした: ${err.message}`, 'error');
    return null;
  }
}

async function flush(t) {
  const rows = timing.take();
  if (t.trial && rows.length) await send(t, () => t.ctx.api.trialTiming(t.trial.trial, rows));
}

function questions(t) {
  const inputs = t.trial.questions.map((q, i) => h('input', { type: 'text', 'aria-label': q, id: `sa-${i}` }));
  const submit = async (e) => {
    e.preventDefault();
    await send(t, () => t.ctx.api.trialAnswer(t.trial.trial, 'sa', inputs.map((x) => x.value.trim())));
    t.ctx.hideTabs(false);
    await flush(t);
    await t.ctx.refresh();
  };
  return h('form', { class: 'stack', onsubmit: submit },
    t.trial.questions.map((q, i) => h('label', { for: `sa-${i}` }, q, inputs[i])),
    h('button', { type: 'submit', class: 'button primary' }, '答える'));
}

function taskRow(t, task, state) {
  const open = state.trial?.task?.task === task.task;
  const act = async (action) => {
    await send(t, () => t.ctx.api.trialTask(t.trial.trial, task.task, action));
    t.ctx.hideTabs(action === 'start' && task.task === 1);
    if (action === 'quit') await flush(t);
    await t.ctx.refresh();
  };
  return h('li', {}, `課題 ${task.task}：${TASK_TEXT[task.task]} `,
    h('button', { type: 'button', class: 'button small', onclick: () => act('start'), disabled: Boolean(state.trial?.task) }, '始める'),
    h('button', { type: 'button', class: 'button small', onclick: () => act('quit'), disabled: !open }, 'やめる'),
    open && task.task === 1 ? questions(t) : null);
}

function surveys(t, resultRoot) {
  const sus = susForm();
  const tlx = tlxForm();
  const answer = async () => {
    await flush(t);
    await send(t, () => t.ctx.api.trialAnswer(t.trial.trial, 'sus', sus.read()));
    const out = await send(t, () => t.ctx.api.trialAnswer(t.trial.trial, 'tlx', tlx.read()));
    if (out) fill(resultRoot, resultTable(out));
  };
  return h('details', {}, h('summary', {}, '全ての課題の後に、質問紙に答える'),
    h('h4', {}, 'SUS'), sus.el, h('h4', {}, 'TLX'), tlx.el,
    h('button', { type: 'button', class: 'button primary', onclick: answer }, '回答を送る'));
}

export function createTrial(root, ctx) {
  const t = { ctx, trial: null };
  const version = h('input', { type: 'number', min: 0, value: 1, id: 'trial-version', size: 4 });
  const tasks = h('ol', { class: 'stack' });
  const survey = h('div', {});
  const result = h('div', {});
  let key = '';

  const begin = async () => {
    t.trial = await send(t, () => ctx.api.startTrial(Number(version.value)));
    if (t.trial) fill(survey, surveys(t, result));
    await ctx.refresh();
  };
  fill(root, h('div', { class: 'actions' }, h('label', { for: 'trial-version' }, '版の番号 '), version,
    h('button', { type: 'button', class: 'button primary', onclick: begin }, '試験を始める')), tasks, survey, result);

  return {
    update(state) {
      if (!t.trial) return;
      if (!state.trial?.task) flush(t);
      // 課題の開閉が変わったときだけ描き直す。質問の入力の途中で描き直すと、入力が消えるからである
      const next = JSON.stringify([t.trial.trial, state.trial?.task?.task ?? null]);
      if (next === key) return;
      key = next;
      fill(tasks, t.trial.tasks.map((task) => taskRow(t, task, state)));
    },
  };
}
