# ECSS のソフトウェアの規格の用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Software の 8 本の表に共通する決め方（語のソース、行の水準、英語の列の括弧、JIS の訳語の確かめ方）は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、欧州宇宙標準化協力機構（ECSS）の次の 2 本の規格の、3.2（この規格に固有の用語）の用語である。

- ソフトウェアのエンジニアリングを定めた ECSS-E-ST-40C Rev.1
- ソフトウェアのプロダクトアシュアランスを定めた ECSS-Q-ST-80C Rev.2

2 本の 3.1 は、ECSS-S-ST-00-01 などのほかの ECSS の規格の用語を使うとだけ書いていて、定義がない。2 本は、同じ用語に同じ定義を置くことが多い。定義が違う用語は、注記に違いを書いた。

用語集のほかのファイルにある用語は、このファイルに足していない。次の用語の行は、ほかのファイルにある。

- [process.md](process.md)：software、software item、software product、software unit
- [testing.md](testing.md)：test case、test procedure、test script
- [test-types.md](test-types.md)：stress test
- [test-techniques.md](test-techniques.md)：condition、decision
- [quality.md](quality.md)：quality characteristic、quality model、reusability
- [review.md](review.md)：walk-through
- [lifecycle.md](../lifecycle.md)：validation、verification
- [simulation-nasa.md](../simulation-nasa.md)：regression testing

英語の列に括弧を付けた行は、次の 5 行である。

- acceptance test
- metric
- migration
- operational
- usability

## ECSS-E-ST-40C Rev.1 と ECSS-Q-ST-80C Rev.2 の 3.2

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| acceptance test（ソフトウェアのテスト） | 受入れテスト | 優先 | ECSS-E-ST-40C Rev.1 3.2.1、ECSS-Q-ST-80C Rev.2 3.2.1 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | システムか機能単位のテストで、契約上の要件を満たすことを確かめるものを指す。主に顧客が、設置した後に自分の場所で、供給者も加わって行う。 |
| automatic code generation | コードの自動生成 | 優先 | ECSS-E-ST-40C Rev.1 3.2.2、ECSS-Q-ST-80C Rev.2 3.2.2 | 新規。 | 無料 | ツールを使って、モデルからソースコードを生成することを指す。E-ST-40C Rev.1 の注記のとおり、生成 AI（人工知能）が出したコードは、手で作ったコードとして扱う。 |
| code coverage | コードカバレッジ | 優先 | ECSS-E-ST-40C Rev.1 3.2.3、ECSS-Q-ST-80C Rev.2 3.2.3 | 新規。定着した片仮名語。 | 無料 | テストスイートで実行したソフトウェアの割合を指す。 |
| competent assessor | 力量のある評価者 | 優先 | ECSS-Q-ST-80C Rev.2 3.2.4 | 新規。 | 無料 | ISO/IEC 33002 に適合するプロセスアセスメントを主導するのに必要な技能、力量、経験を示した人を指す。 |
| configurable code | 構成可能なコード | 優先 | ECSS-E-ST-40C Rev.1 3.2.5、ECSS-Q-ST-80C Rev.2 3.2.6 | 新規。 | 無料 | ソフトウェア製品の特定の構成だけで実行することを意図したコードを指す。 |
| COTS, MOTS software | COTS と MOTS のソフトウェア | 優先 | ECSS-E-ST-40C Rev.1 3.2.6、ECSS-Q-ST-80C Rev.2 3.2.7 | 新規。略語は英字のまま書く。 | 無料 | 使用の実績がある、市販のソフトウェア（COTS）と、市販品を改修したソフトウェア（MOTS）を指す。COTS の元の用語は、information-items.md の Commercial-Off-The-Shelf の行で訳す。 |
| critical software | クリティカルソフトウェア | 優先 | ECSS-E-ST-40C Rev.1 3.2.7、ECSS-Q-ST-80C Rev.2 3.2.8 | 新規。 | 無料 | 重要度分類が A、B、C のソフトウェアを指す。重要度分類は、ECSS-Q-ST-80 の表 D-1 にある。 |
| deactivated code | 非活性化コード | 優先 | ECSS-E-ST-40C Rev.1 3.2.8、ECSS-Q-ST-80C Rev.2 3.2.9 | 新規。航空機のソフトウェアの分野の語を当てた。 | 無料 | 対象のソフトウェア製品か、その運用の構成で、実行することを意図していないコードを指す。 |
| decision coverage | デシジョンカバレッジ | 優先 | ECSS-E-ST-40C Rev.1 3.2.10 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | 全てのエントリーポイントとエグジットポイントを 1 回以上呼び出し、全ての判定が全ての取り得る結果を 1 回以上取った、プログラムの部分の測度を指す。 |
| existing software | 既存ソフトウェア | 優先 | ECSS-E-ST-40C Rev.1 3.2.11、ECSS-Q-ST-80C Rev.2 3.2.10 | 新規。 | 無料 | この規格を適用する業務の合意の外で開発したソフトウェアを指す。前の開発のソフトウェアや、COTS と MOTS のソフトウェアを含む。 |
| integration testing | 統合テスト | 優先 | ECSS-E-ST-40C Rev.1 3.2.12、ECSS-Q-ST-80C Rev.2 3.2.11 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | ソフトウェアの構成要素かハードウェアの構成要素を組み合わせて、その間の相互作用を評価するテストを指す。 |
| logical model | 論理モデル | 優先 | ECSS-E-ST-40C Rev.1 3.2.13 | 新規。 | 無料 | ソフトウェア要件を分析してドキュメントにするために使う、実装に依存しないソフトウェア品目のモデルを指す。 |
| margin philosophy | マージンの方針 | 優先 | ECSS-E-ST-40C Rev.1 3.2.14 | 新規。 | 無料 | 開発の性能の指標とコンピューターの資源に割り当てたマージンの根拠と、プロジェクトのライフサイクルでそのマージンを管理する方法を指す。 |
| metric（ソフトウェアの測定） | メトリクス | 優先 | ECSS-E-ST-40C Rev.1 3.2.15、ECSS-Q-ST-80C Rev.2 3.2.12 | 新規。simulation-nasa.md の metrics の訳語に合わせた。 | 無料 | E-ST-40C Rev.1 では、定めた測定の方法と尺度を指す。Q-ST-80C Rev.2 では、システム、構成要素、プロセスが、ある属性を持つ度合いの定量的な測度を指す。妥当性確認の metric（指標）とは別の概念である。 |
| migration（新しい環境への移植） | 移行 | 優先 | ECSS-E-ST-40C Rev.1 3.2.16、ECSS-Q-ST-80C Rev.2 3.2.13 | 新規。一般の語を当てた。 | 無料 | ソフトウェア製品を、新しい環境に移すことを指す。 |
| mission products | ミッションプロダクト | 優先 | ECSS-Q-ST-80C Rev.2 3.2.14 | 新規。 | 無料 | 宇宙システムが提供する製品とサービスを指す。 |
| modified condition and decision coverage | 改良条件判定カバレッジ | 優先 | ECSS-E-ST-40C Rev.1 3.2.17 | 新規。航空機のソフトウェアの分野の語を当てた。 | 無料 | プログラムの部分の測度を指す。その部分では、全てのエントリーポイントとエグジットポイントを呼び出し、全ての判定と条件が全ての結果を取る。また、各条件が判定の結果に独立に影響することを示す。略語は MC/DC である。 |
| operational（ECSS の運用） | 運用の | 優先 | ECSS-E-ST-40C Rev.1 3.2.18、ECSS-Q-ST-80C Rev.2 3.2.15 | 新規。 | 無料 | この規格では、ソフトウェアの運用に関わることを指す。原文は形容詞なので、文脈に合わせて「運用で」「運用時の」と訳す。 |
| portability | 移植性 | 優先 | ECSS-E-ST-40C Rev.1 3.2.19、ECSS-Q-ST-80C Rev.2 3.2.16 | 新規。JIS X 25010 の訳語に合わせた。 | 無料 | ソフトウェアを、ある環境から別の環境に移せる能力を指す。原文は、見出しに「品質特性」と添えている。 |
| processing unit | 処理装置 | 優先 | ECSS-E-ST-40C Rev.1 3.2.20、ECSS-Q-ST-80C Rev.2 3.2.17 | 新規。 | 無料 | ソフトウェアを実行するように定めた機能を指す。 |
| real-time | リアルタイム | 優先 | ECSS-E-ST-40C Rev.1 3.2.23、ECSS-Q-ST-80C Rev.2 3.2.20 | 新規。定着した片仮名語。 | 無料 | 外部のプロセスが起こる実際の時間の間に計算を行い、その結果を外部のプロセスの制御に使うシステムか運用の方式に関わることを指す。 |
| robustness | ロバスト性 | 優先 | ECSS-E-ST-40C Rev.1 3.2.26 | 新規。 | 無料 | 無効な入力か、負荷の高い環境の条件があっても、システムか構成要素が正しく機能できる度合いを指す。 |
| runtime error | 実行時エラー | 優先 | ECSS-E-ST-40C Rev.1 3.2.27 | 新規。定着した語を当てた。 | 無料 | プログラムの実行中に起こるプログラムのエラーを指す。 |
| singular input | 特異入力 | 優先 | ECSS-E-ST-40C Rev.1 3.2.28 | 新規。 | 無料 | 関数の特異点に当たる入力を指す。 |
| software component | ソフトウェアコンポーネント | 優先 | ECSS-E-ST-40C Rev.1 3.2.30、ECSS-Q-ST-80C Rev.2 3.2.24、ISO/IEC/IEEE 24765 3.3791 | 新規。component の訳語（process.md）に合わせた。 | 無料 | ECSS の 2 本では、ソフトウェアシステムの一部を指す。24765 では、component の 1 番目の定義と同じ文を使う。24765 の略語は SC である。 |
| software intensive system | ソフトウェア集約型システム | 優先 | ECSS-E-ST-40C Rev.1 3.2.31 | 新規。 | 無料 | 構成要素の大部分がソフトウェアの要素である宇宙システムを指す。 |
| software observability | ソフトウェアの可観測性 | 優先 | ECSS-E-ST-40C Rev.1 3.2.33 | 新規。 | 無料 | 出力変数を観測して、状態変数の値を決められるシステムの性質を指す。 |
| software problem | ソフトウェアの問題 | 優先 | ECSS-E-ST-40C Rev.1 3.2.35、ECSS-Q-ST-80C Rev.2 3.2.27 | 新規。problem の訳語（process.md）に合わせた。 | 無料 | ソフトウェアの使用に困難か不確かさを生む、ソフトウェア製品の状態を指す。 |
| software product assurance | ソフトウェアプロダクトアシュアランス | 優先 | ECSS-E-ST-40C Rev.1 3.2.36、ECSS-Q-ST-80C Rev.2 3.2.28 | 新規。宇宙機の分野で片仮名で使われている語を当てた。 | 無料 | ソフトウェア製品が要件を満たすという信頼を与える、ソフトウェア製品の生涯の活動、標準、管理、手順の全体を指す。 |
| statement coverage | ステートメントカバレッジ | 優先 | ECSS-E-ST-40C Rev.1 3.2.38、ISO/IEC/IEEE 24765 3.3965 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | ECSS では、全ての実行可能なソースコードのステートメントを 1 回以上呼び出した、プログラムの部分の測度を指す。24765 では、テストセットで実行した、テストアイテムの実行可能ステートメントの割合を指す。 |
| test design | テスト設計 | 優先 | ECSS-E-ST-40C Rev.1 3.2.41 | 新規。JSTQB の用語集の訳語に合わせた。 | 無料 | ソフトウェアの機能か機能の組合せについて、テストの方法の詳細を定め、関連するテストを特定するドキュメントを指す。 |
| threat | 脅威 | 優先 | ECSS-E-ST-40C Rev.1 3.2.44、ECSS-Q-ST-80C Rev.2 3.2.32、ISO/IEC TR 24028 3.39 | 新規。情報セキュリティーの分野の語を当てた。 | 無料 | システムか組織に危害を与え得る、望ましくないインシデントの潜在的な原因を指す。 |
| unit test | 単体テスト | 優先 | ECSS-E-ST-40C Rev.1 3.2.45、ECSS-Q-ST-80C Rev.2 3.2.33 | 新規。定着した語を当てた。 | 無料 | 個々のソフトウェアユニットのテストを指す。 |
| unreachable code | 到達不能コード | 優先 | ECSS-E-ST-40C Rev.1 3.2.46、ECSS-Q-ST-80C Rev.2 3.2.34 | 新規。 | 無料 | 設計かコーディングの誤りのため、実行できないコードを指す。 |
| usability（ECSS の品質特性） | 使用性 | 優先 | ECSS-E-ST-40C Rev.1 3.2.47、ECSS-Q-ST-80C Rev.2 3.2.35 | 新規。JIS X 25010 の訳語に合わせた。 | 無料 | ソフトウェアの能力を指す。この能力があると、指定した条件で使うユーザーが、ソフトウェアを理解し、習得し、使い、好む。ISO 9241-11 の usability（ユーザビリティー）とは定義が違う。 |
| vulnerability | ぜい弱性 | 優先 | ECSS-E-ST-40C Rev.1 3.2.50、ECSS-Q-ST-80C Rev.2 3.2.38、ISO/IEC TR 24028 3.48 | 新規。情報セキュリティーの分野の語を当てた。常用漢字でない字は仮名で書いた。 | 無料 | 脅威の源が悪用できる弱点を指す。ISO/IEC TR 24028 では、一つ以上の脅威が悪用できる、資産か管理策の弱点を指す。 |
