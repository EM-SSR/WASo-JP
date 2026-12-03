// コンテクストの図に使う純粋な関数。DOM を使わないので node で確かめられる。
// C_a = z_a ⊕ wrap(f_π(1)) ⊕ … ⊕ wrap(f_π(n)) ⊕ t_a（docs/society/formalization.md「コンテクストの組立て」）。
// ⊕ は連結で、非可換である。順序を変えた差 Δ は約 9〜40 ポイント（docs/society/survey/context-order.md）。

import { STAGES } from './model.js';

export const keyOfPart = (p) => (p.kind === 'file' ? `file:${p.path}` : p.kind);

// サーバーの parts（/api/context/:id/parts）を、図の部分の並びにする。
// symbol は式の記号（z、f1、…、t）で、base と index は添字で描くときの文字と番号である。
// from と to は全体の長さに対する位置（0〜1）である。
// numbers を渡すと、ファイルの番号をその対応（キー → 番号）から取る。編集中の図では保存済みの番号を使い、
// 動かしたファイルが同じ記号のまま新しい位置に描かれるようにする。対応にないファイルには続きの番号を振る。
export function segmentsOf(res, numbers = null) {
  const parts = res?.parts ?? [];
  const total = Math.max(1, res?.length ?? 0);
  let n = numbers ? Math.max(0, ...numbers.values()) : 0;
  return parts.map((p) => {
    const i = p.kind === 'file' ? numbers?.get(keyOfPart(p)) ?? (n += 1) : 0;
    return {
      key: keyOfPart(p),
      kind: p.kind,
      path: p.path ?? null,
      ...labelsOf(p, i),
      start: p.start,
      length: p.length,
      from: p.start / total,
      to: (p.start + p.length) / total,
      error: p.error ?? null,
    };
  });
}

// 部分の種類ごとの段階、記号、名前。i はファイルの番号である。
function labelsOf(p, i) {
  if (p.kind === 'file') {
    return { stage: Number(p.stage), symbol: `f${i}`, base: 'f', index: String(i), name: p.path,
      stageName: STAGES[p.stage] ?? `段階 ${p.stage}` };
  }
  if (p.kind === 'header') {
    return { stage: -1, symbol: 'z', base: 'z', index: '', name: '要点（名前と役割を含む）', stageName: '要点' };
  }
  return { stage: Number(p.stage), symbol: 't', base: 't', index: '', name: '指示', stageName: STAGES[p.stage] ?? `段階 ${p.stage}` };
}

// ファイルのキーから番号への対応。保存済みの部分から作り、segmentsOf に渡す。
export const numbering = (segments) => new Map(segments.filter((x) => x.kind === 'file').map((x) => [x.key, Number(x.index)]));

const factorial = (n) => { let f = 1n; for (let i = 2n; i <= BigInt(n); i += 1n) f *= i; return f; };

// 管理システムが受け付ける順序の数。段階の順は固定なので、段階ごとの n_s! の積になる。
// 段階を無視した並べ方は n! 通りである。
export function orderFreedom(segments) {
  const files = segments.filter((s) => s.kind === 'file');
  const byStage = new Map();
  for (const s of files) byStage.set(s.stage, (byStage.get(s.stage) ?? 0) + 1);
  const stages = [...byStage].sort((a, b) => a[0] - b[0]).map(([stage, count]) => ({ stage, name: STAGES[stage] ?? `段階 ${stage}`, count }));
  const accepted = stages.reduce((p, s) => p * factorial(s.count), 1n);
  return { stages, accepted, all: factorial(files.length), n: files.length };
}

// 二つの順序の、共通する部分の対を数える。N_dis は前後が逆になった対、N_con は同じ向きの対である。
// τ = (N_con − N_dis) / N_pair は Kendall の τ と同じ形（context-order.md の CDDI の式）。
export function compareOrders(before, after) {
  const pos = new Map(after.map((s, i) => [s.key, i]));
  const common = before.filter((s) => pos.has(s.key));
  let con = 0;
  let dis = 0;
  const swapped = new Set();
  for (let i = 0; i < common.length; i += 1) {
    for (let j = i + 1; j < common.length; j += 1) {
      if (pos.get(common[i].key) < pos.get(common[j].key)) con += 1;
      else { dis += 1; swapped.add(common[i].key); swapped.add(common[j].key); }
    }
  }
  const pairs = con + dis;
  const byKey = new Map(after.map((s) => [s.key, s]));
  const shifts = common.map((s) => ({ key: s.key, shift: byKey.get(s.key).start - s.start }));
  const keysBefore = new Set(before.map((s) => s.key));
  return {
    con, dis, pairs, tau: pairs ? (con - dis) / pairs : 1,
    swapped,
    added: after.filter((s) => !keysBefore.has(s.key)).map((s) => s.key),
    removed: before.filter((s) => !pos.has(s.key)).map((s) => s.key),
    maxShift: shifts.reduce((m, s) => (Math.abs(s.shift) > Math.abs(m.shift) ? s : m), { key: null, shift: 0 }),
  };
}

// files の中で、path のファイルを target の前（after が真なら後）へ移す。段階の違うファイルの間へは移さない。
export function moveFile(files, path, target, after = false) {
  const from = files.findIndex((f) => f.path === path);
  const to = files.findIndex((f) => f.path === target);
  if (from < 0 || to < 0 || from === to || Number(files[from].stage) !== Number(files[to].stage)) return files;
  const next = files.filter((_, i) => i !== from);
  const at = next.findIndex((f) => f.path === target) + (after ? 1 : 0);
  next.splice(at, 0, files[from]);
  return next;
}

// 同じ段階の中で、隣のファイルの前か後ろへ移す。dir は −1 か 1。連結の順（段階で安定に並べた順）で隣を探す。
export function stepFile(files, path, dir) {
  const ordered = [...files].sort((a, b) => Number(a.stage) - Number(b.stage));
  const i = ordered.findIndex((f) => f.path === path);
  const j = i + dir;
  if (i < 0 || j < 0 || j >= ordered.length || Number(ordered[j].stage) !== Number(ordered[i].stage)) return files;
  return moveFile(files, path, ordered[j].path, dir > 0);
}

export const percent = (x) => `${Math.round(x * 100)} %`;
export const chars = (n) => `${Number(n).toLocaleString('ja-JP')} 字`;
