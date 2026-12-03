// 状態機械のビュー（docs/society/design-gui.md「状態機械のビュー」）。
// M_x ごとに、状態ごとの対象の数と、辺ごとの遷移の数を表にする。定義の外の状態と辺は「定義の外」と書く。
// 状態を選ぶと、その状態の対象の表を出す。表の行から、遷移の履歴を開ける。

import { h, fill, badge } from './dom.js';
import { MACHINES, edgeCounts, outside, stateCounts } from './machines.js';
import { formatTime, toneOf } from './model.js';

const NAME_KEYS = ['name', 'title', 'snd', 'owner', 'censor'];

function objectsOf(state, name) {
  return state[MACHINES[name].table] ?? [];
}

function objectTable(name, objects, ctx) {
  const column = MACHINES[name].column ?? 'state';
  return h('table', { class: 'stats-table' },
    h('thead', {}, h('tr', {}, ['ID', '名前か題名', '状態', '作った時刻', ''].map((c) => h('th', { scope: 'col' }, c)))),
    h('tbody', {}, objects.map((o) => h('tr', {},
      h('td', {}, String(o.id)),
      h('td', {}, String(NAME_KEYS.map((k) => o[k]).find((v) => v != null) ?? '')),
      h('td', {}, badge(o[column] ?? '', toneOf(o[column]))),
      h('td', {}, formatTime(o.created ?? o.started)),
      h('td', {}, h('button', { type: 'button', class: 'button small', onclick: () => ctx.showHistory(name, o.id) }, '履歴'))))));
}

function edgeTable(name, state, extra) {
  const edges = edgeCounts(name, state.transition_counts);
  const keys = [...MACHINES[name].edges.map(([a, b]) => `${a ?? '⊥'}→${b}`), ...extra.edges];
  return h('table', { class: 'stats-table' }, h('tbody', {}, keys.map((key) => h('tr',
    { 'data-tone': (edges.get(key) ?? 0) === 0 ? 'muted' : null },
    h('td', {}, key), h('td', {}, String(edges.get(key) ?? 0)),
    h('td', {}, extra.edges.includes(key) ? '定義の外' : '')))));
}

function machineSection(name, state, ctx, chosen, choose) {
  const m = MACHINES[name];
  const objects = objectsOf(state, name);
  const extra = outside(name, state.transition_counts, objects);
  const stateButtons = [...stateCounts(name, objects)].map(([s, n]) => h('button', {
    type: 'button', class: 'button small', 'aria-pressed': String(chosen === `${name}:${s}`),
    onclick: () => choose(`${name}:${s}`),
  }, `${s}${extra.states.includes(s) ? '（定義の外）' : ''} ${n}`));
  const selected = chosen?.startsWith(`${name}:`) ? chosen.slice(name.length + 1) : null;
  const column = m.column ?? 'state';
  return h('section', { class: 'stack' },
    h('h3', {}, `${m.title}（${objects.length} 件）`),
    h('div', { class: 'actions' }, stateButtons),
    h('details', {}, h('summary', {}, '遷移の辺と記録の数'), edgeTable(name, state, extra)),
    selected != null ? objectTable(name, objects.filter((o) => String(o[column]) === selected), ctx) : null);
}

export function createStateMachines(root, ctx) {
  let state = null;
  let chosen = null;
  let key = '';

  function render() {
    if (!state) return;
    fill(root, Object.keys(MACHINES).map((name) => machineSection(name, state, ctx, chosen, (c) => {
      chosen = chosen === c ? null : c;
      render();
    })));
  }

  return {
    update(next) {
      state = next;
      const k = `${next.boot}:${next.write_count}:${chosen}`;
      if (k === key) return;
      key = k;
      render();
    },
  };
}
