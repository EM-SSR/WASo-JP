# Software のアダプターの仕様：SOS の証明書

## Scope

このドキュメントは SOS（sum of squares、二乗和）の証明書をチェックするアダプター sos を規定する。TMB-SDP はツイ数幾何を改訂する開発計画（[sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd)）の識別番号である。このアダプターは TMB-SDP の変更 H4 に該当する。対象は [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) の「SOS の証明書」のブランチである。証明書は多項式を二乗和で表し、多項式が非負であることを示す。アダプターはこの証明書を有理数の正確な計算でチェックする。

## Notation for description

記号は [languages.md](languages.md) と [languages-lean.md](languages-lean.md) の記号である。「（仮説）」を付けた文はドキュメントと測定のどちらでも確認していない。

## References

| 略称 | ドキュメント | 使用した箇所 |
|---|---|---|
| PY | [Python 3.12, fractions](https://docs.python.org/3.12/library/fractions.html) | 有理数 Fraction |
| TA | Tarski、What is elementary geometry?（The Axiomatic Method、North-Holland、1959） | 定理 7 |
| BR | [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) | 「SOS の証明書」のブランチを適用できる主張の分類 |
| SDP | [sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) | TMB-SDP の変更 H4 |
| SyRS | [syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd) | REQ-11 のリークの判定 |
| LG | [languages.md](languages.md) | 記号 |
| LL | [languages-lean.md](languages-lean.md) | 記号 |
| 15289 | ISO/IEC/IEEE 15289:2019、Content of life-cycle information items (documentation) | 7.2（Description、Generic content）の項目名（scope、notation for description、references、glossary、change history）をこのドキュメントの見出しに使用した。7.2 の本文は WAISO のデータにない（仮説）。JIS X 0171:2020 は 15289 の 2019 年より前の規格を翻訳したものである。そのため、見出しには 15289:2019 の英語の原文を使用した |

## Glossary

| 略語 | 元の用語 |
|---|---|
| SARIF | Static Analysis Results Interchange Format。静的解析の結果の形式 |
| SOS | sum of squares（二乗和） |

## アダプターが測定する量

拡張子の集合は $\{\texttt{sos}\}$ で、$\mathrm{cap} = \emptyset$ である。proof のほかの量は全て ⊥ である。$U$ はプロジェクトのディレクトリーで、$\mathrm{map}$ はその直下の .sos のファイルを返す。

comparator.json はプロジェクトのルートにあり、$\mathrm{Thm}(\delta)$ はその `theorem_names` である。定理 $t$ の証明書はルートのファイル `t.sos` である。

| 量 $\omega$ | Step | run | ツールの出力 | conv |
|---|---|---|---|---|
| proof | Step(run_proof, conv_proof) | sos.py のチェックの手順 1〜3 | `OUT/sos.json`（定理ごとの判定） | 判定 → SARIF |
| ほかの 5 個 | ⊥ | なし | なし | なし |

## 証明書の形

主張は $\mathrm{R}$ の全称文 $\forall x \in \mathbb{R}^n :\ \bigwedge_{j=1}^{m} g_j(x) \ge 0 \Rightarrow f(x) \ge 0$ で、$f, g_j \in \mathbb{Q}[x]$ である。$\mathrm{T}$ の全称文も、Tarski 1959 の定理 7 を使用する翻訳 $\tau_{\mathrm{SOS}}$ でこの形にする（TA、BR）。$g_0 = 1$ とする。証明書は各 $j \in \{0, \dots, m\}$ について単項式のベクトル $z_j$ と有理数の対称行列 $Q_j$ を有する。

```math
f = \sum_{j=0}^{m} g_j \, z_j^{\top} Q_j \, z_j \quad (\mathbb{Q}[x] \text{ の恒等式}), \qquad Q_j = Q_j^{\top} \succeq 0
```

$Q_j \succeq 0$ であれば、$z_j^{\top} Q_j z_j$ は全ての $x$ で非負になる。$g_j(x) \ge 0$ を満たす点では右辺の各項が非負なので、$f(x) \ge 0$ が成り立つ。

ファイル `t.sos` は次の JSON である。多項式は項の列で記載する。項は、指数のベクトルと有理数の文字列（例えば `"-3/4"`）の組である。

```
{"vars": ["x"], "f": [[[2], "1"], [[0], "1"]], "g": [],
 "sigma": [{"mult": 0, "basis": [[0], [1]], "Q": [["1", "0"], ["0", "1"]]}]}
```

`mult` は $j$ を表す。`basis` は $z_j$ の各単項式を指数のベクトルで表した列である。

## チェックの手順

run_proof は Python の Fraction（PY）を使用して、全ての値を有理数のまま計算する。

1. 各 $Q_j$ について $Q_j = Q_j^{\top}$ を確認する。
2. 各 $Q_j$ に、ピボットを対角から選択する LDLᵀ 分解を適用する。$Q_j \succeq 0$ は次の 2 個の条件がともに成り立つことと同値である。
   - 全てのピボット $d_k$ が $d_k \ge 0$ を満たす。
   - $d_k = 0$ のとき、残りの行列の第 $k$ 列が全て 0 である。
3. 残差 $\rho = f - \sum_j g_j \, z_j^{\top} Q_j z_j$ を、指数のベクトルから係数への写像として展開し、$\rho$ の全ての係数が 0 であることを確認する。

run_proof は定理ごとの判定を `OUT/sos.json` に保存する。conv_proof はこの判定を SARIF にする。次の式では、定理 $t$ の証明書が有する $Q_j$ を $Q_j^{t}$ で、$\rho$ を $\rho_t$ で表す。$\mathrm{rd}(t) = \bot$ は、`t.sos` がないか、証明書を読み込めないことを表す。

```math
\psi_{\text{proof}}^{\text{SOS}}(\delta) = \exists t \in \mathrm{Thm}(\delta) :\ \mathrm{rd}(t) = \bot \ \lor\ \bigl(\exists j :\ Q_j^{t} \ne (Q_j^{t})^{\top} \ \lor\ Q_j^{t} \not\succeq 0\bigr) \ \lor\ \rho_t \ne 0
```

全ての result の欄は次のとおりである。

- level：error
- file：定理の名前
- line：1

ruleId の値はアダプターが出力する文字列で、次の表のとおりである。

| ruleId | 条件 | メッセージ |
|---|---|---|
| `入力がない` | `t.sos` がない | ファイルのパス |
| `証明書を読み込めない` | JSON の構文のエラーか、有理数として解釈できない値 | エラーの位置 |
| `対称でない行列` | $Q_j \ne Q_j^{\top}$ | $j$ と、最初に値が異なる成分の位置 |
| `半正定値でない行列` | 手順 2 の条件を満たさない | $j$ と、条件を満たさないピボットの番号 $k$ |
| `恒等式の不一致` | $\rho \ne 0$ | 0 でない係数の数と、最初の単項式 |

## ブランチの依存の集合

次の表は SOS のブランチの $B_i$ に入るコンポーネントである。REQ-11（[syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd)）のリークの判定はこの表を入力にする。

| コンポーネントの種類 | コンポーネント |
|---|---|
| 翻訳 | $\tau_{\mathrm{SOS}}$：$f$ と $g_j$。Tarski 1959 の定理 7 による変換を含む |
| 証明 | `t.sos` の証明書 |
| チェッカー | sos.py のチェックの手順 1〜3 |
| 公理 | なし |
| ライブラリー | Python 3.12 の fractions |
| アダプター | sos.py の JSON の解析 |

## テストの設計

comparator.json の `theorem_names` は各行の $t$ の 1 個である。全ての行で $m = 0$ である。

| 番号 | 種類 | 証明書 | 期待する proof.sarif の result（ruleId） |
|---|---|---|---|
| Q1 | 合格する証明 | $f = x^2 + 1$、$z_0 = (1, x)$、$Q_0 = I$ | なし |
| Q2 | 失敗する証明 | $f = x^2 + 4x + 1$、$z_0 = (1, x)$、$Q_0 = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ | `半正定値でない行列`。$k = 2$ |
| Q3 | 失敗する証明 | $f = x^2 + 1$、$z_0 = (1, x)$、$Q_0 = \mathrm{diag}(1, 2)$ | `恒等式の不一致`。$\rho = -x^2$ |
| Q4 | 失敗する証明 | $Q_0 = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ | `対称でない行列` |
| Q5 | 有理数として解釈できない値を含む証明書 | `"Q": [["x"]]` | `証明書を読み込めない` |
| Q6 | 証明書のファイルがない | `t.sos` を削除する | `入力がない` |
| Q7 | ツールがない | Q1 と同じ。Python 3.12 が PATH にない | proof.sarif を作成しない。produce() は proof を「ツールがない」と報告する |

Q2 の LDLᵀ のピボットは $d_1 = 1$、$d_2 = 1 - 2^2 = -3$ である。Q3 の残差は $\rho = (x^2 + 1) - (1 + 2x^2) = -x^2$ である。

## 確認する点

| 確認する点 | 確認の方法 | 現在の状態 |
|---|---|---|
| SOS の証明書を作成するツール | Peyrl と Parrilo の有理数への丸めの方法 | このドキュメントが規定するのは、証明書のチェックである |
| $m \ge 1$ の主張で、$g_j$ の積の項が必要か | $\mathrm{R}$ の主張の監査の表 | この形の証明書は、$g_j$ を 1 個ずつ乗じた項を有する |

## Change history

| バージョン | 日付 | 変更 |
|---|---|---|
| 1 | 2026-12-01 | 最初のバージョン。TMB-SDP の変更 H4 の設計を記載した。languages-smt.md から分割した |
| 2 | 2026-12-02 | 見出しを ISO/IEC/IEEE 15289:2019 7.2 の項目名にした。証明系の系統はブランチと記載した。構成要素はコンポーネントと記載した。カーネルやチェッカーによる確認はチェックと記載した |
