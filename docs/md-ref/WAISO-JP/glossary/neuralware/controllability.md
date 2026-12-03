# 自動化した AI システムの制御可能性の用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Neuralware の表に共通する決め方は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、ISO/IEC TS 8200（自動化した AI システムの制御可能性）の用語である。この表は、バージョン 5 では [evaluation.md](evaluation.md) にあった。evaluation.md は性能と品質の評価の用語の表なので、バージョン 6 で、制御可能性の用語の表をこのファイルに分けた。

ISO/IEC TS 8200 の control は、[trustworthiness.md](trustworthiness.md) の行に入れた。

用語集のほかのファイルにある用語は、このファイルに足していない。次のファイルの行には、「概念の番号」の列に、ISO/IEC TS 8200 の箇条を足した。

- [lifecycle.md](../lifecycle.md)：system、interface、process
- [software/testing.md](../software/testing.md)：test completion report
- [software/documentation.md](../software/documentation.md)：function（システムか構成要素の機能）
- [safety.md](safety.md)：functional safety

英語の列に括弧を付けた語は、次の 4 語である。どれも、括弧がないと、terms.py が既にある規格の訳文に外れを出す語である。

- controller（制御する主体）
- failure（要求どおりの能力の喪失）
- success（要求したパフォーマンスの達成）
- functionality（製品が提供する機能の能力）

## ISO/IEC TS 8200（自動化した AI システムの制御可能性）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| ontology | オントロジー | 優先 | ISO/IEC TS 8200 3.1 | 新規。 | 無料 | ある領域を概念化したものを指す。 |
| knowledge representation | 知識表現 | 優先 | ISO/IEC TS 8200 3.2 | 新規。 | 無料 | 機械が認識し処理できる知識を表すのに使う、記号のシステム、規則、フレームワークなどを設計し構築するプロセスを指す。 |
| knowledge computing | 知識計算 | 優先 | ISO/IEC TS 8200 3.3 | 新規。 | 無料 | 既にある知識とその関係に基づき、新しい知識を得るプロセスを指す。 |
| knowledge fusion | 知識融合 | 優先 | ISO/IEC TS 8200 3.4 | 新規。 | 無料 | 異なる資源からの知識を、一貫した形に合わせ、組み合わせ、統合するプロセスを指す。 |
| controller（制御する主体） | 制御者 | 優先 | ISO/IEC TS 8200 3.6 | 新規。control の訳語「制御」に合わせた。 | 無料 | 制御する、認可された人か、ほかの外部のエージェントを指す。 |
| disengagement of control、control disengagement | 制御の解除 | 優先 | ISO/IEC TS 8200 3.7 | 新規。 | 無料 | 制御者が、制御点の集合を手放すプロセスを指す。 |
| engagement of control、control engagement | 制御の引継ぎ | 優先 | ISO/IEC TS 8200 3.8 | 新規。 | 無料 | 制御者が、制御点の集合を引き継ぐプロセスを指す。 |
| system state | システム状態 | 優先 | ISO/IEC TS 8200 3.10 | 新規。 | 無料 | システムの運用の幾つかの段階か局面の一つを指す。単に state（状態）とも呼ぶ。 |
| system state stability、stable system state | システム状態の安定性 | 優先 | ISO/IEC TS 8200 3.11 | 新規。 | 無料 | 指定した期間か、空間などのほかの次元で、システムのパラメーターと観測できる特性が変わらない度合いを指す。 |
| safe state | 安全状態 | 優先 | ISO/IEC TS 8200 3.12 | 新規。JIS C 0508 の訳語に合わせた。 | 無料 | 望まない結果か制御の喪失を持たず、それに至らない状態を指す。 |
| unsafe state | 非安全状態 | 優先 | ISO/IEC TS 8200 3.13 | 新規。safe state の訳語に合わせた。 | 無料 | 安全状態でない状態を指す。 |
| failure（要求どおりの能力の喪失） | 故障 | 優先 | ISO/IEC TS 8200 3.14 | 新規。JIS Z 8115 の訳語に合わせた。 | 無料 | 要求どおりに実行する能力を失うことを指す。 |
| success（要求したパフォーマンスの達成） | 成功 | 優先 | ISO/IEC TS 8200 3.15 | 新規。 | 無料 | 要求したパフォーマンスの全ての特性を、同時に達成することを指す。 |
| control point | 制御点 | 優先 | ISO/IEC TS 8200 3.16 | 新規。trustworthiness.md の control（目的を満たす働きかけ）の訳語「制御」に合わせた。 | 無料 | 制御を適用できる、システムのインターフェースの部分を指す。機能、スイッチなどの物理的な設備、信号を受け取るサブシステムがある。 |
| span of control | 制御範囲 | 優先 | ISO/IEC TS 8200 3.17 | 新規。 | 無料 | 特定の目的の制御を適用できる、制御点の部分集合を指す。 |
| transfer of control、control transfer | 制御の移譲 | 優先 | ISO/IEC TS 8200 3.19 | 新規。 | 無料 | システムを制御する制御者が変わるプロセスを指す。システムのインターフェースの制御点を、エージェントの間で引き渡す。 |
| finite state machine | 有限状態機械 | 優先 | ISO/IEC TS 8200 3.20 | 新規。 | 無料 | 有限個の状態と、状態の間の遷移から成る計算モデルを指す。遷移に動作を伴うこともある。略語は FSM である。 |
| system state transition | システム状態の遷移 | 優先 | ISO/IEC TS 8200 3.21 | 新規。system state の訳語に合わせた。 | 無料 | システムが、ある状態から別の状態か同じ状態に変わるプロセスを指す。条件が満たされたときに起きる。条件には、制御者の介入も含む。transition（遷移）とも呼ぶ。 |
| cost of control | 制御のコスト | 優先 | ISO/IEC TS 8200 3.22 | 新規。 | 無料 | AI システムを制御するのに使った資源と、制御に伴う外部への影響を指す。資源は、時間、空間、エネルギー、材料などである。 |
| functionality（製品が提供する機能の能力） | 機能性 | 優先 | ISO/IEC TS 8200 3.26 | 新規。 | 無料 | 製品が提供する、計算、ユーザーインターフェース、入出力、データ管理などの機能の能力を指す。 |
| system state observation | システム状態の観測 | 優先 | ISO/IEC TS 8200 3.28 | 新規。system state の訳語に合わせた。 | 無料 | システムの性質か状態の値を、測定するか、ほかの方法で決める行為を指す。observation（観測）とも呼ぶ。 |
| transaction | トランザクション | 優先 | ISO/IEC TS 8200 3.29 | 新規。 | 無料 | 原子性、一貫性、独立性、永続性の四つの性質を持つ、関係する操作の集合を指す。 |
| atomic operation | 不可分操作 | 優先 | ISO/IEC TS 8200 3.30 | 新規。 | 無料 | 実行されるか、全く実行されないかのどちらかであることを保証した操作を指す。 |
| out of control state | 制御不能状態 | 優先 | ISO/IEC TS 8200 3.31 | 新規。unsafe state の訳語に合わせた。 | 無料 | 実行できる制御の指示を、システムが受け取ることも実行することもできない、非安全状態を指す。原因は、通信の途絶、システムの欠陥、資源の制限などである。 |
