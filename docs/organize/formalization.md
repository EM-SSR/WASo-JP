# プロジェクトの構造化のハーネスの定式化

このドキュメントは、ハーネス WASo-organize-harness の動作を式で規定する。ハーネスは、プロジェクトの構造（工程、成果物、ディレクトリー、ファイル、コメント、識別子）を、出典を有する番号付きの規則でテストする。あわせて、工程ごとの成果物の状態を管理システム $\Sigma$ で追う。規則の本体は [rules.md](rules.md)、規則ごとの理由と出典は [rationale.md](rationale.md) にある。実装は src/WASo-organize-harness に置く。

WASo-JP harness（docs/society/formalization.md）とは、管理システムのサーバー、$\Sigma$、フック、管理 GUI を共有する。このハーネスが追加するものは、規則の集合 $Q$、そのテスト、工程の状態機械、MCP（Model Context Protocol）のツール、管理 GUI の二つのビューである。

## 記号

| 記号 | 意味 |
|---|---|
| $r$ | テストする範囲のルートディレクトリー |
| $X$ | テストから外すパスのパターンの集合（data/ignore.txt） |
| $V(r) = D \sqcup F$ | $r$ の下のディレクトリーの集合 $D$ とファイルの集合 $F$。$X$ に該当するものを除く |
| $\mathrm{ch}(d)$ | ディレクトリー $d$ の直下の要素の集合 |
| $\mathrm{dep}(v)$ | $r$ から $v$ までのディレクトリーの段数。$\mathrm{dep}(r) = 0$ |
| $n_{\mathrm{dep}}$ | 規則 D-1 のディレクトリーの段数の最大値 |
| $Q$ | 規則の集合。[rules.md](rules.md) の表の行 |
| $\hat V_Q(r)$ | $r$ への強い規則の指摘の集合 |
| $\Phi$ | 工程の列。レビューで区切る |
| $\Delta$ | 成果物の集合 |
| $\sigma(\delta)$ | 成果物 $\delta$ の状態 |

## 規則の分類の方法

規則は、WASo-JP の $R^{*}$ と同じく、判定に参照する範囲で分類する（docs/society/formalization.md「ルールの分類の方法」）。強い規則はプログラムで判定し、残りは 3 種類のエディターが判定する。

```math
Q = Q_S \sqcup Q_{W'} \sqcup Q_N \sqcup Q_F
```

| 範囲 | 参照するもの | 区分の例 |
|---|---|---|
| $S$ | ディレクトリーツリー、ファイルの長さ、コードの字句 | D、F、C、N、P のテストできる項目 |
| $W'$ | 識別子 | N-4 |
| $N$ | コメントの文 | C-3、C-4 |
| $F$ | ドキュメント、ファイル、ディレクトリーの構成 | F-3、D-6、A-1 |

規則の ID は、区分の記号と番号の組である。

| 区分 | 対象 |
|---|---|
| P | 工程と成果物 |
| D | ディレクトリー |
| F | ファイル |
| C | コメントとソースの中のドキュメント |
| N | 識別子の名前 |
| A | エージェント向けのコンテクストファイル（AGENTS.md、CLAUDE.md） |

$Q_{W'}$、$Q_N$、$Q_F$ は、WASo-JP のエディターに提供するルールの本文に追加する。エディターの数と回の最大値は、WASo-JP harness のままである。

## 強い規則のテスト

### ディレクトリーとファイル

```math
\begin{aligned}
\text{D-1} &: \mathrm{dep}(d) \le n_{\mathrm{dep}} & (d \in D),\quad n_{\mathrm{dep}} = 2 \\
\text{D-2} &: \lvert \mathrm{ch}(d) \rvert \le \beta & (d \in D),\quad \beta = 32 \\
\text{D-3} &: \mathrm{ch}(d) \cap F \neq \emptyset \Rightarrow \texttt{README.md} \in \mathrm{ch}(d) & (d \in D) \\
\text{D-4} &: \mathrm{ch}(d) \neq \emptyset & (d \in D) \\
\text{D-5} &: \mathrm{name}(v) \notin L(\texttt{[0-9]\{1,3\}[\_.\textvisiblespace-].*}) \lor \bigl(v \in F \land \mathrm{stem}(v) \in L(\texttt{[0-9]+([.-][0-9]+)*})\bigr) & (v \in V) \\
\text{F-1} &: \lvert f \rvert_{\text{字}} \le 14{,}000 \ \land\ h(f) \le 40 & (f \in F_{\text{md}})
\end{aligned}
```

$h(f)$ は Markdown の見出しの数である。$n_{\mathrm{dep}} = 2$ と F-1 のしきい値は、WASo-JP の構成の規則 $G$ の値である。$\beta = 32$ は、2 段の構造で探索が速かった配置の、上の段の最大の幅である（docs/society/survey/discourse-structure.md「階層の深さと幅」）。D-5 の $L(\cdot)$ は正規表現が表す言語で、1〜3 桁の数と区切りを先頭に有する名前（`01_units.md`）を指す。日付のように 4 桁の数を先頭に有する名前は、この言語の外にある。拡張子を除いた名前 $\mathrm{stem}(v)$ が箇条の番号だけのファイル（`3.6.1.qmd`）は、原文の箇所を表す名前なので、D-5 を満たす（[rationale.md](rationale.md) の D-5 が引く layout.md）。

### コード

コードのテストは Python（`.py`）と JavaScript（`.js`、`.mjs`）のファイルで行う。$\mathrm{fn}(f)$ はファイル $f$ で定義した関数の集合、$\lvert \cdot \rvert$ は空行を除く行数である。$c(g)$ は関数 $g$ の直前のコメントの塊と、Python の docstring である。

```math
\begin{aligned}
\text{F-2} &: \lvert g \rvert \le 60 & (g \in \mathrm{fn}(f)) \\
\text{C-1} &: \text{文と同じ行の後ろにコメントを置かない行} & (\ell \in f) \\
\text{C-2} &: \lvert c(g) \rvert \le \lvert \mathrm{body}(g) \rvert & (g \in \mathrm{fn}(f)) \\
\text{N-1} &: x \notin L(\texttt{(sz|psz|lpsz|lp|dw|str|arr|obj)[A-Z].*}) & (x \in \mathrm{def}(f)) \\
\text{N-2} &: \lvert x \rvert \ge 3 & (x \in \mathrm{def}_{\text{top}}(f)) \\
\text{N-3} &: \lvert \{\, \mathrm{style}(x) : x \in \mathrm{def}(f) \,\} \cap \{\text{snake}, \text{camel}\} \rvert \le 1
\end{aligned}
```

$\mathrm{def}(f)$ は $f$ で定義した名前（関数、変数、定数）、$\mathrm{def}_{\text{top}}(f)$ はそのうちモジュールの最上位で定義した名前である。$\mathrm{style}(x)$ は、2 語以上の名前の書き方で、`count_active_users` を snake、`countActiveUsers` を camel とする。N-3 の対象は関数と変数の名前で、クラス名（CapWords）と定数（大文字）は対象の外にある。C-1 の対象から、ツールへの指示（`# noqa`、`# type:`、`// eslint-` など）を除く。

強い規則の指摘の集合は、全てのテストの和である。

```math
\hat V_Q(r) = \bigcup_{q \in Q_S} \{\, (q, v, \ell, \text{引用}) : v \in V(r),\ q \text{ が } v \text{ の行 } \ell \text{ で偽} \,\}
```

## 工程と成果物

### 工程のモデル

工程の列 $\Phi$ は、ECSS-E-ST-40C（欧州宇宙標準化協力機構 ECSS のソフトウェアの標準）のレビューの列である。レビューは、システム要求レビュー（SRR）、基本設計レビュー（PDR）、詳細設計レビュー（CDR）、認定レビュー（QR）、受入れレビュー（AR）、運用準備レビュー（ORR）である。各工程で提出する成果物と、その目次の規定（DRD：Document Requirements Definition）は、同じ標準の付属書 Q と付属書 B〜T による（[rationale.md](rationale.md) の P-1）。

```math
\Phi = (\mathrm{SRR},\ \mathrm{PDR},\ \mathrm{CDR},\ \mathrm{QR},\ \mathrm{AR},\ \mathrm{ORR}), \qquad \varphi : \Delta \to \Phi
```

$\varphi(\delta)$ は、成果物 $\delta$ を最初に提出するレビューである。工程と成果物の既定の表は data/phases.tsv にある。

工程のモデルは、ほかのハーネスが登録できる。モデルは、レビューの列、成果物の列と、レビューごとに求める成熟度 $\mu(\delta, k)$ の表を保持する。成熟度は $\mathcal{M}_\mu = (\text{Initial}, \text{Preliminary}, \text{Baseline}, \text{Updated}, \text{Final})$ の順に進む。レビュー $k$ で求める成熟度は、$k$ より前で最後に決定した値を引き継ぐ。

```math
\mu^{*}(\delta, k) = \mu\bigl(\delta,\ \max\{\, k' \le k : \mu(\delta, k') \text{ を決めた} \,\}\bigr)
```

ECSS のモデルは、$\mu(\delta, \varphi(\delta)) = \text{Final}$ だけを決定した場合に該当する。成果物を承認するときは、達した成熟度 $\hat\mu(\delta)$ を記録する。

### 成果物の状態

```math
\sigma(\delta) \in \{\text{未着手},\ \text{作成中},\ \text{レビュー中},\ \text{承認},\ \text{要更新},\ \text{除外}\}
```

| 規則 | 式 |
|---|---|
| P-2 テーラリング | $\sigma(\delta) = \text{除外} \Rightarrow \mathrm{reason}(\delta) \neq \varepsilon$。$\sigma(\delta)$ を除外にするのは人間だけである。除外の成果物は P-3 の条件を満たすので、エージェントだけではレビューを通せないようにする |
| P-3 レビューの通過 | $\mathrm{pass}(k) \iff \forall \delta : \mu^{*}(\delta, k) \text{ がある} \Rightarrow \bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, k)\bigr) \lor \sigma(\delta) = \text{除外}$ |
| P-4 来歴の追跡 | $\sigma(\delta) = \text{承認} \land H(\{p(\delta)\} \cup \tau(\delta)) \neq H_0(\delta) \Rightarrow \sigma(\delta) := \text{要更新}$ |

$p(\delta)$ は成果物のファイル、$\tau(\delta)$ は成果物がトレースするファイルの集合である。$H$ は、ファイルの内容の SHA-256 を、パスの順に連結した値の SHA-256 である。$H_0(\delta)$ は、承認したときの $H$ である。

現在の工程は、通過していない最初のレビューである。

```math
k^{*} = \min \{\, k : \lnot\,\mathrm{pass}(k) \,\}
```

P-3 は、現在の工程を表示するために使用する。後の工程で前の工程の成果物を修正する作業は、P-4 が「要更新」として扱う。

### 状態機械

```mermaid
stateDiagram-v2
  [*] --> 未着手
  未着手 --> 作成中: パスを登録
  作成中 --> レビュー中
  レビュー中 --> 承認: H₀ を記録
  レビュー中 --> 作成中: 差戻し
  承認 --> 要更新: H ≠ H₀
  要更新 --> レビュー中
  未着手 --> 除外: 理由を記録
  除外 --> 未着手
```

## 管理システムとのつなぎ方

### $\Sigma$ の表

| 表 | 列 |
|---|---|
| org_projects | id、root、model、created |
| org_deliverables | id、project、code、phase、title、path、traces、state、reason、approved_hash、approved_at、updated |

プロジェクトは root のパスで決定される。セッションをまたいで残る。

### MCP のツール

| ツール | 入力 | 動作 |
|---|---|---|
| `waso_organize_scan` | root | $\hat V_Q(\mathrm{root})$ を返す |
| `waso_organize_plan` | root、model | プロジェクトを登録し、$\Delta$ を model の表から作成する |
| `waso_organize_deliverable` | root、code、path、traces、state、reason | 成果物の項目を変える。P-2 と状態機械の遷移を確認する |
| `waso_organize_state` | root | 工程、$k^{*}$、成果物の状態をテキストで返す。P-4 を評価してから返す |

### フック

| イベント | 対象 | 動作 |
|---|---|---|
| PostToolUse | Edit、Write のコードのファイル | そのファイルの F-2、C-1、C-2、N-1〜N-3 の指摘を `additionalContext` で返す |
| PostToolUse | Write の新しいファイル | そのファイルのディレクトリーの D-2、D-3、D-5 の指摘を返す |
| PreToolUse | Edit、Write、Bash | src/WASo-organize-harness への書き込みを、WASo-JP harness と同じく拒む |

### 管理 GUI

管理 GUI には、次の二つのビューを追加する。

- 構造：$V(r)$ の木を、指摘の数を付けて表示する。ディレクトリーを選択すると、その下の指摘の一覧を開く。
- 工程：$\Phi$ の列ごとに成果物を並べ、$\sigma$ と $k^{*}$ を表示する。人間は状態と除外の理由を変えられる。

## ブートストラップ

| フェーズ | 作成するもの | 確認の方法 |
|---|---|---|
| 0 | rules.md の読み込みと、強い規則のテスト | WASo-JP のリポジトリーをテストし、指摘の数を規則ごとに集計する |
| 1 | 工程と成果物、$\Sigma$ の表、MCP のツール | 状態機械の遷移と P-4 を、ファイルを書き換えて確認する |
| 2 | フックとエディターのルールの本文 | Edit と Write の後に、指摘がツールの結果に添えて返る。エディターの本文に $Q_{W'}$、$Q_N$、$Q_F$ が入る |
| 3 | 管理 GUI のビュー | ビューの数が `/api/organize/state` と一致する |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | D-1 の深さのしきい値の記号を、成果物の δ と区別して n_dep にした。エディターの本文に入る規則の集合を Q_W'、Q_N、Q_F に修正した。語彙を分野の標準の用語に修正した |
