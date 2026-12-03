# 合格基準を確認する試験の設計：管理 GUI の JavaScript の試験

## 範囲

このファイルは、[design-tests.md](design-tests.md) の節「管理 GUI の JavaScript の試験」の内容である。design-tests.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を design-tests-javascript.md に分割した。

## 管理 GUI の JavaScript の試験

試験のファイルは、gui/tests/ の `*.test.mjs` である。試験は、`node:test` と `node:assert` で記載する。JavaScript のアダプターは、src/WASo-JP-harness/gui をプロジェクトのルート $S$ にし、$T$ を `tests/**/*.test.{js,mjs,cjs}` にして実行する。出力のディレクトリーは、src/WASo-JP-harness/build/sw/gui/ である（[design.md](design.md)「重要度の分類の記録」）。コマンドは、[gui/tests/README.md](../../src/WASo-JP-harness/gui/tests/README.md) にある。

document と window を使用するモジュールは、jsdom 29.1.1 で開いた index.html の上で試験する（gui/tests/window.mjs）。jsdom は npm のキャッシュに置き、プロジェクトのディレクトリーには置かない。アダプターは、gui/tests/npm-packages.txt に記載したパッケージの場所を NODE_PATH に追加する（[languages-javascript.md](../waiso-auth/software/languages-javascript.md)「ブラウザーのモジュール」）。fixtures/state.json は、tests/gui_fixture.py が試験の Σ から出力する。Σ の表の列を変えたら、`py -3.12 tests/gui_fixture.py` で再作成する。

| ファイル | 試験する関数 | 入力 | 期待する結果 | 合格基準の条件 |
|---|---|---|---|---|
| machines.test.mjs | modules/machines.js の状態と辺 | 7 個の状態機械 | 全ての辺の両端が、その状態機械の状態の列か $\bot$ である。state-machine.md「状態機械ごとの状態」の全ての状態が、状態の列にある。定義の外の辺と状態を検出する | 4 |
| model.test.mjs | `normalizeState` | 項目が欠けた /api/state の JSON | 欠けた項目が、空の列か 0 になる。launches、rebuttals、write_count、boot を参照する | 4 |
| model.test.mjs | `answerState` | gui-operations.md の $\mathrm{ans}(m_q)$ の場合ごとに 1 個の $m_q$ | 回答済み、未回答、回答待ちが、式のとおりに返る | 1 |
| api.test.mjs | modules/api.js の `request` | `globalThis.fetch` を、403、400、200 の応答を返す関数に置き換える | 403 では、`request` は、プロパティー `forbidden` の値が true の Error のオブジェクトを throw する。400 では、`request` は、プロパティー message に応答の理由の文を有する Error のオブジェクトを throw する。200 では、本体の JSON を返す | 3 |

ほかの試験のファイルは、次のとおりである。window.mjs のほかの 6 個のファイルは、window.mjs の環境で動く。

| ファイル | 試験する内容 |
|---|---|
| window.mjs | 試験の環境。jsdom で index.html を開き、ブラウザーの大域の名前を置く。サーバーの代わりに fixtures/state.json を GET の応答として返し、POST を記録する。CDN の mermaid の代わりを、モジュールの読み込みのフックで置く |
| app.test.mjs | app.js のペアリング、サーバープッシュの状態、タブ、古い状態の破棄、終了の許可、拒否の帯、エージェントの選択、状態機械と遷移の履歴、テキストのダイアログ |
| app-poll.test.mjs | app.js の G0 の試験の形（?mode=poll）、ペアリングの拒否、ほかのハーネスのビュー、ビューの更新の失敗 |
| views.test.mjs | メッセージ、タスク、指示、レビュー、停止と質問のダイアログの操作と、失敗の知らせ |
| context.test.mjs | コンテクストの編集、連結の順序の図のキーとドラッグ、部分の本文、版の読み込みと取消し |
| flow.test.mjs | エージェントの図、拡大と移動、全体図、表示の設定、描けない定義 |
| trial.test.mjs | 試験のビュー、SUS と TLX の質問紙、区間の測定 |

どの試験も読み込まなかったファイルには、アダプターが、LF（Lines Found）がファイルの行の数で、LH（Lines Hit）が 0 の記録を追加する（languages-javascript.md「網羅率の記録」）。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[design-tests.md](design-tests.md) の節「管理 GUI の JavaScript の試験」を移した |
