# テストタイプと人工知能のテストの用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Software の 8 本の表に共通する決め方（語のソース、行の水準、英語の列の括弧、JIS と JSTQB の訳語の確かめ方）は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、ISO/IEC/IEEE 29119-1 と 29119-2 の用語のうち、テストの種類を表す用語と、29119-1 が人工知能の分野の用語とする用語である。テストの概念、プロセス、ドキュメントの用語は、[testing.md](testing.md) に置いた。

用語集のほかのファイルにある用語は、このファイルに足していない。regression testing の行は [simulation-nasa.md](../simulation-nasa.md) に、safety の行は [process.md](process.md) にある。

英語の列に括弧を付けた行は、次の 3 行である。

- performance testing
- stress test
- classification

## テストの種類

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| dynamic testing | 動的テスト | 優先 | ISO/IEC/IEEE 29119-1 3.29、ISO/IEC/IEEE 29119-2 3.3 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムを実行して評価するテストを指す。 |
| static testing | 静的テスト | 優先 | ISO/IEC/IEEE 29119-1 3.78、ISO/IEC/IEEE 29119-2 3.20 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムを実行せずに、品質の基準などに照らして調べるテストを指す。 |
| scripted testing | スクリプトテスト | 優先 | ISO/IEC/IEEE 29119-1 3.73、ISO/IEC/IEEE 29119-2 3.18 | 新規。 | 無料 | ドキュメントにしたテストスクリプトに基づいて行うテストを指す。 |
| unscripted testing | 非スクリプトテスト | 優先 | ISO/IEC/IEEE 29119-1 3.133 | 新規。scripted testing の訳語に合わせた。 | 無料 | テストケースに書いた指示で、テスターの行動を決めない動的テストを指す。 |
| manual testing | 手動テスト | 優先 | ISO/IEC/IEEE 29119-1 3.46、ISO/IEC/IEEE 29119-5 3.15 | 新規。 | 無料 | 人がテストアイテムに情報を入力し、結果を確かめてテストを行うことを指す。 |
| retesting、confirmation testing | 再テスト | 優先 | ISO/IEC/IEEE 29119-1 3.68、ISO/IEC/IEEE 29119-2 3.15 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 障害を直すための変更で、その障害が取り除けたかを確かめるテストを指す。confirmation testing は許容用語で、JSTQB の用語集は「確認テスト」と訳す。 |
| risk-based testing | リスクベースドテスト | 優先 | ISO/IEC/IEEE 29119-1 3.69、ISO/IEC/IEEE 29119-2 3.16 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストの活動と資源の管理、選択、優先順位付け、使用を、リスクの種類と水準に基づいて決めるテストを指す。 |
| performance testing（ソフトウェアのテスト） | 性能テスト | 優先 | ISO/IEC/IEEE 29119-1 3.58、ISO/IEC/IEEE 29119-2 3.11 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムが、時間と資源の制約の中で決められた機能を果たす度合いを評価するテストを指す。 |
| load testing | 負荷テスト | 優先 | ISO/IEC/IEEE 29119-1 3.43 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 想定した範囲で変わる負荷の条件での、テストアイテムの振る舞いを評価する性能テストを指す。 |
| stress test、stress testing（ソフトウェアのテスト） | ストレステスト | 優先 | ISO/IEC/IEEE 29119-1 3.79、ECSS-E-ST-40C Rev.1 3.2.39 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 29119-1 では、想定した負荷か指定した能力の要件を超える条件での、テストアイテムの振る舞いを評価するテストを指す。ECSS-E-ST-40C Rev.1 では、要求した能力の限界かその先で、システムかソフトウェアの構成要素を評価するテストを指す。pcb.md の stress testing（ストレス試験）とは別の概念である。 |
| security testing | セキュリティーテスト | 優先 | ISO/IEC/IEEE 29119-1 3.74、ISO/IEC/IEEE 29119-2 3.19 | 新規。security の訳語（quality.md）に合わせた。 | 無料 | テストアイテムと関連するデータと情報が保護されている度合いを評価するテストタイプを指す。 |
| reliability testing | 信頼性テスト | 優先 | ISO/IEC/IEEE 29119-1 3.66 | 新規。reliability の訳語（quality.md）に合わせた。 | 無料 | テストアイテムが、決められた機能を、決められた条件で、決められた期間果たせる能力を評価するテストを指す。 |
| maintainability testing | 保守性テスト | 優先 | ISO/IEC/IEEE 29119-1 3.45 | 新規。maintainability の訳語（quality.md）に合わせた。 | 無料 | テストアイテムを変更できる有効さと効率の度合いを評価するテストタイプを指す。 |
| portability testing | 移植性テスト | 優先 | ISO/IEC/IEEE 29119-1 3.59 | 新規。portability の訳語（ecss.md）に合わせた。 | 無料 | テストアイテムを、あるハードウェアかソフトウェアの環境から別の環境に移せる容易さを評価するテストを指す。 |
| compatibility testing | 互換性テスト | 優先 | ISO/IEC/IEEE 29119-1 3.19 | 新規。compatibility の訳語（quality.md）に合わせた。 | 無料 | テストアイテムが、ほかの独立した製品と環境を共有して、満足に機能できる度合いを評価するテストを指す。 |
| accessibility testing | アクセシビリティーテスト | 優先 | ISO/IEC/IEEE 29119-1 3.2 | 新規。accessibility の訳語（design/ergonomics.md）に合わせた。 | 無料 | 最も幅広い特性と能力を持つユーザーが、テストアイテムを操作できる度合いを測る、ユーザビリティーのテストの一種を指す。 |
| procedure testing | 手順テスト | 優先 | ISO/IEC/IEEE 29119-1 3.60 | 新規。 | 無料 | テストアイテムを操作するための手順の指示が、ユーザーのニーズを満たすかを評価する、機能適合性のテストの一種を指す。 |
| A/B testing、split-run testing | A/B テスト | 優先 | ISO/IEC/IEEE 29119-1 3.1 | 新規。定着した語を当てた。 | 無料 | 二つのシステムか構成要素のどちらが良いかを、テスターが決められる統計的なテストの方法を指す。split-run testing は許容用語である。 |
| back-to-back testing、differential testing | バックツーバックテスト | 優先 | ISO/IEC/IEEE 29119-1 3.10 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | システムの別の版を使って期待結果を作り、比べるテストの方法を指す。differential testing は許容用語である。 |
| exhaustive testing | 全数テスト | 優先 | ISO/IEC/IEEE 29119-1 3.34 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 入力の値と事前条件の全ての組合せをテストするテストアプローチを指す。 |
| fuzz testing | ファズテスト | 優先 | ISO/IEC/IEEE 29119-1 3.38 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 大量のランダムなデータか、ほぼランダムなデータを、テストアイテムの入力に使うテストの方法を指す。このデータをファズと呼ぶ。29119-1 は、人工知能の分野の用語とする。 |
| non-deterministic system | 非決定的システム | 優先 | ISO/IEC/IEEE 29119-1 3.52 | 新規。 | 無料 | 同じ入力と開始の状態でも、いつも同じ出力と最終の状態を出すとは限らないシステムを指す。 |

## 人工知能を使うシステムのテストの用語

29119-1 は、この節の表の用語と、次の 6 語を、人工知能の分野の用語とする。次の 6 語は、ISO/IEC 22989 などの Neuralware の規格にもあるので、Neuralware の表の行で訳す。

- [neuralware/concepts.md](../neuralware/concepts.md)：artificial intelligence（3.7）、autonomy（3.9）、robot（3.70）
- [neuralware/ml.md](../neuralware/ml.md)：machine learning（3.44）、neural network（3.50）、activation function（3.3）

括弧の中は、29119-1 の箇条である。

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| AI-based system | AI ベースのシステム | 優先 | ISO/IEC/IEEE 29119-1 3.6 | 新規。 | 無料 | AI を実装した構成要素を一つ以上含むシステムを指す。 |
| activation value | 活性化値 | 優先 | ISO/IEC/IEEE 29119-1 3.4 | 新規。activation function の訳語（neuralware/ml.md）に合わせた。 | 無料 | ニューラルネットワークのノードの、活性化関数の出力を指す。 |
| neuron coverage | ニューロンカバレッジ | 優先 | ISO/IEC/IEEE 29119-1 3.51 | 新規。 | 無料 | テストで活性化したニューロンの数を、ニューラルネットワークのニューロンの総数で割った割合を指す。 |
| classification（機械学習の分類） | 分類 | 優先 | ISO/IEC/IEEE 29119-1 3.16 | 新規。documents.md の classification の訳語に合わせた。 | 無料 | 与えた入力の出力のクラスを予測する機械学習の機能を指す。documents.md の classification（ドキュメントの分類）とは別の概念である。 |
| autonomous system | 自律システム | 優先 | ISO/IEC/IEEE 29119-1 3.8 | 新規。 | 無料 | 人の介入なしに長い期間働けるシステムを指す。 |
