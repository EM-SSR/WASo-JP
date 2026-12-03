// 状態機械 M_x の状態の列と、定義した遷移の辺（docs/society/design-gui.md「状態機械のビュー」）。
// 純粋な定数と関数なので、node --test で確かめられる。辺の元の null は ⊥（行を追加したときの遷移の元）である。

export const BOTTOM = null;
const STOP_FROM = ['起動', '作業中', '検閲待ち'];

export const MACHINES = {
  agent: {
    title: 'エージェント', table: 'agents',
    states: ['起動', '作業中', '検閲待ち', '停止', '終了'],
    edges: [[BOTTOM, '作業中'], ['作業中', '終了'], ...STOP_FROM.map((s) => [s, '停止']), ['停止', '終了']],
  },
  msg: {
    title: 'メッセージ', table: 'messages',
    states: ['下書き', '強いルールで差戻し', '検閲中', '差戻し', '改訂済み', '送信済み', '確認待ち', '取下げ'],
    edges: [[BOTTOM, '検閲中'], [BOTTOM, '送信済み'], ['検閲中', '送信済み'], ['検閲中', '差戻し'], ['検閲中', '確認待ち'],
      ['差戻し', '改訂済み'], ['確認待ち', '送信済み'], ['確認待ち', '差戻し'],
      ...['下書き', '強いルールで差戻し', '検閲中', '差戻し'].map((s) => [s, '取下げ'])],
  },
  task: {
    title: 'タスク', table: 'tasks',
    states: ['未着手', '作業中', '完了', '取下げ'],
    edges: [[BOTTOM, '未着手'], ['未着手', '作業中'], ['未着手', '完了'], ['未着手', '取下げ'], ['作業中', '完了'], ['作業中', '取下げ']],
  },
  review: {
    title: 'レビュー', table: 'reviews',
    states: ['強いルール', '強いルールで差戻し', '検閲中', '対応中', '確認待ち', '完了', '取下げ'],
    edges: [[BOTTOM, '強いルール'], ['強いルール', '強いルールで差戻し'], ['強いルール', '検閲中'], ['強いルールで差戻し', '検閲中'],
      ['検閲中', '完了'], ['検閲中', '対応中'], ['検閲中', '確認待ち'], ['対応中', '検閲中'], ['対応中', '完了'],
      ['対応中', '確認待ち'], ['対応中', '強いルールで差戻し'], ['確認待ち', '完了'], ['確認待ち', '取下げ'],
      ...['強いルール', '検閲中', '対応中', '強いルールで差戻し'].map((s) => [s, '取下げ'])],
  },
  job: {
    title: 'エディターの job', table: 'censor_jobs',
    states: ['ready', 'launched', 'done', 'missed', 'cancelled'],
    edges: [[BOTTOM, 'ready'], ['ready', 'launched'], ['launched', 'done'], ['launched', 'missed'],
      ['ready', 'cancelled'], ['launched', 'cancelled']],
  },
  rebut: {
    title: '反論', table: 'rebuttals',
    states: ['ready', 'launched', 'judged', 'done', 'cancelled'],
    edges: [[BOTTOM, 'ready'], ['ready', 'launched'], ['launched', 'judged'], ['judged', 'done'], ['judged', 'ready'],
      ['ready', 'done'], ['launched', 'done'], ['ready', 'cancelled'], ['launched', 'cancelled']],
  },
  ctx: {
    title: 'コンテクスト', table: 'contexts', column: 'status',
    states: ['draft', 'sent', 'rejected'],
    edges: [[BOTTOM, 'draft'], ['draft', 'sent'], ['draft', 'rejected'], ['draft', 'draft']],
  },
};

const VERSION = /^版 \d+$/;

// transition_counts の行を、M_x の辺ごとの数 N_x(s → s') にする。版 n → 版 n+1 は draft → draft にまとめる。
export function edgeCounts(machine, counts) {
  const out = new Map();
  for (const c of counts.filter((row) => row.machine === machine)) {
    const versions = VERSION.test(c.from_state ?? '') && VERSION.test(c.to_state ?? '');
    const key = versions ? 'draft→draft' : `${c.from_state ?? '⊥'}→${c.to_state}`;
    out.set(key, (out.get(key) ?? 0) + c.n);
  }
  return out;
}

// 定義の外の辺と状態。記録にあって、定義にないものである。
export function outside(name, counts, objects) {
  const m = MACHINES[name];
  const defined = new Set(m.edges.map(([a, b]) => `${a ?? '⊥'}→${b}`));
  const edges = [...edgeCounts(name, counts).keys()].filter((k) => !defined.has(k));
  const column = m.column ?? 'state';
  const states = [...new Set(objects.map((o) => o[column]).filter((s) => s != null && !m.states.includes(s)))];
  return { edges, states };
}

// N_x(s)：状態ごとの対象の数。定義の外の状態も数える。
export function stateCounts(name, objects) {
  const column = MACHINES[name].column ?? 'state';
  const out = new Map(MACHINES[name].states.map((s) => [s, 0]));
  for (const o of objects) out.set(o[column], (out.get(o[column]) ?? 0) + 1);
  return out;
}
