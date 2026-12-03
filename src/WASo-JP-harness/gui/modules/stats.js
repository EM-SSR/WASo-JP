// 統計のビュー。GET /api/stats が返す、状態のデータベースの統計のビュー（store.STATS）を表で示す。
// 統計は状態のたびに変わらないので、ビューを開いたときと「読み直す」を押したときだけ読む。

import { h, fill } from './dom.js';

// ビューの名前と表題と列の見出し。列の順は、ここに並べた順にする。
const TABLES = [
  { view: 'stats_editors', title: 'エディターのカナリアへの気付き',
    cols: { censor: 'エディター', origin: 'カナリアのソース', jobs: 'job の数', caught: '気付いた数', missed: '見逃した数', catch_rate: '気付いた割合' } },
  { view: 'stats_judges', title: 'ジャッジのカナリアへの判定',
    cols: { origin: 'カナリアのソース', canaries: 'カナリアの数', rejected: '却下した数', accepted: '認めた数', reject_rate: '却下した割合' } },
  { view: 'stats_rebuttals', title: '反論の判定',
    cols: { decision: '判定', n: '件数' } },
  { view: 'stats_canaries', title: '生成的カナリア',
    cols: { kind: '種類', censor: '担当', state: '状態', n: '件数', hits: '気付かれた数', misses: '見逃された数' } },
  { view: 'stats_messages', title: 'メッセージ',
    cols: { state: '状態', n: '件数', mean_round: '回の平均', max_round: '回の最大' } },
  { view: 'stats_reviews', title: 'レビュー',
    cols: { state: '状態', n: '件数', mean_round: '回の平均', max_round: '回の最大' } },
  { view: 'stats_agents', title: 'エージェント',
    cols: { role: '役割', n: '人数', mean_seconds: '動いた時間の平均（秒）' } },
];

const SOURCE = { rule: 'ルールベース', generated: '生成的' };
const KIND = { editor: 'エディター', judge: 'ジャッジ' };
const STATE = { trial: '試行中', active: '使用中', rejected: '不採用' };

function cell(col, value) {
  if (value === null || value === undefined) return '―';
  if (col === 'origin') return SOURCE[value] ?? value;
  if (col === 'kind') return KIND[value] ?? value;
  if (col === 'state' && STATE[value]) return STATE[value];
  if (col.endsWith('_rate')) return `${(value * 100).toFixed(1)} %`;
  return String(value);
}

function table(spec, rows) {
  const cols = Object.keys(spec.cols);
  return h('section', { class: 'stack' },
    h('h3', {}, spec.title),
    rows.length
      ? h('table', { class: 'stats-table' },
        h('thead', {}, h('tr', {}, ...cols.map((c) => h('th', { scope: 'col' }, spec.cols[c])))),
        h('tbody', {}, ...rows.map((r) => h('tr', {}, ...cols.map((c) => h('td', {}, cell(c, r[c])))))))
      : h('p', { class: 'empty' }, '記録は 0 件です。'));
}

export function createStats(root, ctx) {
  const reload = h('button', { type: 'button', class: 'button' }, '読み直す');
  const body = h('div', { class: 'stack' });
  fill(root, h('div', { class: 'actions' }, reload, h('span', { class: 'hint' }, '今のセッションの統計です。')), body);

  async function load() {
    reload.disabled = true;
    try {
      const data = await ctx.api.stats();
      fill(body, ...TABLES.map((spec) => table(spec, data[spec.view] ?? [])));
    } catch (err) {
      ctx.notify(`統計を読めませんでした: ${err.message}`, 'error');
    } finally {
      reload.disabled = false;
    }
  }

  reload.addEventListener('click', load);
  return {
    update() {},
    activate(on) { if (on) load(); },
  };
}
