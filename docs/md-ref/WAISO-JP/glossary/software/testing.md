# ソフトウェアテストの用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Software の 8 本の表に共通する決め方（語のソース、行の水準、英語の列の括弧、JIS と JSTQB の訳語の確かめ方）は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、ソフトウェアテストを定めた ISO/IEC/IEEE 29119 のうち、次の 3 本の用語である。

- 29119-1（一般的な概念）
- 29119-2（テストのプロセス）
- 29119-3（テストのドキュメント）

29119-1 の用語のうち、テスト技法の用語は [test-techniques.md](test-techniques.md) に置いた。テストタイプと、人工知能を使うシステムのテストの用語は、[test-types.md](test-types.md) に置いた。29119-2 と 29119-3 の用語の多くは、29119-1 と同じ定義を使っている。定義が違う用語は、注記に違いを書いた。次の規格にある、同じテストの用語の箇条も、このファイルの行に並べた。

- ECSS の 2 本
- ISO/IEC/IEEE 24765
- Neuralware の 3 本（ISO/IEC TS 8200、ISO/IEC TR 5469、ISO/PAS 8800）

英語の列に括弧を付けた行は、次の 12 行である。

- test
- testing
- test condition
- test data
- test result
- test strategy
- incident
- incident report
- project risk
- test plan
- test specification
- test procedure

## テストの概念

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| test（ソフトウェアのテスト） | テスト | 優先 | ISO/IEC/IEEE 29119-1 3.82、ISO/IEC/IEEE 29119-2 3.21、ISO/IEC/IEEE 29119-4 3.48、ISO/IEC/IEEE 24765 3.4206 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 指定した条件でシステムか構成要素を実行し、結果を観察か記録して、ある面を評価する活動を指す。製造の分野の test は「試験」と訳す。 |
| testing（ソフトウェアのテスト） | テスト | 優先 | ISO/IEC/IEEE 29119-1 3.131、ISO/IEC/IEEE 29119-2 3.61、ISO/IEC/IEEE 29119-4 3.57、ISO/IEC/IEEE 29119-5 3.27、ISO/PAS 8800 3.5.8 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの性質を発見し、評価するために行う活動の集合を指す。ISO/PAS 8800 では、アイテムか要素が要件を満たすことを検証し、安全の異常を検出するために、アイテムか要素を計画し、準備し、動かすプロセスを指す。 |
| test item、test object | テストアイテム | 優先 | ISO/IEC/IEEE 29119-1 3.107、ISO/IEC/IEEE 29119-2 3.42、ISO/IEC/IEEE 29119-4 3.52、ISO/IEC/IEEE 29119-5 3.23 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストする作業成果物を指す。test object は許容用語である。 |
| test basis | テストベース | 優先 | ISO/IEC/IEEE 29119-1 3.84、ISO/IEC/IEEE 29119-2 3.22、ISO/IEC/IEEE 29119-3 3.7 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストケースの設計と実装の基にする情報を指す。 |
| test case | テストケース | 優先 | ISO/IEC/IEEE 29119-1 3.85、ISO/IEC/IEEE 29119-2 3.23、ISO/IEC/IEEE 29119-4 3.49、ISO/IEC/IEEE 29119-5 3.16、ECSS-E-ST-40C Rev.1 3.2.40、ECSS-Q-ST-80C Rev.2 3.2.30、ISO/IEC/IEEE 24765 3.4210 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 29119 では、テスト目的を満たすようにテストアイテムの実行を進めるために作った、事前条件、入力、期待結果の集合を指す。ECSS の 2 本と 24765 では、特定の目的のために作った、テストの入力、実行の条件、期待結果の集合を指す。 |
| test condition（ソフトウェアのテスト） | テスト条件 | 優先 | ISO/IEC/IEEE 29119-1 3.88、ISO/IEC/IEEE 29119-2 3.27、ISO/IEC/IEEE 29119-4 3.50 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストの基になる、構成要素かシステムのテストできる面を指す。機能、トランザクション、フィーチャー、品質の属性、構造の要素などである。 |
| test coverage | テストカバレッジ | 優先 | ISO/IEC/IEEE 29119-1 3.89、ISO/IEC/IEEE 29119-2 3.28 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 指定したテストカバレッジアイテムを、テストケースかその組合せが実行した度合いを百分率で表したものを指す。 |
| test coverage item、coverage item | テストカバレッジアイテム | 優先 | ISO/IEC/IEEE 29119-1 3.90、ISO/IEC/IEEE 29119-2 3.29 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストの焦点になる、テストアイテムの測定できる属性を指す。coverage item は許容用語である。 |
| test data（ソフトウェアのテスト） | テストデータ | 優先 | ISO/IEC/IEEE 29119-1 3.91、ISO/IEC/IEEE 29119-2 3.30 | 新規。定着した片仮名語。 | 無料 | 一つ以上のテストケースを実行するための入力の要件を満たすように、作るか選んだデータを指す。 |
| test environment | テスト環境 | 優先 | ISO/IEC/IEEE 29119-1 3.95、ISO/IEC/IEEE 29119-2 3.34、ISO/IEC/IEEE 29119-5 3.17 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストを行うのに必要な施設、ハードウェア、ソフトウェア、ファームウェア、手順を含む環境を指す。 |
| test environment item | テスト環境アイテム | 優先 | ISO/IEC/IEEE 29119-3 3.11 | 新規。test item の訳語に合わせた。 | 無料 | テスト環境のほかの部分と分けて考えられる、テスト環境の要素を指す。 |
| test environment requirements | テスト環境要件 | 優先 | ISO/IEC/IEEE 29119-1 3.98、ISO/IEC/IEEE 29119-2 3.36、ISO/IEC/IEEE 29119-3 3.13 | 新規。requirement の訳語（lifecycle.md）に合わせた。 | 無料 | テスト環境に必要な性質の記述を指す。29119-3 は、記述でなくドキュメンテーションと書く。 |
| test execution | テスト実行 | 優先 | ISO/IEC/IEEE 29119-1 3.99、ISO/IEC/IEEE 29119-2 3.38、ISO/IEC/IEEE 29119-4 3.51、ISO/IEC/IEEE 29119-5 3.18 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムでテストを実行し、実行結果を得るプロセスを指す。 |
| test independence | テストの独立性 | 優先 | ISO/IEC/IEEE 29119-1 3.106 | 新規。 | 無料 | テストを行う人が、テストアイテムを開発する人と別の責任を持つ度合いを指す。 |
| test level | テストレベル | 優先 | ISO/IEC/IEEE 29119-1 3.108、ISO/IEC/IEEE 29119-2 3.43、ISO/IEC/IEEE 29119-4 3.53 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 特定の目的の達成に結び付き、プロジェクトのテストの全体を分けるのに使う、一連のテストの段階の一つを指す。 |
| test type | テストタイプ | 優先 | ISO/IEC/IEEE 29119-1 3.130、ISO/IEC/IEEE 29119-2 3.60、ISO/IEC/IEEE 29119-4 3.56 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 特定の品質特性に焦点を当てたテストを指す。 |
| test model | テストモデル | 優先 | ISO/IEC/IEEE 29119-1 3.111、ISO/IEC/IEEE 29119-2 3.46、ISO/IEC/IEEE 29119-4 3.54、ISO/IEC/IEEE 29119-3 3.16 | 新規。 | 無料 | テストアイテムを表したものを指す。この表現を使うと、テストを特定の特性か品質に絞れる。 |
| test objective | テスト目的 | 優先 | ISO/IEC/IEEE 29119-1 3.114、ISO/IEC/IEEE 29119-2 3.49、ISO/IEC/IEEE 29119-4 3.55、ISO/IEC/IEEE 29119-5 3.24 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストを行う理由を指す。 |
| test oracle | テストオラクル | 優先 | ISO/IEC/IEEE 29119-1 3.115、ISO/IEC TR 5469 3.17 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストが合格したか不合格かを決めるための情報のソースを指す。 |
| test oracle problem | テストオラクル問題 | 優先 | ISO/IEC/IEEE 29119-1 3.116 | 新規。test oracle の訳語に合わせた。 | 無料 | テストの入力と状態の組について、テストが合格したか不合格かを決めることの難しさを指す。 |
| test result（ソフトウェアのテスト） | テスト結果 | 優先 | ISO/IEC/IEEE 29119-1 3.122、ISO/IEC/IEEE 29119-2 3.56、ISO/IEC/IEEE 29119-5 3.26、ISO/IEC/IEEE 29119-3 3.22 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 特定のテストケースが合格したか不合格かの表示を指す。実行結果が期待結果に合うかで決まる。 |
| actual result | 実行結果 | 優先 | ISO/IEC/IEEE 29119-1 3.5、ISO/IEC/IEEE 29119-2 3.1、ISO/IEC/IEEE 29119-3 3.1、ISO/IEC/IEEE 29119-5 3.1 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストを実行した結果として観察したものを指す。テストアイテムの振る舞いか条件の集合と、関連するデータかテスト環境の条件の集合がある。29119-2 と 29119-3 は、複数形の actual results を見出しにする。 |
| expected result | 期待結果 | 優先 | ISO/IEC/IEEE 29119-1 3.35、ISO/IEC/IEEE 29119-2 3.4、ISO/IEC/IEEE 29119-3 3.2、ISO/IEC/IEEE 29119-4 3.32、ISO/IEC/IEEE 29119-5 3.6 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 仕様かほかのソースに基づいて予測した、指定した条件でのテストアイテムの観察できる振る舞いを指す。29119-2 と 29119-3 は、複数形の expected results を見出しにする。 |
| test scenario | テストシナリオ | 優先 | ISO/IEC/IEEE 29119-1 3.123 | 新規。 | 無料 | テストケースを作る基にする、テストアイテムの状況か設定を指す。 |
| test suite | テストスイート | 優先 | ISO/IEC/IEEE 29119-1 3.129 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストケースかテスト手順の集合を指す。 |
| testware | テストウェア | 優先 | ISO/IEC/IEEE 29119-1 3.132 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストを計画し、設計し、実行するのに必要な、テストプロセスで作る作成物を指す。 |
| test approach | テストアプローチ | 優先 | ISO/IEC/IEEE 29119-1 3.83 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テスト戦略を設計する活動の中で選ぶ、上位のテストの実装の選択を指す。 |
| test strategy（ソフトウェアのテスト） | テスト戦略 | 優先 | ISO/IEC/IEEE 29119-1 3.127、ISO/IEC/IEEE 29119-2 3.59、ISO/IEC/IEEE 29119-3 3.25 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 特定のプロジェクト、テストレベル、テストタイプのテストの方法を記述する、テスト計画の一部を指す。 |
| test practice | テストプラクティス | 優先 | ISO/IEC/IEEE 29119-1 3.119 | 新規。 | 無料 | 組織のテストプロセス、テストマネジメントプロセス、動的テストのプロセスに適用できる概念の枠組みを指す。 |
| test framework | テストフレームワーク | 優先 | ISO/IEC/IEEE 29119-1 3.103、ISO/IEC/IEEE 29119-5 3.20 | 新規。定着した片仮名語。 | 無料 | テストを組織し、選び、伝えるために使う、原則、指針、慣行の構造化した集合を指す。 |
| completion criteria | 完了基準 | 優先 | ISO/IEC/IEEE 29119-1 3.20、ISO/IEC/IEEE 29119-2 3.2 | 新規。criteria の訳語（information-items.md）に合わせた。 | 無料 | テストの活動が完了したとする条件を指す。 |
| suspension criteria | 中断基準 | 優先 | ISO/IEC/IEEE 29119-1 3.81 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストの活動の全部か一部を一時的に止めるために使う基準を指す。 |
| incident（予期しない事象） | インシデント | 優先 | ISO/IEC/IEEE 12207 3.1.30、ISO/IEC/IEEE 29119-1 3.39、ISO/IEC/IEEE 29119-2 3.6、ISO/IEC/IEEE 29119-3 3.3 | 新規。定着した片仮名語。 | 無料 | プロジェクト、製品、サービス、システムのライフサイクルのいずれかの時点で起こる、異常か予期しない事象、事象の集合、条件、状況を指す。12207 は、条件と状況を挙げない。 |
| incident report（インシデントの記録） | インシデントレポート | 優先 | ISO/IEC/IEEE 29119-1 3.40、ISO/IEC/IEEE 29119-2 3.7、ISO/IEC/IEEE 29119-3 3.4 | 新規。 | 無料 | インシデントの発生、性質、状態のドキュメンテーションを指す。 |
| test incident | テストインシデント | 優先 | ISO/IEC/IEEE 29119-1 3.104、ISO/IEC/IEEE 29119-3 3.15 | 新規。incident の訳語に合わせた。 | 無料 | テストの実行中に起こり、調査が必要な事象を指す。 |
| product risk | プロダクトリスク | 優先 | ISO/IEC/IEEE 29119-1 3.61、ISO/IEC/IEEE 29119-2 3.12 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 製品の機能、品質、構造の特定の面に、欠陥があるリスクを指す。 |
| project risk（プロジェクトのマネジメントのリスク） | プロジェクトリスク | 優先 | ISO/IEC/IEEE 29119-1 3.62、ISO/IEC/IEEE 29119-2 3.13 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | プロジェクトのマネジメントに関わるリスクを指す。 |
| risk treatment | リスク対応 | 優先 | ISO/IEC/IEEE 29119-2 3.17 | 新規。JIS Q 31000 の訳語に合わせた。 | 無料 | リスクをなくすか、許容できる水準に減らすプロセスを指す。 |
| regulatory standard | 規制の規格 | 優先 | ISO/IEC/IEEE 29119-1 3.65 | 新規。 | 無料 | 規制当局が公布した規格を指す。 |

## テストのプロセスとドキュメント

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| test process | テストプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.121、ISO/IEC/IEEE 29119-2 3.55 | 新規。process の訳語（lifecycle.md）に合わせた。 | 無料 | テスト目的を達成するために行うテストの活動の集合を指す。 |
| test management | テストマネジメント | 優先 | ISO/IEC/IEEE 29119-1 3.109、ISO/IEC/IEEE 29119-2 3.44 | 新規。management の訳語（process.md）に合わせた。 | 無料 | テストの活動の計画、日程、見積り、監視、報告、制御、完了を指す。 |
| test management process | テストマネジメントプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.110、ISO/IEC/IEEE 29119-2 3.45 | 新規。 | 無料 | テストを調整し、監視し、制御するために使うプロセスを指す。 |
| organizational test process | 組織のテストプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.54、ISO/IEC/IEEE 29119-2 3.9 | 新規。 | 無料 | 組織のテスト仕様を作り、管理するテストプロセスを指す。 |
| organizational test specification | 組織のテスト仕様 | 優先 | ISO/IEC/IEEE 29119-1 3.55、ISO/IEC/IEEE 29119-2 3.10、ISO/IEC/IEEE 29119-3 3.6 | 新規。specification の訳語（information-items.md）に合わせた。 | 無料 | 組織のテストについての情報を与えるドキュメントを指す。プロジェクトに固有でない情報である。 |
| organizational test practices | 組織のテストプラクティス | 優先 | ISO/IEC/IEEE 29119-1 3.53、ISO/IEC/IEEE 29119-2 3.8、ISO/IEC/IEEE 29119-3 3.5 | 新規。test practice の訳語に合わせた。 | 無料 | 組織の中で行うテストの、推奨する方法を示すドキュメンテーションを指す。 |
| test policy、organizational test policy | テストポリシー | 優先 | ISO/IEC/IEEE 29119-1 3.118、ISO/IEC/IEEE 29119-2 3.52、ISO/IEC/IEEE 29119-3 3.20 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 組織の中でのテストの目的、目標、原則、範囲を記述する、経営層のドキュメントを指す。organizational test policy は許容用語である。 |
| test strategy and planning process | テスト戦略と計画のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.128、ISO/IEC/IEEE 29119-2 3.51 | 新規。 | 無料 | テスト戦略を設計し、テストの計画を立て、テスト計画を作って保つためのテストマネジメントプロセスを指す。 |
| test monitoring and control process | テストの監視と制御のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.113、ISO/IEC/IEEE 29119-2 3.48 | 新規。 | 無料 | テストを、テスト計画と組織のテスト仕様に沿って行うためのテストマネジメントプロセスを指す。 |
| test completion process | テスト完了のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.86、ISO/IEC/IEEE 29119-2 3.25 | 新規。 | 無料 | 役に立つテストの資産を後で使えるようにし、テスト環境を満足な状態にし、テストの結果を記録して伝えるためのテストマネジメントプロセスを指す。 |
| test design and implementation process | テストの設計と実装のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.93、ISO/IEC/IEEE 29119-2 3.32 | 新規。 | 無料 | テストケースとテスト手順を導いて定めるテストプロセスを指す。 |
| test environment and data management process | テスト環境とデータの管理のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.96、ISO/IEC/IEEE 29119-2 3.37 | 新規。 | 無料 | 必要なテスト環境と、対応するテストデータを用意して保つテストプロセスを指す。 |
| test execution process | テスト実行のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.102、ISO/IEC/IEEE 29119-2 3.40 | 新規。 | 無料 | テストの設計と実装のプロセスで作ったテスト手順を、準備したテスト環境で実行する動的テストのプロセスを指す。 |
| test incident reporting process | テストインシデントの報告のプロセス | 優先 | ISO/IEC/IEEE 29119-1 3.105、ISO/IEC/IEEE 29119-2 3.41 | 新規。 | 無料 | テストの実行で見付けた、更に処置が必要なインシデントを報告する動的テストのプロセスを指す。 |
| test plan（ソフトウェアのテスト） | テスト計画 | 優先 | ISO/IEC/IEEE 29119-1 3.117、ISO/IEC/IEEE 29119-2 3.50、ISO/IEC/IEEE 29119-3 3.19 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 達成するテスト目的と、その手段と日程の詳しい記述を指す。テストの活動を調整するように組み立てる。 |
| test specification（ソフトウェアのテスト） | テスト仕様 | 優先 | ISO/IEC/IEEE 29119-1 3.125、ISO/IEC/IEEE 29119-2 3.57、ISO/IEC/IEEE 29119-3 3.23 | 新規。specification の訳語（information-items.md）に合わせた。 | 無料 | 特定のテストアイテムの、テストの設計、テストケース、テスト手順の完全なドキュメンテーションを指す。 |
| test case specification | テストケース仕様 | 優先 | ISO/IEC/IEEE 29119-2 3.24、ISO/IEC/IEEE 29119-3 3.8 | 新規。 | 無料 | 一つ以上のテストケースの集合のドキュメンテーションを指す。 |
| test model specification | テストモデル仕様 | 優先 | ISO/IEC/IEEE 29119-1 3.112、ISO/IEC/IEEE 29119-2 3.47、ISO/IEC/IEEE 29119-3 3.17 | 新規。 | 無料 | テストモデルを定めるドキュメントを指す。 |
| test procedure（ソフトウェアのテスト） | テスト手順 | 優先 | ISO/IEC/IEEE 29119-1 3.120、ISO/IEC/IEEE 29119-2 3.53、ISO/IEC/IEEE 29119-5 3.25、ECSS-E-ST-40C Rev.1 3.2.42、ECSS-Q-ST-80C Rev.2 3.2.31 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 29119 では、事前条件を整え、後始末をするのに必要な処置を伴う、実行の順に並べたテストケースの列を指す。ECSS の 2 本では、テストの準備、操作、結果の評価のための詳しい指示を指す。 |
| test procedure specification | テスト手順仕様 | 優先 | ISO/IEC/IEEE 29119-1 3.124、ISO/IEC/IEEE 29119-2 3.54、ISO/IEC/IEEE 29119-3 3.21 | 新規。 | 無料 | 一つ以上のテスト手順を定めるドキュメントを指す。29119-2 では優先用語で、29119-1 では test script の許容用語である。 |
| test script | テストスクリプト | 優先 | ISO/IEC/IEEE 29119-1 3.124、ISO/IEC/IEEE 29119-2 3.54、ECSS-E-ST-40C Rev.1 3.2.43、ISO/IEC/IEEE 29119-3 3.21 | 新規。定着した片仮名語。 | 無料 | 29119 では、一つ以上のテスト手順を定めるドキュメントを指す。29119-1 では優先用語で、29119-2 では test procedure specification の許容用語である。ECSS-E-ST-40C Rev.1 では、テストを自動で行うために、ツールが処理できる形式で書いたコマンドか命令のファイルを指す。 |
| test completion report、test summary report | テスト完了報告 | 優先 | ISO/IEC/IEEE 29119-1 3.87、ISO/IEC/IEEE 29119-2 3.26、ISO/IEC/IEEE 29119-3 3.9、ISO/IEC TS 8200 3.23 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 行ったテストの要約を示す報告を指す。test summary report は許容用語である。 |
| test status report | テスト状況報告 | 優先 | ISO/IEC/IEEE 29119-1 3.126、ISO/IEC/IEEE 29119-2 3.58、ISO/IEC/IEEE 29119-3 3.24 | 新規。 | 無料 | 指定した報告の期間に行っているテストの状況の情報を示す報告を指す。 |
| test data readiness report | テストデータの準備状況の報告 | 優先 | ISO/IEC/IEEE 29119-1 3.92、ISO/IEC/IEEE 29119-2 3.31、ISO/IEC/IEEE 29119-3 3.10 | 新規。 | 無料 | テストデータの要件ごとに、その状況を記述するドキュメントを指す。 |
| test environment readiness report | テスト環境の準備状況の報告 | 優先 | ISO/IEC/IEEE 29119-1 3.97、ISO/IEC/IEEE 29119-2 3.35、ISO/IEC/IEEE 29119-3 3.12 | 新規。 | 無料 | テスト環境の状況を記述するドキュメントを指す。29119-3 では、テスト環境の要件ごとの状況を記述する。 |
| test execution log | テスト実行ログ | 優先 | ISO/IEC/IEEE 29119-1 3.101、ISO/IEC/IEEE 29119-2 3.39、ISO/IEC/IEEE 29119-3 3.14 | 新規。 | 無料 | 一つ以上のテスト手順の実行の記録を指す。 |
| test organization | テスト組織 | 優先 | ISO/IEC/IEEE 29119-3 3.18 | 新規。organization の訳語「組織」（lifecycle.md）に合わせた。 | 無料 | 組織の中で、テストに責任を持つ管理の構造を指す。多くは、開発の組織から、技術、管理、財務の面で独立している。 |
| test traceability matrix | テストトレーサビリティーマトリックス | 優先 | ISO/IEC/IEEE 29119-3 3.26 | 新規。process.md の traceability matrix の訳語に合わせた。 | 無料 | 要件と関係するテストのように、ドキュメントとソフトウェアの中の関係する項目を識別するのに使う、ドキュメント、表計算のシート、ほかのツールを指す。許容用語は、verification cross reference matrix、requirements test matrix、requirements verification table である。 |
