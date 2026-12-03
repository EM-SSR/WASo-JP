// 「依存の木」のビュー。ハーネスの部分の依存を mermaid で描く。ノードの番号は、管理システムが読み込む順である。
// mermaid は、管理 GUI のエージェントのグラフ（/modules/flow.js）と同じ版を使う。

import { h, fill } from '/modules/dom.js';

const MERMAID_URL = 'https://cdn.jsdelivr.net/npm/mermaid@12.3.0/dist/mermaid.esm.min.mjs';
let mermaidPromise = null;
const loadMermaid = () => (mermaidPromise ??= import(MERMAID_URL).then((m) => m.default));

export function createTree(root, ctx) {
  const figure = h('div', { class: 'card' });
  const definition = h('pre', { class: 'hint' });
  async function load() {
    const tree = await ctx.api.get('/api/waiso-auth/tree');
    const mermaid = await loadMermaid();
    mermaid.initialize({ startOnLoad: false, securityLevel: 'strict',
      theme: matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'neutral' });
    figure.innerHTML = (await mermaid.render('waiso-tree-svg', tree.mermaid)).svg;
    fill(definition, tree.mermaid);
  }
  fill(root, h('h2', { class: 'section-title' }, '依存の木'),
    h('p', { class: 'hint' }, '矢印は、元の部分が先の部分の関数とデータを使うことを表します。'), figure,
    h('details', {}, h('summary', {}, 'mermaid の定義'), definition));
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
