// 「構造」のビュー。強い規則の指摘を、ディレクトリーの木に数を付けて表示する。
// 検査はファイルを全て読むので、ボタンを押したときと、ビューを初めて開いたときに行う。

import { h, fill } from '/modules/dom.js';

// 指摘のパスから木を作る。ノードの count は、その下の指摘の数である。
function treeOf(findings) {
  const root = { name: '.', children: new Map(), items: [], count: 0 };
  for (const f of findings) {
    const parts = f.path === '.' ? [] : f.path.split('/');
    let node = root;
    node.count += 1;
    for (const part of parts.slice(0, -1)) {
      if (!node.children.has(part)) node.children.set(part, { name: part, children: new Map(), items: [], count: 0 });
      node = node.children.get(part);
      node.count += 1;
    }
    node.items.push(f);
  }
  return root;
}

function findingRow(f, rules) {
  const where = f.path.split('/').pop() + (f.line ? `:${f.line}` : '');
  return h('li', { class: 'finding', title: rules.get(f.rule) ?? '' },
    h('code', { class: 'rule-id' }, f.rule), h('span', { class: 'where' }, where), h('span', {}, f.message));
}

function nodeEl(node, rules, depth) {
  const kids = [...node.children.values()].sort((a, b) => b.count - a.count);
  return h('details', { open: depth < 1 || null },
    h('summary', {}, h('span', { class: 'dir' }, `${node.name}/`), h('span', { class: 'num' }, `${node.count} 件`)),
    node.items.length ? h('ul', { class: 'finding-list' }, node.items.map((f) => findingRow(f, rules))) : null,
    kids.map((k) => nodeEl(k, rules, depth + 1)));
}

function countsTable(result, rules, filter, onPick) {
  const rows = Object.entries(result.counts).sort(([a], [b]) => a.localeCompare(b, 'en', { numeric: true }));
  return h('table', { class: 'rule-counts' },
    h('thead', {}, h('tr', {}, h('th', {}, '規則'), h('th', {}, '内容'), h('th', { class: 'num' }, '指摘'))),
    h('tbody', {}, rows.map(([id, n]) => h('tr', { 'aria-selected': String(filter === id) },
      h('td', {}, h('button', { type: 'button', class: 'link', onclick: () => onPick(filter === id ? '' : id) }, id)),
      h('td', {}, rules.get(id) ?? ''), h('td', { class: 'num' }, String(n))))));
}

export function createStructure(root, ctx) {
  const input = h('input', { type: 'text', value: '.', 'aria-label': '検査するルート', placeholder: 'リポジトリーからの相対パスか、絶対パス' });
  const button = h('button', { type: 'submit', class: 'button primary' }, '検査する');
  const status = h('p', { class: 'hint', role: 'status' });
  const body = h('div', { class: 'structure-body' });
  let result = null;
  let rules = new Map();
  let filter = '';
  let loaded = false;

  const render = () => {
    if (!result) return;
    const shown = filter ? result.findings.filter((f) => f.rule === filter) : result.findings;
    status.textContent = `${result.root}：指摘 ${result.findings.length} 件` + (filter ? `（${filter} の ${shown.length} 件を表示）` : '');
    fill(body,
      countsTable(result, rules, filter, (id) => { filter = id; render(); }),
      shown.length ? nodeEl(treeOf(shown), rules, 0) : h('p', { class: 'empty' }, '指摘はありません。'));
  };

  async function run() {
    button.disabled = true;
    status.textContent = '検査しています。';
    try {
      const [scan, info] = await Promise.all([
        ctx.api.get('/api/organize/scan', { root: input.value.trim() || '.' }),
        ctx.api.get('/api/organize/state', { root: input.value.trim() || '.' })]);
      result = scan;
      rules = new Map(info.rules.map((r) => [r.id, r.text]));
      render();
    } catch (err) {
      status.textContent = '';
      ctx.notify(`検査できませんでした: ${err.message}`, 'error');
    } finally {
      button.disabled = false;
    }
  }

  const form = h('form', { class: 'inline', onsubmit: (e) => { e.preventDefault(); run(); } }, input, button);
  fill(root, h('h2', { class: 'section-title' }, 'プロジェクトの構造'),
    h('p', { class: 'hint' }, '規則は docs/organize/rules.md、理由と出典は rationale.md にあります。規則の ID を押すと、その指摘に絞ります。'),
    form, status, body);

  return {
    update() {},
    activate(on) {
      if (on && !loaded) { loaded = true; run(); }
    },
  };
}
