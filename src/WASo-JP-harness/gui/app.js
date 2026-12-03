// 管理画面で最初に読み込むファイル。GET /api/events のサーバープッシュで状態を受け、各ビューに渡す
// （docs/society/design-gui.md「状態の受信」）。URL に ?mode=poll があるときは、2 秒ごとに /api/state を読む（G0 の試験）。
// ビューはタブで切り替える。ほかのハーネスのビュー（/api/harnesses）は、モジュールを読み込んでタブに足す。

import { api, withSession } from './modules/api.js';
import { h, fill } from './modules/dom.js';
import { POLL_MS, normalizeState } from './modules/model.js';
import { createSummary } from './modules/summary.js';
import { createFlow } from './modules/flow.js';
import { createAgents } from './modules/agents.js';
import { createMessages } from './modules/messages.js';
import { createTasks } from './modules/tasks.js';
import { createInstructions } from './modules/instructions.js';
import { createReviews } from './modules/reviews.js';
import { createStats } from './modules/stats.js';
import { createStateMachines } from './modules/statemachine.js';
import { createHistory } from './modules/history.js';
import { createTrial } from './trial/trial.js';
import { timing } from './trial/timing.js';

const byId = (id) => document.getElementById(id);
const dialog = byId('text-dialog');
const POLL_MODE = new URLSearchParams(location.search).get('mode') === 'poll';
const views = [
  { id: 'agents', title: 'エージェント' },
  { id: 'messages', title: 'メッセージ' },
  { id: 'work', title: 'タスクと指示' },
  { id: 'machines', title: '状態機械' },
  { id: 'history', title: '遷移の履歴' },
  { id: 'trial', title: '試験' },
  { id: 'stats', title: '統計' },
];

function showText(title, text, note = '') {
  dialog.querySelector('#text-dialog-title').textContent = title;
  dialog.querySelector('[data-note]').textContent = note;
  dialog.querySelector('[data-body]').textContent = text;
  dialog.showModal();
}

const ctx = {
  api, refresh, showText, show,
  pollMode: POLL_MODE,
  notify: (text, kind) => summary.notify(text, kind),
  showPending: () => { show('messages'); messages.showPending(); },
  selectAgent: (id) => agents.select(id),
  selectedAgent: () => agents.selected(),
  agentSelected: () => flow.refresh(),
  toggleFold: (id) => { flow.toggleFold(id); agents.refresh(); },
  isFolded: (id) => flow.isFolded(id),
  showHistory: (obj, id) => { historyView.filter({ obj, id }); show('history'); },
  hideTabs: (hidden) => { byId('tabs').hidden = hidden; },
  latest: () => last,
};

const summary = createSummary(byId('summary'), ctx);
const messages = createMessages(byId('messages'), ctx);
const agents = createAgents(byId('agent-head'), byId('agent-tree'), byId('context-panel'), ctx);
const flow = createFlow(byId('flow'), ctx);
const stats = createStats(byId('stats'), ctx);
const historyView = createHistory(byId('history'), ctx);
const trial = createTrial(byId('trial'), ctx);
const machines = createStateMachines(byId('machines'), ctx);
for (const [id, panel] of [['stats', stats], ['history', historyView], ['trial', trial], ['machines', machines]]) {
  views.find((v) => v.id === id).panel = panel;
}
const panels = [summary, agents, flow, messages, createTasks(byId('tasks'), ctx), createReviews(byId('reviews'), ctx),
  createInstructions(byId('instructions'), ctx), stats, historyView, trial, machines];

function renderTabs() {
  const current = location.hash.slice(1) || 'agents';
  fill(byId('tabs'), views.map((v) =>
    h('a', { href: `#${v.id}`, 'aria-current': v.id === current ? 'page' : null }, v.title)));
  for (const el of document.querySelectorAll('.view')) el.hidden = el.dataset.view !== current;
  for (const v of views) v.panel?.activate?.(v.id === current);
  timing.pageShown(current);
}

function show(id) {
  if (location.hash !== `#${id}`) location.hash = id;
  else renderTabs();
}

// ほかのハーネスのビュー。モジュールは createXxx(root, ctx) を持ち、update(state) と activate(on) を返す。
async function loadHarnesses() {
  for (const harness of await api.harnesses()) {
    const mod = await import(harness.module);
    for (const v of harness.views) {
      const section = h('section', { class: 'view', 'data-view': v.id, 'aria-label': v.title, hidden: true });
      document.querySelector('main').append(section);
      const panel = mod[v.export](section, ctx);
      views.push({ ...v, panel });
      panels.push(panel);
    }
  }
}

// ---- 状態の受信 ----

let last = null;
let latest = null;
let drawing = false;

// 同じ起動で、書き込みの回数が増えていない状態は捨てる（design-gui.md「SSE」）。
function stale(s) {
  return last && s.boot === last.boot && s.write_count <= last.write_count && s.write_count > 0;
}

async function draw(state) {
  await Promise.all(panels.map(async (panel) => {
    try {
      await panel.update(state);
    } catch (err) {
      console.error(err);
      summary.notify(`画面の更新でエラーが出ました: ${err.message}`, 'error');
    }
  }));
  timing.displayed(state);
}

async function accept(raw) {
  const s = normalizeState(raw);
  if (stale(s)) return;
  latest = s;
  if (drawing) return;
  drawing = true;
  while (latest) {
    const next = latest;
    latest = null;
    last = next;
    await draw(next);
  }
  drawing = false;
}

// /api/state を 1 回読んで accept に入れる。ビューは、POST の後にこの関数を呼べる。
async function refresh() {
  try {
    await accept(await api.state());
    summary.setConnection({ ok: true, at: new Date() });
  } catch (err) {
    summary.setConnection({ ok: false, error: err });
  }
}

function connect() {
  const source = new EventSource(withSession('/api/events'));
  source.addEventListener('state', (e) => accept(JSON.parse(e.data)));
  source.addEventListener('open', () => summary.setConnection({ ok: true, at: new Date() }));
  source.addEventListener('error', () => summary.setConnection({ ok: false, dropped: true }));
}

async function poll() {
  await refresh();
  setTimeout(poll, POLL_MS);
}

// ---- ペアリング ----

function replaceHash(hash) {
  window.history.replaceState(null, '', `${location.pathname}${location.search}${hash}`);
}

async function pairFromFragment() {
  if (!location.hash.startsWith('#pair=')) return;
  const tau = location.hash.slice('#pair='.length);
  replaceHash('#agents');
  try {
    await api.pair(tau);
    summary.notify('管理システムと、このブラウザーをペアリングしました。');
  } catch (err) {
    summary.forbidden(err.forbidden
      ? 'ほかのクライアントが、先にセッショントークンを受け取りました。管理システムを再起動してください。'
      : `ペアリングできませんでした: ${err.message}`);
  }
}

for (const dlg of document.querySelectorAll('dialog')) dlg.querySelector('[data-close]')?.addEventListener('click', () => dlg.close());
window.addEventListener('hashchange', renderTabs);
timing.install(ctx);
pairFromFragment()
  .then(loadHarnesses)
  .catch((err) => summary.notify(`ほかのハーネスのビューを読めませんでした: ${err.message}`, 'error'))
  .finally(() => {
    renderTabs();
    if (POLL_MODE) poll();
    else connect();
  });
