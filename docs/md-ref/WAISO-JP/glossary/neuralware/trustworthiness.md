# 信頼できる AI と AI システムの透明性の用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Neuralware の表に共通する決め方は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、次の 3 本の規格の用語である。

- ISO/IEC 22989（AI の概念と用語）の 3.5（信頼できることの用語）
- ISO/IEC TR 24028（AI の信頼できることの概要）
- ISO/IEC 12792（AI システムの透明性の分類体系）

この 3 本の表は、バージョン 5 では [concepts.md](concepts.md) にあった。バージョン 6 で ISO/IEC TR 24028 の行を足すと、concepts.md は、Markdown のファイルの字数の上限（[docs/organize/rules.md](../../../../organize/rules.md) の F-1。14,000 字）を超える。そのため、バージョン 6 で、信頼できる AI の用語の表を、このファイルに分けた。

ISO/IEC TR 24028 の用語のうち、ISO/IEC 22989 と同じ英語の用語は、ISO/IEC 22989 の行に入れた。その行は、concepts.md か、このファイルの ISO/IEC 22989 の 3.5 の表にある。data と data subject は [data.md](data.md) に、decision tree は [ml.md](ml.md) に入れた。effectiveness は、ISO/IEC 42001 と ISO/IEC TR 17903 も定義する。この語も、このファイルの行に入れた。ISO/IEC TS 8200 の control と、ISO/IEC 25059 の transparency と robustness も、このファイルの行に入れた。

用語集のほかのファイルにある用語は、このファイルに足していない。次のファイルの行には、「概念の番号」の列に、このファイルの規格の箇条を足した。

- [lifecycle.md](../lifecycle.md)：entity、process、stakeholder、system、user、validation、verification
- [simulation-nasa.md](../simulation-nasa.md)：intended use、risk
- [design/color-symbols.md](../design/color-symbols.md)：harm、hazard（危害の潜在的な源）
- [design/ergonomics.md](../design/ergonomics.md)：efficiency
- [software/quality.md](../software/quality.md)：security
- [software/ecss.md](../software/ecss.md)：threat、vulnerability
- [concepts.md](concepts.md)：robot、robotics
- [ml.md](ml.md)：machine learning、machine learning model、neural network、training（機械学習の訓練）
- [safety.md](safety.md)：safety（許容できないリスクがないこと）
- [eu-ai-act.md](eu-ai-act.md)：personal data

英語の列に括弧を付けた語は、次の 18 語である。

- バージョン 5 で concepts.md に括弧を付けた 12 語。reliability と robustness は、Software の表（[software/quality.md](../software/quality.md) と [software/ecss.md](../software/ecss.md)）の同じ英語の行と区別した。reliability は、[data.md](data.md) の reliability（評価の一貫性）とも区別した。effectiveness は、design/ergonomics.md の effectiveness（ユーザビリティーの有効さ）と区別した。ほかの 9 語は、括弧がないと、terms.py が既にある規格の訳文に外れを出す語である。
- バージョン 6 で足した 6 語。human factors は design/ergonomics.md の ergonomics、human factors と、integrity は software/quality.md の integrity（品質特性）と区別した。value の 2 行は、互いを区別した。information と pattern は、括弧がないと、terms.py が既にある規格の訳文に外れを出す語である。

バージョン 5 で括弧を付けた 12 語は、次のとおりである。

- control（目的を満たす働きかけ）
- accountable（説明する責任がある）
- availability（使用できる性質）
- bias（扱いの系統的な違い）
- transparency（情報を伝える性質）
- reliability（意図した振る舞いと結果の一貫性）
- robustness（パフォーマンスの水準を保つ能力）
- asset（価値のあるもの）
- effectiveness（計画した結果の達成の度合い）
- data protection（不正なアクセスを防ぐ対策）
- specified requirement（明示したニーズか期待）
- taxonomy（体系的な分類）

バージョン 6 で括弧を付けた 6 語は、次のとおりである。

- human factors（人の振る舞いに影響する要因）
- integrity（正確さと完全さを保護する性質）
- value（データの単位）
- value（組織の価値観）
- information（意味のあるデータ）
- pattern（エンティティーを認識する特徴の集合）

## ISO/IEC 22989 の 3.5（信頼できることの用語）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| accountable（説明する責任がある） | アカウンタビリティーを負う | 優先 | ISO/IEC 22989 3.5.1 | 新規。accountability の訳語に合わせた。 | 無料 | アクション、決定、パフォーマンスについて説明する責任があることを指す。 |
| accountability | アカウンタビリティー | 優先 | ISO/IEC 22989 3.5.2、ISO/IEC TR 24028 3.1 | 新規。JIS X 22989 の訳語に合わせ、語末に長音を付けた。 | 無料 | ISO/IEC 22989 は、アカウンタビリティーを負う状態と定義する。ISO/IEC TR 24028 は、エンティティーのアクションを、そのエンティティーに一意にたどれることを確実にする性質と定義する。 |
| availability（使用できる性質） | 可用性 | 優先 | ISO/IEC 22989 3.5.3 | 新規。JIS Q 27000 の訳語に合わせた。 | 無料 | 認可されたエンティティーが要求したときに、アクセスでき使用できる性質を指す。 |
| bias（扱いの系統的な違い） | バイアス | 優先 | ISO/IEC 22989 3.5.4、ISO/IEC TR 24027 3.2.2、ISO/IEC TR 24028 3.8、ISO/PAS 8800 3.1.22 | AI セーフティに関する評価観点ガイド（第 1.20 版）の 1.2 にある、公平性の定義の『バイアス』 | 無料 | 特定の物、人、集団の扱いが、ほかと比べて系統的に違うことを指す。ISO/IEC TR 24028 は、あるもの、人、集団をほかよりひいきすることと定義する。統計のバイアスは、[management.md](management.md) の statistical bias の行で訳す。ISO/PAS 8800 では、学習のプロセスの誤りによる、AI システムの予測の、望ましくない系統的な違いを指す。 |
| control（目的を満たす働きかけ） | 制御 | 優先 | ISO/IEC 22989 3.5.5、ISO/IEC TR 24028 3.10、ISO/IEC TS 8200 3.5 | JIS X 22989:2023 の 3.1 の自律性の定義にある『制御』。AI セーフティに関する評価観点ガイド（第 1.20 版）の 1.2 が引用している。 | 無料 | 指定した目的を満たすために、プロセスに意図して働きかけることを指す。ISO/IEC TS 8200 の 3.5 は、動詞の control を〈制御可能性〉の領域で定義する。システムの出力を監視して期待した出力と比べ、違うときに是正の処置をとることを指す。 |
| controllability | 制御可能性 | 優先 | ISO/IEC 22989 3.5.6 | 新規。control の訳語に合わせた。 | 無料 | 人かほかの外部のエージェントが、システムの機能に介入できる、AI システムの性質を指す。形容詞の controllable は「制御可能な」と訳す。 |
| explainability | 説明可能性 | 優先 | ISO/IEC 22989 3.5.7 | AI セーフティに関する評価観点ガイド（第 1.20 版）の目次 3.7『説明可能性』 | 無料 | AI システムの結果に影響した重要な要因を、人が理解できる形で示せる、AI システムの性質を指す。 |
| predictability | 予測可能性 | 優先 | ISO/IEC 22989 3.5.8 | 新規。 | 無料 | 利害関係者が、出力について信頼できる想定を持てるようにする、AI システムの性質を指す。 |
| reliability（意図した振る舞いと結果の一貫性） | 信頼性 | 優先 | ISO/IEC 22989 3.5.9、ISO/IEC TR 24028 3.30 | 新規。JIS Q 27000 の訳語に合わせた。 | 無料 | 意図した振る舞いと結果が一貫している性質を指す。trustworthiness（トラストワージネス）とは別の語である。 |
| resilience | レジリエンス | 優先 | ISO/IEC 22989 3.5.10 | 新規。 | 無料 | インシデントの後に、運用の状態に速く戻るシステムの能力を指す。 |
| robustness（パフォーマンスの水準を保つ能力） | ロバスト性 | 優先 | ISO/IEC 22989 3.5.12、ISO/IEC TR 24029-1 3.6、ISO/IEC 25059 3.2.5 | AI セーフティに関する評価観点ガイド（第 1.20 版）の目次 3.8『ロバスト性』 | 無料 | どのような状況でも、パフォーマンスの水準を保つシステムの能力を指す。ISO/IEC 25059 は、AI システムが、どのような状況でも機能正確性の水準を保てる度合いと定義する。 |
| transparency（情報を伝える性質） | 透明性 | 優先 | ISO/IEC 22989 3.5.14、3.5.15、ISO/IEC 25059 3.1.5 | AI セーフティに関する評価観点ガイド（第 1.20 版）の 1.2 の『透明性』 | 無料 | ISO/IEC 22989 は、二つの領域で定義する。〈組織〉では、適切な活動と決定を、関係する利害関係者に伝える組織の性質を指す。〈システム〉では、システムについての適切な情報を、関係する利害関係者が手に入れられるシステムの性質を指す。ISO/IEC 25059 は、AI システムについての適切な情報を、関係する利害関係者に伝える度合いと定義する。 |
| trustworthiness | トラストワージネス | 優先 | ISO/IEC 22989 3.5.16、ISO/IEC TR 24028 3.42 | 新規。reliability の訳語「信頼性」と区別した。 | 無料 | 利害関係者の期待に、検証できる形で応える能力を指す。 |

## ISO/IEC TR 24028（AI の信頼できることの概要）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| actor | アクター | 優先 | ISO/IEC TR 24028 3.2 | 新規。 | 無料 | 通信し、インタラクションするエンティティーを指す。 |
| algorithm | アルゴリズム | 優先 | ISO/IEC TR 24028 3.3 | 新規。 | 無料 | データの論理的な表現を変換する規則の集合を指す。 |
| asset（価値のあるもの） | 資産 | 優先 | ISO/IEC TR 24028 3.5 | 新規。JIS Q 27000 の訳語に合わせた。 | 無料 | 利害関係者にとって価値のあるもの全てを指す。 |
| consistency | 一貫性 | 優先 | ISO/IEC TR 24028 3.9 | 新規。information-items.md の consistent の訳語「一貫した」に合わせた。 | 無料 | ドキュメントの間か、システムかコンポーネントの部分の間の、一様さ、標準化、矛盾のなさの度合いを指す。 |
| effectiveness（計画した結果の達成の度合い） | 有効性 | 優先 | ISO/IEC TR 24028 3.14、ISO/IEC 42001 3.13、ISO/IEC TR 17903 3.12 | 新規。JIS Q 9000 の訳語に合わせた。 | 無料 | 計画した活動を実行し、計画した結果を達成した度合いを指す。design/ergonomics.md の effectiveness（ユーザビリティーの有効さ）とは別の概念である。 |
| human factors（人の振る舞いに影響する要因） | ヒューマンファクター | 優先 | ISO/IEC TR 24028 3.19 | 新規。 | 無料 | 人の認知の特性とともに、人か組織の振る舞いに影響する、環境、組織、職務の要因を指す。design/ergonomics.md の ergonomics、human factors（人間工学）は、学問の分野と専門職を指す別の概念である。 |
| information（意味のあるデータ） | 情報 | 優先 | ISO/IEC TR 24028 3.20 | 新規。JIS Q 9000 の訳語に合わせた。 | 無料 | 意味のあるデータを指す。 |
| integrity（正確さと完全さを保護する性質） | 完全性 | 優先 | ISO/IEC TR 24028 3.21 | 新規。JIS Q 27000 の訳語に合わせた。 | 無料 | 資産の正確さと完全さを保護する性質を指す。software/quality.md の integrity（品質特性）とは別の概念である。 |
| pattern（エンティティーを認識する特徴の集合） | パターン | 優先 | ISO/IEC TR 24028 3.26 | 新規。 | 無料 | ある文脈の中でエンティティーを認識するのに使う、特徴とその関係の集合を指す。 |
| privacy | プライバシー | 優先 | ISO/IEC TR 24028 3.28 | 新規。 | 無料 | 個人についてのデータを不当か違法に集めて使うことによる、個人の私生活か私事への侵入がないことを指す。 |
| sensitive data | 機微データ | 優先 | ISO/IEC TR 24028 3.36 | 新規。 | 無料 | 開示されるか誤用されると、有害な影響があり得るデータを指す。 |
| trust | 信頼 | 優先 | ISO/IEC TR 24028 3.41 | 新規。 | 無料 | ユーザーかほかの利害関係者が、製品かシステムが意図どおりに振る舞うと確信している度合いを指す。trustworthiness（トラストワージネス）とは別の語である。 |
| value（データの単位） | 値 | 優先 | ISO/IEC TR 24028 3.45 | 新規。 | 無料 | 〈データ〉の領域で、データの単位を指す。 |
| value（組織の価値観） | 価値観 | 優先 | ISO/IEC TR 24028 3.46 | 新規。 | 無料 | 〈社会〉の領域で、組織が従う信念と、守ろうとする基準を指す。 |
| workload | ワークロード | 優先 | ISO/IEC TR 24028 3.49 | 新規。 | 無料 | あるコンピューターシステムで通常実行するタスクの組合せを指す。 |

## ISO/IEC 12792（AI システムの透明性の分類体系）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| attestation | 証明 | 優先 | ISO/IEC 12792 3.1 | 新規。JIS Q 17000 の訳語に合わせた。 | 無料 | 決定に基づき、規定要件を満たしたことが実証されたと表明することを指す。 |
| carbon footprint of a product、carbon footprint | 製品のカーボンフットプリント | 優先 | ISO/IEC 12792 3.2、ISO/IEC TR 20226 3.6 | 新規。JIS Q 14067 の訳語に合わせた。 | 無料 | 製品システムの温室効果ガスの排出量と除去量の合計を、二酸化炭素の換算量で表したものを指す。ライフサイクルアセスメントに基づく。略語は CFP である。 |
| confidential data | 機密データ | 優先 | ISO/IEC 12792 3.3 | 新規。 | 無料 | 限られた人だけがアクセスでき、使い方が制限されたデータを指す。 |
| conformity assessment body | 適合性評価機関 | 優先 | ISO/IEC 12792 3.4、Regulation (EU) 2024/1689 第 3 条 (21) | 新規。JIS Q 17000 の訳語に合わせた。 | 無料 | 認定を除く、適合性評価の活動を行う機関を指す。EU の AI 法は、第三者として、試験、認証、検査などの適合性評価の活動を行う機関と定義する。 |
| data breach | データ侵害 | 優先 | ISO/IEC 12792 3.5 | 新規。 | 無料 | セキュリティーの侵害のうち、保護したデータの破壊、紛失、改変か、認可されない開示かアクセスにつながるものを指す。偶発的なものも、不法なものも含む。 |
| data protection（不正なアクセスを防ぐ対策） | データ保護 | 優先 | ISO/IEC 12792 3.6 | 新規。 | 無料 | データへの、認可されないアクセスを防ぐ、管理的、技術的、物理的な対策を実施することを指す。 |
| digital fingerprint | デジタルフィンガープリント | 優先 | ISO/IEC 12792 3.7 | 新規。 | 無料 | 元のドキュメントを一意に識別するアルゴリズムで、デジタルのドキュメントから生成したビット列を指す。 |
| evolutive system | 進化型システム | 優先 | ISO/IEC 12792 3.8 | 新規。 | 無料 | AI 開発者の明示的なアクションなしに、振る舞いが変わり得る AI システムを指す。 |
| life cycle impact assessment | ライフサイクル影響評価 | 優先 | ISO/IEC 12792 3.10 | 新規。JIS Q 14040 の訳語に合わせた。 | 無料 | ライフサイクルアセスメントのうち、製品システムの潜在的な環境影響の大きさと重要性を理解し評価する段階を指す。略語は LCIA である。environmental impact assessment（環境影響評価）とも呼ぶ。 |
| object of conformity assessment | 適合性評価の対象 | 優先 | ISO/IEC 12792 3.11 | 新規。JIS Q 17000 の訳語に合わせた。 | 無料 | 規定要件を適用するエンティティーを指す。単に object とも呼ぶ。 |
| power usage effectiveness | 電力使用効率 | 優先 | ISO/IEC 12792 3.12 | 新規。 | 無料 | データセンターの総エネルギー消費量の、IT 機器のエネルギー消費量に対する比を指す。略語は PUE である。 |
| scope of attestation | 証明の範囲 | 優先 | ISO/IEC 12792 3.13 | 新規。attestation の訳語に合わせた。 | 無料 | 証明の対象になる、適合性評価の対象の範囲か特性を指す。 |
| specified requirement（明示したニーズか期待） | 規定要件 | 優先 | ISO/IEC 12792 3.14 | 新規。lifecycle.md の requirement の訳語「要件」に合わせた。 | 無料 | 明示したニーズか期待を指す。 |
| taxonomy（体系的な分類） | 分類体系 | 優先 | ISO/IEC 12792 3.15 | 新規。 | 無料 | 項目を、幾つかの項目に共通する要因に基づいて、一般的なグループに体系的に分類したものを指す。 |
| water footprint | ウォーターフットプリント | 優先 | ISO/IEC 12792 3.16 | 新規。JIS Q 14046 の訳語に合わせた。 | 無料 | 水に関係する潜在的な環境影響を定量化する指標を指す。 |
