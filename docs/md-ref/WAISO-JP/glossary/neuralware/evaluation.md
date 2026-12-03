# AI システムの性能と品質の評価の用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Neuralware の表に共通する決め方は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、次の 3 本の規格の用語である。

- ISO/IEC TS 4213（機械学習の分類の性能の評価）
- ISO/IEC TR 24029-1（ニューラルネットワークの頑健性の評価。概要）
- ISO/IEC 25059（AI システムの品質モデル）

ISO/IEC TS 8200（自動化した AI システムの制御可能性）の表は、バージョン 6 で [controllability.md](controllability.md) に分けた。

ISO/IEC TR 24029-1 のデータの用語は [data.md](data.md) の行に入れた。artificial intelligence は [concepts.md](concepts.md) の行に、robustness は [trustworthiness.md](trustworthiness.md) の行に、neural network は [ml.md](ml.md) の行に入れた。ISO/IEC 25059 の transparency と robustness は、trustworthiness.md の行に入れた。

用語集のほかのファイルにある用語は、このファイルに足していない。次のファイルの行には、「概念の番号」の列に、このファイルの規格の箇条を足した。

- [documents.md](../documents.md)：classification
- [lifecycle.md](../lifecycle.md)：requirement、verification、validation
- [software/quality.md](../software/quality.md)：measure（測定の結果の値）

英語の列に括弧を付けた語は、次の 5 語である。recall は、製品の回収（Regulation (EU) 2024/1689 の recall of an AI system）と区別した。measure（動詞の測定）は、software/quality.md の名詞の measure と区別した。ほかの 3 語は、括弧がないと、terms.py が既にある規格の訳文に外れを出す語である。

- accuracy（分類の正解率）
- precision（分類の適合率）
- recall（分類の再現率）
- testing（条件を指定した実行と評価）
- measure（動詞の測定）

## ISO/IEC TS 4213（機械学習の分類の性能の評価）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| classifier | 分類器 | 優先 | ISO/IEC TS 4213 3.1.2 | 新規。 | 無料 | 分類に使う、訓練済みモデルとそれに伴う仕組みを指す。 |
| evaluation | 評価 | 優先 | ISO/IEC TS 4213 3.2.1 | 新規。 | 無料 | ISO/IEC TS 4213 では、モデルがデータに対して出した分類の予測を、データの実際のラベルと比べるプロセスを指す。 |
| false negative | 偽陰性 | 優先 | ISO/IEC TS 4213 3.2.2 | 新規。 | 無料 | 誤って陰性に分類したサンプルを指す。miss（見逃し）、type II error（第二種の誤り）とも呼ぶ。記号は F<sub>N</sub> である。 |
| false positive | 偽陽性 | 優先 | ISO/IEC TS 4213 3.2.3 | 新規。 | 無料 | 誤って陽性に分類したサンプルを指す。false alarm（誤警報）、type I error（第一種の誤り）とも呼ぶ。記号は F<sub>P</sub> である。 |
| true positive | 真陽性 | 優先 | ISO/IEC TS 4213 3.2.4 | 新規。 | 無料 | 正しく陽性に分類したサンプルを指す。記号は T<sub>P</sub> である。 |
| true negative | 真陰性 | 優先 | ISO/IEC TS 4213 3.2.5 | 新規。 | 無料 | 正しく陰性に分類したサンプルを指す。記号は T<sub>N</sub> である。 |
| accuracy（分類の正解率） | 正解率 | 優先 | ISO/IEC TS 4213 3.2.6 | 新規。 | 無料 | 正しく分類したサンプルの数を、分類した全てのサンプルの数で割った値を指す。simulation-nasa.md の accuracy（精度）とは別の概念である。 |
| confusion matrix | 混同行列 | 優先 | ISO/IEC TS 4213 3.2.7 | 新規。 | 無料 | サンプルの正しい分類と誤った分類の数を記録する行列を指す。 |
| F1 score | F1 スコア | 優先 | ISO/IEC TS 4213 3.2.8 | 新規。 | 無料 | 適合率と再現率の調和平均を指す。F-score、F-measure、F1-measure とも呼ぶ。 |
| precision（分類の適合率） | 適合率 | 優先 | ISO/IEC TS 4213 3.2.9 | 新規。 | 無料 | 正しく陽性に分類したサンプルの数を、陽性に分類した全てのサンプルの数で割った値を指す。positive predictive value（陽性的中率）とも呼ぶ。 |
| recall（分類の再現率） | 再現率 | 優先 | ISO/IEC TS 4213 3.2.10 | 新規。 | 無料 | 正しく陽性に分類したサンプルの数を、全ての陽性のサンプルの数で割った値を指す。true positive rate（真陽性率）、sensitivity（感度）、hit rate とも呼ぶ。 |
| specificity | 特異度 | 優先 | ISO/IEC TS 4213 3.2.11 | 新規。 | 無料 | 正しく陰性に分類したサンプルの数を、全ての陰性のサンプルの数で割った値を指す。selectivity、true negative rate（真陰性率）とも呼ぶ。 |
| false positive rate、fall-out | 偽陽性率 | 優先 | ISO/IEC TS 4213 3.2.12 | 新規。false positive の訳語に合わせた。 | 無料 | 誤って陽性に分類したサンプルの数を、全ての陰性のサンプルの数で割った値を指す。F<sub>P,R</sub> = F<sub>P</sub> / (F<sub>P</sub> + T<sub>N</sub>) で計算する。 |
| cumulative response curve | 累積反応曲線 | 優先 | ISO/IEC TS 4213 3.2.13 | 新規。 | 無料 | 複数のしきい値で、真陽性率と、全データの中の陽性の予測の割合を示す図の手法を指す。gain chart（ゲインチャート）とも呼ぶ。 |
| lift curve | リフト曲線 | 優先 | ISO/IEC TS 4213 3.2.14 | 新規。 | 無料 | 複数のしきい値で、y 軸にモデルとランダムな分類器の真陽性率の比を、x 軸に全データの中の陽性の予測の割合を示す図の手法を指す。 |
| precision recall curve | 適合率再現率曲線 | 優先 | ISO/IEC TS 4213 3.2.15 | 新規。precision と recall の訳語に合わせた。 | 無料 | 複数のしきい値で、再現率と適合率を示す図の手法を指す。略語は PRC である。不均衡なデータで性能を示すには、ROC 曲線よりも向く。 |
| receiver operating characteristic curve | 受信者動作特性曲線 | 優先 | ISO/IEC TS 4213 3.2.16 | 新規。attacks.md の receiver operating characteristic の訳語に合わせた。 | 無料 | 複数のしきい値で、真陽性率と偽陽性率を示す図の手法を指す。ROC curve（ROC 曲線）とも呼ぶ。 |
| cross-validation | 交差検証 | 優先 | ISO/IEC TS 4213 3.2.17 | 新規。 | 無料 | 一つのデータセットを使って、機械学習の手法のパフォーマンスを推定する方法を指す。多くは、最終のモデルを訓練する前に、設計の選択の妥当性を確認するのに使う。 |
| majority class | 多数派クラス | 優先 | ISO/IEC TS 4213 3.2.18 | 新規。ml.md の class の訳語に合わせた。 | 無料 | データセットで、サンプルが最も多いクラスを指す。 |

## ISO/IEC TR 24029-1（ニューラルネットワークの頑健性の評価。概要）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| field trial | 実地試験 | 優先 | ISO/IEC TR 24029-1 3.2 | 新規。 | 無料 | 新しいシステムを、意図した実際の状況で試すことを指す。ユーザーのグループを限ることもある。 |
| testing（条件を指定した実行と評価） | テスト | 優先 | ISO/IEC TR 24029-1 3.7 | 新規。 | 無料 | 指定した条件でシステムかコンポーネントを実行し、結果を観測か記録して、ある面を評価する活動を指す。 |

## ISO/IEC 25059（AI システムの品質モデル）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| measure（動詞の測定） | 測定する | 優先 | ISO/IEC 25059 3.1.2、ISO/IEC 5259-2 3.17 | 新規。 | 無料 | 動詞の measure で、測定することを指す。測定は、測定量の値を決める操作の集合である。 |
| software quality measure | ソフトウェア品質測定量 | 優先 | ISO/IEC 25059 3.1.3 | 新規。JIS X 25010 の訳語に合わせた。 | 無料 | 内部のソフトウェア品質、外部のソフトウェア品質、利用時の品質の測定量を指す。 |
| risk treatment measure | リスク対応策 | 優先 | ISO/IEC 25059 3.1.4 | 新規。 | 無料 | ハザードを除くか、リスクを減らす処置か手段を指す。protective measure（保護方策）とも呼ぶ。 |
| user controllability | ユーザー制御可能性 | 優先 | ISO/IEC 25059 3.2.1 | 新規。controllability の訳語に合わせた。 | 無料 | ユーザーが、適時に、適切に AI システムの機能に介入できる度合いを指す。 |
| functional adaptability | 機能適応性 | 優先 | ISO/IEC 25059 3.2.2 | 新規。 | 無料 | AI システムが、データか前のアクションの結果から正確に情報を獲得し、その情報を将来の予測に使える度合いを指す。 |
| functional correctness | 機能正確性 | 優先 | ISO/IEC 25059 3.2.3 | 新規。JIS X 25010 の訳語に合わせた。 | 無料 | 製品かシステムが、必要な精度で正しい結果を出す度合いを指す。 |
| intervenability | 介入可能性 | 優先 | ISO/IEC 25059 3.2.4 | 新規。 | 無料 | 危害かハザードを防ぐために、操作者が、適時に AI システムの機能に介入できる度合いを指す。 |
| societal and ethical risk mitigation | 社会的及び倫理的リスクの緩和 | 優先 | ISO/IEC 25059 3.3.1 | 新規。 | 無料 | AI システムが、社会への潜在的なリスクを緩和する度合いを指す。 |
