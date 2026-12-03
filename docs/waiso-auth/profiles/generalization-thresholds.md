# デザイン、ソフトウェア、ニューラルウェアのプロファイルの一般化：出典にしきい値がない量

## 範囲

このファイルは、[generalization.md](generalization.md) の節「出典にしきい値がない量」の内容である。generalization.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を generalization-thresholds.md に分割した。

## 出典にしきい値がない量

しきい値 $\theta_q$ のうち、出典に値がなく $\Theta^{0}_d$ に入らないものの集合を $\Theta^{\varnothing}_d$ と記載する。

| 分野 | $\Theta^{\varnothing}_d$ | 出典 |
|---|---|---|
| Design | $\theta_{\Delta E_{00}}$ | design-standards「色差：CIEDE2000」 |
| SW | 静的解析と型の検査の指摘の数、ISO/IEC 5055 の弱点の数、分類 C と D の網羅率 | software-standards「プログラムで判定できる量」 |
| NW | 全ての合否のしきい値（ECE、ASR、公平性の指標、頑健性） | neuralware-standards「プログラムで測定できる量とツール」 |

分類 C と D の網羅率のしきい値は、顧客との合意で決定される（ECSS-E-ST-40C の 5.8.3.5b）。EU の AI 法の第 9 条 8 項は、試験の前に、指標と、確率のしきい値を規定することを、提供者に求める。決定 42 で、$\Theta^{\varnothing}_d$ の全ての量では、成果物 $\delta$ が評価の前に $\theta_q(\delta)$ を記載する。値がないときの情報不足は決定 42 による。記録の条件と違反の条件は仮説である。$v$ は成果物が記載した値、$\hat v$ は記録から計算した値である（neuralware-standards「プロファイルの要素への対応」）。$\epsilon_q$ は、$v$ と $\hat v$ の差の許容幅である。判定の値は、決定 11 の 5 値から次のように選択する。

```math
z_q(\delta) = \begin{cases}
\text{情報不足} & \theta_q(\delta) \text{ がない} \ \lor\ \delta \text{ に予測と判定の記録がない} \\
\text{違反} & \lvert v - \hat v \rvert > \epsilon_q \ \lor\ \hat v \text{ が } \theta_q(\delta) \text{ を満たさない} \ \lor\ t_\theta(\delta) > t_{\mathrm{eval}}(\delta) \\
\text{合格} & \text{それ以外}
\end{cases}
```

$t_\theta(\delta)$ はしきい値を記載した日付、$t_{\mathrm{eval}}(\delta)$ は評価の記録の最初の日付である。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[generalization.md](generalization.md) の節「出典にしきい値がない量」を移した |
