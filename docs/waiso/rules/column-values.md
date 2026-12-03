# 規則の表の判定者、分野、重大、件数の決定の方法

## 範囲

このファイルは、規則の表（[README.md](README.md)）の 4 列（判定者、分野、重大、件数）の値の決定の方法を規定する。README.md の字数が規則 F-1 の最大値（14,000 字）を超えたので、README.md から分割した。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | 規則の表の形と記述の規則 |
| [WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) | 分類と扱い、判定者と担当の独立 |
| [WAISO-Auth の generalization.md](../../waiso-auth/generalization.md) | 判定者の分類の方法（決定 75） |

## 決定の方法

式は、[WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) の「分類と扱い」と「判定者と担当の独立」にある。

- 判定者：範囲が S の規則は P（プログラム）にする。ほかの規則は、原則として L（エディター）にする。最終の確認は人間が行える。H（人間）にするのは、エディターでは判定できない十分な理由がある規則だけで、その理由を各ファイルの「判定者、重大、件数の理由」の節に記載する（WAISO-Auth の決定 75、[generalization.md](../../waiso-auth/generalization.md)「判定者の分類の方法」）。
- 分野：全ての分野で共有する 5 本の規格（[WAISO-Auth の決定](../../waiso-auth/decisions.md) 15）の規則は 0 にする。ほかの規則は、その規則を適用する分野にする。ただし、5 本の規格を引く規則でも、一つの分野の型だけを対象にする規則は、その分野にする。例えば、15289 を引く WI-40 は Docs、29148 を引く WR-32 は MG である。5 本は、次の規格である。
  - ISO 29845
  - ISO 7200
  - ISO/IEC/IEEE 15288
  - ISO/IEC/IEEE 15289
  - ISO/IEC/IEEE 29148
- 重大：違反すると成果物の意図した結果を損なう規則に、1 を付ける（ISO/IEC 17021-1 の 3.12、WAISO-Auth の決定 19）。PCB の意図した結果は、次の三つである。
  - 回路が動くこと
  - 基板を製造できること
  - 認証官が審査できること

  CAD の意図した結果は、次の四つである。
  - 受け手のシステムが、形状と PMI を送り手と同じに読み込めること
  - 図面と 3D モデルのとおりに、部品を製造して検査できること
  - 解析の結果を、決定した使用の文脈の判断に使用できること
  - 認証官が審査できること

  ほかの分野の意図した結果は、次の場所にある。
  - Design：[design-overview.md](design/design-overview.md)
  - Software と Neuralware：各ファイルの「判定者、重大、件数の理由」の節
  - Docs：[docs/README.md](docs/README.md)「重大を決定する意図した結果」
  - MG：[management/README.md](management/README.md)
  - Math：[math/README.md](math/README.md)
- 件数：重大が 0 で、一つの成果物に同じ規則の違反が何件も出る規則に記載する。値は、どの規則も 3 にした。WAISO-Auth の決定 19 は、件数の値を規定していない。同じ違反が一つの成果物に 3 件あれば、書き手の手順の誤りと判断した。

規則ごとの理由は、各ファイルの「判定者、重大、件数の理由」の節に記載する。判定者が P で、重大が 0 で、件数が「なし」の規則を、その節に載せるかは、分野ごとに決定する。MG の規則の表は、全ての規則を載せる。計画のフェーズ 5 の合格基準が、全ての規則に重大と件数の理由を求めるためである（[WAISO-Auth の profiles/bootstrap-docs-management-math.md](../../waiso-auth/profiles/bootstrap-docs-management-math.md)）。人間が管理 GUI で承認するまで、4 列の値はテストに使用されない。

水準が知識の規則の所見は、重大の値によらず、懸念事項になる（[WAISO-Auth の generalization.md](../../waiso-auth/generalization.md)「所見の分類と扱い」）。水準が知識の規則の重大と件数は、本文で水準を上げた後に効く。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | README.md から分割した。判定者の決定の方法を、WAISO-Auth の決定 75 に合わせた |
