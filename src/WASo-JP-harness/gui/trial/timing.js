// NUREG-0700 表 2.4 の 5 個の行が定める区間の測定（docs/society/design-trial.md「区間の測定」）。
// 試験の課題が開いている間だけ測る。測定値はメモリーに置き、課題の終わりと試験の終わりにまとめて送る。

const ROWS = {
  control: '操作器の作動',
  query: '簡単な状態の問合せ',
  page: '次のページの要求',
  error: 'エラーの通知',
  intervention: '自動の処理への人の介入',
};
const INTERVENTIONS = ['停止', '根拠', '取り消', '承認', '差戻', '終了を許可'];

const afterTwoFrames = (fn) => requestAnimationFrame(() => requestAnimationFrame(fn));

function createTiming() {
  let ctx = null;
  let measured = [];
  let pendingPage = null;
  let pendingError = null;
  let pendingIntervention = null;
  let lastCount = -1;

  const open = () => Boolean(ctx?.latest()?.trial?.task);
  const record = (row, seconds) => {
    if (open()) measured.push({ row: ROWS[row], seconds, at: Date.now() / 1000 });
  };

  function onControl(e) {
    if (!open() || !e.target.closest?.('button, input, select, textarea')) return;
    const start = performance.now();
    afterTwoFrames(() => record('control', (performance.now() - start) / 1000));
    const text = e.target.closest('button')?.textContent ?? '';
    if (e.type === 'pointerdown' && INTERVENTIONS.some((w) => text.includes(w))) pendingIntervention = performance.now();
    if (e.type === 'pointerdown') pendingError = performance.now();
  }

  return {
    install(c) {
      ctx = c;
      document.addEventListener('pointerdown', onControl, true);
      document.addEventListener('keydown', onControl, true);
      window.addEventListener('hashchange', () => { pendingPage = performance.now(); });
      globalThis.addEventListener('waso-forbidden', () => this.errorShown());
    },
    pageShown() {
      if (pendingPage == null) return;
      const start = pendingPage;
      pendingPage = null;
      afterTwoFrames(() => record('page', (performance.now() - start) / 1000));
    },
    errorShown() {
      if (pendingError == null) return;
      record('error', (performance.now() - pendingError) / 1000);
      pendingError = null;
    },
    displayed(state) {
      if (state.write_count > lastCount && lastCount >= 0 && state.written_at) {
        record('query', Math.max(0, Date.now() / 1000 - state.written_at));
        if (pendingIntervention != null) {
          record('intervention', (performance.now() - pendingIntervention) / 1000);
          pendingIntervention = null;
        }
      }
      lastCount = state.write_count;
    },
    take() {
      const out = measured;
      measured = [];
      return out;
    },
  };
}

export const timing = createTiming();
