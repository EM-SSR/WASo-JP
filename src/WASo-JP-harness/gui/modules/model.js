// 表示に使う定数と、/api/state の JSON を読む関数。純粋な関数なので node で確かめられる。
// 状態の名前と段階は docs/society/formalization.md の「状態機械」と「コンテクストの組立て」に合わせる。

export const POLL_MS = 2000;
export const L_MAX = 120000;
export const POINTS_MAX_LINES = 5;

export const STAGES = ['原則', '方針', '資料', '指示'];
export const TASK_STATES = ['未着手', '作業中', '完了', '取下げ'];
export const MESSAGE_STATES = ['下書き', '強いルールで差戻し', '検閲中', '差戻し', '送信済み', '確認待ち', '取下げ', '改訂済み'];
export const PENDING = '確認待ち';
export const CENSORS = ["W'", 'N', 'F'];

export const ROLE_LABELS = {
  o: 'オーケストレーター',
  W: 'ライター',
  "W'": 'エディター（弱いルール）',
  N: 'エディター（近いルール）',
  F: 'エディター（遠いルール）',
  d: 'ジャッジ',
};
export const CENSOR_LABELS = { "W'": '弱い', N: '近い', F: '遠い' };
export const ACT_LABELS = {
  send: 'エージェント間', post: '管理システムへの記載', report: 'チャットへの報告',
  ask: '根拠の説明の要求', stop: '停止の通知',
};
export const LIVE = ['起動', '作業中', '検閲待ち'];
export const CONTEXT_STATUS = { draft: '起動前（編集できる）', sent: '送信済み' };
export const INSTRUCTION_STATES = { queued: '配信待ち', delivered: '配信済み' };

export const label = (map, key) => map[key] ?? String(key ?? '');

// 前方一致で色を決める。「検閲中(2)」のように回の番号が付いた状態も同じ色になる。
const TONES = [
  ['強いルールで差戻し', 'danger'],
  ['差戻し', 'warn'],
  ['確認待ち', 'warn'],
  ['検閲待ち', 'warn'],
  ['検閲中', 'info'],
  ['作業中', 'info'],
  ['起動', 'info'],
  ['送信済み', 'ok'],
  ['完了', 'ok'],
  ['終了', 'muted'],
  ['停止', 'warn'],
  ['cancelled', 'muted'],
  ['取下げ', 'muted'],
  ['queued', 'warn'],
  ['delivered', 'ok'],
  ['draft', 'info'],
  ['sent', 'ok'],
];

export function toneOf(state) {
  const s = String(state ?? '');
  return TONES.find(([prefix]) => s.startsWith(prefix))?.[1] ?? 'neutral';
}

// /api/state の項目と、欠けたときの値を作る関数。列と表は呼ぶたびに新しく作り、ビューの間で共有しない。
const LISTS = ['agents', 'contexts', 'messages', 'censor_jobs', 'tasks', 'reviews', 'pending', 'instructions',
  'launches', 'rebuttals', 'context_versions', 'transition_counts'];
const SCALARS = { mermaid: '', goal: '', write_count: 0, written_at: 0, boot: 0, server_starts: 0, trial: null, session: null };

export function normalizeState(raw) {
  const s = raw ?? {};
  return {
    ...Object.fromEntries(LISTS.map((k) => [k, s[k] ?? []])),
    ...Object.fromEntries(Object.entries(SCALARS).map(([k, v]) => [k, s[k] ?? v])),
    miss_rate: s.miss_rate ?? {},
    grant: Boolean(s.grant),
  };
}

// ans(m_q)：根拠の説明の要求 m_q への回答の状態（WAISO-Auth の gui-operations.md）。
export function answerState(mq, messages, agents) {
  if (messages.some((m) => m.reply === mq.id && m.state === '送信済み')) return '回答済み';
  const agent = agents.find((a) => a.name === mq.rcv);
  return agent && ['停止', '終了'].includes(agent.state) ? '未回答' : '回答待ち';
}

// 親子の木を作る。親の ID が一覧の外を指すエージェントと、循環の中のエージェントは根に出す。
export function buildTree(agents) {
  const nodes = new Map(agents.map((a) => [a.id, { agent: a, children: [] }]));
  const roots = [];
  for (const node of nodes.values()) {
    const parent = node.agent.parent == null ? null : nodes.get(node.agent.parent);
    (parent && parent !== node ? parent.children : roots).push(node);
  }
  const seen = new Set();
  const walk = (n) => {
    if (seen.has(n)) return;
    seen.add(n);
    n.children.forEach(walk);
  };
  roots.forEach(walk);
  for (const node of nodes.values()) {
    if (seen.has(node)) continue;
    const siblings = nodes.get(node.agent.parent).children;
    siblings.splice(siblings.indexOf(node), 1);
    roots.push(node);
    walk(node);
  }
  return roots;
}

export function countBy(items, key, names) {
  const counts = new Map(names.map((n) => [n, 0]));
  for (const item of items) counts.set(item[key], (counts.get(item[key]) ?? 0) + 1);
  return counts;
}

export const isState = (item, state) => String(item.state ?? '').startsWith(state);

// ID の大きい順を新しい順とする。数字の部分は数として比べる（m9 < m10）。
export function newestFirst(items) {
  return [...items].sort((a, b) =>
    String(b.id).localeCompare(String(a.id), 'en', { numeric: true }));
}

// 見逃しの率は 0〜1 で受け取り、百分率で出す。
export function formatRate(v) {
  return typeof v === 'number' && Number.isFinite(v) ? `${(v * 100).toFixed(1)}%` : '—';
}

// 数は UNIX 時刻（10 桁なら秒、13 桁ならミリ秒）、文字列は ISO 8601 として読む。
export function formatTime(v) {
  if (v == null || v === '') return '';
  const ms = typeof v === 'number' ? (v < 1e12 ? v * 1000 : v) : Date.parse(v);
  if (!Number.isFinite(ms)) return String(v);
  return new Date(ms).toLocaleString('ja-JP', { dateStyle: 'short', timeStyle: 'medium' });
}

export const formatLength = (n) => `${Number(n ?? 0).toLocaleString('ja-JP')} / ${L_MAX.toLocaleString('ja-JP')} 字`;

// 段階ごとにファイルをまとめる。index は files の中の位置で、並べ替えと削除に使う。
export function groupByStage(files) {
  const indexed = files.map((file, index) => ({ file, index, stage: Number(file.stage) }));
  const extra = [...new Set(indexed.map((x) => x.stage).filter((s) => !(s in STAGES)))];
  return [...STAGES.keys(), ...extra].map((stage) => ({
    stage,
    name: STAGES[stage] ?? `段階 ${stage}`,
    items: indexed.filter((x) => Object.is(x.stage, stage)),
  }));
}

// 同じ段階の中で、隣のファイルと入れ替える。dir は -1（上）か 1（下）。
export function moveWithinStage(files, index, dir) {
  const stage = files[index].stage;
  let j = index + dir;
  while (j >= 0 && j < files.length && files[j].stage !== stage) j += dir;
  if (j < 0 || j >= files.length) return files;
  const next = [...files];
  [next[index], next[j]] = [next[j], next[index]];
  return next;
}

// 要点はサーバーの型（文字列か行の配列）のまま返す。
export function pointsToText(points) {
  return Array.isArray(points) ? points.join('\n') : String(points ?? '');
}

export function textToPoints(text, original) {
  if (!Array.isArray(original)) return text;
  return text.split('\n').map((l) => l.trimEnd()).filter((l) => l !== '');
}

export const countLines = (text) => text.split('\n').filter((l) => l.trim() !== '').length;

export const jobsOf = (jobs, msgId) => jobs.filter((j) => j.msg_id === msgId);
