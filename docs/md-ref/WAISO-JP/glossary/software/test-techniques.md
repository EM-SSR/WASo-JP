# テスト技法とキーワード駆動テストの用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Software の 8 本の表に共通する決め方（語のソース、行の水準、英語の列の括弧、JIS と JSTQB の訳語の確かめ方）は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、ISO/IEC/IEEE 29119 の次の 3 本の、テスト技法とキーワード駆動テストの用語である。

- 29119-1（一般的な概念）のうち、テスト技法の用語
- 29119-4（テスト技法）
- 29119-5（キーワード駆動テスト）

ECSS の 2 本にある condition の箇条と、ECSS-E-ST-40C Rev.1 にある decision の箇条も、このファイルの行に並べた。ISO/IEC 24029-2 にある、構造ベースのテストと仕様ベースのテストの箇条も、このファイルの行に並べた。テストの概念の用語（test case、test item など）は、[testing.md](testing.md) にある。

英語の列に括弧を付けた行は、次の 4 行である。

- condition
- decision
- path
- keyword

## テスト技法

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| test design technique、test technique | テスト技法 | 優先 | ISO/IEC/IEEE 29119-1 3.94、ISO/IEC/IEEE 29119-2 3.33 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストモデルを作るか選び、テストカバレッジアイテムを特定し、テストケースを導く手順を指す。test technique は許容用語である。 |
| specification-based testing | 仕様ベースのテスト | 優先 | ISO/IEC/IEEE 29119-1 3.75、ISO/IEC 24029-2 3.18 | 新規。 | 無料 | テストアイテムの外部の入力と出力を、主なテストベースにするテストを指す。多くは仕様に基づく。ISO/IEC 24029-2 は、closed-box testing、specification-based testing、black-box testing の順に挙げる。 |
| black-box testing、closed box testing | ブラックボックステスト | 許容 | ISO/IEC/IEEE 29119-1 3.75、ISO/IEC 24029-2 3.18 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | specification-based testing の許容用語である。 |
| structure-based testing | 構造ベースのテスト | 優先 | ISO/IEC/IEEE 29119-1 3.80、ISO/IEC 24029-2 3.17 | 新規。 | 無料 | テストアイテムの構造を調べてテストを導く動的テストを指す。ISO/IEC 24029-2 は、structural-based testing と書く。 |
| white box testing、glass-box testing、structural testing | ホワイトボックステスト | 許容 | ISO/IEC/IEEE 29119-1 3.80、ISO/IEC 24029-2 3.17 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | structure-based testing の許容用語である。 |
| experience-based testing | 経験ベースのテスト | 優先 | ISO/IEC/IEEE 29119-1 3.36、ISO/IEC/IEEE 29119-4 3.33 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テスターの経験を使ってテストケースを作るテスト技法の分類を指す。 |
| exploratory testing | 探索的テスト | 優先 | ISO/IEC/IEEE 29119-1 3.37、ISO/IEC/IEEE 29119-2 3.5 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テスターが、既にある知識と、前のテストの結果からの情報に基づいて、その場でテストを設計し、実行する経験ベースのテストを指す。 |
| error guessing | エラー推測 | 優先 | ISO/IEC/IEEE 29119-1 3.32 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 過去の故障の知識か、故障のモードの一般的な知識に基づいてテストケースを導くテスト技法を指す。 |
| equivalence partition、equivalence class | 同値パーティション | 優先 | ISO/IEC/IEEE 29119-1 3.30、ISO/IEC/IEEE 29119-4 3.28 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムが同じように扱うと期待される、入力か出力のクラスを指す。equivalence class は許容用語である。 |
| equivalence partitioning | 同値分割法 | 優先 | ISO/IEC/IEEE 29119-1 3.31、ISO/IEC/IEEE 29119-4 3.29 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 同値パーティションを実行するようにテストケースを設計するテスト技法を指す。 |
| boundary value analysis | 境界値分析 | 優先 | ISO/IEC/IEEE 29119-1 3.12、ISO/IEC/IEEE 29119-4 3.3 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 同値パーティションの境界を実行する仕様ベースのテスト技法を指す。 |
| base choice、base value | 基本選択値 | 優先 | ISO/IEC/IEEE 29119-1 3.11、ISO/IEC/IEEE 29119-4 3.2 | 新規。 | 無料 | パラメーターの代表的か典型的な値として選ぶ、入力のパラメーターの値を指す。29119-4 では、基本選択テストで使う。base value は許容用語である。 |
| combinatorial testing | 組合せテスト | 優先 | ISO/IEC/IEEE 29119-1 3.18 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | P-V ペアの組合せを実行する、仕様ベースのテスト技法の分類を指す。 |
| combinatorial test design techniques | 組合せテスト技法 | 優先 | ISO/IEC/IEEE 29119-1 3.18、ISO/IEC/IEEE 29119-4 3.12 | 新規。test design technique の訳語「テスト技法」に合わせた。 | 無料 | 29119-1 では combinatorial testing の許容用語で、29119-4 では優先用語である。 |
| pairwise testing | ペアワイズテスト | 優先 | ISO/IEC/IEEE 29119-1 3.57 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 入力のパラメーターの全ての組について、取り得る値の組合せを全て実行するようにテストケースを設計するテスト技法を指す。 |
| P-V pair、parameter-value pair | P-V ペア | 優先 | ISO/IEC/IEEE 29119-1 3.56、ISO/IEC/IEEE 29119-4 3.38 | 新規。 | 無料 | テストアイテムのパラメーターと、それに割り当てた値の組を指す。テストカバレッジアイテムとして使う。parameter-value pair は許容用語である。 |
| classification tree | 分類ツリー | 優先 | ISO/IEC/IEEE 29119-1 3.17、ISO/IEC/IEEE 29119-4 3.10 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | プログラムへの入力データを、テストに関わる分類とクラスで表した、階層の木のモデルを指す。 |
| classification tree method | 分類ツリー法 | 優先 | ISO/IEC/IEEE 29119-4 3.11 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 分類ツリーのクラスを実行する仕様ベースのテスト技法を指す。 |
| cause-effect graph | 原因結果グラフ | 優先 | ISO/IEC/IEEE 29119-1 3.14、ISO/IEC/IEEE 29119-4 3.8 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 原因（ブール条件で書いた入力）と結果（ブール式で書いた出力）の間のデシジョンルールを、図で表したものを指す。 |
| cause-effect graphing | 原因結果グラフ法 | 優先 | ISO/IEC/IEEE 29119-1 3.15、ISO/IEC/IEEE 29119-4 3.9 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 原因結果グラフのデシジョンルールを実行する仕様ベースのテスト技法を指す。 |
| condition（ブール式） | 条件 | 優先 | ISO/IEC/IEEE 29119-1 3.21、ISO/IEC/IEEE 29119-4 3.13、ECSS-E-ST-40C Rev.1 3.2.4、ECSS-Q-ST-80C Rev.2 3.2.5 | 新規。lifecycle.md の condition の訳語に合わせた。 | 無料 | ブール演算子を含まないブール式を指す。lifecycle.md の condition（要件に付ける条件）とは別の概念である。 |
| decision（制御構造の判定） | 判定 | 優先 | ISO/IEC/IEEE 29119-1 3.23、ECSS-E-ST-40C Rev.1 3.2.9 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 29119-1 では、二つ以上の結果のどれを選ぶかで、実行する処置の集合が決まるステートメントの種類を指す。ECSS-E-ST-40C Rev.1 では、条件と、0 個以上のブール演算子から成る、制御構造の中のブール式を指す。 |
| decision outcome | 判定結果 | 優先 | ISO/IEC/IEEE 29119-1 3.24、ISO/IEC/IEEE 29119-4 3.21 | 新規。 | 無料 | 実行する分岐を決める、判定の結果を指す。 |
| decision rule | デシジョンルール | 優先 | ISO/IEC/IEEE 29119-1 3.25、ISO/IEC/IEEE 29119-4 3.22 | 新規。decision table の訳語に合わせた。 | 無料 | デシジョンテーブルか原因結果グラフで、特定の結果を生む条件（原因）と処置（結果）の組合せを指す。 |
| decision table | デシジョンテーブル | 優先 | ISO/IEC/IEEE 29119-1 3.26、ISO/IEC/IEEE 29119-4 3.23 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 原因と結果の間のデシジョンルールを、表で表したものを指す。 |
| decision table testing | デシジョンテーブルテスト | 優先 | ISO/IEC/IEEE 29119-1 3.27、ISO/IEC/IEEE 29119-4 3.24 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | デシジョンテーブルのデシジョンルールを実行する仕様ベースのテスト技法を指す。 |
| decision testing | デシジョンテスト | 優先 | ISO/IEC/IEEE 29119-1 3.28、ISO/IEC/IEEE 29119-4 3.25 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの制御フローの判定結果を実行する構造ベースのテスト技法を指す。 |
| control flow | 制御フロー | 優先 | ISO/IEC/IEEE 29119-1 3.22、ISO/IEC/IEEE 29119-4 3.14 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの実行中に、操作を行う順序を指す。 |
| control flow sub-path | 制御フローのサブパス | 優先 | ISO/IEC/IEEE 29119-4 3.15 | 新規。 | 無料 | テストアイテムの中の、実行可能ステートメントの列を指す。 |
| path（実行の経路） | パス | 優先 | ISO/IEC/IEEE 29119-4 3.39 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの実行可能ステートメントの列を指す。 |
| sub-path | サブパス | 優先 | ISO/IEC/IEEE 29119-4 3.47 | 新規。 | 無料 | より大きなパスの一部であるパスを指す。 |
| entry point | エントリーポイント | 優先 | ISO/IEC/IEEE 29119-4 3.27 | 新規。定着した片仮名語。 | 無料 | テストアイテムの実行を始められる箇所を指す。 |
| exit point | エグジットポイント | 優先 | ISO/IEC/IEEE 29119-4 3.31 | 新規。entry point の訳語に合わせた。 | 無料 | テストアイテムの中の、最後の実行可能ステートメントを指す。 |
| executable statement | 実行可能ステートメント | 優先 | ISO/IEC/IEEE 29119-1 3.33、ISO/IEC/IEEE 29119-4 3.30 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | コンパイルするとオブジェクトコードになり、テストアイテムの実行で手続き的に実行されるステートメントを指す。 |
| statement testing | ステートメントテスト | 優先 | ISO/IEC/IEEE 29119-1 3.77、ISO/IEC/IEEE 29119-4 3.45 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムのソースコードの実行可能ステートメントを実行する構造ベースのテスト技法を指す。 |
| branch testing | ブランチテスト | 優先 | ISO/IEC/IEEE 29119-1 3.13、ISO/IEC/IEEE 29119-4 3.6 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの制御フローの分岐を実行する構造ベースのテスト技法を指す。 |
| branch condition testing | ブランチ条件テスト | 優先 | ISO/IEC/IEEE 29119-4 3.5 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 判定の中の条件のブール値と、判定結果を実行する構造ベースのテスト技法を指す。 |
| branch condition combination testing | ブランチ条件組合せテスト | 優先 | ISO/IEC/IEEE 29119-4 3.4 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 判定の中の条件のブール値の組合せを実行する構造ベースのテスト技法を指す。 |
| modified condition/decision coverage testing、MCDC testing、MC/DC testing、modified condition decision testing | MC/DC テスト | 優先 | ISO/IEC/IEEE 29119-1 3.47、ISO/IEC/IEEE 29119-4 3.36 | 新規。 | 無料 | 判定の中の一つのブール条件が、ほかの条件と独立に判定結果に影響し得ることを示す構造ベースのテスト技法を指す。29119-1 では MC/DC testing が、29119-4 では modified condition/decision coverage testing が優先用語である。 |
| data flow testing | データフローテスト | 優先 | ISO/IEC/IEEE 29119-4 3.19 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 定義使用ペアを実行する構造ベースのテスト技法の分類を指す。 |
| data definition、variable definition | データ定義 | 優先 | ISO/IEC/IEEE 29119-4 3.16 | 新規。 | 無料 | 変数に値を代入するステートメントを指す。variable definition は許容用語である。 |
| data use | データ使用 | 優先 | ISO/IEC/IEEE 29119-4 3.20 | 新規。 | 無料 | 変数の値を参照する実行可能ステートメントを指す。 |
| c-use、computation data use | 計算使用 | 優先 | ISO/IEC/IEEE 29119-4 3.7 | 新規。 | 無料 | 任意の種類のステートメントで、変数の値を使うことを指す。computation data use は許容用語である。 |
| p-use、predicate data use | 述語使用 | 優先 | ISO/IEC/IEEE 29119-4 3.37 | 新規。predicate の訳語に合わせた。 | 無料 | 判定のステートメントで、判定結果を決める述語の部分が変数の値を使うデータ使用を指す。predicate data use は許容用語である。 |
| definition-use pair、data definition-use pair | 定義使用ペア | 優先 | ISO/IEC/IEEE 29119-4 3.26 | 新規。 | 無料 | データ定義と、その値を使う後の述語使用か計算使用の組を指す。data definition-use pair は許容用語である。 |
| data definition c-use pair | データ定義と計算使用のペア | 優先 | ISO/IEC/IEEE 29119-4 3.17 | 新規。 | 無料 | データ定義と、その値を使う後の計算使用の組を指す。 |
| data definition p-use pair | データ定義と述語使用のペア | 優先 | ISO/IEC/IEEE 29119-4 3.18 | 新規。 | 無料 | データ定義と、その値を使う後の述語使用の組を指す。 |
| predicate | 述語 | 優先 | ISO/IEC/IEEE 29119-4 3.40 | 新規。 | 無料 | コードの実行パスを決めるために、真か偽に評価する論理式を指す。 |
| Backus-Naur Form | バッカス・ナウア記法 | 優先 | ISO/IEC/IEEE 29119-4 3.1 | 新規。定着した語を当てた。 | 無料 | 言語の構文を文字で定義するのに使う、形式的なメタ言語を指す。略語は BNF である。 |
| syntax testing | 構文テスト | 優先 | ISO/IEC/IEEE 29119-4 3.46 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの入力の構文を形式的に定義し、その定義の要素を実行する仕様ベースのテスト技法を指す。 |
| random testing | ランダムテスト | 優先 | ISO/IEC/IEEE 29119-1 3.63、ISO/IEC/IEEE 29119-4 3.41 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムの入力をランダムに選び、その入力を実行するテストケースを作る仕様ベースのテスト技法を指す。 |
| requirements-based testing | 要件ベースのテスト | 優先 | ISO/IEC/IEEE 29119-1 3.67、ISO/IEC/IEEE 29119-4 3.42 | 新規。requirement の訳語（lifecycle.md）に合わせた。 | 無料 | 分けられない単位の要件を実行する仕様ベースのテスト技法を指す。 |
| scenario testing | シナリオテスト | 優先 | ISO/IEC/IEEE 29119-1 3.72、ISO/IEC/IEEE 29119-4 3.43 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | テストアイテムとほかのシステムの間の相互作用の列を実行する仕様ベースのテスト技法を指す。 |
| state transition testing | 状態遷移テスト | 優先 | ISO/IEC/IEEE 29119-1 3.76、ISO/IEC/IEEE 29119-4 3.44 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 状態モデルの遷移を実行する仕様ベースのテスト技法を指す。 |
| metamorphic relation | メタモルフィック関係 | 優先 | ISO/IEC/IEEE 29119-1 3.48、ISO/IEC/IEEE 29119-4 3.34 | 新規。 | 無料 | 要求した振る舞いに基づいて、テストケースの入力の変化が、期待する出力にどう影響するかの記述を指す。 |
| metamorphic testing | メタモルフィックテスト | 優先 | ISO/IEC/IEEE 29119-1 3.49、ISO/IEC/IEEE 29119-4 3.35 | 新規。 | 無料 | 既にあるテストケースとメタモルフィック関係から、テストケースを作る仕様ベースのテスト技法を指す。 |

## キーワード駆動テスト

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| keyword（キーワード駆動テスト） | キーワード | 優先 | ISO/IEC/IEEE 29119-1 3.41、ISO/IEC/IEEE 29119-5 3.8 | 新規。product-data.md の keyword の訳語に合わせた。 | 無料 | テストケースの実行中に行う、特定の処置の集合を参照するのに使う、一つ以上の語を指す。product-data.md の keyword の行（Unicode の推奨手順の語）とは別の概念である。 |
| keyword-driven testing | キーワード駆動テスト | 優先 | ISO/IEC/IEEE 29119-1 3.42、ISO/IEC/IEEE 29119-5 3.10 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | キーワードで組み立てたテストケースを使うテストを指す。 |
| composite keyword | 複合キーワード | 優先 | ISO/IEC/IEEE 29119-5 3.2 | 新規。 | 無料 | 二つ以上のほかのキーワードから成るキーワードを指す。 |
| high-level keyword | 高水準キーワード | 優先 | ISO/IEC/IEEE 29119-5 3.7 | 新規。 | 無料 | ほかのキーワードから組み立てられる複雑な活動を表し、分野の専門家がキーワードテストケースを組み立てるのに使うキーワードを指す。 |
| low-level keyword | 低水準キーワード | 優先 | ISO/IEC/IEEE 29119-5 3.14 | 新規。high-level keyword の訳語に合わせた。 | 無料 | 一つか少数の単純な処置だけを表し、ほかのキーワードから組み立てないキーワードを指す。 |
| keyword library、keyword dictionary | キーワードライブラリー | 優先 | ISO/IEC/IEEE 29119-5 3.9 | 新規。 | 無料 | テストケースを書くのに使う言語と抽象度を表すキーワードの集合を持つリポジトリーを指す。keyword dictionary は許容用語である。 |
| keyword test case | キーワードテストケース | 優先 | ISO/IEC/IEEE 29119-5 3.13 | 新規。 | 無料 | テストケースを記述するために組み立てた、キーワードの列と、そのパラメーターの値を指す。 |
| keyword execution code | キーワード実行コード | 優先 | ISO/IEC/IEEE 29119-5 3.12 | 新規。 | 無料 | テスト実行エンジンが実行することを意図した、キーワードの実装を指す。 |
| keyword-driven testing framework | キーワード駆動テストのフレームワーク | 優先 | ISO/IEC/IEEE 29119-5 3.11 | 新規。test framework の訳語（testing.md）に合わせた。 | 無料 | キーワード駆動のエディター、デコンポーザー、データシーケンサー、キーワードライブラリーなどの機能を含むテストフレームワークを指す。 |
| decomposer | デコンポーザー | 優先 | ISO/IEC/IEEE 29119-5 3.4 | 新規。 | 無料 | 高水準キーワードを、全ての水準にわたって分解し、低水準キーワードの列にする構成要素を指す。 |
| data sequencer | データシーケンサー | 優先 | ISO/IEC/IEEE 29119-5 3.3 | 新規。 | 無料 | 必要に応じて、複数の階層の水準にわたって、キーワードのパラメーターをデータに置き換える構成要素を指す。 |
| domain layer | ドメイン層 | 優先 | ISO/IEC/IEEE 29119-5 3.5 | 新規。 | 無料 | テストアイテムの最も高い抽象度を指す。 |
| test interface | テストインターフェース | 優先 | ISO/IEC/IEEE 29119-5 3.21 | 新規。interface の訳語（lifecycle.md）に合わせた。 | 無料 | テストアイテムに刺激を与えるか、応答を得るために使う、テストアイテムへのインターフェースを指す。 |
| test interface layer | テストインターフェース層 | 優先 | ISO/IEC/IEEE 29119-5 3.22 | 新規。 | 無料 | テストアイテムと直接やり取りし、分けられない単位の処置をまとめる、キーワードの最も低い抽象度を指す。 |
| test execution engine | テスト実行エンジン | 優先 | ISO/IEC/IEEE 29119-1 3.100、ISO/IEC/IEEE 29119-5 3.19 | 新規。 | 無料 | テストアイテムにデータを渡して実行させ、データを受け取ってテストケースを実行するツールを指す。29119-1 では、ソフトウェアで実装し、ハードウェアで実装することもあるツールとする。 |
| tool bridge | ツールブリッジ | 優先 | ISO/IEC/IEEE 29119-5 3.28 | 新規。 | 無料 | キーワードを、テスト実行エンジンが実行するコードとデータに対応させて変換する構成要素を指す。 |
