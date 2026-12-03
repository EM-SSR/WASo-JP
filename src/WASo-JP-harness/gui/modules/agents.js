// 選んだエージェントの詳細と、エージェントの一覧。グラフのノードを選んでも、一覧の行を選んでも同じ動きになる。

import { h, fill, badge } from './dom.js';
import { buildTree, label, ROLE_LABELS, toneOf, LIVE, answerState } from './model.js';
import { createContextPanel } from './context.js';
import { confirmStop, askReason, questionList } from './operations.js';

function operationButtons(agent, ctx) {
  if (!LIVE.includes(agent.state)) return null;
  const main = agent.parent == null;
  return h('span', { class: 'actions' },
    main ? null : h('button', { type: 'button', class: 'button small danger', onclick: () => confirmStop(agent, ctx) }, '停止'),
    h('button', { type: 'button', class: 'button small', onclick: () => askReason(agent, ctx) }, '根拠を聞く'),
    h('button', { type: 'button', class: 'button small', onclick: () => ctx.showHistory('agent', agent.id) }, '履歴'));
}

function headerOf(agent, ctx, state) {
  if (!agent) return h('p', { class: 'empty' }, 'グラフのノードか、下の一覧からエージェントを選びます。');
  return h('div', { class: 'agent-head' },
    h('p', { class: 'eyebrow' }, label(ROLE_LABELS, agent.role)),
    h('h2', {}, agent.name ?? agent.id),
    h('p', { class: 'agent-meta' }, badge(agent.state, toneOf(agent.state)),
      agent.context_id != null ? h('span', {}, `コンテクスト ${agent.context_id}`) : null,
      h('button', { type: 'button', class: 'button small', onclick: () => ctx.toggleFold(agent.id) },
        ctx.isFolded(agent.id) ? '枝を開く' : '枝を畳む'),
      operationButtons(agent, ctx)),
    questionList(agent, state, answerState));
}

// どのエージェントの context_id でもない、draft か rejected のコンテクスト
function unlaunched(state) {
  const used = new Set(state.agents.map((a) => a.context_id));
  return state.contexts.filter((c) => ['draft', 'rejected'].includes(c.status) && !used.has(c.id));
}

export function createAgents(headRoot, treeRoot, contextRoot, ctx) {
  const context = createContextPanel(contextRoot, ctx);
  let state = null;
  let selected = null;
  let selectedDraft = null;
  let treeKey = '';

  function nodeEl({ agent: a, children }) {
    const button = h('button', {
      type: 'button', class: 'agent', 'data-id': a.id, 'aria-pressed': String(a.id === selected),
      onclick: () => select(a.id),
    },
    h('span', { class: 'agent-name' }, a.name ?? a.id),
    badge(a.state, toneOf(a.state)));
    return h('li', {}, button, children.length ? h('ul', {}, children.map(nodeEl)) : null);
  }

  function render() {
    const agent = state.agents.find((a) => a.id === selected) ?? null;
    fill(headRoot, headerOf(agent, ctx, state));
    const key = JSON.stringify([selected, state.agents.map((a) => [a.id, a.state, a.parent])]);
    if (key !== treeKey) {
      treeKey = key;
      const roots = buildTree(state.agents);
      fill(treeRoot, roots.length
        ? h('ul', { class: 'tree-root' }, roots.map(nodeEl))
        : h('p', { class: 'empty' }, 'エージェントは 0 体です。'));
    }
    const drafts = agent?.parent == null ? unlaunched(state) : [];
    if (drafts.length) headRoot.append(draftList(drafts));
    const chosen = drafts.find((c) => c.id === selectedDraft);
    context.update(agent, chosen ?? (agent ? state.contexts.find((c) => c.id === agent.context_id) ?? null : null));
  }

  // 起動前のコンテクストの一覧。メインエージェントを選んだときに出す（design-gui.md「起動前のコンテクストの一覧」）
  function draftList(drafts) {
    return h('details', { open: selectedDraft != null },
      h('summary', {}, `起動前のコンテクスト（${drafts.length} 件）`),
      h('ul', {}, drafts.map((c) => h('li', {}, h('button', {
        type: 'button', class: 'button small', 'aria-pressed': String(c.id === selectedDraft),
        onclick: () => { if (context.canLeave()) { selectedDraft = c.id === selectedDraft ? null : c.id; render(); } },
      }, `${c.id} ${c.name}（${c.status}）`)))));
  }

  function select(id) {
    if (id === selected || !context.canLeave()) return;
    selected = id;
    selectedDraft = null;
    treeKey = '';
    render();
    ctx.agentSelected();
  }

  return {
    update(next) {
      state = next;
      if (selected == null || !state.agents.some((a) => a.id === selected)) {
        selected = (state.agents.find((a) => a.parent == null) ?? state.agents[0])?.id ?? null;
      }
      render();
    },
    select,
    selected: () => selected,
    refresh: () => state && render(),
  };
}
