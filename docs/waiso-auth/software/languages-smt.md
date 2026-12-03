# Software のアダプターの仕様：SMT

## Scope

このドキュメントは SMT のソルバーで主張を証明する 2 個のアダプター z3 と cvc5 を規定する。TMB-SDP はツイ数幾何を改訂する開発計画（[sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd)）の識別番号である。2 個のアダプターは TMB-SDP の変更 H3 に該当する。対象は [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) の「Z3 の nlqsat」と「cvc5」の 2 本のブランチである。二乗和（SOS）の証明書のアダプター（変更 H4）は [languages-sos.md](languages-sos.md) にある。

2026-12-01 の時点で、ソルバーのインストール先は次のとおりである。

| ソルバー | バージョン | インストール先 |
|---|---|---|
| Z3 | 5.3.3 | D:/Programs/z3/bin/z3.exe |
| cvc5 | 1.4.2 | D:/Programs/cvc5-1.4.2/cvc5-Win64-x86_64-static/bin/cvc5.exe |

Cooperating Proof Calculus（CPC）の証明のチェッカー Ethos は、このコンピューターにない。ドキュメントと測定で確認できない点は節「確認する点」の表にある。

## Notation for description

記号は [languages.md](languages.md) と [languages-lean.md](languages-lean.md) の記号である。「（仮説）」を付けた文はドキュメントと測定のどちらでも確認していない。

## References

| 略称 | ドキュメント | 使用した箇所 |
|---|---|---|
| SL | [The SMT-LIB Standard, Version 2.7](https://smt-lib.org/papers/smt-lib-reference-v2.7-r2025-07-07.pdf) | 4.2.5「Checking for satisfiability」、図 3.10 の check_sat_response |
| CPC | [cvc5 1.4.2, Proof format: Cooperating Proof Calculus](https://cvc5.github.io/docs/latest/proofs/output_cpc.html) | 証明の出力のオプション、Ethos の結果、trust のステップ |
| ALE | [cvc5 1.4.2, Proof format: Alethe](https://cvc5.github.io/docs/latest/proofs/output_alethe.html) | Alethe の証明が扱う理論 |
| SDP | [sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) | TMB-SDP の変更 H3 |
| BR | [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) | 対象の 2 本のブランチ、ブランチが共有するコンポーネント |
| SyRS | [syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd) | REQ-11 のリークの判定 |
| LG | [languages.md](languages.md) | 記号 |
| LL | [languages-lean.md](languages-lean.md) | 記号 |
| LISA | [languages-isabelle.md](languages-isabelle.md) | 同じコンポーネントとして扱う条件 |
| LSOS | [languages-sos.md](languages-sos.md) | SOS の証明書のアダプター |
| 15289 | ISO/IEC/IEEE 15289:2019、Content of life-cycle information items (documentation) | 7.2（Description、Generic content）の項目名（scope、notation for description、references、glossary、change history）をこのドキュメントの見出しに使用した。7.2 の本文は WAISO のデータにない（仮説）。JIS X 0171:2020 は 15289 の 2019 年より前の規格を翻訳したものである。そのため、見出しには 15289:2019 の英語の原文を使用した |

## Glossary

| 略語 | 元の用語 |
|---|---|
| SMT | Satisfiability Modulo Theories |
| NRA | Nonlinear Real Arithmetic。非線形の実数算術を扱う SMT-LIB の論理 |
| CPC | Cooperating Proof Calculus。cvc5 の証明の形式 |
| SARIF | Static Analysis Results Interchange Format。静的解析の結果の形式 |
| SOS | sum of squares（二乗和） |

## アダプターが測定する量

2 個のアダプターの拡張子の集合は $\{\texttt{smt2}\}$ で、$\mathrm{cap} = \emptyset$ である。proof のほかの量は全て ⊥ である。$U$ はプロジェクトのディレクトリーで、$\mathrm{map}$ はその直下の .smt2 のファイルを返す。

comparator.json はプロジェクトのルートにあり、$\mathrm{Thm}(\delta)$ はその `theorem_names` である。定理 $t$ の入力はルートのファイル `t.smt2` である。全ての result の file は定理の名前で、line は 1 である。

## 証明の形

主張 $\varphi_t$ は順序体の言語の閉じた文である。この文は実数で解釈する。翻訳 $\tau_{\mathrm{SMT}}$ は $\neg\varphi_t$ を論理 NRA の 1 個の `assert` にする。`t.smt2` の最後の行は `(check-sat)` である。

```math
\mathrm{solver}(\neg\varphi_t) = \texttt{unsat} \ \Longrightarrow\ \mathbb{R} \models \varphi_t
```

SL 4.2.5 の定義ではソルバーはモデルがないことを確立したときに unsat を応答する。unknown の応答は探索が決着しなかったことを示す。その原因は資源の制限かソルバーの不完全性である。応答の集合は $\{\texttt{sat},\ \texttt{unsat},\ \texttt{unknown}\}$ である（SL 図 3.10）。$r(t)$ は出力の最初の行で、その行が応答の集合にないとき $r(t) = \bot$ とする。

## z3 のアダプター

run_proof は `t.smt2` の `(check-sat)` を `(check-sat-using nlqsat)` に置き換えたファイルを出力のディレクトリーに作成し、次のコマンドを実行する。`-T` は秒を単位とする時間の制限である。

```
z3 -smt2 -T:600 OUT/t.z3.smt2
```

2026-12-01 に Z3 5.3.3 で測定した値は次のとおりである。

| 主張 $\varphi_t$ | オプション | 出力 |
|---|---|---|
| $\forall x.\ x^2 \ge 0$ | なし | unsat |
| $\forall x.\ x^2 > 0$（偽の文） | なし | unknown |
| $\forall x.\ x^2 \ge 0$ | `proof=true` | unknown |

証明の出力を有効にすると、nlqsat は unknown を返した。branches.md も同じ結果を記載している。そのため z3 のブランチは証明書を有しない。nlqsat は偽の文に対しても unknown を返した。

```math
\psi_{\text{proof}}^{\text{Z3}}(\delta) = \exists t \in \mathrm{Thm}(\delta) :\ r_{\mathrm{Z3}}(t) \ne \texttt{unsat}
```

## cvc5 のアダプター

run_proof は次のコマンドを実行する。`--tlimit` はミリ秒を単位とする時間の制限である（cvc5 の `--help`）。CPC の形式を選択すると、cvc5 は unsat の行の後に証明を出力する（CPC「Generating CPC Proofs」）。

```
cvc5 --tlimit=600000 --dump-proofs --proof-format-mode=cpc t.smt2
ethos OUT/t.cpc
```

アダプターは、cvc5 の出力のうち 2 行目以降にある証明を `OUT/t.cpc` に保存する。Ethos は CPC の証明のチェッカーである。全てのステップが完全に記載されていれば Ethos は correct を返し、trust のステップが 1 個でもあれば incomplete を返す。trust のステップは根拠なしに任意の式を導くステップである。cvc5 は trust のステップに記録した内部の規則を警告で出力する（CPC「Checking with Ethos」）。$c(t)$ は Ethos の出力で、$\{\texttt{correct},\ \texttt{incomplete}\}$ 以外の出力は $\bot$ とする。

Alethe の形式が扱う理論は次のとおりである（ALE）。

- 等号と未解釈関数
- 線形算術
- ビットベクトル
- 文字列の一部

非線形の実数算術はこの一覧にないので、アダプターは CPC の形式を使用する。

2026-12-01 に cvc5 1.4.2 で測定した値は次のとおりである。

| 主張 $\varphi_t$ | 出力 |
|---|---|
| $\forall x.\ x^2 \ge 0$ | unsat。CPC の証明は 192 行で、trust のステップを含まない |
| $\forall x.\ x^2 > 0$（偽の文） | sat |
| $\forall x.\ x \le 0$（偽の文） | sat |

```math
\psi_{\text{proof}}^{\text{cvc5}}(\delta) = \exists t \in \mathrm{Thm}(\delta) :\ r_{\mathrm{cvc5}}(t) \ne \texttt{unsat} \ \lor\ c(t) = \bot
```

conv_proof は、$c(t) = \texttt{incomplete}$ の定理に level が warning の result を 1 個作成する。sw-proof が計数するのは level が error の result なので、この定理は合格する。このとき cvc5 は定理 $t$ の $B_i$ で信頼するコンポーネントになる。

## result の ruleId と level

ruleId の値はアダプターが出力する文字列である。

| ruleId | 条件 | level |
|---|---|---|
| `入力がない` | `t.smt2` がない | error |
| `反例` | $r(t) = \texttt{sat}$ | error |
| `決定できない` | $r(t) \in \{\texttt{unknown},\ \bot\}$ | error |
| `証明書のチェックの失敗` | cvc5 で、$r(t) = \texttt{unsat}$ かつ $c(t) = \bot$ | error |
| `trust のステップ` | cvc5 で、$c(t) = \texttt{incomplete}$ | warning |

## ブランチの依存の集合

次の表は 2 本のブランチの $B_i$ に入るコンポーネントである。REQ-11（[syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd)）のリークの判定はこの表を入力にする。

| コンポーネントの種類 | Z3 の nlqsat | cvc5 |
|---|---|---|
| 翻訳 | $\tau_{\mathrm{SMT}}$（`t.smt2`） | $\tau_{\mathrm{SMT}}$（同じ `t.smt2`） |
| 証明 | なし | CPC の証明 |
| チェッカー | Z3 5.3.3 の nlqsat と、円柱状代数分解の理論 | Ethos。$c(t) = \texttt{incomplete}$ のときは cvc5 1.4.2 も含む |
| 公理 | Z3 の実閉体の理論 | cvc5 と CPC の規則 |
| ライブラリー | なし | CPC を定義する Ethos のファイル Cpc.eo |
| アダプター | smt.py の置換と応答の解析 | smt.py の応答の解析 |

Z3 と cvc5 のブランチは $\tau_{\mathrm{SMT}}$ を共有する（[branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md)）。Isabelle の contrib にも cvc5 1.3.4 と Z3 4.4.0pre-8 がある。これらをこの 2 本のブランチと同じコンポーネントとして扱う条件は、[languages-isabelle.md](languages-isabelle.md)「証明が使用するソルバー」にある。

## テストの設計

comparator.json の `theorem_names` は各行の $t$ の 1 個である。

| 番号 | アダプター | 種類 | 主張 $\varphi_t$ | 期待する proof.sarif の result（ruleId、level） |
|---|---|---|---|---|
| S1 | z3 | 合格する証明 | $\forall x.\ x^2 \ge 0$ | なし |
| S2 | z3 | 失敗する証明 | $\forall x.\ x^2 > 0$ | （`決定できない`、error）。測定の値は unknown |
| S3 | cvc5 | 合格する証明 | $\forall x.\ x^2 \ge 0$ | なし。測定では、cvc5 は unsat を出力し、続けて trust のステップを含まない証明を出力した。Ethos の結果は未測定 |
| S4 | cvc5 | 失敗する証明 | $\forall x.\ x \le 0$ | （`反例`、error）。測定の値は sat |
| S5 | cvc5 | 未完の証明 | Ethos が incomplete を返す文 | （`trust のステップ`、warning） |
| S6 | z3、cvc5 | ツールがない | z3、cvc5、ethos のうち 1 個以上が PATH にない | proof.sarif を作成しない。produce() は proof を「ツールがない」と報告する |
| S7 | z3 | 入力がない | `t.smt2` を削除する | （`入力がない`、error） |

## 確認する点

| 確認する点 | 確認の方法 | 現在の状態 |
|---|---|---|
| Ethos の入手方法とコマンドの引数 | cvc5 のリポジトリーの contrib/get-ethos-checker | CPC によれば、このスクリプトが Ethos と実行用のスクリプトを作成する |
| NRA の証明で trust のステップになる規則 | S5 の cvc5 の警告と、Cpc.eo | 2026-12-01 の測定では、$\forall x.\ x^2 \ge 0$ の証明は trust のステップを含まなかった |
| 時間の制限を超えたときの z3 と cvc5 の出力 | 時間の制限を超える文のテスト | 最初の行が応答の集合にないとき、$r = \bot$ にする |
| cvc5 と Ethos のライセンス、Z3 のライセンスの名前 | 各配布物の LICENSE のファイル | D:/Programs/z3/LICENSE.txt には Microsoft Corporation の著作権が記載されている |

## Change history

| バージョン | 日付 | 変更 |
|---|---|---|
| 1 | 2026-12-01 | 最初のバージョン。TMB-SDP の変更 H3 の設計と、Z3 5.3.3 と cvc5 1.4.2 で測定した結果を記載した |
| 2 | 2026-12-02 | 見出しを ISO/IEC/IEEE 15289:2019 7.2 の項目名にした。証明系の系統はブランチと記載した。構成要素はコンポーネントと記載した。カーネルやチェッカーによる確認はチェックと記載した |
