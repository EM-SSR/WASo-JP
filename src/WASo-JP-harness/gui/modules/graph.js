// エージェントの木から、表示する範囲を決めて mermaid の定義を作る。DOM を使わないので node で確かめられる。
//
// 表示するノードの数を budget 以下にする。人が読めるノードリンク図は 20 ノード前後までで
// （docs/society/survey/visualization.md「人間が読めるノードリンク図の規模」）、既定の budget は 20 である。
// 減らす順は (1) 終了したエディターとジャッジを親ごとにまとめる (2) 選んだエージェントの周りに絞る
// (3) 終了した枝、深い枝、大きい枝の順に畳む。選んだエージェントと、その祖先は畳まない。

import { buildTree } from './model.js';

export const DEFAULT_OPTIONS = { direction: 'TD', messages: 'open', groupEnded: true, focus: false, budget: 20 };

export const PALETTES = {
  light: { paper: '#ffffff', ink: '#161616', sub: '#4a4a48', faint: '#6b6b68', rule: '#a8a8a4', fill: '#f1f1ef', attn: '#c2410c' },
  dark: { paper: '#1c1c1e', ink: '#ececea', sub: '#bdbdb8', faint: '#8e8e8a', rule: '#5c5c58', fill: '#262628', attn: '#f08c4a' },
};

const OPEN_MESSAGE = ['検閲中', '差戻し', '確認待ち'];
const MESSAGE_LIMIT = 60;
const GROUPED_ROLES = ['エディター', 'ジャッジ'];

const esc = (s) => String(s ?? '').replace(/"/g, "'").replace(/[<>]/g, '');
const startsWithAny = (s, list) => list.some((p) => String(s ?? '').startsWith(p));

export function classOf(state) {
  if (startsWithAny(state, ['検閲待ち'])) return 'attn';
  if (startsWithAny(state, ['終了'])) return 'ended';
  return 'live';
}

function count(node) {
  return node.children.reduce((n, c) => n + 1 + count(c), 0);
}

function ancestorsOf(roots, id) {
  const path = new Set(id ? [id] : []);
  const find = (n) => {
    if (n.agent.id === id) return true;
    const hit = n.children.some(find);
    if (hit) path.add(n.agent.id);
    return hit;
  };
  roots.some(find);
  return path;
}

// 子を、個別に描く子と、役割ごとにまとめる終了した葉に分ける。まとめるのは同じ役割の葉が 2 体以上のときである。
function partition(node, groupEnded, selectedId) {
  const groups = new Map();
  const single = [];
  for (const c of node.children) {
    const endedLeaf = groupEnded && !c.children.length && classOf(c.agent.state) === 'ended'
      && GROUPED_ROLES.includes(c.agent.role) && c.agent.id !== selectedId;
    if (endedLeaf) groups.set(c.agent.role, [...(groups.get(c.agent.role) ?? []), c]);
    else single.push(c);
  }
  for (const [role, list] of groups) {
    if (list.length === 1) { single.push(list[0]); groups.delete(role); }
  }
  return { single, groups };
}

// manual は人の操作で、値が true なら畳み、false なら開く。自動で畳む対象は、manual に入っていない枝である。
function chooseCollapsed(roots, opts, manual, keep, selectedId) {
  const collapsed = new Set([...manual].filter(([, v]) => v).map(([id]) => id));
  const depth = new Map();
  const walk = (n, d) => { depth.set(n, d); n.children.forEach((c) => walk(c, d + 1)); };
  roots.forEach((r) => walk(r, 0));
  const visible = () => {
    let n = 0;
    const visit = (node) => {
      n += 1;
      if (collapsed.has(node.agent.id)) return;
      const { single, groups } = partition(node, opts.groupEnded, selectedId);
      n += groups.size;
      single.forEach(visit);
    };
    roots.forEach(visit);
    return n;
  };
  const budget = opts.budget;
  const ended = (n) => Number(classOf(n.agent.state) === 'ended');
  const candidates = [...depth.keys()]
    .filter((n) => n.children.length && !keep.has(n.agent.id) && !manual.has(n.agent.id))
    .sort((a, b) => ended(b) - ended(a) || depth.get(b) - depth.get(a) || count(b) - count(a));
  for (const n of candidates) {
    if (visible() <= budget) break;
    collapsed.add(n.agent.id);
  }
  return collapsed;
}

function focusRoots(roots, selectedId) {
  const keep = ancestorsOf(roots, selectedId);
  const prune = (n) => {
    if (n.agent.id === selectedId) return n;
    const kids = n.children.filter((c) => keep.has(c.agent.id)).map(prune);
    return { ...n, children: kids, hiddenSiblings: n.children.length - kids.length };
  };
  return roots.filter((r) => keep.has(r.agent.id)).map(prune);
}

function agentLabel(agent, folded) {
  const lines = [esc(agent.name ?? agent.id), esc(agent.state)];
  if (agent.context_id != null) lines.push(`ctx ${agent.context_id}`);
  if (folded) lines.push(`＋${folded} 体`);
  return lines.join('<br/>');
}

// 木を辿って、ノードと起動の辺を out に書く。shownOf は、エージェントの ID から表示するノードへの対応である。
function emitTree(out, roots, collapsed, selectedId, groupEnded) {
  const emit = (node, parentId) => {
    const a = node.agent;
    const folded = collapsed.has(a.id) && node.children.length ? count(node) : 0;
    const id = out.node({ type: 'agent', id: a.id }, agentLabel(a, folded), classOf(a.state));
    if (folded) out.line(`  class ${id} folded`);
    out.shownOf.set(a.id, id);
    if (parentId) out.line(`  ${parentId} --> ${id}`);
    if (node.hiddenSiblings) out.line(`  ${id} -.- ${out.node({ type: 'unfocus' }, `ほか ${node.hiddenSiblings} 体`, 'summary', true)}`);
    if (folded) {
      const mark = (n) => n.children.forEach((c) => { out.shownOf.set(c.agent.id, id); mark(c); });
      return mark(node);
    }
    const { single, groups } = partition(node, groupEnded, selectedId);
    single.forEach((c) => emit(c, id));
    for (const [role, list] of groups) {
      const g = out.node({ type: 'group', parent: a.id, role }, `${esc(role)} ${list.length} 体<br/>終了`, 'summary', true);
      out.line(`  ${id} --> ${g}`);
      list.forEach((c) => out.shownOf.set(c.agent.id, g));
    }
  };
  roots.forEach((r) => emit(r, null));
}

// メッセージの点線。畳んだ枝のメッセージは、表示しているノードの組ごとに通数でまとめる。
function emitMessages(out, agents, messages, mode) {
  if (mode === 'none') return;
  const byName = new Map(agents.map((a) => [a.name, a.id]));
  const pairs = new Map();
  const picked = messages.filter((m) => m.act === 'send' && (mode === 'all' || startsWithAny(m.state, OPEN_MESSAGE)));
  for (const m of picked.slice(0, MESSAGE_LIMIT)) {
    const s = out.shownOf.get(byName.get(m.snd));
    const r = out.shownOf.get(byName.get(m.rcv));
    if (!s || !r || s === r) continue;
    const p = pairs.get(`${s}>${r}`) ?? { s, r, n: 0, open: 0 };
    p.n += 1;
    p.open += Number(startsWithAny(m.state, OPEN_MESSAGE));
    pairs.set(`${s}>${r}`, p);
  }
  for (const p of pairs.values()) {
    out.line(`  ${p.s} -. "${p.open ? `${p.n} 通（途中 ${p.open}）` : `${p.n} 通`}" .-> ${p.r}`);
  }
}

function classDefs(c) {
  return [
    `  classDef live fill:${c.paper},stroke:${c.ink},stroke-width:1px,color:${c.ink}`,
    `  classDef attn fill:${c.paper},stroke:${c.attn},stroke-width:2.5px,color:${c.ink}`,
    `  classDef ended fill:${c.fill},stroke:${c.rule},stroke-dasharray:4 3,color:${c.faint}`,
    `  classDef summary fill:${c.fill},stroke:${c.rule},color:${c.sub}`,
    '  classDef folded stroke-width:2px',
  ];
}

export function buildView(agents, messages, options = {}, manual = new Map(), selectedId = null, palette = PALETTES.light) {
  const opts = { ...DEFAULT_OPTIONS, ...options };
  let roots = buildTree(agents);
  if (opts.focus && selectedId && agents.some((a) => a.id === selectedId)) roots = focusRoots(roots, selectedId);
  const collapsed = chooseCollapsed(roots, opts, manual, ancestorsOf(roots, selectedId), selectedId);
  const lines = [`flowchart ${opts.direction === 'LR' ? 'LR' : 'TD'}`];
  const nodeMap = new Map();
  const out = {
    shownOf: new Map(),
    line: (l) => lines.push(l),
    node(key, text, cls, pill = false) {
      const id = `n${nodeMap.size}`;
      nodeMap.set(id, key);
      lines.push(`  ${id}${pill ? `(["${text}"])` : `["${text}"]`}:::${cls}`);
      return id;
    },
  };
  emitTree(out, roots, collapsed, selectedId, opts.groupEnded);
  emitMessages(out, agents, messages, opts.messages);
  lines.push(...classDefs(palette));
  return { definition: lines.join('\n'), nodeMap, shown: nodeMap.size, total: agents.length, collapsed };
}
