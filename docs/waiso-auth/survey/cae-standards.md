# 解析の検証、妥当性確認、品質管理の規格の調査

## 範囲

このトピックは、WAISO-Auth の要件のうち、次の三つの項目に関わる。

- **規格**：機械の CAD（Computer-Aided Design、コンピューターによる設計）と CAE（Computer-Aided Engineering、コンピューターによる解析）の規格は、依頼の表にない。調査は候補を探す。使用する規格はユーザーが決定する。
- **作業の順序**：規格の原文のうち、無料で入手できる範囲を、まず和訳する。
- **一般化**：WAISO-for-CAD は、解析の報告書を成果物 $\delta \in \Delta_{\text{CAD}}$ として審査する。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [requirements.md](../requirements.md) | WAISO-Auth の要件 |
| [evidence/cae-standards-evidence.md](evidence/cae-standards-evidence.md) | この調査の出典の記録 |
| [lifecycle-trace.md](../../waiso/survey/lifecycle-trace.md) | WAISO の、工程、成果物、トレーサビリティーの調査 |
| [abbreviations.md](abbreviations.md) | 調査で使用する略語 |

出典の記録は [cae-standards-evidence.md](evidence/cae-standards-evidence.md) にある。WAISO の [lifecycle-trace.md](../../waiso/survey/lifecycle-trace.md) は、次の二つを扱う。

- ISO/IEC/IEEE 15288 が規定する、検証と妥当性確認の工程
- 人間による承認と、作業の来歴

この調査は、この二つと重なる点で、lifecycle-trace.md を参照する。

版、価格、状態は、全て 2026-11-23 に発行元の公式ページで確認した。

このドキュメントで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| CAE | Computer-Aided Engineering（コンピューターによる解析） |
| CM&S | Computational Modeling and Simulation（計算によるモデル化とシミュレーション）。FDA のガイダンスの用語 |
| NAFEMS | National Agency for Finite Element Methods and Standards。有限要素法とシミュレーションの国際団体で、今はこの略称を団体の名前にしている |
| ESQMS | Engineering Simulation Quality Management Standard。NAFEMS のシミュレーションの品質マネジメントの規格 |
| V&V | Verification and Validation（検証と妥当性確認） |
| VVUQ | Verification, Validation, and Uncertainty Quantification（検証、妥当性確認と不確かさの定量化） |
| ASME | American Society of Mechanical Engineers（米国機械学会） |
| NASA | National Aeronautics and Space Administration（米国航空宇宙局） |
| FDA | Food and Drug Administration（米国食品医薬品局） |
| NIST | National Institute of Standards and Technology（米国国立標準技術研究所） |
| AIAA | American Institute of Aeronautics and Astronautics（米国航空宇宙学会） |
| CFD | Computational Fluid Dynamics（数値流体力学） |
| LLM | Large Language Model（大規模言語モデル）|
| M&S | Models and Simulations。NASA-STD-7009B は、要求に「M&S 40」の形の番号を付ける |
| QSS | Quality System Supplement。ESQMS の前に NAFEMS が発行した、ISO 9001 を補う規格 |
| GCI | Grid Convergence Index（格子の収束の指標） |
| QOI | Quantity of Interest（関心のある量） |

## 一般化した問題と結論

要件の一般化（[requirements.md](../requirements.md)）は、分野 $d$ の規格の集合 $\mathcal{S}_d$ から、規則 $Q_d$ と工程の列 $\Phi_d$ などを作成する。この調査は、$d = \text{CAD}$ の規則のうち、解析の報告書に適用する規則を $Q_{\text{CAE}} \subseteq Q_{\text{CAD}}$ と記載する。解析の報告書 $\delta$ を審査する $Q_{\text{CAE}}$ を、判定の方法で三つに分類する。

```math
Q_{\text{CAE}} = Q_{\text{rec}} \cup Q_{\text{num}} \cup Q_{\text{jdg}}, \qquad V(\delta) = \{\, q \in Q_{\text{CAE}} : \delta \text{ が } q \text{ に反する} \,\}
```

| 集合 | 判定すること | 判定する者 |
|---|---|---|
| $Q_{\text{rec}}$ | 規格が求める記録の項目が報告書にあるか | プログラム |
| $Q_{\text{num}}$ | 報告書の数値から、規格の式で量を再計算する。その量を、報告書に記載された値と比べ、規格のしきい値とも比べる | プログラム |
| $Q_{\text{jdg}}$ | 前提、用途との関係、リスクの評価が妥当か | 人間か LLM |

結論は次の五つである。

1. 機械の CAE で V&V を規定する規格は、ASME の VVUQ の規格群が中心である。V&V 10、V&V 20、V&V 40 は安定保守（stabilized maintenance）にある。ASME の販売ページは、安定保守の版が引き続き有効であると記載する。3 本とも本文は有料である。全文が無料の規格とガイダンスは、次の節の表のうち 4 本である。
2. 解の検証の式は、Richardson の外挿と GCI である。妥当性確認の式は、V&V 20 の比較の誤差 $E$ と妥当性確認の不確かさ $u_{\text{val}}$ である。どちらも報告書の数値から再計算できる。
3. 報告書の記録の項目は、FDA の 2016 年のガイダンスが 15 節で、NASA-STD-7009B が 43 個の要求で規定する。後の「解析の報告書に求める記録」の節で表に挙げた 16 項目のうち、11 項目は両方が求める。
4. V&V 40 と FDA 2023 は、検証と妥当性確認に要求する厳しさを、モデルのリスクで決定する。リスクの評価と、証拠が十分かの判定は、$Q_{\text{jdg}}$ に入る。
5. 品質管理の規格（NAFEMS ESQMS、日本計算工学会の HQC001）は、組織の手順を規定する。ESQMS は ISO 9001:2015 の構成に従う。

## 規格ごとの版、価格、無料の範囲

ASME の PDF と冊子は同じ価格である。価格の単位は次のとおりである。

- ASME：米ドル（USD）
- NAFEMS：英ポンド（GBP）
- 日本の学会：税込みの円

| 規格 | 発行元 | 内容 | 最新版 | 価格 | 無料の範囲 |
|---|---|---|---|---|---|
| VVUQ 1 | ASME | V&V と不確かさの定量化（UQ）の用語 | 2022 | USD 0 | 全文 |
| V&V 10 | ASME | 固体力学の V&V | 2019（R2025 と表示）、安定保守 | USD 60 | なし |
| V&V 10.1 | ASME | V&V 10 の概念の例示 | 2012 | USD 43 | なし |
| VVUQ 10.2 | ASME | 固体力学の V&V での UQ | 2021（2022-05-31 発行）。次の版は 2026 年の予定 | USD 59 | 目次 |
| V&V 20 | ASME | 流体と伝熱の V&V | 2009（R2021）、安定保守 | USD 72 | 目次 |
| VVUQ 20.1 | ASME | 多変数の妥当性確認の指標 | 2024 | USD 65 | なし |
| V&V 40 | ASME | 医療機器のモデルの信頼性の評価 | 2018、安定保守 | USD 85 | なし |
| VVUQ 40.1 | ASME | V&V 40 の適用例（人工膝関節の部品の疲労試験） | 2026 | USD 110 | なし |
| VVUQ 50.1 | ASME | モデルのライフサイクルの指針 | 2025 | USD 115 | なし |
| VVUQ 60.1 | ASME | 解析ソフトウェアの選定 | 2025 | USD 65 | なし |
| ESQMS:01 | NAFEMS | シミュレーションの品質マネジメント。ISO 9001:2015 を補う | 2020-04-30。2020-03-30 に発効し、QSS:2015 を置き換えた | GBP 90（会員 GBP 20） | 目次 |
| NASA-STD-7009B | NASA | モデルとシミュレーションの標準 | 2024-03-05、88 ページ、有効 | 無料 | 全文 |
| FDA 2023 | 米国 FDA | 医療機器の申請でのモデルの信頼性の評価 | 2023-11、最終版 | 無料 | 全文 |
| FDA 2016 | 米国 FDA | 医療機器の申請での解析の報告書 | 2016-09、最終版 | 無料 | 全文 |
| S-HQC001 | 日本計算工学会 | 工学シミュレーションの品質マネジメント | 第 3 版、2017 | 2,750 円（会員 1,650 円） | なし |
| S-HQC002 | 日本計算工学会 | 工学シミュレーションの標準手順 | 第 2 版、2015 | 2,750 円（会員 1,650 円） | なし |
| HQC003 | 日本計算工学会 | HQC001 と HQC002 の事例集 | 2015 | 2,750 円（会員 1,650 円） | なし |
| AESJ-SC-A008 | 日本原子力学会 | シミュレーションの信頼性確保に関するガイドライン | 2015（2016-07-15 発行） | 20,625 円（会員 16,500 円）。英訳 A008E は 9,625 円 | なし |
| 非線形解析法の V&V | 土木学会 | 地盤と構造物の非線形解析法の V&V の指針と事例 | 2022 | 公式ページに単独の価格なし | なし |

ASME の 2026 年の案内は、V&V 10、20、40 を VVUQ 10、20、40 と呼ぶ。販売ページの名前は V&V のままである。版の後の R2025 などは、ASME が規格を見直し、変えずに再確認（reaffirmation）した年を表す。日本原子力学会の日本語版の価格は、2021 年 4 月の標準目録の値である。

まとめると、要件の作業の順序 1（無料の範囲の和訳）に使用できる全文は、次の 4 本である。

- ASME VVUQ 1
- NASA-STD-7009B
- FDA 2023
- FDA 2016

ASME の V&V 10 と V&V 40 は、無料の範囲がない。V&V 20 は、目次だけが無料である。

出典は次のとおりである。

- 本文を参照したもの：[NASA-STD-7009B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)（4.1〜4.3）、[FDA 2023](https://www.fda.gov/media/154985/download)（V、VI、Appendix 2）、[FDA 2016](https://www.fda.gov/media/87586/download)（I〜XV）
- 本文の一部を参照したもの：[V&V 20-2009 の目次](https://www.asme.org/getmedia/692ee706-d396-49fd-b62c-d8e3de655a27/21356.pdf)、[VVUQ 10.2-2021 の目次](https://www.asme.org/getmedia/f422a6f3-9ec9-4908-8be2-7194fd677ffd/Table-of-Contents_VVUQ-10-2_2021.pdf)、[ASME VVUQ の案内 2026](https://www.asme.org/getmedia/c9d712f3-cc5b-4326-b6e4-bd53c50ed9a6/ASME-VVUQ-Standards-Portfolio-Brochure-3-2026_FINAL.pdf)、日本原子力学会の標準目録 2021（リンクは出典の記録にある。）
- 要旨と書誌を参照したもの：[ASME の VVUQ の販売ページ](https://www.asme.org/codes-standards/vvuq-standards)、[NAFEMS ESQMS:01](https://www.nafems.org/publications/resource_center/esqms-01)、[NASA の標準のページ](https://standards.nasa.gov/standard/NASA/NASA-STD-7009)、[日本計算工学会の出版](https://www.jsces.org/activity/issue/index.html)、[日本原子力学会の A008E](https://www.aesj.net/publish-1722)、[土木学会の小委員会](https://committees.jsce.or.jp/eec218/node/9)

## V&V の手順の式

### コードの検証

コードの検証は、プログラムが数学的モデルの解を誤りなく計算するかを確認する。FDA 2023 は、数値によるコードの検証について、段階を次の 4 段で例示する。

| 段 | 活動 |
|---|---|
| a | 数値のコードの検証をしていない |
| b | 検証済みの別のコードの解と比べた |
| c | 厳密解と比べて、離散化誤差を定量化した |
| d | 観測した精度の次数を、理論の次数と比べた |

### 解の検証：Richardson の外挿と GCI

Celik ら（2008）は、ASME の Journal of Fluids Engineering の方針として、離散化誤差の推定に Richardson の外挿を推奨する。前提は次の三つである。

- 反復の収束：各方程式の正規化した残差が、3 桁以上（できれば 4 桁）下がる。
- 格子は 3 個で、細分の比は $r = h_{\text{coarse}}/h_{\text{fine}} > 1.3$ である。1.3 は経験の値である。
- 代表の格子の大きさは、3 次元で $h = \left[\frac{1}{N}\sum_{i=1}^{N} \Delta V_i\right]^{1/3}$ である。

$h_1 < h_2 < h_3$ の格子の解を $\varphi_1, \varphi_2, \varphi_3$ とし、$\varepsilon_{21} = \varphi_2 - \varphi_1$、$\varepsilon_{32} = \varphi_3 - \varphi_2$ と記載する。

```math
p = \frac{\left|\ln|\varepsilon_{32}/\varepsilon_{21}| + q(p)\right|}{\ln r_{21}}, \quad q(p) = \ln\frac{r_{21}^{p} - s}{r_{32}^{p} - s}, \quad s = \operatorname{sign}(\varepsilon_{32}/\varepsilon_{21})
```

```math
\varphi_{\text{ext}}^{21} = \frac{r_{21}^{p}\varphi_1 - \varphi_2}{r_{21}^{p} - 1}, \qquad e_a^{21} = \left|\frac{\varphi_1 - \varphi_2}{\varphi_1}\right|, \qquad \mathrm{GCI}_{\text{fine}}^{21} = \frac{1.25\, e_a^{21}}{r_{21}^{p} - 1}
```

$\varepsilon_{32}/\varepsilon_{21} < 0$ は振動する収束を表す。$\varepsilon_{32}$ か $\varepsilon_{21}$ が 0 にごく近いと、この手順は使用できない。Celik らは、この近さのしきい値を数で示していない。この調査で上の式を Python で記載し、Celik らの表 1 の 3 例を計算した。$p$、$\varphi_{\text{ext}}$、$e_a$、GCI は、表の桁で全て一致した。例えば第 1 例は $p = 1.53$、GCI $= 2.2\,\%$ である。

NIST IR 8298（2020）は、GCI を V&V 20 の数値の不確かさに変える。GCI を 95 % の拡張不確かさとして扱い、包含係数 $k$ で割る。

```math
u_{\text{num}} = u_h + u_{\text{it}} + u_{\text{ro}}, \qquad u_h = \mathrm{GCI}/k
```

$k$ は、誤差の分布が細かい格子の解を中心とする正規分布なら 2 である。中心がずれた正規分布なら 1.1〜1.15 である。三つの不確かさは無相関と仮定できないので、NIST は二乗和の平方根でなく、単純な和を取る。

### 妥当性確認：V&V 20 の比較の誤差

V&V 20 は、妥当性確認の点（validation point）で、シミュレーションの値 $S$ と実験の値 $D$ を比べる。NIST IR 8298 の要約では、次の式になる。

```math
E = S - D = \delta_{\text{model}} + \delta_{\text{num}} + \delta_{\text{input}} - \delta_D, \qquad u_{\text{val}} = \sqrt{u_{\text{num}}^2 + u_{\text{input}}^2 + u_D^2}
```

```math
\delta_{\text{model}} \in \left[E - k u_{\text{val}},\ E + k u_{\text{val}}\right], \qquad k \in [2, 3]
```

$|E| \gg u_{\text{val}}$ なら、$E$ はモデルの誤差 $\delta_{\text{model}}$ に近い。$|E| \le u_{\text{val}}$ なら、$\delta_{\text{model}}$ は、$\delta_{\text{num}} + \delta_{\text{input}} - \delta_D$ と同じ程度の大きさである。求めた $\delta_{\text{model}}$ の大きさが十分に小さいかは、用途が求める精度で決定される。

固体力学では、VVUQ 10.2-2021 の 5.2 節が平均の指標と面積の指標を扱う。この点は、目次にある図の名前から判断した。面積の指標は、予測の分布関数 $F$ と、$n$ 個の実験から作成する経験分布関数 $S_n$ とに挟まれた面積である。この定義は Ferson らによる。

```math
d(F, S_n) = \int_{-\infty}^{\infty} \left| F(x) - S_n(x) \right| dx
```

### 信頼性の評価の手順：モデルのリスクで、求める証拠を決定する

V&V 40 と FDA 2023 は、モデルのリスクを、モデルの影響度と決定の重大さの組で決定する。影響度は、決定に対するモデルの寄与である。重大さは、決定を誤ったときに起きる悪い結果の大きさである。FDA は 3×3 の表を例示し、5×5 や 5×4 も認める。

```math
\text{リスク} = f(\text{影響度},\ \text{重大さ}), \qquad \text{目標}(c) \ \text{は、信頼性の因子 } c \text{ の段階から、リスクに応じて選ぶ}
```

FDA 2023 は、信頼性の因子の例として、次のものを挙げる。

- コードの検証：ソフトウェアの品質保証、数値によるコードの検証
- 解の検証：離散化誤差、ソルバーの誤差、使用の誤差
- 妥当性確認：モデルの形、入力、試験の試料、試験の条件、入力の同等性

FDA は、評価の手順を 9 段に分類する。手順 6 と 8 は、証拠が用途に対して十分かを判定する。

NASA-STD-7009B は、モデルの能力を 5 個の因子で、結果を 6 個の因子で評価する。能力の因子は次の 5 個である。

- データの来歴
- 検証
- 妥当性確認
- 開発の技術レビュー
- 開発の工程と成果物の管理

まとめると、GCI、比較の誤差 $E$、不確かさ $u_{\text{val}}$ は、報告書の数値から再計算できる。リスクの評価と、因子ごとの目標の選択の方法は、人間か LLM が判断する。

出典は次のとおりである。

- 本文を参照したもの：[Celik ら 2008（ASME の方針のドキュメント）](https://www.asme.org/wwwasmeorg/media/ResourceFiles/Shop/Journals/JFENumAccuracy.pdf)（1〜9 ページ）、[NIST IR 8298](https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf)（3 章、4.1 節）、FDA 2023（V、VI.A〜C）、NASA-STD-7009B（4.2、Appendix E の一部）
- 本文の一部を参照したもの：[Ferson ら（Reliable Engineering Computing の 2008 年の研究集会）](https://www.rec.ce.gatech.edu/rec2008/documents/REC08_Paper_Ferson_000.pdf)（面積の指標の定義）、VVUQ 10.2-2021 の目次

## 解析の報告書に求める記録

### FDA 2016 と NASA-STD-7009B の記録の項目

次の表は、FDA 2016 の節と、NASA-STD-7009B の要求の番号を、記録の項目ごとに列挙する。最後の列は、前の「一般化した問題と結論」の節で規定した判定の集合である。

| 記録の項目 | FDA 2016 | NASA-STD-7009B | 判定 |
|---|---|---|---|
| 用途と関心のある量（QOI） | I | M&S 40、22 | rec、jdg |
| 系の形状と、形状を作成したソフトウェア | IV | M&S 10 | rec |
| モデルの前提と簡略化、その理由 | III〜X の各 B | M&S 11 | rec、jdg |
| 支配方程式と構成則 | V | M&S 12 | rec |
| 材料などの系の性質の値、ばらつき、値を取った文献や試験 | VI | M&S 24 | rec、num |
| 境界条件、荷重、初期条件 | VII | M&S 13 | rec、jdg |
| 単位と座標系 | なし | M&S 46 | rec、num |
| メッシュの種類、品質、細分の検討 | VIII | なし | rec、num |
| ソルバーの設定と収束の判定基準 | IX | なし | rec、num |
| 警告とエラーのメッセージ | なし | M&S 27 | rec |
| コードの検証 | III | M&S 15、16 | rec |
| 妥当性確認と、その範囲 | X | M&S 17、18 | rec、num、jdg |
| 結果の不確かさと、その求め方 | X | M&S 29、33、34 | rec、num |
| 感度の解析 | X | M&S 30 | rec |
| 制限 | XIII | M&S 32 | rec、jdg |
| 技術レビューの所見、担当者の資格 | なし | M&S 36、37 | rec |

FDA 2016 は、III〜X の各節を二つに分割する。A は詳細で、B は前提、簡略化、その理由である。FDA 2016 は、ソルバーの設定について、既定の値を使用した場合でも理由を求める。

FDA 2023 が求める信頼性の評価の報告書は、10 項目からなる。中心になる記録は、次の 4 個である。

- 因子ごとの段階
- 因子ごとの目標
- 達した水準
- 証拠が十分かの判定

### NASA-STD-7009B の警告と不確かさの報告

NASA-STD-7009B は、報告に警告を記載する場合を 8 個挙げる（M&S 32）。

- 受入れ基準を満たさない
- 前提に反する
- モデルの限界を超える
- 実行の警告とエラーがある
- 用途への適合の評価が悪い
- 準備と使用で問題が起きた
- 要求の免除がある
- 未解決の欠陥がある

M&S 26 は、次のどちらかを求める。一つは、許された用途と V&V の範囲の中でモデルを使用することである。もう一つは、範囲の外で使用したときに、超えた限界の種類と程度を警告に記載することである。M&S 33 は、報告に次のどれかを記載することを求める。

- 不確かさの定量的な推定
- 不確かさの定性的な記述
- 推定と記述がないことの明記

### ESQMS:01 の構成

ESQMS:01 の構成は ISO 9001:2015 の箇条 4〜10 にそろう。附属書は次の 5 個である。

- シミュレーションの範囲の分類
- リスクの区分
- 検証の方法
- 妥当性確認の方法
- 技術者の制度

まとめると、報告書の項目の有無は、FDA 2016 の 15 節と NASA の要求の番号を表にすれば、プログラムで判定できる。前提と制限の妥当性は、人間か LLM が判断する。

出典は次のとおりである。

- 本文を参照したもの：FDA 2016（I〜XV と Subject Matter Appendix I の一部）、NASA-STD-7009B（4.1〜4.3）、FDA 2023（Appendix 2）
- 要旨と書誌を参照したもの：NAFEMS ESQMS:01 の販売ページの目次

## プログラムで判定できる量と、人間か LLM が判断する量

$Q_{\text{num}}$ の規則は、報告書の値から計算できる。

| 規則 | 判定の式 | 出典 |
|---|---|---|
| 残差の低下 | $\log_{10}(R_0/R_{\text{end}}) \ge 3$ | Celik ら |
| 細分の比 | 格子は 3 個で、$r_{21}, r_{32} > 1.3$ | Celik ら |
| GCI の再計算 | 報告の $\varphi_1, \varphi_2, \varphi_3, r$ から GCI を計算し、報告の値と比べる | Celik ら |
| 次数の比較 | 観測した $p$ を理論の次数と比べる | FDA 2023 の段 d |
| 妥当性確認の不確かさ | $u_{\text{val}}$ を再計算し、$\lvert E\rvert$ と $k u_{\text{val}}$ を比べる | V&V 20、NIST |
| 用途の範囲 | 入力の値が、妥当性確認の範囲 $[a, b]$ に入る | NASA M&S 26 |
| 単位 | 全ての量と入出力に単位がある | NASA M&S 46 |

$Q_{\text{jdg}}$ には、次の判定が入る。

- 前提と簡略化が、用途に対して妥当か（FDA 2016 の各 B、NASA M&S 11）
- 比較に使用した実験が、用途に関係するか（FDA 2023 の用途との関係の因子）
- 決定の重大さとモデルの影響度の評価（V&V 40）
- 証拠が用途に対して十分か（FDA 2023 の手順 6 と 8）

まとめると、規格の式から作成する $Q_{\text{num}}$ は、報告書が必要な数値を載せていれば一定の値を返す。LLM の判定の再現率と適合率を、CAE の報告書で測定した研究は発見していない。出典は、前の二つの節と同じである。

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 規格（機械の CAE） | 解析の報告書を審査する規格の集合 $\mathcal{S}_{\text{CAD}}$ を選択する | ASME の VVUQ の規格群は、V&V の式を規定する。FDA 2016 と NASA-STD-7009B は、報告の項目を規定する。ESQMS と HQC001 は、組織の手順を規定する |
| 作業の順序 1（無料の範囲の和訳） | 無料で参照できる本文を選択する | VVUQ 1、NASA-STD-7009B、FDA 2016、FDA 2023 は全文が無料である |
| 一般化（規則 $Q_d$ と違反 $V(\delta)$） | 規則を、記録の有無、数値、判断に分類する | 解の検証と妥当性確認は、式で再計算できる。リスクと証拠の十分さは、人間か LLM が判断する |
| 工程（$\Phi_d$） | 検証と妥当性確認を工程の成果物に対応付ける | NASA は記録を開発と使用の段階に分類する。FDA 2023 は評価を 9 段に分類する |

## これから確認する点

この節の内容は、[cae-standards-open-points.md](cae-standards-open-points.md) にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 規則 WD-13 が求める範囲と参照するドキュメントの節と、この変更の履歴の節を追加した。構造の規則 F-1 の字数の最大値を超えたので、節「これから確認する点」を [cae-standards-open-points.md](cae-standards-open-points.md) に分割した。語彙を分野の標準の用語に修正した |
