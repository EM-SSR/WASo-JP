# MG の規則と検査の用語

## 範囲

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。対象は、マネジメント（MG）のプロファイルの規則と検査が日本語の語で書く概念の用語である。語のソースは、次の規格と資料にある、用語と定義のユニットである。

- ISO 21500、ISO 21502、ISO 21503、ISO 21504、ISO 21506（ISO/TR 21506）、ISO 21511
- ISO/IEC/IEEE 24748-4、ECSS-M-ST-60C、ECSS-M-ST-80C
- GAO-16-89G、GAO-20-195G の用語集（Glossary）
- NPR 7120.5F と NID 7120.148 の付録 A

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | 3 個の表に共通する決め方。語を選んだ条件、行の水準、訳語の選び方 |
| [checks.md](../../../../waiso-auth/management/checks.md) | MG の計画の式と検査。略語の表 |
| [rules.md](../../../../waiso-auth/management/rules.md) | MG の規則 WR-1〜WR-41 |
| [design/audio.md](../design/audio.md)、[lifecycle.md](../lifecycle.md) | 同じ英語の、別の概念の行 |

## 表の作り方

MG の規則は、NID 7120.148 と NPR 7120.5F が食い違う箇所では NID 7120.148 を根拠にする（WAISO-Auth の決定 66）。そのため、次の 4 個の語の行では、概念の番号の列に、NPR 7120.5F と NID 7120.148 の両方の付録 A を書いた。4 個の語の定義の最初の文は、2 本で同じである。

- budget
- earned value management
- joint cost and schedule confidence level
- risk assessment

programme（プロジェクトを束ねる単位）の行は、英語に括弧を付けた。[design/audio.md](../design/audio.md) に、programme（番組）の行があるからである。

ほかの 26 行の英語にも、括弧「（プロジェクトマネジメント）」を付けた。括弧がないと、tools/check/terms.py が、既にある訳文に外れを出すからである。外れの数は、[README.md](README.md) の「英語の列の括弧」の節に書いた。括弧を付けていない行は、次の 7 行である。

- date constraint
- vertical traceability
- planned value
- cost performance index
- schedule performance index
- to complete performance index
- joint cost and schedule confidence level

訳語は、checks.md と rules.md の語に合わせた。日本の技術者がプロジェクトマネジメントで使う語が、checks.md と rules.md の語と違うときは、注記にその語を書いた。

## 日程の作業と依存関係

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| critical path（プロジェクトマネジメント） | クリティカルパス | 優先 | ISO 21506 3.18、ISO 21502 3.8、ECSS-M-ST-60C 3.2.3、GAO-16-89G Glossary | 新規。checks.md の CPM（クリティカルパス法）の語に合わせた。 | 無料 | 21506 と 21502 は、プロジェクトかフェーズの最も早い完了日を決める作業の列とする。ECSS-M-ST-60C は、プロジェクトを期限どおりに完了するために重要な作業の連なりとする。 |
| total float（プロジェクトマネジメント） | 総余裕 | 優先 | GAO-16-89G Glossary | 新規。checks.md の TF の語に合わせた。 | 知識 | 日本の技術者は「トータルフロート」とも書く。 |
| lag（プロジェクトマネジメント） | ラグ | 優先 | GAO-16-89G Glossary | 新規。 | 知識 | 検査 mg-float が数を数える。checks.md の式では、辺 $(i, j)$ の $l_{ij}$ である。 |
| date constraint | 日付の制約 | 優先 | GAO-16-89G Glossary | 新規。 | 知識 | 検査 mg-float が数を数える「制約」である。[lifecycle.md](../lifecycle.md) の constraint（制約）とは、別の概念である。 |
| predecessor（プロジェクトマネジメント） | 先行作業 | 優先 | GAO-16-89G Glossary | 新規。 | 知識 | 検査 mg-logic は、「先行」と書く。 |
| successor（プロジェクトマネジメント） | 後続作業 | 優先 | GAO-16-89G Glossary | 新規。 | 知識 | 検査 mg-logic は、「後続」と書く。 |
| dangling logic（プロジェクトマネジメント） | 宙に浮いた論理 | 優先 | GAO-16-89G Glossary | 新規。checks.md の mg-logic の語に合わせた。 | 知識 | |
| forward pass（プロジェクトマネジメント） | 前進の計算 | 優先 | GAO-16-89G Glossary | 新規。checks.md の「非巡回と CPM」の語に合わせた。 | 知識 | 日本の技術者は「フォワードパス」とも書く。 |
| backward pass（プロジェクトマネジメント） | 後退の計算 | 優先 | GAO-16-89G Glossary | 新規。checks.md の「非巡回と CPM」の語に合わせた。 | 知識 | 日本の技術者は「バックワードパス」とも書く。 |
| vertical traceability | 垂直のトレーサビリティー | 優先 | GAO-16-89G Glossary | 新規。rules.md の変更の履歴の語に合わせた。 | 知識 | 検査 mg-vertical-trace の対象である。 |
| status date（プロジェクトマネジメント） | 基準日 | 優先 | GAO-16-89G Glossary | 新規。checks.md の mg-critical-path の語に合わせた。 | 知識 | |
| milestone（プロジェクトマネジメント） | マイルストーン | 優先 | ISO 21506 3.37、GAO-16-89G Glossary | 新規。 | 無料 | 21506 は、プロジェクト、プログラム、ポートフォリオの中の、計画した重要な時点とする。 |

## 作業分解構成と成果物

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| work breakdown structure（プロジェクトマネジメント） | 作業分解構成 | 優先 | ISO 21506 3.96、ISO 21511 3.13、ISO 21502 3.29、GAO-16-89G Glossary、GAO-20-195G Glossary | 新規。checks.md の略語の表の語に合わせた。 | 無料 | プロジェクトかプログラムの定めた範囲を、作業の要素から成る段に分け、段を順に下げて分解したものを指す。略語は WBS である。 |
| work breakdown structure element（プロジェクトマネジメント） | WBS の要素 | 優先 | ISO 21506 3.98、ISO 21511 3.15 | 新規。checks.md の「計画」の表の語に合わせた。 | 無料 | WBS の決まった段の作業で、親の要素か子の要素のどちらかを指す。 |
| work package（プロジェクトマネジメント） | 作業パッケージ | 優先 | ISO 21506 3.99、3.100、ISO 21502 3.30 | 新規。checks.md の語に合わせた。 | 無料 | 21506 には 2 個の項がある。3.99（プロジェクトマネジメント）は、管理勘定の中の、関係する作業の群とする。3.100（アーンドバリューマネジメント）と 21502 は、範囲、成果物、期間、コストを決めた作業の群とする。日本の技術者は「ワークパッケージ」とも書く。 |
| decomposition（プロジェクトマネジメント） | 分解 | 優先 | ISO 21506 3.19 | 新規。 | 無料 | プロジェクトかプログラムのライフサイクルの中で、詳細の段を増やす繰り返しのプロセスを指す。規則 WR-16 の検査 mg-split が、分解するかを判定する。 |
| deliverable（プロジェクトマネジメント） | 成果物 | 優先 | ISO 21506 3.20、ISO 21502 3.9、ISO 21500 3.3、ISO 21503 3.3 | 新規。 | 無料 | プロジェクトかプログラムが作ることを求められる、一意で検証できる要素を指す。21502 は、プロジェクトに限る。 |
| progress report（プロジェクトマネジメント） | 進捗の報告 | 優先 | ISO 21506 3.60 | 新規。rules.md の WR-26、27 の語に合わせた。 | 無料 | 決まった期間の現状と、済んだ作業の報告を指す。 |
| programme（プロジェクトを束ねる単位） | プログラム | 優先 | ISO 21506 3.54、ISO 21500 3.12、ISO 21502 3.18、ISO 21503 3.10、ISO 21504 3.10 | 新規。 | 無料 | 便益を実現するために、調整して管理するプログラムの構成要素の群を指す。NPR 7120.5F の付録 A は、米国の書き方で program と書く。 |

## アーンドバリューマネジメント

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| planned value、budgeted cost of work scheduled | 計画値 | 優先 | ISO 21506 3.45、GAO-20-195G Glossary | 新規。checks.md の BCWS の語に合わせた。 | 無料 | 予定した作業に承認した、期間ごとの予算を指す。budgeted cost of work scheduled（BCWS）は、21506 の許容用語である。 |
| earned value（プロジェクトマネジメント）、budgeted cost of work performed | 出来高 | 優先 | ISO 21506 3.21、GAO-20-195G Glossary | 新規。checks.md の BCWP の語に合わせた。 | 無料 | 完了した作業の値を、その作業に割り当てた予算で表したものを指す。budgeted cost of work performed（BCWP）は、21506 の許容用語である。日本の技術者は「アーンドバリュー」とも書く。 |
| actual cost（プロジェクトマネジメント）、actual cost of work performed | 実コスト | 優先 | ISO 21506 3.3、GAO-20-195G Glossary | 新規。checks.md の ACWP の語に合わせた。 | 無料 | 行った作業に掛かったコストを指す。actual cost of work performed（ACWP）は、21506 の許容用語である。 |
| budget at completion（プロジェクトマネジメント） | 完成時の総予算 | 優先 | ISO 21506 3.7 | 新規。checks.md の BAC の語に合わせた。 | 無料 | 21506 は、作業パッケージ、作業、管理勘定に関わる作業を終えるための、予測した総コストとする。checks.md は、BAC を作業の予算の和で計算する。 |
| estimate at completion（プロジェクトマネジメント）、estimate-at-complete | 完成時の見積り | 優先 | ISO 21506 3.25、GAO-20-195G Glossary | 新規。checks.md の EAC の語に合わせた。 | 無料 | プロジェクト、プログラム、作業パッケージ、作業のどれかを終えるために予測した、総コストを指す。日本の技術者は「完成時総コスト見積り」とも書く。GAO-20-195G は estimate-at-complete と書く。 |
| cost performance index | コスト効率指数 | 優先 | GAO-20-195G Glossary | 新規。checks.md の CPI の語に合わせた。 | 知識 | 式は、GAO-20-195G の表 23 にある。 |
| schedule performance index | スケジュール効率指数 | 優先 | ISO 21506 3.84、GAO-20-195G Glossary | 新規。checks.md の SPI の語に合わせた。 | 無料 | 承認した性能測定ベースラインと比べて、プロジェクトかプログラムが完了にどれだけ近いかの尺度を指す。 |
| to complete performance index | 残作業効率指数 | 優先 | GAO-20-195G Glossary | 新規。checks.md の TCPI の語に合わせた。 | 知識 | 式は、GAO-20-195G の表 23 にある。 |
| earned value management（プロジェクトマネジメント） | アーンドバリューマネジメント | 優先 | ISO 21506 3.22、NPR 7120.5F 付録 A、NID 7120.148 付録 A | 新規。checks.md の EVM の語に合わせた。 | 無料 | 21506 は、進捗と性能を評価するために、範囲、実コスト、予算、日程を合わせる方法とする。 |
| budget（プロジェクトマネジメント） | 予算 | 優先 | NPR 7120.5F 付録 A、NID 7120.148 付録 A | 新規。 | 無料 | 承認したプログラム、プロジェクト、活動の、財務の計画を指す。この財務の計画は、決まった期間の収入と支出の正式な見積りを示す。checks.md の計画の組の $b$ である。 |
| cost estimate（プロジェクトマネジメント） | コストの見積り | 優先 | GAO-20-195G Glossary | 新規。checks.md の CER（コストの見積りの報告）の語に合わせた。 | 知識 | |

## コストと日程の同時信頼水準、リスク、計画

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| joint cost and schedule confidence level | コストと日程の同時信頼水準 | 優先 | NPR 7120.5F 付録 A、NID 7120.148 付録 A | 新規。checks.md の JCL の語に合わせた。 | 無料 | コストが目標のコスト以下で、終了の日付が目標の日付以前である確率を指す。略語は JCL である。checks.md の式は、NPR 7120.5F の 2.4.3.1 による。 |
| risk index（プロジェクトマネジメント） | リスクの指標 | 優先 | ECSS-M-ST-80C 3.2.3 | 新規。rules.md の $\mathcal{R}_{\mathrm{ng}}$ の語に合わせた。 | 無料 | リスクの大きさを測る点数を指す。起こりやすさの点数と、結果の重大さの点数の組合せである。80C は、見出しを「(risk) index」と書く。 |
| risk assessment（プロジェクトマネジメント） | リスク評価 | 優先 | NPR 7120.5F 付録 A、NID 7120.148 付録 A | 新規。checks.md の RAR（リスク評価の報告）の語に合わせた。 | 無料 | リスクの項目について、起こり得ること、起こりやすさ、結果、不確かさ、緩和の計画を決める評価を指す。 |
| systems engineering management plan（プロジェクトマネジメント） | システムズエンジニアリング管理計画 | 優先 | ISO/IEC/IEEE 24748-4 3.1.7 | 新規。checks.md の略語の表の語に合わせた。 | 無料 | システムズエンジニアリングの作業を管理する、最上位の技術の計画を指す。略語は SEMP である。 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。用語集のバージョン 7 の案 |
