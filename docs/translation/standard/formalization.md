# 和訳の手順の定式化

## 範囲

ここまでの手順を関数の合成として記載し、出来上がった訳文が満たす条件と、手順が必ず完了することを示す。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [原文の分割の方法と訳し方](units.md) | ユニットの種類 $\tau$ |
| [README.md](README.md) | 和訳の手順のドキュメントの一覧 |
| [レビュー](review.md) | 公用文のルール、指摘の書き方、レビューの手順と終了条件 |
| [先行研究](../survey/README.md) | 手順の根拠にした先行研究 |

## 記号

| 記号 | 意味 |
|---|---|
| $\mathcal{D} = \{D_{\mathrm{COGA}}\}$ | 和訳する原文。書き起こす公用文は $D_{\mathrm{K}}$ |
| $U(D)$ | $D$ のユニット列。$\mathrm{seg}: D \mapsto U(D)$ はスクリプトで計算する |
| $\tau(u)$ | ユニット $u$ の種類（[原文の分割の方法と訳し方](units.md)の 7 種類） |
| $\mathcal{B}(D)$ | バッチへの分割。$U(D) = \bigsqcup_{b \in \mathcal{B}(D)} b$ |
| $R^{*} = \bigsqcup_{f \in F} R_f$ | レビューに使用するルールの 111 項目と、その観点ごとの分類 |
| $T$ | 版を固定した用語集 |

## 手順

フェーズ $i$ の出力を $X_i$ とすると、手順全体は次のように記載できる。

```math
\begin{aligned}
X_0 &= \mathrm{transcribe}(D_{\mathrm{K}}), & R^{*} &= \mathrm{rules}(X_0) \\
X_1 &= \{\, \mathrm{seg}(D) : D \in \mathcal{D} \,\} \\
X_2 &= T = \mathrm{fix}\bigl(\mathrm{review}^{*}(\mathrm{translate}(\mathrm{terms}(X_1)))\bigr) \\
X_3 &= \{\, \mathrm{review}^{*}(\mathrm{translate}(b \mid R_{\text{本体}}, T, \pi_{\tau(b)})) : b \in \mathcal{B}(D),\ D \in \mathcal{D} \,\} \\
X_4 &= \mathrm{assemble}(X_3)
\end{aligned}
```

$\mathrm{review}^{*}$ は[レビュー](review.md)の繰り返しである。$k$ 回目のレビュー $\rho_k$ は、訳文 $j_{k-1}$ を 4 体のレビューエージェントに参照させて指摘 $V_k$ を集め、翻訳エージェントが修正した $j_k$ を返す。

```math
\rho_k: j_{k-1} \mapsto j_k, \qquad \mathrm{review}^{*} = \rho_{k^{*}} \circ \cdots \circ \rho_1, \qquad k^{*} = \min\{\, k \le 4 : E_k = \emptyset \,\}
```

4 回目でも $E_k$ が残った場合は $k^{*} = 4$ とする。レビューエージェント $(k, f)$ の入力は $C_{\mathrm{rev}}(b, k, f)$ で全てなので、$V_{k,f}$ は $j_{k-1}$、ルール、用語集から決定される。

## テストの項目

出来上がった $X_4$ は、次の六つを満たす。フェーズ 4 で、スクリプトか目で確認する。

| 項目 | 式 | 確認の方法 |
|---|---|---|
| 原文を全て含む | $\forall D \in \mathcal{D}:\ \sum_{u \in U(D)} \lvert s(u) \rvert = \lvert D \rvert$ | ユニットの語数の合計を原文の語数と比べる |
| 形が同じ | $\forall u:\ n_{\mathrm{par}}(j(u)) = n_{\mathrm{par}}(s(u)),\ n_{\mathrm{item}}(j(u)) = n_{\mathrm{item}}(s(u)),\ n_{\mathrm{ex}}(j(u)) = n_{\mathrm{ex}}(s(u))$ | 段落、箇条、例文の数を計数する |
| 訳語がそろう | $\forall t \in T,\ \forall u \in U:\ e(t) \in s(u) \Rightarrow j(t) \in j(u)$ | 用語ごとに検索し、例外はログと照らす |
| レビューが済んでいる | $\forall u:\ E_{k^{*}}(u) = \emptyset$、又は $E_4(u)$ の全件をメインエージェントが確認したログがある | ログを参照する |
| 書き起こしが正しい | $\mathrm{norm}(X_0) = \mathrm{norm}(D_{\mathrm{K}})$、又は差分を全て PDF の画像で確認したログがある | [作業の順序](bootstrap.md)の差分 |
| ファイルの対応 | $u \mapsto (\text{ファイル}, \text{位置})$ が単射で、全ての $u$ がどれかのファイルに入る | ファイルと位置を列挙する |

段落や箇条の数が原文と食い違うユニットには、訳抜けがあるか、原文の段落を組み替えた箇所がある。どちらも基-2-(1)-ウ の Major の指摘として、レビューに戻す。

## 手順が完了すること

レビューは多くても 4 回で、1 回に起動するエージェントの数も決定されているので、$\mathrm{review}^{*}$ は必ず完了する。$k$ 回目の反論の数を $n_d(k)$ とすると、一つのバッチで起動するエージェントの数 $N(b)$ は次の範囲に入る。

```math
5 \le N(b) = 1 + 4k^{*} + \sum_{k=1}^{k^{*}} n_d(k) \le 17 + \sum_{k=1}^{4} n_d(k)
```

バッチの数が決まれば、反論の分を除いたエージェント数の最大値 $17 \lvert \mathcal{B} \rvert$ を見積もれる。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 範囲、参照するドキュメント、変更の履歴の節を追加した。語彙と表記を修正した |
