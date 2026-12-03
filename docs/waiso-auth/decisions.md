# WAISO-Auth の設計の決定の索引（2026-11-23〜29）

## 範囲

このファイルは、WAISO-Auth の設計についてのユーザーの決定の索引である。決定の表は、[decisions/](decisions/README.md) のファイルに、主題ごとに置く。ほかのドキュメントが「決定 N」と記載するとき、N はこの索引の番号である。

質問への決定の番号は、次のように付ける。

- 質問 1〜15（[questions.md](questions.md)）：質問 N の決定は、決定 N である。
- 質問 16〜30（[profiles/questions.md](profiles/questions.md)）：質問 N の決定は、決定 N + 17 である。
- 質問 31〜45（[profiles/questions-docs-management-math.md](profiles/questions-docs-management-math.md)、[formalization/gui-usability-questions.md](formalization/gui-usability-questions.md)）：質問 N の決定は、決定 N + 18 である。

決定 16〜32、48、64〜81 の番号は、決定の順に付けた。決定 64〜70 は、[profiles/bootstrap-docs-management-math.md](profiles/bootstrap-docs-management-math.md) の計画とそのフェーズ 3 の設計について、質問フォームで聞いた番号のない質問への決定である。決定 71〜74 は、同じ計画のフェーズ 4 の設計（[../society/design.md](../society/design.md)）の承認する点への決定である。決定 75〜81 は、規則の表と語彙についての、2026-11-29 の決定である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions/README.md](decisions/README.md) | 決定のファイルの一覧。題名、改訂、種類 |
| [questions.md](questions.md) | 質問 1〜15 と、略語の表 |
| [profiles/questions.md](profiles/questions.md) | 質問 16〜30 と、略語の表 |
| [profiles/questions-docs-management-math.md](profiles/questions-docs-management-math.md) | 質問 31〜42 |
| [formalization/gui-usability-questions.md](formalization/gui-usability-questions.md) | 質問 43〜45 |
| [profiles/questions-bootstrap-docs-management-math.md](profiles/questions-bootstrap-docs-management-math.md) | 決定 64〜70 の、番号のない質問 |
| [../society/design.md](../society/design.md) | 決定 71〜74 の、フェーズ 4 の設計の承認する点 |

この索引の表と変更の履歴で使用する略語の元の用語は、次のとおりである。ほかの略語は、各ファイルが、参照するドキュメントの節で元の用語を示す。

| 略語 | 元の用語 |
|---|---|
| CAD | コンピューターによる設計（Computer-Aided Design） |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| PMI | 製品と製造の情報（Product and Manufacturing Information） |
| GVP | 形状の検証用のプロパティー（Geometric Validation Properties） |
| OCCT | Open CASCADE Technology。3D の形状を扱うライブラリー |
| XCAF | OCCT が有する、形状と属性のデータの構造（Extended Common Application Framework） |
| Docs、MG、Math | ドキュメント、マネジメント、数学の各プロファイル |
| NID | NASA Interim Directive。NASA の暫定の指令 |
| SW | ソフトウェアのプロファイル |

## 決定の番号とファイル

| 決定 | ファイル | 主題 | 決定の日付 |
|---|---|---|---|
| 1〜15 | [decisions/review-foundation.md](decisions/review-foundation.md) | 規格の扱い、審査の仕組み、WAISO の分割の方法（questions.md の質問 1〜15） | 2026-11-23 |
| 16〜26 | [decisions/formalization-choices.md](decisions/formalization-choices.md) | 定式化に残った選択と、CAD の成果物の作成の方法 | 2026-11-23 |
| 27〜29 | [decisions/freecad-addon.md](decisions/freecad-addon.md) | FreeCAD を測定した結果を受けた、アドオン | 2026-11-24 |
| 30 | [decisions/mesh-quality-thresholds.md](decisions/mesh-quality-thresholds.md) | メッシュの要素品質のしきい値 | 2026-11-24 |
| 31、32 | [decisions/drawing-annotation-comparison.md](decisions/drawing-annotation-comparison.md) | 2D 図面の注記の比べ方 | 2026-11-24 |
| 33〜47 | [decisions/design-software-neuralware.md](decisions/design-software-neuralware.md) | デザイン、ソフトウェア、ニューラルウェアのプロファイルの質問 16〜30 | 2026-11-24 |
| 48 | [decisions/translation-scope.md](decisions/translation-scope.md) | 全文が無料の規格と資料の和訳の範囲 | 2026-11-25 |
| 49〜60 | [decisions/docs-management-math.md](decisions/docs-management-math.md) | ドキュメント、マネジメント、数学のプロファイルの質問 31〜42 | 2026-11-28 |
| 61〜63 | [decisions/gui-usability.md](decisions/gui-usability.md) | 管理 GUI の操作しやすさの質問 43〜45 | 2026-11-28 |
| 64〜70 | [decisions/bootstrap-docs-management-math.md](decisions/bootstrap-docs-management-math.md) | Docs、MG、Math の計画とフェーズ 3 の設計の、次の事項。<br>・購入した本文のユニットの保存先<br>・S1000D の版<br>・NID 7120.148<br>・重要度の分類<br>・外部の取得<br>・organize/plan.py の変更<br>・SW の工程の表の除外の行 | 2026-11-28 |
| 71〜74 | [decisions/bootstrap-docs-management-math.md](decisions/bootstrap-docs-management-math.md) | 同じ計画のフェーズ 4 の設計の、次の事項。<br>・重要度の分類<br>・形 A とメインエージェントの書き込み<br>・アクセス制御のドキュメントの改訂<br>・状態機械のドキュメントの改訂<br>・可視化の対象<br>・organize のプロジェクト<br>・JavaScript のアダプターと $G_0$ の試験 | 2026-11-29 |
| 75〜81 | [decisions/rule-tables-and-vocabulary.md](decisions/rule-tables-and-vocabulary.md) | 規則の表と語彙の、次の事項。<br>・規則の判定者<br>・規則の列の文<br>・Knuth 1989 と Inglis 2015<br>・規則の表のテストの列<br>・語彙<br>・先送りの禁止<br>・規則の表のサブディレクトリー | 2026-11-29 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-23 | 決定 1〜26 を記載した |
| 2026-11-24 | 決定 27〜32 を記載した |
| 2026-11-24 | 決定 33〜47 を記載した。次の節を追加した。<br>・範囲<br>・参照するドキュメント<br>・変更の履歴 |
| 2026-11-24 | レビューの指摘に従い、既にある決定の語順と表記を修正した。選択した案とユーザーの言葉は変えていない。修正した箇所は次のとおりである。<br>・決定 7、13：箇条書の前の文の順<br>・決定 23：uv の文を 2 文に分割した<br>・決定 27：「それ」を「PMI と GVP を記載した XCAF のデータ」にした<br>・決定 30：片方の出典に値がない族の文を、箇条書の後に移した<br>・決定 31：引用符を「」にした<br>・決定 31、32 の前の段落：数式の記号の誤りを修正した。相手の 3D モデルの文を、末尾が「必要である」の文と、先頭が「しかし」の文の 2 文に分割した |
| 2026-11-25 | 決定 48 を記載した。範囲の節の表の数と日付を修正した。<br>レビューの指摘に従い、次の箇所を修正した。<br>・決定 15、44：並びを箇条書にした<br>・決定 7：OCCT の元の用語を示した<br>・決定 30：規則を有するものの主語を記載した<br>・決定 31：2 個の比べ方を箇条書にした<br>・決定 46：「5 つ」を「五つ」にした<br>・決定 48：訳す部分を箇条書にした<br>どの箇所でも、選択した案は変えていない |
| 2026-11-28 | 決定 49〜63 を、decisions/ の 2 個のファイルに記載した。決定 33〜47 の節を、decisions/design-software-neuralware.md に移した。プロファイルと管理 GUI の決定を、主題ごとのファイルに統一するためである。決定の内容は変えていない。このファイルでは、次の箇所を修正した。<br>・題名の日付<br>・範囲の節の回の数、日付、決定の並び<br>・参照するドキュメントの表と記号の文<br>・決定 48：「千」を「1,000」にした<br>・決定 33〜47 の節の見出しに、3 個のプロファイルの名前を記載した（この節は、後で decisions/ に移した。） |
| 2026-11-28 | このファイルを、決定の索引にした。ファイルが規則 F-1 の字数の最大値を超えたためである。決定 1〜32 と 48 の節を、decisions/ の 6 個のファイルに移した。決定の内容と番号は変えていない。範囲の節を、索引の説明に書き換えた。参照するドキュメントの節には、質問のファイルと決定のファイルの一覧だけを保持した。記号を規定するドキュメントは、移した先の各ファイルで、「参照するドキュメント」の節に記載した。決定の番号とファイルの表と、略語の表を追加した。題名を「索引」にした |
| 2026-11-28 | 決定 64〜66 を、decisions/bootstrap-docs-management-math.md に記載した。決定の番号とファイルの表に、このファイルの行を追加した。範囲の節の、決定の順に番号を付けた決定に、64〜66 を追加した。表の列の名前と変更の履歴の和語を、禁止の語の表に従って「内容」「追加する」に修正した。レビューの指摘に従い、変更の履歴の和語の動詞を「修正する」に、「上限」を「最大値」にした。略語の表に、Docs、MG、Math と NID を追加した |
| 2026-11-28 | 決定 67〜70 を、decisions/bootstrap-docs-management-math.md に追加した。決定の番号とファイルの表の行と、範囲の節の決定の番号を、64〜70 にした。略語の表に SW を追加した。レビューの指摘に従い、参照するドキュメントの表に決定 64〜70 の質問のファイルを追加し、主題の並びを箇条書にした。括弧の中の文に句点を打った |
| 2026-11-29 | 決定 71〜74 を、decisions/bootstrap-docs-management-math.md に追加した。決定の番号とファイルの表に、決定 71〜74 の行を追加した。範囲の節の決定の番号を 64〜74 にし、題名の日付を 2026-11-29 までにした。参照するドキュメントの表に、フェーズ 4 の設計を追加した。レビューの指摘に従い、決定 71〜74 の行の事項を、1 行に 1 個の箇条書にした |
| 2026-11-29 | 決定 75〜81 を、decisions/rule-tables-and-vocabulary.md に記載した。決定の番号とファイルの表に、決定 75〜81 の行を追加した。範囲の節の決定の番号を 64〜81 にした。表の列の名前と、変更の履歴の禁止の語などを、規定の語にした |
