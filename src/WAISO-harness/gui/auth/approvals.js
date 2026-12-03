// 「承認リクエスト」のビュー。人間が承認する操作（WAISO の決定 11）を並べる。
// 規則は、表のファイルごとの要約を先に見せ、ファイルごとに 1 回で決める。1 件ずつの行は、折りたたんだ詳細に置く。
// 根拠の規格と箇条を先に見せる。このビューは LLM の判定を見せない（WAISO の決定 12）。

import { h, fill, badge } from '/modules/dom.js';
import { LEVEL_TONE } from './rules.js';

function decision(label, tone, onDecide) {
  const note = h('input', { type: 'text', placeholder: 'メモ（任意）', 'aria-label': `${label}のメモ` });
  return { note, button: h('button', { type: 'button', class: `button small ${tone}`, onclick: () => onDecide(note.value.trim()) }, label) };
}

const counts = (obj) => Object.entries(obj).map(([k, n]) => `${k} ${n}`).join('、') || '—';
const list = (ids) => (ids.length ? `${ids.length} 個（${ids.join('、')}）` : 'なし');

function ruleLine(r) {
  return h('li', {},
    h('div', { class: 'inline' }, h('code', {}, r.ID), h('strong', {}, `${r['規格']} ${r['箇条']}`), badge(r['水準'], LEVEL_TONE[r['水準']]),
      badge(r.state, 'warn')),
    h('p', {}, r['規則']),
    h('p', { class: 'hint' }, `範囲 ${r['範囲']}、対象 ${r['対象']}、検査 ${r['検査']}、判定者 ${r['判定者']}、分野 ${r['分野']}、重大 ${r['重大']}、件数 ${r['件数']}`));
}

function groupCard(g, send) {
  const ok = decision(`${g.count} 個をまとめて承認`, 'primary',
    (note) => send('/api/waiso-auth/rules/decide-file', { file: g.file, state: '承認', note }));
  const drop = decision('まとめて廃止', 'danger',
    (note) => send('/api/waiso-auth/rules/decide-file', { file: g.file, state: '廃止', note: ok.note.value.trim() || note }));
  return h('section', { class: 'card stack' },
    h('h4', {}, `${g.path}（${g.count} 個）`),
    h('dl', { class: 'facts' },
      h('dt', {}, '規格'), h('dd', {}, g.standards.join('、')),
      h('dt', {}, '状態'), h('dd', {}, counts(g.states)),
      h('dt', {}, '根拠の水準'), h('dd', {}, counts(g.levels)),
      h('dt', {}, '判定者'), h('dd', {}, counts(g.eta)),
      h('dt', {}, '重大'), h('dd', {}, list(g.major)),
      h('dt', {}, '件数で重大に上げる'), h('dd', {}, list(g.escalate)),
      h('dt', {}, '人が判定する'), h('dd', {}, list(g.human))),
    h('p', { class: 'hint' }, `重大と件数と判定者の理由は、${g.path} の表の後の節にあります。`),
    h('div', { class: 'inline' }, ok.note, ok.button, drop.button),
    h('details', {}, h('summary', {}, 'ルールを 1 件ずつ見る'), h('ul', { class: 'stack' }, g.rules.map(ruleLine))));
}

function opItem(o, send) {
  const ok = decision('承認', 'primary', (note) => send('/api/waiso-auth/ops/decide', { id: o.id, state: '承認', note }));
  const no = decision('却下', 'danger', (note) => send('/api/waiso-auth/ops/decide', { id: o.id, state: '却下', note: ok.note.value.trim() || note }));
  return h('li', { class: 'stack' },
    h('div', { class: 'inline' }, h('strong', {}, `依頼 ${o.id}：${o.kind}`), badge('人間の承認', 'danger')),
    h('p', {}, `対象：${o.target}`), h('p', { class: 'hint' }, `理由：${o.reason}（依頼したエージェント：${o.requested_by}）`),
    h('div', { class: 'inline' }, ok.note, ok.button, no.button));
}

export function createApprovals(root, ctx) {
  const body = h('div', {});
  async function load() {
    const info = await ctx.api.get('/api/waiso-auth/approvals');
    const pending = info.groups.reduce((n, g) => n + g.count, 0);
    fill(body,
      h('h3', {}, `依頼（${info.ops.length} 件）`),
      info.ops.length ? h('ul', { class: 'stack' }, info.ops.map((o) => opItem(o, send))) : h('p', { class: 'hint' }, '依頼はありません。'),
      h('h3', {}, `ルールの追加と変更（${info.groups.length} ファイル、${pending} 個）`),
      info.groups.length ? h('div', { class: 'stack' }, info.groups.map((g) => groupCard(g, send)))
        : h('p', { class: 'hint' }, '決めるルールはありません。'));
  }
  async function send(path, payload) {
    try {
      await ctx.api.post(path, payload);
      await load();
    } catch (err) {
      ctx.notify(err.message.replace(/^POST \S+: \d+ /, ''), 'error');
    }
  }
  fill(root, h('h2', { class: 'section-title' }, '承認リクエスト'),
    h('p', { class: 'hint' }, 'ルールの変更と、人間の承認が必要な操作を決めます。ルールは、表のファイルごとの要約を読んで、まとめて決めます。'),
    body);
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
