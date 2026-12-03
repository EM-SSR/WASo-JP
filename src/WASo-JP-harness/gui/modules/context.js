// 選んだエージェントのコンテクスト。draft のコンテクストは編集して保存できる。
// 編集中は写し（work）を持つ。2 秒ごとの更新では見出しと注意の行を描き直し、入力欄は保存か破棄まで保つ。

import { h, fill, badge, select, facts } from './dom.js';
import {
  STAGES, L_MAX, POINTS_MAX_LINES, CONTEXT_STATUS, ROLE_LABELS,
  label, toneOf, formatTime, formatLength, groupByStage, moveWithinStage,
  pointsToText, textToPoints, countLines,
} from './model.js';
import { createContextMap } from './contextmap.js';
import { moveFile, stepFile } from './contextlayout.js';
import { createVersions } from './versions.js';

const STAGE_OPTIONS = STAGES.map((name, i) => ({ value: String(i), label: `${i} ${name}` }));

export function createContextPanel(root, ctx) {
  const head = h('div', { class: 'context-head' });
  const banner = h('p', { class: 'banner', role: 'status', hidden: true });
  const body = h('div', { class: 'context-body' });
  const mapNote = h('p', { class: 'hint', role: 'status' });
  const maps = new Set();
  const inline = createContextMap({ onMove: moveTo, onStep: step, onOpen: openPart });
  maps.add(inline);
  const mapBox = h('section', { class: 'context-map', 'aria-label': '連結の順序', hidden: true },
    h('div', { class: 'map-head' }, h('h4', {}, '連結の順序'),
      h('button', { type: 'button', class: 'button small', onclick: openLarge }, '大きく表示')),
    mapNote, inline.el);
  const versions = createVersions(ctx, loadDraft);
  fill(root, head, banner, versions.el, mapBox, body);

  let agent = null;
  let server = null;   // サーバーから来た最新のコンテクスト
  let work = null;     // 編集中の写し。保存か破棄で null に戻す
  let headKey = '';
  let bodyKey = '';
  let saved = null;    // 保存済みの部分（/api/context/:id/parts）
  let draft = null;    // 編集中の部分（preview）
  let partsKey = '';
  let previewTimer = 0;
  let previewSeq = 0;

  const isDraft = () => server?.status === 'draft';

  function startWork() {
    work ??= {
      base: JSON.stringify(server),
      files: (server.files ?? []).map((f) => ({ path: f.path, stage: Number(f.stage) })),
      points: pointsToText(server.points),
      instruction: server.instruction ?? '',
    };
    return work;
  }

  function renderHead() {
    const key = JSON.stringify([agent, server]);
    if (key === headKey) return;
    headKey = key;
    if (!agent) {
      fill(head, h('p', { class: 'empty' }, '左の木からエージェントを選んでください。'));
      return;
    }
    fill(head,
      h('h3', {}, agentName(agent), ' ', badge(agent.state, toneOf(agent.state))),
      facts([
        ['エージェントの ID', agent.id],
        ['役割', label(ROLE_LABELS, agent.role)],
        ['起動', formatTime(agent.started)],
        ['終了', formatTime(agent.ended)],
        ['コンテクストの ID', agent.context_id ?? 'なし'],
      ]),
      server ? h('div', { class: 'context-meta' },
        badge(label(CONTEXT_STATUS, server.status), toneOf(server.status)),
        h('span', { class: Number(server.length) > L_MAX ? 'length over' : 'length' }, `長さ ${formatLength(server.length)}`),
        h('button', { type: 'button', class: 'button', onclick: openText }, '連結した後の本文を開く'))
      : null);
  }

  function renderBanner() {
    if (!work) {
      banner.hidden = true;
      return;
    }
    if (!isDraft()) {
      banner.textContent = 'コンテクストが送信済みになりました。変更を破棄して最新の内容を表示してください。';
    } else if (JSON.stringify(server) !== work.base) {
      banner.textContent = 'サーバー側でコンテクストが変わりました。保存すると、こちらの内容で上書きします。';
    } else {
      banner.textContent = '保存していない変更があります。';
    }
    banner.hidden = false;
  }

  function renderBody(force = false) {
    if (work && !force) return;
    const key = JSON.stringify([server, Boolean(work)]);
    if (key === bodyKey && !force) return;
    bodyKey = key;
    if (!server) {
      fill(body);
      return;
    }
    // 描き直しの前にフォーカスのあった欄かボタンを、描き直した後に探して戻す
    const selector = focusSelector(body);
    fill(body, isDraft() || work ? editor() : readOnly());
    if (selector) body.querySelector(selector)?.focus();
  }

  function readOnly() {
    return [
      h('h4', {}, '要点'),
      h('pre', { class: 'text-body' }, pointsToText(server.points) || '（空）'),
      h('h4', {}, 'ファイル'),
      groupByStage(server.files ?? []).map((g) => h('div', { class: 'stage' },
        h('h5', {}, `${g.stage} ${g.name}`, h('span', { class: 'count' }, `${g.items.length} 件`)),
        g.items.length ? h('ol', { class: 'files' }, g.items.map(({ file }) => h('li', {}, h('code', {}, file.path)))) : null)),
      h('h4', {}, '指示'),
      h('pre', { class: 'text-body' }, server.instruction || '（空）'),
    ];
  }

  function editor() {
    const w = work ?? {
      files: (server.files ?? []).map((f) => ({ path: f.path, stage: Number(f.stage) })),
      points: pointsToText(server.points),
      instruction: server.instruction ?? '',
    };
    const editable = isDraft();
    const saveButton = h('button', { type: 'button', class: 'button primary', disabled: !work || !editable, onclick: save }, '保存');
    const discardButton = h('button', { type: 'button', class: 'button', disabled: !work, onclick: discard }, '変更を破棄');
    const pointsHint = h('p', { class: 'hint' });
    const showPointsHint = (text) => {
      const n = countLines(text);
      pointsHint.textContent = `${n} / ${POINTS_MAX_LINES} 行`;
      pointsHint.classList.toggle('over', n > POINTS_MAX_LINES);
    };
    showPointsHint(w.points);

    // 入力欄の変更は写しに書き込む。フォーカスを保つため、本体はそのままにする
    const touched = () => {
      saveButton.disabled = !editable;
      discardButton.disabled = false;
      renderBanner();
    };
    const mutate = changeFiles;

    const points = h('textarea', {
      id: 'ctx-points', rows: POINTS_MAX_LINES, value: w.points, disabled: !editable,
      oninput: (e) => { startWork().points = e.target.value; showPointsHint(e.target.value); touched(); schedulePreview(); },
    });
    const instruction = h('textarea', {
      id: 'ctx-instruction', rows: 6, value: w.instruction, disabled: !editable,
      oninput: (e) => { startWork().instruction = e.target.value; touched(); schedulePreview(); },
    });

    const groups = groupByStage(w.files).map((g) => h('div', { class: 'stage' },
      h('h5', {}, `${g.stage} ${g.name}`, h('span', { class: 'count' }, `${g.items.length} 件`)),
      g.items.length ? h('ol', { class: 'files' }, g.items.map(({ file, index }, pos) => h('li', { class: 'file-row' },
        h('code', { class: 'file-path' }, file.path),
        h('span', { class: 'file-tools' },
          select(STAGE_OPTIONS, file.stage, {
            'aria-label': `${file.path} の段階`, disabled: !editable,
            onchange: (e) => mutate((cur) => { cur.files[index].stage = Number(e.target.value); }),
          }),
          h('button', {
            type: 'button', class: 'icon-button', 'aria-label': `${file.path} を上へ`, title: '上へ',
            disabled: !editable || pos === 0,
            onclick: () => mutate((cur) => { cur.files = moveWithinStage(cur.files, index, -1); }),
          }, '↑'),
          h('button', {
            type: 'button', class: 'icon-button', 'aria-label': `${file.path} を下へ`, title: '下へ',
            disabled: !editable || pos === g.items.length - 1,
            onclick: () => mutate((cur) => { cur.files = moveWithinStage(cur.files, index, 1); }),
          }, '↓'),
          h('button', {
            type: 'button', class: 'icon-button danger', 'aria-label': `${file.path} を削除`, title: '削除',
            disabled: !editable,
            onclick: () => mutate((cur) => { cur.files.splice(index, 1); }),
          }, '×'))))) : null));

    const newPath = h('input', { type: 'text', id: 'ctx-new-path', placeholder: 'docs/md-ref/glossary.md', disabled: !editable });
    const newStage = select(STAGE_OPTIONS, 2, { 'aria-label': '追加するファイルの段階', disabled: !editable });
    const add = () => {
      const path = newPath.value.trim();
      if (!path) return;
      if (w.files.some((f) => f.path === path)) {
        ctx.notify(`${path} は既に一覧にあります`, 'error');
        return;
      }
      mutate((cur) => { cur.files.push({ path, stage: Number(newStage.value) }); });
      body.querySelector('#ctx-new-path')?.focus();
    };
    newPath.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); add(); } });

    return [
      h('label', { class: 'field-label', for: 'ctx-points' }, '要点'),
      points,
      pointsHint,
      h('h4', {}, 'ファイル'),
      groups,
      h('div', { class: 'add-row' },
        h('label', { class: 'field-label', for: 'ctx-new-path' }, 'ファイルを追加'),
        h('div', { class: 'inline' }, newPath, newStage,
          h('button', { type: 'button', class: 'button', disabled: !editable, onclick: add }, '追加'))),
      h('label', { class: 'field-label', for: 'ctx-instruction' }, '指示'),
      instruction,
      h('div', { class: 'actions' }, saveButton, discardButton),
    ];
  }

  async function save() {
    const id = server.id;
    const payload = {
      files: work.files,
      points: textToPoints(work.points, server.points),
      instruction: work.instruction,
    };
    try {
      await ctx.api.saveContext(id, payload);
      work = null;
      bodyKey = '';
      renderBanner();
      ctx.notify(`コンテクスト ${id} を保存しました`);
      await ctx.refresh();
    } catch (err) {
      ctx.notify(`コンテクスト ${id} を保存できませんでした: ${err.message}`, 'error');
    }
  }

  function discard() {
    work = null;
    renderBanner();
    renderBody(true);
    schedulePreview();
  }

  // ファイルの一覧を写しの上で変え、図と入力欄を描き直す
  function changeFiles(fn) {
    fn(startWork());
    renderBanner();
    renderBody(true);
    schedulePreview();
  }

  function moveTo(path, target, after) {
    if (isDraft()) changeFiles((cur) => { cur.files = moveFile(cur.files, path, target, after); });
  }

  function step(path, dir) {
    if (isDraft()) changeFiles((cur) => { cur.files = stepFile(cur.files, path, dir); });
  }

  function pushMaps() {
    mapBox.hidden = !saved;
    for (const m of maps) m.update(saved ? { saved, draft: work ? draft : null, editable: isDraft() } : null);
  }

  async function loadSaved() {
    const key = JSON.stringify(server);
    if (key === partsKey) return;
    partsKey = key;
    if (!server) { saved = null; draft = null; pushMaps(); return; }
    try {
      saved = await ctx.api.contextParts(server.id);
      mapNote.textContent = '';
    } catch (err) {
      saved = null;
      mapNote.textContent = /404/.test(err.message)
        ? '部分の位置と長さを読めません。管理システムのサーバーを再起動すると表示します。'
        : `部分の位置と長さを読めません：${err.message}`;
      mapBox.hidden = false;
    }
    pushMaps();
  }

  // 入力が止まってから 250 ms 後に、編集中の内容で部分の長さを求め直す
  function schedulePreview() {
    clearTimeout(previewTimer);
    if (!work) { draft = null; pushMaps(); return; }
    previewTimer = setTimeout(async () => {
      const run = ++previewSeq;
      try {
        const res = await ctx.api.previewContext(server.id, {
          files: work.files, points: textToPoints(work.points, server.points), instruction: work.instruction,
        });
        if (run !== previewSeq || !work) return;
        draft = res;
        mapNote.textContent = '';
      } catch (err) {
        if (run !== previewSeq) return;
        mapNote.textContent = `編集中の内容を図にできません：${err.message}`;
      }
      pushMaps();
    }, 250);
  }

  // 部分の本文は、保存済みの連結した本文から切り出す。位置はサーバーと同じく Unicode の符号位置で数える。
  async function openPart(seg) {
    const base = saved?.parts?.find((p) => (p.kind === 'file' ? `file:${p.path}` : p.kind) === seg.key);
    if (!base) {
      ctx.notify(`${seg.name} は保存した後に開けます`);
      return;
    }
    try {
      const res = await ctx.api.contextText(server.id);
      const text = Array.from(res?.text ?? '').slice(base.start, base.start + base.length).join('');
      ctx.showText(`${seg.symbol} ${seg.name}`, text, `コンテクスト ${server.id} の ${(base.start + 1).toLocaleString('ja-JP')} 字目から ${base.length.toLocaleString('ja-JP')} 字。保存済みの内容である。`);
    } catch (err) {
      ctx.notify(`本文を読めませんでした: ${err.message}`, 'error');
    }
  }

  // 図を広いダイアログに出す。ダイアログの図も、インスペクターの図と同じ操作を受ける。
  function openLarge() {
    const dialog = document.getElementById('figure-dialog');
    const big = createContextMap({ onMove: moveTo, onStep: step, onOpen: openPart, large: true });
    dialog.querySelector('#figure-dialog-title').textContent = `コンテクスト ${server?.id ?? ''} の連結の順序`;
    fill(dialog.querySelector('[data-figure]'), big.el);
    maps.add(big);
    dialog.addEventListener('close', () => { maps.delete(big); big.disconnect(); }, { once: true });
    dialog.showModal();
    pushMaps();
  }

  async function openText() {
    const dialog = document.getElementById('text-dialog');
    const id = server.id;
    dialog.querySelector('#text-dialog-title').textContent = `連結した後のコンテクスト ${id}`;
    dialog.querySelector('[data-note]').textContent = work ? '表示するのはサーバーに保存された内容です。' : '';
    const pre = dialog.querySelector('[data-body]');
    pre.textContent = '読込み中';
    if (!dialog.open) dialog.showModal();
    try {
      const res = await ctx.api.contextText(id);
      pre.textContent = res?.text ?? '';
    } catch (err) {
      pre.textContent = `読み込めませんでした: ${err.message}`;
    }
  }

  // 版の内容を、編集中の内容にする（design-gui.md「3 個の操作の画面」の変更の取消し）
  function loadDraft(version) {
    work = {
      base: JSON.stringify(server),
      files: (version.files ?? []).map((f) => ({ path: f.path, stage: Number(f.stage) })),
      points: pointsToText(version.points),
      instruction: version.instruction ?? '',
    };
    renderBanner();
    renderBody(true);
    schedulePreview();
  }

  return {
    update(nextAgent, nextContext) {
      const changed = nextAgent?.id !== agent?.id || nextContext?.id !== server?.id;
      if (changed) {
        work = null;
        bodyKey = '';
      }
      agent = nextAgent;
      server = nextContext;
      renderHead();
      renderBanner();
      renderBody(changed);
      if (changed) { draft = null; clearTimeout(previewTimer); }
      versions.update(server, ctx.latest()?.context_versions ?? []);
      loadSaved();
    },

    canLeave() {
      return !work || confirm('保存していないコンテクストの変更を破棄しますか？');
    },
  };
}

// root の中でフォーカスのある要素を、描き直した後に探すためのセレクター。なければ null。
function focusSelector(root) {
  const active = root.contains(document.activeElement) ? document.activeElement : null;
  if (active?.id) return `#${CSS.escape(active.id)}`;
  const name = active?.getAttribute('aria-label');
  return name ? `[aria-label="${CSS.escape(name)}"]` : null;
}

function agentName(agent) {
  return agent.name ?? String(agent.id);
}
