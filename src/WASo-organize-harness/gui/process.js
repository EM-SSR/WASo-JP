// 「工程」のビュー。レビューごとの列に成果物を並べ、状態と除外の理由を変える。
// 移れる状態は、サーバーが返す moves（docs/organize/formalization.md の状態機械）に従う。

import { h, fill, badge } from '/modules/dom.js';

const TONE = { 要更新: 'warn', レビュー中: 'info', 承認: 'ok', 除外: 'muted' };

// 成熟度の表（レビュー → 求める成熟度）を、レビューの順に並べた短い文にする。
function maturityText(need, reviews) {
  return reviews.filter((r) => need[r.review]).map((r) => `${r.review} ${need[r.review]}`).join('・');
}

function deliverableEl(d, moves, onChange, need, reviews, levels) {
  const next = moves[d.state] ?? [];
  const path = h('input', { type: 'text', value: d.path ?? '', placeholder: 'ファイルのパス', 'aria-label': `${d.code} のパス` });
  const reason = h('input', { type: 'text', value: d.reason ?? '', placeholder: '除外の理由', 'aria-label': `${d.code} の除外の理由` });
  const pick = h('select', { 'aria-label': `${d.code} の次の状態` },
    h('option', { value: '' }, '状態を変える'), next.map((s) => h('option', { value: s }, s)));
  const level = h('select', { 'aria-label': `${d.code} の承認の成熟度` },
    h('option', { value: '' }, '承認の成熟度'), levels.map((m) => h('option', { value: m }, m)));
  const apply = h('button', { type: 'button', class: 'button small', onclick: () =>
    onChange(d.code, { state: pick.value || undefined, path: path.value.trim() || undefined,
      reason: reason.value.trim() || undefined, maturity: level.value || undefined }) }, '反映');
  return h('li', { class: 'deliverable', 'data-state': d.state },
    h('div', { class: 'deliverable-head' }, h('code', {}, d.code), h('span', { class: 'deliverable-title' }, d.title)),
    badge(d.state, TONE[d.state] ?? 'neutral'),
    d.state === '除外' ? h('p', { class: 'hint' }, `理由：${d.reason}`) : null,
    d.maturity ? h('p', { class: 'hint' }, `承認した成熟度：${d.maturity}`) : null,
    Object.keys(need).length > 1 ? h('p', { class: 'hint' }, `求める成熟度：${maturityText(need, reviews)}`) : null,
    h('details', {}, h('summary', {}, '編集'),
      h('div', { class: 'stack' }, path, reason, h('div', { class: 'inline' }, pick, level, apply))));
}

function boardEl(plan, moves, onChange, levels) {
  return h('div', { class: 'board' }, plan.reviews.map((r) =>
    h('section', { class: 'lane', 'aria-current': plan.current === r.review ? 'step' : null },
      h('h3', {}, h('span', { class: 'lane-code' }, r.review), ' ', r.name),
      h('p', { class: 'lane-state' }, badge(r.passed ? '通過' : '未通過', r.passed ? 'ok' : 'neutral')),
      h('ul', { class: 'deliverable-list' },
        plan.deliverables.filter((d) => d.phase === r.review)
          .map((d) => deliverableEl(d, moves, onChange, plan.maturity?.[d.code] ?? {}, plan.reviews, levels))))));
}

export function createProcess(root, ctx) {
  const input = h('input', { type: 'text', value: '.', 'aria-label': 'プロジェクトのルート' });
  const status = h('p', { class: 'hint', role: 'status' });
  const body = h('div', {});

  async function load() {
    const info = await ctx.api.get('/api/organize/state', { root: input.value.trim() || '.' });
    if (!info.plan) {
      status.textContent = `${info.root} は工程の表に登録していません。`;
      fill(body, h('div', { class: 'inline' }, (info.models ?? ['ecss']).map((m) =>
        h('button', { type: 'button', class: 'button primary', onclick: () => send('/api/organize/plan', { model: m }) },
          `モデル ${m} の工程で登録する`))));
      return;
    }
    status.textContent = `${info.plan.root}：現在の工程は ${info.plan.current ?? '全てのレビューを通過'}`;
    fill(body, boardEl(info.plan, info.moves, (code, change) => send('/api/organize/deliverable', { code, ...change }),
      info.levels ?? []));
  }

  async function send(path, body) {
    try {
      await ctx.api.post(path, { root: input.value.trim() || '.', ...body });
      await load();
    } catch (err) {
      ctx.notify(err.message.replace(/^POST \S+: \d+ /, ''), 'error');
    }
  }

  const form = h('form', { class: 'inline', onsubmit: (e) => { e.preventDefault(); load().catch((err) => ctx.notify(err.message, 'error')); } },
    input, h('button', { type: 'submit', class: 'button primary' }, '読む'));
  fill(root, h('h2', { class: 'section-title' }, '工程と成果物'),
    h('p', { class: 'hint' }, '承認した成果物か、それが依るファイルが変わると「要更新」になります（規則 P-4）。'),
    form, status, body);

  // 工程の状態はファイルのハッシュの評価（P-4）を含む。読み直すのは、ビューを開いたときと操作の後である。
  // 2 秒ごとの更新で読み直すと、書きかけの入力が消える。
  return {
    update() {},
    activate(on) {
      if (on) load().catch((err) => ctx.notify(err.message, 'error'));
    },
  };
}
