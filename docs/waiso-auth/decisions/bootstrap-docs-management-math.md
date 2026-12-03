# Docs、MG、Math の計画とフェーズ 3、4 の設計への決定（決定 64〜74）

## 範囲

このファイルは、ユーザーの決定 64〜74 を列挙する。ほかの決定のファイルは、[../decisions.md](../decisions.md) の索引にある。決定 64〜66 は、[../profiles/bootstrap-docs-management-math.md](../profiles/bootstrap-docs-management-math.md) の計画について、メインエージェントが質問フォームで聞いた質問への答えである。決定 67〜70 は、同じ計画のフェーズ 3 の設計（[../profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md)）について、メインエージェントが質問フォームで聞いた質問への答えである。決定 71〜74 は、同じ計画のフェーズ 4 の設計（[../../society/design.md](../../society/design.md)）の「承認する点」の 9 点への答えである。決定 64〜70 の質問には番号がないので、決定 64〜74 の番号は、決定の順に付けた。決定 71〜74 の項目には、承認する点の番号を括弧で記載した。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../profiles/questions-bootstrap-docs-management-math.md](../profiles/questions-bootstrap-docs-management-math.md) | 7 個の質問と、比べた選択肢の文 |
| [../profiles/bootstrap-docs-management-math.md](../profiles/bootstrap-docs-management-math.md) | Docs、MG、Math の計画。フェーズ 0〜2、5〜8 |
| [../profiles/bootstrap-docs-management-math-schedule.md](../profiles/bootstrap-docs-management-math-schedule.md) | 計画の作業、所要時間、資源、予算、コストと日程の同時信頼水準 |
| [../profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md) | フェーズ 3 の共通の部分の設計。SW の工程の表の成果物と、重要度の分類の記録を置くディレクトリー |
| [../management/formalization.md](../management/formalization.md) | テーラリングと、テーラリングの表の値 $x(\delta, k)$ |
| [docs/sources/standards/documentation/formats/README.md](../../sources/standards/documentation/formats/README.md) | S1000D の配布のページと、利用条件への同意の画面 |
| [docs/sources/standards/management/planning/README.md](../../sources/standards/management/planning/README.md) | NPR 7120.5F の 1 ページ目の、NID 7120.148 の欄 |
| [docs/md-ref/WAISO-JP/README.md](../../md-ref/WAISO-JP/README.md) | 群と規格のディレクトリー |
| [decisions/docs-management-math.md](docs-management-math.md) | 決定 49〜60。決定 60 は、英語の用語の扱いである |
| [../../society/design.md](../../society/design.md) | フェーズ 4 の設計の全体と、承認する点の 9 点 |
| [../../society/guard.md](../../society/guard.md) | 形 A（ツールの呼出しの拒否）と、形 A で拒否しない呼出しの集合 $\Xi$ |
| [../../society/state-machine.md](../../society/state-machine.md) | 管理システムの状態機械の状態と、記録の表 |
| [../../society/design-trial.md](../../society/design-trial.md) | 管理 GUI の試験と、$G_0$ の試験の方法 |
| [../software/languages.md](../software/languages.md) | 言語のアダプター。JavaScript のアダプターの節 |

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| Docs、MG、Math | ドキュメント、マネジメント、数学の各プロファイル |
| NPR | NASA Procedural Requirements。NASA の手続の要求 |
| NID | NASA Interim Directive。NASA の暫定の指令 |
| SW | ソフトウェアのプロファイル |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| HTML | Web のページを記述する言語（HyperText Markup Language） |
| JUnit XML、LCOV | 試験の結果を XML（Extensible Markup Language）で記述する形式と、網羅率をテキストで記述する lcov の tracefile の形式 |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| REVP、VERP、IRD、ICD、SVALP、SVS、TSTP、OPS、ACCP、MNTP、HDR | SW の工程の表の成果物の記号。元の用語は [../software/process.md](../software/process.md)「略語」にある |

## 決定

2026-11-28 に、ユーザーは質問フォームで、計画の 3 個の質問に答えた。決定 64 には、ユーザーの言葉をそのまま写す。ただし、半角の英数字と和文の間には、表記のルールに従って半角の空白を置いた。決定 65 と 66 では、ユーザーは選択肢の一つを指定し、理由は示さなかった。

| 項目 | 決定 |
|---|---|
| 64. 購入した ISO の本文のユニットと、和訳の保存先 | ユーザーは選択肢を選択しなかった。ユーザーの言葉は「md-ref の下の構造化されたディレクトリなのは間違いないが、何度も言っているけど無理に和訳しないでください。よほど必要がなければ和訳は基本的に不要です。」である。<br>購入した本文のユニットは、docs/md-ref/WAISO-JP/ の下の、群と規格のディレクトリーに置く。和訳は、既定では作成しない。決定 60 と同じ趣旨である |
| 65. S1000D の本文 | 選択肢「ユーザーが利用条件に同意して最新の Issue を取得し、保存先を伝える。版は取得した Issue にする」。S1000D の版は、ユーザーが取得した Issue である |
| 66. NID 7120.148 | 選択肢「追加する。本文を取得し、NPR 7120.5F と食い違う箇所では NID を優先する」。NID 7120.148 を MG の規格に追加する。NID 7120.148 と NPR 7120.5F が食い違う箇所では、NID 7120.148 の要求を使用する |

同じ日に、ユーザーは質問フォームで、フェーズ 3 の設計の 4 個の質問に答えた。決定 69 には、ユーザーの言葉をそのまま写す。決定 67、68、70 では、ユーザーは選択肢の一つを指定し、理由は示さなかった。

| 項目 | 決定 |
|---|---|
| 67. 重要度の分類 | 選択肢「承認する」。フェーズ 3 のコードには、docs、management、math の 3 個のコンポーネントがある。3 個とも、分類は C である。出典に値がないしきい値は、次の値である。<br>・命令の網羅率：0.90<br>・判定の網羅率：0.80<br>・静的解析（lint）と型のテスト（type）の指摘の数：0<br>・ISO/IEC 5055 の 4 個の特性の弱点の数：0<br>記録は src/WAISO-harness/criticality.qmd に置く。承認者はユーザーで、承認の日付は 2026-11-28 である |
| 68. 外部のファイルとツールの取得 | 選択肢「全部を取得する」。取得するのは、次の 4 個である。<br>・lid.176<br>・MathML 3 の RelaxNG のスキーマ<br>・Strawberry Perl と LaTeXML<br>・Z の型のテストのツール fuzz<br>保存先は、D:/Programs の下のディレクトリーである。Perl のディレクトリーは、PATH に追加する。取得は、メインエージェントが行う |
| 69. organize/plan.py の変更 | 選択肢「承認する」。ユーザーの言葉は「承認はするけど、ジャーゴンを改善してください。除外の印とか言われても意味不明です。」である。ユーザーのこの言葉に従い、設計のドキュメントで $x(\delta, k)$ を呼ぶ用語を、ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」に修正した。テーラリングは、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に記載する手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。<br>organize/plan.py の register に、引数 adjust を追加する。$x(\delta, k)$ は、成果物 $\delta$ をレビュー $k$ に提出する要求をテーラリングで外したかを表す。定義は、[../management/formalization.md](../management/formalization.md)「テーラリング」にある |
| 70. SW の工程の表の除外の行 | 選択肢は、除外の行の状態を管理 GUI で決定する案である。SW の工程の表の 25 行のうち、除外の 11 行は、次の成果物の行である。<br>・REVP<br>・VERP<br>・IRD<br>・ICD<br>・SVALP<br>・SVS<br>・TSTP<br>・OPS<br>・ACCP<br>・MNTP<br>・HDR<br>メインエージェントが、理由を記載して 11 行を登録する。ユーザーが、管理 GUI の「工程」で、各行の状態を除外にする |

2026-11-29 に、ユーザーは、フェーズ 4 の設計の承認する点の 9 点に答えた。決定 74 には、ユーザーの言葉をそのまま写す。決定 71〜73 では、ユーザーは承認する点ごとに決定し、理由は示さなかった。

| 項目 | 決定 |
|---|---|
| 71. 重要度の分類（承認する点 1） | 案のとおりにする。フェーズ 4 のコードには、次の 7 個のコンポーネントがある。<br>・state<br>・server<br>・guard<br>・society<br>・trials<br>・relay<br>・gui<br>7 個とも、分類 $c$ は C である。しきい値は、フェーズ 3 と同じ値（決定 67）である。<br>・命令の網羅率：0.90<br>・判定の網羅率：0.80<br>・静的解析（lint）と型のテスト（type）の指摘の数：0<br>・ISO/IEC 5055 の 4 個の特性の弱点の数：0<br>記録は src/WASo-JP-harness/criticality.qmd に置く。置くのはメインエージェントである。承認者はユーザーで、承認の日付は 2026-11-29 である |
| 72. 形 A とメインエージェントの書き込み（承認する点 3） | 形 A に例外を設ける。メインエージェント $o$ が Edit と Write で src/WASo-JP-harness/ の下のファイルに書き込む呼出しを、形 A で拒否しない呼出しの集合 $\Xi$ に加える。この部分集合を $\Xi_{\mathrm{src}}$ と記載する。サブエージェントの同じ呼出しは、今までどおり拒否する。$\Xi_{\mathrm{src}}$ の式は、[../../society/guard.md](../../society/guard.md)「形 A で拒否しないツールの呼出し」にある。この決定で、フェーズ 4 の後の society のコードの変更も、ソサエティーに登録したセッションで行える |
| 73. 設計の 5 点（承認する点 2、4、5、7、9） | 案のとおりにする。承認したのは、次の 5 点である。<br>・guard.md の「変える関数」の表を、設計に合わせて改訂する。関数を置くファイルは、形 A の関数が guard.py、形 B の関数が human_api.py である。cancelled の対象への提出の扱いは、censor.py に置く<br>・[../../society/state-machine.md](../../society/state-machine.md) の状態の表に、状態の値「改訂済み」「強いルール」「rejected」を追加する<br>・state-machine.md の記録の表 trial_tasks に、列 target を追加する<br>・表 chat_watch は、管理 GUI で全ての記録を表示する対象から外す。chat_watch は、チャットの校閲の位置の記録である<br>・organize のプロジェクトは、フェーズ 3 のプロジェクトと別にする |
| 74. JavaScript のアダプターと $G_0$ の試験（承認する点 6、8） | ユーザーの言葉は「アダプターを追加すべきだが、なんでジャーゴン使うの？？？？画面って何。相手に伝わらないと意味ないよ。説明しなさい。」である。<br>JavaScript の言語のアダプターを追加する。管理 GUI の JavaScript のファイルの試験の結果と網羅率は、このアダプターで測定する。$G_0$ の試験の方法は、案のとおりにする。<br>ユーザーのこの言葉に従い、二つの語を次のように説明する。<br>・言語のアダプター：ある言語のソースの試験と網羅率などを測定するツールを実行し、ツールの出力を、言語によらない形式に変換するプログラムである。試験の結果は JUnit XML の形式に、網羅率は LCOV の形式に変換する。定義は [../software/languages.md](../software/languages.md) にある<br>・画面：管理 GUI がブラウザーに表示するページである。管理 GUI のページは、gui/ の下の HTML と JavaScript のファイルでできている<br>$G_0$ は、決定 61、62 を反映する前の管理 GUI の版（版の番号 0）である。フェーズ 4 の後には、$G_0$ のコードは残らない。そこで、$G_0$ の試験では、新しい管理 GUI を、次の 2 点を変えて実行する。<br>・状態の取得は、2 秒ごとのポーリングにする<br>・3 個の操作のボタンを隠す。3 個の操作は、エージェントの停止、根拠の説明の要求、変更の取消しである<br>人間がこの管理 GUI で課題 1、2、6、7 を行った結果を、$G_0$ の値にする。この管理 GUI は可視化の 5 個の表示を有するので、ブラウザーに表示する内容は、決定 61、62 の前の管理 GUI と違う。方法の細目は、[../../society/design-trial.md](../../society/design-trial.md)「G0 の試験」にある |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | フェーズ 3 の設計の質問への決定 67〜70 を追加した。題名と範囲の決定の番号を、64〜70 にした。参照するドキュメントの表に、フェーズ 3 の設計と MG の定式化を追加した。略語の表に、SW、GUI、ECSS を追加した。レビューの指摘に従い、決定 67 のしきい値の名前を静的解析と型の検査にし、決定 69 でユーザーの言葉と用語の修正の文を隣り合わせた。レビューの指摘に従い、題名を短くし、略語の表に SW の工程の表の記号を、決定 69 にテーラリングの説明を追加した |
| 2026-11-29 | フェーズ 4 の設計の承認する点への決定 71〜74 を追加した。題名と範囲の決定の番号を、64〜74 にした。参照するドキュメントの表に、次の 5 本のドキュメントを追加した。<br>・フェーズ 4 の設計（design.md）<br>・アクセス制御（guard.md）<br>・状態機械（state-machine.md）<br>・管理 GUI の試験（design-trial.md）<br>・言語のアダプター（languages.md）<br>レビューの指摘に従い、範囲の節に決定の番号の付け方を記載し、決定 73 を 5 点の箇条書にし、決定 74 の $G_0$ の試験の文を箇条書にした |
| 2026-11-29 | 禁止の語と、使用を避ける語を、規定の語にした。決定 67、71 のしきい値の名前を、静的解析と型のテストにした。決定 70 では、選択肢の文が禁止の語を含むので、選択肢の内容を記載した |
