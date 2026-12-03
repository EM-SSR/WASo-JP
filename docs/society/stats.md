# 状態のデータベースの統計の定式化

## 範囲

このドキュメントは、統計のビューを式で規定する。統計のビューは、管理システムの状態のデータベースにある。このドキュメントは、統計を返す API と、管理 GUI の統計のビューも規定する。実装は src/WASo-JP-harness/society/store.py の STATS と、gui/modules/stats.js にある。

ビューが集計する値は、次の六つである。

- エディターのカナリアへの気付き
- ジャッジのカナリアへの判定
- 本物の反論の判定
- 生成的カナリアの状態
- メッセージとレビューの状態と回
- エージェントの動いた時間

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [canary.md](canary.md) | エディターとジャッジのカナリア、job の有効性 $\mathrm{valid}(j)$、生成的カナリアの状態 |
| [state-machine.md](state-machine.md) | 記録の表と、管理システムの API |

## 記号

| 記号 | 意味 |
|---|---|
| $j$ | 表 jobs の行。エディターの job 1 件である |
| $\mathrm{valid}(j)$ | job の有効性。canary.md「job の有効性」の式で決定され、表 jobs の列 valid に入る |
| $\mathrm{round}_d(v)$ | $v$ を小数点以下 $d$ 桁に丸めた値 |
| $\bot$ | 値がないこと |

## ビューの列

状態のデータベースは、統計の 7 個のビューを有する（store.STATS）。ビューごとに、行を分類する列と値の列を、次の表に示す。

| ビュー | 分類する列 | 値の列 |
|---|---|---|
| stats_editors | session、censor、origin | jobs $= \lvert\mathcal{E}_{s,c,o}\rvert$、caught、missed、catch_rate |
| stats_judges | session、origin | canaries、rejected、accepted、reject_rate |
| stats_rebuttals | session、decision | 状態が done の本物の反論の数 n |
| stats_canaries | kind、censor、state | 生成的カナリアの行の数 n、hits の和、misses の和 |
| stats_messages | session、state | n、round の平均（round$_2$）、round の最大 |
| stats_reviews | session、state | n、round の平均（round$_2$）、round の最大 |
| stats_agents | session、role | n、ended − started の平均（round$_1$、秒。終了した時刻のあるエージェントで計算する） |

## カナリアへの気付きの式

stats_editors は、エディターの job の集合 $\mathcal{E}$ を、セッション $s$、種類 $c$、主のカナリアのソース $o$ ごとに集計する。$o$ は列 planted の値 origin で、値がない行では rule である。

```math
\mathcal{E} = \{\, j :\ \mathrm{target}(j) \in \{\text{msg}, \text{review}\} \land \mathrm{planted}(j) \neq \bot \land \mathrm{state}(j) \in \{\text{done}, \text{missed}\} \,\}
```

```math
\mathrm{caught} = \sum_{j \in \mathcal{E}_{s,c,o}} \mathrm{valid}(j), \qquad \mathrm{missed} = |\mathcal{E}_{s,c,o}| - \mathrm{caught}, \qquad \mathrm{catch\_rate} = \mathrm{round}_3\bigl(\mathrm{caught} / |\mathcal{E}_{s,c,o}|\bigr)
```

stats_judges が集計する行は、ジャッジのカナリアの行のうち、判定が「認める」か「却下」の行である。行は、セッションとソースで分類する。ソースは列 canary の値 origin で、値がない行では rule である。

```math
\mathrm{reject\_rate} = \mathrm{round}_3\bigl(\mathrm{rejected} / \mathrm{canaries}\bigr)
```

## 統計を返す API と、管理 GUI の統計のビュー

GET /api/stats は、ビューの名前から行の列への写像を返す（`store.stats`）。列 session を有するビューは、今のセッションの行に絞る。stats_canaries は、全ての行を返す。表 canaries にはセッションの列がなく、生成的カナリアは同じ状態のデータベースの全てのセッションで共有するからである。

管理 GUI の統計のビュー（gui/modules/stats.js）は、7 個のビューを表で示す。カナリアのソースは、ルールベースか生成的と表示する。生成的カナリアの状態は、試行中、使用中、不採用と表示する。割合は百分率で、小数点以下 1 桁にする。統計のビューは、ビューを開いたときと、再読み込みのボタンを押したときに GET /api/stats を呼ぶ。サーバープッシュでは更新しない。

## 残る点

- stats_editors の $\mathcal{E}$ は、カナリアを作成する job も含む。この job は planted を有し、状態 done、列 valid が 1 で、ソースは rule として集計する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。canary.md の節「統計」を、主題を分離するために移した |
