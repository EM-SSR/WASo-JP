# 解析の検証と妥当性確認の用語

このファイルは、[WAISO-JP の用語集](../glossary.md)の一部である。glossary.md には、次の 4 点を書いた。

- 対象の語
- 訳語の選び方
- 列の意味
- バージョン

製品データの交換（ISO 10303 の STEP）と、3D モデルに付ける寸法や公差（PMI）の用語は、[product-data.md](product-data.md) にある。

## このファイルの対象

対象は、次の資料に出る用語である。資料は、解析（CAE。Computer-Aided Engineering）の検証と妥当性確認（V&V。Verification and Validation）と、解析の品質マネジメントを扱う。

- FDA-2013-D-1530（米国食品医薬品局（FDA。Food and Drug Administration）の 2016 年のガイダンス。解析の報告書）の Glossary と目次
- FDA-2021-D-0980（FDA の 2023 年のガイダンス。計算モデルの信頼性の評価）の IV（Definitions）と、用語を説明した節
- 米国機械学会（ASME。American Society of Mechanical Engineers）の VVUQ 1、V&V 10、V&V 20、V&V 40、VVUQ 10.2 の、販売ページの概要と目次
- NAFEMS（有限要素法とシミュレーションの国際団体）の ESQMS:01 の、販売ページの概要と目次

概念の番号の列では、FDA の 2 本をドケット番号で書いた。ドケット番号は、FDA がガイダンスへの意見を受け付ける記録に付けた番号である。

行は、次の 2 種類である。

- 定義か、定義に当たる説明を読んだ用語。水準を「無料」にした。
- 販売ページの概要と目次に繰り返し出て、訳文で訳語をそろえる用語。定義を読んでいないので、水準を「知識」にした。

用語集のほかのファイルにある用語は、足していない。例えば、次の用語は、そのファイルの行で訳す。

- configuration management、environment、entity、training（[lifecycle.md](lifecycle.md)）
- criteria（[information-items.md](information-items.md)）
- deviation requirements の deviation（[standard-structure.md](standard-structure.md) の「逸脱」）

同じ英語で概念が違う用語は、英語の列に括弧で概念を書いて行を足した。違いは注記に書いた。tools/check/terms.py は、括弧の付いた英語を原文から探さない。

## 用語を分けたファイル

米国航空宇宙局（NASA）の NASA-STD-7009B（モデルとシミュレーションの標準）の 3.1（略語）と 3.2（定義）の用語は、行が多いので、[simulation-nasa.md](simulation-nasa.md) に分けた。訳語のソースと行の水準の決め方は、このファイルと同じである。

## 訳語のソース

訳語は、WAISO の[決定](../../../waiso/decisions.md) 10 で選んだ。この分野の JIS（JIS Q 9000、JIS Z 8103 など）は、この作業ではプレビューを読んでいない。そのため、JIS の訳語は確かめていない。

根拠の列に書いた日本語の資料は、日本計算工学会が学会標準を紹介したページを写したものである。

- JSCES S-HQC001:2017『工学シミュレーションの品質マネジメント』の紹介と目次（[jsces-2017-s-hqc001-sales.md](../../../sources/standards/mechanical/simulation/jsces-2017-s-hqc001-sales.md)）
- JSCES S-HQC002:2015『工学シミュレーションの標準手順』の紹介と目次（[jsces-2015-s-hqc002-sales.md](../../../sources/standards/mechanical/simulation/jsces-2015-s-hqc002-sales.md)）

HQC001 の第 Ⅱ 部は、目次が JIS Q 9001:2015 の箇条の構成に従う。根拠が「新規」の用語は、JIS か学会標準の本文を読んだら、訳語と概念を照らし直す。

## FDA-2013-D-1530（解析の報告書）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| calculation verification | 計算の検証 | 優先 | FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV、VI.B | 新規。 | 無料 | 一つの計算の解の精度を求める過程を指す。solution verification と同じ概念である。 |
| code verification | コードの検証 | 優先 | FDA-2013-D-1530 Glossary、目次 III、FDA-2021-D-0980 IV、ASME V&V 20 目次 2-3 | 新規。 | 無料 |  |
| comparator | 比較対象 | 優先 | FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV | 新規。 | 無料 | 妥当性確認で比べるものを指す。FDA-2013-D-1530 は実験の方法と定義し、FDA-2021-D-0980 は試験のデータと定義する。 |
| computational domain | 計算領域 | 優先 | FDA-2013-D-1530 Glossary | 新規。 | 無料 |  |
| computational modeling and simulation、CM&S | 計算によるモデル化とシミュレーション | 優先 | FDA-2013-D-1530 目次、FDA-2021-D-0980 I | 新規。 | 無料 | FDA-2021-D-0980 は、物理に基づくモデルに限り、統計やデータ駆動のモデルを含めない。訳文では略語の CM&S で書く。 |
| CM&S report | CM&S の報告書 | 優先 | FDA-2013-D-1530 Scope、目次 | 新規。 | 無料 |  |
| constitutive law | 構成則 | 優先 | FDA-2013-D-1530 Glossary、目次 V | 新規。 | 無料 |  |
| context of use（計算モデルの使用の文脈） | 使用の文脈 | 優先 | FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV、ASME VVUQ 1 の販売ページの概要 | 新規。 | 無料 | 略語は COU である。計算モデルの役割と範囲を定めた記述を指す。lifecycle.md の context of use（利用状況）は、別の概念である。 |
| convergence analysis | 収束解析 | 優先 | FDA-2013-D-1530 Glossary | 新規。 | 無料 |  |
| governing equation | 支配方程式 | 優先 | FDA-2013-D-1530 Glossary、目次 V | 新規。 | 無料 |  |
| limitations | 制限 | 優先 | FDA-2013-D-1530 目次 XIII | 新規。 | 知識 |  |
| numerical implementation | 数値の実装 | 優先 | FDA-2013-D-1530 目次 IX | 新規。 | 知識 |  |
| quantity of interest | 関心のある量 | 優先 | FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV | 新規。 | 無料 |  |
| sensitivity | 感度 | 優先 | FDA-2013-D-1530 Glossary、ISO/IEC 24029-2 3.6 | 新規。 | 無料 | ISO/IEC 24029-2 では、入力を変えたときに、ニューラルネットワークの出力が変わる度合いを指す。 |
| subject matter | 対象分野 | 優先 | FDA-2013-D-1530 Glossary、目次 Subject Matter Appendix I〜V | 新規。 | 無料 | Subject Matter Appendix は「対象分野の附属書」と訳す。 |
| system conditions | システムの条件 | 優先 | FDA-2013-D-1530 目次 VII | 新規。 | 知識 |  |
| system configuration | システムの構成 | 優先 | FDA-2013-D-1530 目次 IV | 新規。 | 知識 |  |
| system discretization | システムの離散化 | 優先 | FDA-2013-D-1530 Glossary、目次 VIII | 新規。 | 無料 |  |
| system properties | システムの性質 | 優先 | FDA-2013-D-1530 目次 VI | 新規。 | 知識 |  |

## FDA-2021-D-0980（計算モデルの信頼性の評価）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| adequacy assessment | 十分性の評価 | 優先 | FDA-2021-D-0980 IV、VI.D | 新規。 | 無料 | 信頼性の証拠が、モデルのリスクから見て十分かを決める過程を指す。 |
| applicability | 適用性 | 優先 | FDA-2021-D-0980 IV、VI.C、VI.D | 新規。 | 無料 | 妥当性確認の活動が、使用の文脈でのモデルの使用を支える度合いを指す。 |
| bench test | ベンチ試験 | 優先 | FDA-2021-D-0980 IV、VI.B | 新規。 | 知識 |  |
| COU simulations | COU のシミュレーション | 優先 | FDA-2021-D-0980 IV、VI.B | 新規。 | 無料 |  |
| credibility evidence | 信頼性の証拠 | 優先 | FDA-2021-D-0980 IV、VI.B | 新規。 | 無料 |  |
| credibility factors | 信頼性の因子 | 優先 | FDA-2021-D-0980 IV、VI.C | 新規。 | 無料 |  |
| credibility goals | 信頼性の目標 | 優先 | FDA-2021-D-0980 IV、VI.C | 新規。 | 知識 |  |
| decision consequence | 決定の重大さ | 優先 | FDA-2021-D-0980 IV | 新規。 | 無料 | 誤った決定から生じる悪い結果の大きさを指す。 |
| model form | モデル形式 | 優先 | FDA-2021-D-0980 VI.B | 新規。 | 知識 |  |
| model influence | モデルの影響度 | 優先 | FDA-2021-D-0980 IV | 新規。 | 無料 |  |
| model plausibility | モデルのもっともらしさ | 優先 | FDA-2021-D-0980 目次 VI.B.7 | 新規。 | 知識 |  |
| model risk | モデルのリスク | 優先 | FDA-2021-D-0980 IV | 新規。 | 無料 |  |
| post-study adequacy assessment | 事後の十分性の評価 | 優先 | FDA-2021-D-0980 IV | 新規。 | 無料 |  |
| prospective adequacy assessment | 事前の十分性の評価 | 優先 | FDA-2021-D-0980 IV | 新規。 | 無料 |  |
| question of interest | 検討課題 | 優先 | FDA-2021-D-0980 IV、目次 VI.A | 新規。 | 無料 | 検討する具体的な疑問、決定、懸念を指す。 |
| solution verification | 解の検証 | 優先 | FDA-2021-D-0980 IV、ASME V&V 20 目次 2-4 | 新規。 | 無料 | calculation verification と同じ概念である。原文は二つの語を並べるので、訳語を分けた。 |
| uncertainty quantification、UQ | 不確かさの定量化 | 優先 | FDA-2021-D-0980 IV、VI.B | 新規。 | 無料 |  |

## ASME と NAFEMS（販売ページの概要と目次）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| area metric | 面積の指標 | 優先 | ASME VVUQ 10.2 目次 図 5.2.2-1 | 新規。 | 知識 |  |
| computational fluid dynamics | 数値流体力学 | 優先 | ASME V&V 20 題名、FDA-2013-D-1530 目次 Appendix I | 新規。 | 知識 | 略語は CFD である。 |
| computational solid mechanics、CSM | 計算固体力学 | 優先 | ASME V&V 10 の販売ページの概要、FDA-2013-D-1530 目次 Appendix II | 新規。 | 知識 |  |
| data reduction equation | データ整理式 | 優先 | ASME V&V 20 目次 5-3、5-4 | 新規。 | 知識 |  |
| engineering judgment | 工学的判断 | 優先 | ASME V&V 20、V&V 40 の販売ページの概要 | 新規。 | 知識 |  |
| engineering simulation | 工学シミュレーション | 優先 | NAFEMS ESQMS:01 の販売ページの概要 | HQC001 の題名『工学シミュレーションの品質マネジメント』（Quality Management of Engineering Simulation） | 知識 |  |
| heat transfer | 伝熱 | 優先 | ASME V&V 20 題名、FDA-2013-D-1530 目次 Appendix V | 新規。 | 知識 |  |
| importance factor | 重要度係数 | 優先 | ASME V&V 20 目次 3-4、附属書 B | 新規。 | 知識 |  |
| Latin hypercube sampling、LHS | ラテン超方格サンプリング | 優先 | ASME V&V 20 目次 表 3-3-1 | 新規。 | 知識 |  |
| mean metric | 平均の指標 | 優先 | ASME VVUQ 10.2 目次 図 5.2.1-1 | 新規。 | 知識 |  |
| method of manufactured solutions | 製造解の方法 | 優先 | ASME V&V 20 目次 附属書 A | 新規。 | 知識 | コードの検証で、厳密解を先に決めて方程式に入れる方法を指す。 |
| observed order of convergence | 観測した収束の次数 | 優先 | ASME V&V 20 目次 表 7-2-4 | 新規。 | 知識 |  |
| practitioner | 実務者 | 優先 | ASME V&V 10、V&V 40 の販売ページの概要 | 新規。 | 知識 |  |
| quality management | 品質マネジメント | 優先 | NAFEMS ESQMS:01 の販売ページの概要、ISO/IEC/IEEE 12207 3.1.55 | HQC001 の題名『工学シミュレーションの品質マネジメント』（Quality Management of Engineering Simulation） | 知識 | quality management system は「品質マネジメントシステム」と訳す。12207 では、略語は QM である。 |
| sensitivity coefficient | 感度係数 | 優先 | ASME V&V 20 目次 3-2 | 新規。 | 知識 |  |
| standard uncertainty | 標準不確かさ | 優先 | ASME V&V 20 目次 表 7-2-3 | 新規。 | 知識 |  |
| validation experiment | 妥当性確認の実験 | 優先 | ASME V&V 20 目次 4-3 | 新規。 | 知識 |  |
| validation point | 妥当性確認点 | 優先 | ASME V&V 20 の販売ページの概要 | 新規。 | 知識 |  |
| validation uncertainty | 妥当性確認の不確かさ | 優先 | ASME V&V 20 目次 5 | 新規。 | 知識 | 記号は u_val である。 |
| validation variable | 妥当性確認の変数 | 優先 | ASME V&V 20 の販売ページの概要、目次 5-2 | 新規。 | 知識 |  |
| verification, validation, and uncertainty quantification、VVUQ | 検証、妥当性確認と不確かさの定量化 | 優先 | ASME VVUQ 1、V&V 10 の販売ページの概要 | 新規。V&V と UQ の訳語を組み合わせた。 | 知識 | 規格の名前の VVUQ は英字で書く。 |
| context of the organisation | 組織の状況 | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 4『組織の状況』 | 知識 | ESQMS:01 は ISO 9001:2015 の構成に従い、HQC001 は JIS Q 9001:2015 の構成に従う。この行から improvement の行までの 7 行は、この構成の箇条の見出しである。 |
| leadership | リーダーシップ | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 5『リーダーシップ』 | 知識 |  |
| planning | 計画 | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 6『計画』 | 知識 |  |
| support | 支援 | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 7『支援』 | 知識 |  |
| operation | 運用 | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 8『運用』 | 知識 |  |
| performance evaluation | パフォーマンス評価 | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 9『パフォーマンス評価』 | 知識 |  |
| improvement | 改善 | 優先 | NAFEMS ESQMS:01 目次 | HQC001 の目次 10『改善』 | 知識 |  |
