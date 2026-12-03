# decisions：ユーザーの決定のファイルの一覧

## 範囲

このディレクトリーには、WAISO-Auth の設計についてのユーザーの決定を、主題ごとのファイルに置く。このファイルは、そのファイルの一覧である。決定の番号の範囲と、各範囲を持つファイルの表は、[../decisions.md](../decisions.md) の索引にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../decisions.md](../decisions.md) | 決定 1〜81 の索引。番号の範囲ごとのファイル、主題、決定の日付 |
| [../README.md](../README.md) | WAISO-Auth の設計のファイルとディレクトリーの一覧 |

このファイルの一覧で使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| CAD | コンピューターによる設計（Computer-Aided Design） |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| Docs、MG、Math | ドキュメント、マネジメント、数学の各プロファイル |
| NID | NASA Interim Directive。NASA の暫定の指令 |

## ファイル

識別番号には、親の一覧 ../README.md と同じく、docs/waiso-auth を起点にしたパスを使う。改訂の記号は、各ファイルの変更の履歴にある行の数である。一覧の並びは、各ファイルが持つ決定の番号の順である。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| decisions/README.md | decisions：ユーザーの決定のファイルの一覧 | 5 | 一覧 | このディレクトリーのファイルの一覧 |
| [decisions/review-foundation.md](review-foundation.md) | 規格の扱い、審査の仕組み、WAISO の分割の方法への決定（質問 1〜15） | 2 | 決定 | 決定 1〜15 |
| [decisions/formalization-choices.md](formalization-choices.md) | 定式化に残った選択と、CAD の成果物の作り方への決定 | 2 | 決定 | 決定 16〜26 |
| [decisions/freecad-addon.md](freecad-addon.md) | FreeCAD を測定した結果を受けた、アドオンへの決定 | 2 | 決定 | 決定 27〜29 |
| [decisions/mesh-quality-thresholds.md](mesh-quality-thresholds.md) | メッシュの要素品質のしきい値への決定 | 1 | 決定 | 決定 30 |
| [decisions/drawing-annotation-comparison.md](drawing-annotation-comparison.md) | 2D 図面の注記の比べ方への決定 | 2 | 決定 | 決定 31、32 |
| [decisions/design-software-neuralware.md](design-software-neuralware.md) | デザイン、ソフトウェア、ニューラルウェアのプロファイルの質問 16〜30 への決定 | 2 | 決定 | 決定 33〜47 |
| [decisions/translation-scope.md](translation-scope.md) | 全文が無料の規格と資料の和訳の範囲への決定 | 1 | 決定 | 決定 48 |
| [decisions/docs-management-math.md](docs-management-math.md) | ドキュメント、マネジメント、数学のプロファイルの質問 31〜42 への決定 | 4 | 決定 | 決定 49〜60 |
| [decisions/gui-usability.md](gui-usability.md) | 管理 GUI の操作しやすさの質問 43〜45 への決定 | 3 | 決定 | 決定 61〜63 |
| [decisions/bootstrap-docs-management-math.md](bootstrap-docs-management-math.md) | Docs、MG、Math の計画とフェーズ 3、4 の設計への決定（決定 64〜74） | 4 | 決定 | 決定 64〜74 |
| [decisions/rule-tables-and-vocabulary.md](rule-tables-and-vocabulary.md) | 規則の表と語彙への決定（決定 75〜81） | 1 | 決定 | 決定 75〜81 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 決定 1〜32 と 48 のファイルを一覧に追加した。一覧に、次の列を追加した。<br>・識別番号<br>・題名<br>・改訂<br>・種類<br>次の節を追加した。<br>・範囲<br>・参照するドキュメント<br>・変更の履歴<br>識別番号は、docs/waiso-auth を起点にしたパスにした |
| 2026-11-28 | 決定 64〜66 のファイル decisions/bootstrap-docs-management-math.md を一覧に追加した。参照するドキュメントの表で、索引が持つ決定の範囲を 1〜66 にした。改訂の列の値を、変更の履歴の行の数に合わせた。値を修正したのは、次の行である。<br>・このファイル<br>・decisions/docs-management-math.md<br>・decisions/gui-usability.md<br>表の列の名前と変更の履歴の和語を、禁止の語の表に従って「内容」「追加する」に修正した。レビューの指摘に従い、略語の表を追加した。決定 64〜66 のファイルの題名を、決定の主題を列挙した題名にした |
| 2026-11-28 | decisions/bootstrap-docs-management-math.md の行の題名、改訂、内容を、決定 67〜70 の追加に合わせて修正した。参照するドキュメントの表で、索引が持つ決定の範囲を 1〜70 にした。レビューの指摘に従い、行の題名を、ファイルの短くした題名に合わせた |
| 2026-11-29 | decisions/bootstrap-docs-management-math.md の行の題名、改訂、内容を、決定 71〜74 の追加に合わせて修正した。参照するドキュメントの表で、索引が持つ決定の範囲を 1〜74 にした。このファイルの改訂を 4 にした |
| 2026-11-29 | 決定 75〜81 のファイル decisions/rule-tables-and-vocabulary.md を一覧に追加した。decisions/bootstrap-docs-management-math.md の行の改訂を 4 にした。参照するドキュメントの表で、索引が有する決定の範囲を 1〜81 にし、禁止の語を規定の語にした。このファイルの改訂を 5 にした |
