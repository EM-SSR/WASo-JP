// 遷移の履歴のビュー（docs/society/design-gui.md「遷移の履歴のビュー」）。
// GET /api/history の遷移の記録 H と events を、絞り込みの条件で表にする。書き込みの回数が増えたら読み直す。

import { h, fill } from './dom.js';
import { formatTime } from './model.js';

const FIELDS = [['obj', '対象の種類'], ['id', '対象の ID'], ['actor', '行った者'], ['kind', 'イベントの種類']];

function table(heads, rows) {
  return h('table', { class: 'stats-table' },
    h('thead', {}, h('tr', {}, heads.map((c) => h('th', { scope: 'col' }, c)))),
    h('tbody', {}, rows.map((cells) => h('tr', {}, cells.map((c) => h('td', {}, String(c ?? '')))))));
}

export function createHistory(root, ctx) {
  const inputs = Object.fromEntries(FIELDS.map(([k]) => [k, h('input', { type: 'text', id: `history-${k}`, size: 12 })]));
  const form = h('form', { class: 'actions' },
    FIELDS.map(([k, label]) => h('label', { for: `history-${k}` }, label, ' ', inputs[k])),
    h('button', { type: 'submit', class: 'button' }, '絞り込む'));
  const body = h('div', { class: 'stack' });
  fill(root, form, body);
  let active = false;
  let seen = -1;

  async function load() {
    const filters = Object.fromEntries(FIELDS.map(([k]) => [k, inputs[k].value.trim()]).filter(([, v]) => v));
    try {
      const out = await ctx.api.history(filters);
      fill(body,
        h('p', {}, `遷移の記録：条件に合う ${out.total} 件のうち、新しい ${out.transitions.length} 件`),
        table(['時刻', '対象の種類', 'ID', '遷移の前', '遷移の後', 'イベント', '行った者'],
          out.transitions.map((t) => [formatTime(t.at), t.machine, t.object_id, t.from_state ?? '⊥', t.to_state, t.event, t.actor])),
        h('h3', {}, 'イベント'),
        table(['時刻', '種類', '値'], out.events.map((e) => [formatTime(e.t), e.kind, JSON.stringify(e.data)])));
    } catch (err) {
      ctx.notify(`遷移の履歴を読めませんでした: ${err.message}`, 'error');
    }
  }

  form.addEventListener('submit', (e) => { e.preventDefault(); load(); });
  return {
    update(state) {
      if (active && state.write_count !== seen) {
        seen = state.write_count;
        load();
      }
    },
    activate(on) {
      active = on;
      if (on) load();
    },
    filter({ obj, id }) {
      inputs.obj.value = obj ?? '';
      inputs.id.value = id == null ? '' : String(id);
    },
  };
}
