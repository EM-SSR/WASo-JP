# プロファイル Design の検査：指摘の形と判定の値

## 範囲

このファイルは、[checks.md](checks.md) の節「指摘の形と判定の値」の内容である。checks.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を checks-findings.md に分割した。

## 指摘の形と判定の値

検査は、[formalization/tree.md](../formalization/tree.md) の形で行を返す。

```math
K'_{\text{Design}}(\mathit{name}) : (\mathit{path},\ \theta) \mapsto (\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})^{*}
```

$\mathit{kind}$ は、指摘の種類の名前である。名前は、各検査の指摘の表で、kind の列にある。各 kind は、表の「区分」の列で、違反、人の確認、情報不足のどれかに属する。$\mathit{message}$ は、表の「message」の列の文で、{} の部分を行の値で埋めた文である。規則 $q$ の行の集合 $\mathit{out}_q(\delta)$ から、判定の値を次の順で決定する（仮説）。

```math
z_q(\delta) = \begin{cases}
\text{対象外} & y(q) \cap \mathrm{type}(\delta) = \emptyset \\
\text{違反} & \mathit{out}_q(\delta) \text{ に区分が違反の行がある} \\
\text{人の確認} & \mathit{out}_q(\delta) \text{ に区分が人の確認の行がある} \\
\text{情報不足} & \mathit{out}_q(\delta) \text{ に区分が情報不足の行がある} \\
\text{合格} & \text{それ以外}
\end{cases}
```

1 個の規則の行の集合は、区分の違う行を含むことがある。この式は、[formalization/review.md](../formalization/review.md)「判定の値と所見」の式に、そのときに選択する区分の順を追加したものである。axe-core の結果の種類 needs review の行は、区分を人の確認にする（design-standards「コントラスト比、文字の間隔、的の大きさ」）。ほかに区分を人の確認にする行は、各検査の指摘の表にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[checks.md](checks.md) の節「指摘の形と判定の値」を移した |
