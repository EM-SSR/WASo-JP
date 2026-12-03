# ブートストラップの計画の質問（決定 64〜70）

## 範囲

このファイルは、[bootstrap-docs-management-math.md](bootstrap-docs-management-math.md) の計画について、メインエージェントが 2026-11-28 に質問フォームで聞いた 7 個の質問と、選択肢の文を列挙する。7 個のうち 4 個は、フェーズ 3 の設計（[bootstrap-docs-management-math-design.md](bootstrap-docs-management-math-design.md)）についての質問である。ユーザーの答えは、[../decisions/bootstrap-docs-management-math.md](../decisions/bootstrap-docs-management-math.md) の決定 64〜70 にある。質問と選択肢の文は、質問フォームに出した文のままである。ただし、決定 68 の質問で、Strawberry Perl について書いた語は、表記のルールの禁止の語なので、「必要です」に修正した。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [bootstrap-docs-management-math.md](bootstrap-docs-management-math.md) | 質問の対象の計画 |
| [bootstrap-docs-management-math-design.md](bootstrap-docs-management-math-design.md) | 決定 67〜70 の質問の対象の、フェーズ 3 の設計 |
| [../decisions/bootstrap-docs-management-math.md](../decisions/bootstrap-docs-management-math.md) | ユーザーの答え（決定 64〜70） |

## 略語

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| MG、SW | マネジメントとソフトウェアの各プロファイル |
| NPR | NASA Procedural Requirements。NASA の手続の要求 |
| NID | NASA Interim Directive。NASA の暫定の指令 |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| REVP、VERP、IRD、ICD、SVALP、SVS、TSTP、OPS、ACCP、MNTP、HDR | SW の工程の表の成果物の記号。元の用語は [../software/process.md](../software/process.md)「略語」にある |

## 質問と選択肢

### 計画の質問

| 決定 | 質問 | 選択肢 |
|---|---|---|
| 64 | 購入した ISO の規格 9 本（1 ユーザーの使用許諾）の本文から作るユニットと和訳を、どこに置くか | A：purchased/ の下。units/ と ja/ を .work/waiso-auth/purchased/ に置き、配らない。docs/md-ref/ には、規格ごとの README だけを置く<br>B：docs/md-ref/ に置く。ほかの規格の和訳と同じ構成にする。リポジトリーは共有しない前提になる |
| 65 | S1000D の本文は、users.s1000d.org で利用条件に同意しないと取得できない。配布のページの一覧では Issue 7 が最初の行で、調査は Issue 6 を最新としている。どうするか | A：ユーザーが利用条件に同意して最新の Issue を取得し、保存先を伝える。版は取得した Issue にする<br>B：本文なしで進める。配布のページだけで進め、S1000D の規則は知識の水準にする。版は Issue 6 のまま |
| 66 | NPR 7120.5F は、最新の要求が暫定の指令 NID 7120.148 にあると書いている。NID 7120.148 を MG の規格に追加するか | A：追加する。本文を取得し、NPR 7120.5F と食い違う箇所では NID を優先する<br>B：追加しない。決定 50 の範囲のままにし、NPR 7120.5F だけを使う |

### フェーズ 3 の設計の質問

| 決定 | 質問 | 選択肢 |
|---|---|---|
| 67 | フェーズ 3 のコードの重要度の分類の案は、docs、management、math の 3 個のコンポーネントとも C です。出典に値がないしきい値の案は、命令の網羅率 0.90、判定の網羅率 0.80、静的解析と型の検査の指摘の数 0、ISO/IEC 5055 の 4 個の特性の弱点の数 0 です。記録は src/WAISO-harness/criticality.qmd に置きます。この案を承認しますか？ | A：承認する<br>B：網羅率を 1 にする<br>C：分類を B にする |
| 68 | 検査に使う外部のファイルとツールのうち、この端末にあるのは Java（Amazon Corretto 25）だけです。ないものは、lid.176、MathML 3 の RelaxNG のスキーマ、LaTeXML（Strawberry Perl が必要です。）、Z の型検査器（fuzz）です。どれを取得しますか？ | A：小さい 2 個だけ<br>B：全部を取得する<br>C：何も取得しない |
| 69 | organize/plan.py の register に引数 adjust を追加します。このファイルは、フェーズ 3 で変えると計画に書いたディレクトリーの外にあります。変更を承認しますか？ | A：承認する<br>B：承認しない |
| 70 | SW の工程の表の 25 行のうち、除外の行が 11 行（REVP、VERP、IRD、ICD、SVALP、SVS、TSTP、OPS、ACCP、MNTP、HDR）です。除外をどう決定しますか？ | A：管理 GUI で決定する<br>B：ここで全部を承認する |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | フェーズ 3 の設計の 4 個の質問（決定 67〜70）と選択肢の文を追加した。質問の表を、計画の質問とフェーズ 3 の設計の質問の 2 個の節に分割した。題名と範囲の決定の番号を、64〜70 にした |
| 2026-11-28 | レビューの指摘に従い、略語の節を追加した。参照するドキュメントの節を追加した。括弧の中の文に句点を打った。決定 68 の質問で修正した語を書いた |
