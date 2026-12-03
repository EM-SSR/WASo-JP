# survey：WAISO-Auth の先行研究の調査に使用するファイルの一覧

このディレクトリーには、WAISO-Auth の先行研究の調査を置く。調査の目的は、WAISO-Auth の要件の一般化である。調査は、要件を、大規模言語モデル（LLM）に対するコンテクストエンジニアリングの問題として扱う。

## 範囲

このファイルは、このディレクトリーにある全てのドキュメントの一覧である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/waiso-auth/requirements.md](../requirements.md) | WAISO-Auth の要件 |
| [docs/waiso-auth/README.md](../README.md) | WAISO-Auth の設計の一覧 |
| [abbreviations.md](abbreviations.md) | 略語の元の用語。この README の一覧に出てくる略語も、abbreviations.md の表にある |

## ドキュメントの一覧

識別番号には、docs/waiso-auth を起点にしたパスを使用する。改訂の記号には、各ドキュメントにある変更の履歴の行数を使用する。変更の履歴がないドキュメントの改訂の記号は、0 である。種類は、次の 5 個である。

- 一覧：ファイルの一覧
- 指示：調査を担当するサブエージェントへの指示
- 用語集：略語と元の用語の表
- 調査の報告：1 個のトピックの調査の結果
- 出典の記録：調査の報告に記載した数値と主張の出典と、調査の経緯

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| survey/README.md | survey：WAISO-Auth の先行研究の調査に使用するファイルの一覧 | 5 | 一覧 | このディレクトリーのドキュメントの一覧 |
| [survey/evidence/README.md](evidence/README.md) | evidence：調査の出典の記録 | 1 | 一覧 | 出典の記録のファイルの名前の付け方と、分割の方法 |
| [survey/method.md](method.md) | WAISO-Auth の先行研究を調査するサブエージェントへの指示 | 5 | 指示 | 次の事項を記載する。<br>・調査の方法<br>・出典の記録<br>・ドキュメントの形<br>・文体と書式 |
| [survey/topics.md](topics.md) | WAISO-Auth の先行研究で調査するトピック | 1 | 指示 | 14 個のトピックの対象と調査すること。依頼ごとの節で列挙する |
| [survey/abbreviations.md](abbreviations.md) | WAISO-Auth の先行研究で使用する略語の一覧 | 2 | 用語集 | 次のファイルに出てくる略語の元の用語。<br>・method.md<br>・topics.md<br>・この README |
| [survey/conformity-assessment.md](conformity-assessment.md) | 適合性評価の規格が規定する審査の手順と記録（調査の報告） | 1 | 調査の報告 | ISO/IEC 17000 の群が規定する審査の手順と、認証官が求める記録 |
| [survey/evidence/conformity-assessment-evidence.md](evidence/conformity-assessment-evidence.md) | 適合性評価の規格が規定する審査の手順と記録：出典の記録 | 0 | 出典の記録 | conformity-assessment.md の出典と経緯 |
| [survey/compliance-checking.md](compliance-checking.md) | 規則への適合の自動テスト：先行研究の調査 | 1 | 調査の報告 | 次の事項を記載する。<br>・項目を、プログラムが判定するものと LLM が判定するものに分類する方法<br>・LLM の判定の再現率と適合率 |
| [survey/evidence/compliance-checking-evidence.md](evidence/compliance-checking-evidence.md) | 規則への適合の自動テスト：出典の記録 | 0 | 出典の記録 | compliance-checking.md の出典と経緯 |
| [survey/mechanical-drawing-standards.md](mechanical-drawing-standards.md) | 機械製図の規格の調査報告 | 0 | 調査の報告 | 次の事項を記載する。<br>・機械製図と幾何公差の規格の版と価格<br>・対応する JIS |
| [survey/evidence/mechanical-drawing-standards-evidence.md](evidence/mechanical-drawing-standards-evidence.md) | 機械製図の規格：出典の記録 | 0 | 出典の記録 | mechanical-drawing-standards.md の出典と経緯 |
| [survey/cae-standards.md](cae-standards.md) | 解析の検証、妥当性確認、品質管理の規格の調査 | 1 | 調査の報告 | 次の事項を記載する。<br>・解析を対象にした V&V 規格と品質管理規格の版<br>・審査で求める記録 |
| [survey/cae-standards-open-points.md](cae-standards-open-points.md) | 解析の検証、妥当性確認、品質管理の規格の調査：これから確認する点 | 1 | 調査の報告 | cae-standards.md の節「これから確認する点」を分割したもの |
| [survey/evidence/cae-standards-evidence.md](evidence/cae-standards-evidence.md) | CAE の V&V と品質管理の規格：出典の記録 | 0 | 出典の記録 | cae-standards.md の出典と経緯 |
| [survey/cad-model-checking.md](cad-model-checking.md) | CAD モデルの検査：先行研究の調査 | 1 | 調査の報告 | CAD モデルと製品データの品質をプログラムで判定できる項目と、オープンソースのツール |
| [survey/cad-model-checking-open-points.md](cad-model-checking-open-points.md) | CAD モデルの検査の先行研究：これから確認する点 | 1 | 調査の報告 | cad-model-checking.md の節「これから確認する点」を分割したもの |
| [survey/evidence/cad-model-checking-evidence.md](evidence/cad-model-checking-evidence.md) | CAD モデルの検査：出典の記録 | 0 | 出典の記録 | cad-model-checking.md の出典と経緯 |
| [survey/mesh-quality.md](mesh-quality.md) | メッシュの要素品質の測度としきい値の調査 | 3 | 調査の報告 | メッシュの要素品質を測定する式と、出典ごとのしきい値 |
| [survey/mesh-quality-open-points.md](mesh-quality-open-points.md) | メッシュの要素品質の測度としきい値の調査：これから確認する点 | 1 | 調査の報告 | mesh-quality.md の節「これから確認する点」を分割したもの |
| [survey/evidence/mesh-quality-evidence.md](evidence/mesh-quality-evidence.md) | メッシュの要素品質の測度としきい値：出典の記録 | 0 | 出典の記録 | mesh-quality.md の出典と経緯 |
| [survey/design-standards.md](design-standards.md) | デザインの規格の調査報告：版、計算できる量、美しさの評価、成果物の形 | 0 | 調査の報告 | 次の事項を記載する。<br>・デザインの規格の版と価格<br>・プログラムで計算できる量の式としきい値<br>・美しさの測度が、人の評定と一致する度合い<br>・視覚と言語のモデル（VLM）の評定が、人の評定と一致する度合い<br>・プロファイル waiso-for-design の候補 |
| [survey/evidence/design-standards-evidence.md](evidence/design-standards-evidence.md) | デザインの規格：出典の記録 | 0 | 出典の記録 | design-standards.md の出典と経緯 |
| [survey/software-standards.md](software-standards.md) | waiso-for-software のプロファイルの調査：ソフトウェアの規格、テストのツール、LLM のレビュー | 0 | 調査の報告 | 次の事項を記載する。<br>・ソフトウェアの規格の版と価格<br>・ECSS のレビューごとの成果物<br>・プログラムで判定できる量としきい値<br>・LLM のコードレビューの成績<br>・プロファイル waiso-for-software の要素の候補 |
| [survey/evidence/software-standards-evidence.md](evidence/software-standards-evidence.md) | ソフトウェアの規格：出典の記録 | 0 | 出典の記録 | software-standards.md の出典と経緯 |
| [survey/software-languages.md](software-languages.md) | waiso-for-software の言語ごとのテストの調査：ツール、共通の形式、重要度の分類の単位 | 1 | 調査の報告 | 次の事項を記載する。<br>・5 言語それぞれの検査ツールと、ツールの出力形式<br>・共通の出力の形式への対応<br>・重要度の分類を付ける単位<br>・言語を引数にした検査の形 |
| [survey/evidence/software-languages-evidence.md](evidence/software-languages-evidence.md) | 言語ごとの検査：出典の記録 | 0 | 出典の記録 | software-languages.md の出典と経緯 |
| [survey/neuralware-standards.md](neuralware-standards.md) | ニューラルウェアの規格と評価の方法（調査の報告） | 3 | 調査の報告 | 次の事項を記載する。<br>・AI の規格とフレームワークの版と価格<br>・ISO/IEC 5338 の工程と、ISO/IEC/IEEE 15288 と 12207 の工程の対応<br>・成果物の項目<br>・測定できる量の式とツール<br>・LLM を判定者にした評価の信頼性<br>・人と AI の相互作用の指針<br>・ニューラルウェアのプロファイルの候補 |
| [survey/neuralware-standards-open-points.md](neuralware-standards-open-points.md) | ニューラルウェアの規格と評価の方法の調査：これから確認する点 | 1 | 調査の報告 | neuralware-standards.md の節「これから確認する点」を分割したもの |
| [survey/evidence/neuralware-standards-evidence.md](evidence/neuralware-standards-evidence.md) | ニューラルウェアの規格と評価の方法：出典の記録 | 0 | 出典の記録 | neuralware-standards.md の出典と経緯 |
| [survey/neuralware-models.md](neuralware-models.md) | 言語以外のモデルと従来型以外のニューラルネットワークの規格と評価の方法（調査の報告） | 3 | 調査の報告 | 次の事項を記載する。<br>・言語以外のモデルと、従来型以外のニューラルネットワークの規格の版と価格<br>・測定できる量の式<br>・モデルのファイルの形式の検査のツール<br>・ニューラルウェアのプロファイルに追加する候補 |
| [survey/neuralware-models-open-points.md](neuralware-models-open-points.md) | 言語以外のモデルと従来型以外のニューラルネットワークの調査：これから確認する点 | 1 | 調査の報告 | neuralware-models.md の節「これから確認する点」を分割したもの |
| [survey/evidence/neuralware-models-evidence.md](evidence/neuralware-models-evidence.md) | 言語以外のモデルと従来型以外のニューラルネットワーク：出典の記録 | 0 | 出典の記録 | neuralware-models.md の出典と経緯 |
| [survey/docs-standards.md](docs-standards.md) | waiso-for-docs のプロファイルの調査：技術ドキュメントの規格、テストのツール、Language Confusion | 1 | 調査の報告 | 次の事項を記載する。<br>・技術ドキュメントの規格<br>・検査のツール<br>・Language Confusion（指定した言語と別の言語が出力に混ざる現象）を減らす方法 |
| [survey/evidence/docs-standards-evidence.md](evidence/docs-standards-evidence.md) | 技術ドキュメントの規格：出典の記録 | 2 | 出典の記録 | docs-standards.md の出典と経緯 |
| [survey/management-standards.md](management-standards.md) | waiso-for-management のプロファイルの調査：計画の規格、日程のテスト、LLM の計画と検証器 | 2 | 調査の報告 | 次の事項を記載する。<br>・計画の規格の版と価格<br>・日程のテスト<br>・LLM が立てた計画と、検証器の組合せ |
| [survey/management-standards-open-points.md](management-standards-open-points.md) | waiso-for-management のプロファイルの調査：これから確認する点 | 1 | 調査の報告 | management-standards.md の節「これから確認する点」を分割したもの |
| [survey/evidence/management-standards-evidence.md](evidence/management-standards-evidence.md) | 計画の規格：出典の記録 | 2 | 出典の記録 | management-standards.md の出典と経緯 |
| [survey/math-standards.md](math-standards.md) | waiso-for-math のプロファイルの調査：数式の表記、数値、証明の規格と、LLM の誤り | 2 | 調査の報告 | 次の事項を記載する。<br>・数式と証明の規格<br>・LLM が証明と計算で出力する誤り |
| [survey/math-standards-open-points.md](math-standards-open-points.md) | waiso-for-math のプロファイルの調査：これから確認する点 | 1 | 調査の報告 | math-standards.md の節「これから確認する点」を分割したもの |
| [survey/evidence/math-standards-evidence.md](evidence/math-standards-evidence.md) | 数式、数値、証明の規格：出典の記録 | 1 | 出典の記録 | math-standards.md の出典と経緯 |
| [survey/evidence/math-standards-evidence-llm.md](evidence/math-standards-evidence-llm.md) | 数式、数値、証明の規格：LLM の誤りと検証器の出典の記録 | 1 | 出典の記録 | math-standards-evidence.md の節「LLM の誤りと検証器」を分割したもの |
| [survey/operator-gui.md](operator-gui.md) | 管理 GUI の操作しやすさと合格基準：調査報告 | 3 | 調査の報告 | 次の事項を記載する。<br>・監督画面の規格の版と価格<br>・合格基準にする測定項目としきい値<br>・計画と承認を人が変える画面の評価<br>・今の管理 GUI と規格の要求の対応 |
| [survey/evidence/operator-gui-evidence.md](evidence/operator-gui-evidence.md) | 管理 GUI の操作しやすさ：出典の記録 | 2 | 出典の記録 | operator-gui.md の出典と経緯 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 次の変更をした。<br>・規則 WD-13 が求める 3 個の節を追加した<br>・一覧に、規則 WD-4 が求める列を追加した<br>・一覧から抜けていた 10 個のドキュメントを追加した<br>・topics.md と abbreviations.md の行を追加した<br>・内容の列の列挙を、箇条書きにした<br>・参照するドキュメントに、abbreviations.md を追加した<br>・docs-standards、management-standards、math-standards、operator-gui の調査について、報告と出典の記録の行を追加した<br>・識別番号を docs/waiso-auth 起点のパスにした<br>・改訂の記号を、変更の履歴の行数にした |
| 2026-11-28 | 次の変更をした。<br>・参照するドキュメントの表と一覧の表で、列の名前を「内容」にした<br>・一覧の内容の列と変更の履歴で、ドキュメントや行を加える動詞を「追加する」にした<br>・operator-gui.md の行の題名と内容を、新しい標題に合わせた<br>・変更の履歴がないドキュメントの改訂の記号を 0 にした<br>・全ての行の改訂を、変更の履歴の行数に合わせた |
| 2026-11-30 | 節を分割した 6 本のファイル（management-standards、math-standards、mesh-quality、neuralware-models、neuralware-standards の -open-points.md と、evidence/math-standards-evidence-llm.md）の行を追加した。分割した元の 5 本の改訂の記号を、変更の履歴の行の数に合わせた |
| 2026-11-30 | cad-model-checking.md の節を分割した cad-model-checking-open-points.md の行を追加した |
| 2026-11-30 | 一覧から抜けていた evidence/README.md の行と、cae-standards.md の節を分割した cae-standards-open-points.md の行を追加した。変更の履歴の節を追加した math-standards-evidence.md の改訂の記号を 1 にした。WD-13 の節を追加した conformity-assessment.md、compliance-checking.md、software-languages.md の改訂の記号を 1 に、operator-gui.md の改訂の記号を 3 にした。題名の語彙を、分野の標準の用語に修正した |
