# waiso-for-math のプロファイルの調査：これから確認する点

## 範囲

このファイルは、[math-standards.md](math-standards.md) の節「これから確認する点」の内容である。math-standards.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を math-standards-open-points.md に分割した。

## これから確認する点

| 確認する点 | 手掛かり | 今分かっている範囲 |
|---|---|---|
| 分野 Math の規格の集合 $\mathcal{S}'_{\text{Math}}$ に、どの規格を追加するか（ユーザーが決定する。） | この調査の規格の一覧 | 表記、数値、統計、不確かさ、形式仕様の候補を挙げた |
| $E_\Pi$ に $(\text{Math},\ \text{SW})$ を追加するか（ユーザーが決定する。） | software-languages.md の $\nu_{\text{proof}}$ | Lean の検査は SW にある |
| ISO 80000-2 の記号の表を、検査の規則にどこまで変換できるか | ISO 80000-2 の OBP の試し読み、JIS Z 8000-2 | 箇条の題名だけを参照した |
| Directives Part 2 の現行版で、27.5 と 9.3 が変わったか | ISO の Directives のページ | 2021 年版を参照した |
| 統計と GUM に対応する JIS と、JIS の価格 | JSA と JISC の詳細ページ | JIS Z 8000-1 と -2 の 2 本を確認した |
| AMS の書式の指針の規則 | AMS Style Guide: Journals | 取得できなかった |
| Isabelle で未完の証明を検出する方法 | Isabelle のシステムマニュアル | 最新版の名前だけを確認した |
| 数値の再計算の許容幅 $\epsilon_q$ | ISO/IEC 10967-1（CHF 0）、GUM | 出典のしきい値は発見していない |
| ISO/IEC 60559:2020 と IEEE 754-2019 の技術的内容の差 | 両方の規格の序文 | 60559:2020 は ISO/IEC/IEEE 60559:2011 を置き換えた |
| 規格のドキュメントの数式を、LLM（大規模言語モデル）がどの精度で検査するか | ProcessBench の手順 | 測定したのは競技の問題の解である |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[math-standards.md](math-standards.md) の節「これから確認する点」を移した |
